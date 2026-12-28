"""Build the password-protected page from a folder of graduate PDFs.

    python3 src/publish.py "folder with the PDFs"

Asks for the staff password, then writes index.html in the repository root.
Only encrypted data is written. Keep the PDFs outside this folder.
Needs: pip install -r src/requirements.txt
"""
import base64, getpass, hashlib, json, os, re, sys
from collections import Counter
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from extract import read_all

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "index.html")
ROUNDS = 600_000      # PBKDF2 rounds: makes each password guess slow
SHORTEST = 16         # anyone can download the locked page, so a short password is not safe
PROGRAMS = {          # word in the PDF: Arabic name, English name
    "المعمارية": ("الهندسة المعمارية", "Architectural Engineering"),
    "المدنية": ("الهندسة المدنية - مدني عام", "Civil Engineering"),
    "ميكاترونكس": ("الهندسة الميكانيكية - ميكاترونكس", "Mechatronics Engineering"),
    "الكهربية": ("الهندسة الكهربية - الاتصالات والالكترونيات", "Electronics and Communications Engineering"),
}


def clean(r):
    names = next((v for k, v in PROGRAMS.items() if k in r["program"]), None)
    if not names:
        raise SystemExit(f"New program, add it to PROGRAMS in publish.py: {r['program']}")
    return {
        "code": r["code"], "name": r["name"], "faculty": r["faculty"],
        "program": names[0], "program_en": names[1], "nationality": r["nationality"],
        "gpa": float(r["gpa"]),
        "grade": re.sub(r"\s*مع مرتبة", " مع مرتبة", r["grade"]),
        "year": int(r["year"]), "term": r["term"],
        "source": r["source"], "page": r["page"],
    }


def embed(name):
    """Read a page from src/ and put the files it names from brand/ inside it."""
    def brand(m):
        with open(os.path.join(HERE, m[1]), "rb") as f:
            raw = f.read()
        return raw.decode() if m[1].endswith(".css") else "data:image/png;base64," + base64.b64encode(raw).decode()
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return re.sub(r"\{\{(brand/[\w.-]+)\}\}", brand, f.read())


def lock(text, password):
    salt, iv = os.urandom(16), os.urandom(12)
    key = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, ROUNDS)
    data = AESGCM(key).encrypt(iv, text.encode(), None)
    b64 = lambda b: base64.b64encode(b).decode()
    return json.dumps({"rounds": ROUNDS, "salt": b64(salt), "iv": b64(iv), "data": b64(data)})


def main():
    if len(sys.argv) != 2:
        raise SystemExit(__doc__)
    rows = [clean(r) for r in read_all(sys.argv[1])]
    if not rows:
        raise SystemExit("No graduates found in that folder.")
    twice = [c for c, n in Counter(r["code"] for r in rows).items() if n > 1]
    if twice:
        raise SystemExit(f"Same code used twice: {twice}")
    rows.sort(key=lambda r: (-r["year"], r["program_en"], -r["gpa"]))

    password = os.environ.get("STAFF_PASSWORD") or getpass.getpass("Staff password: ")
    if len(password) < SHORTEST:
        raise SystemExit(f"Use at least {SHORTEST} characters.")
    if "STAFF_PASSWORD" not in os.environ and getpass.getpass("Again: ") != password:
        raise SystemExit("The two passwords are different.")

    data = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    page = embed("template.html").replace("/*DATA*/[]", data)
    out = embed("lock.html").replace("/*LOCKED*/null", lock(page, password))
    if any(r["name"] in out or r["code"] in out for r in rows):
        raise SystemExit("Stopped: student data would be readable in the page.")
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"{len(rows)} graduates locked in {OUT}")


if __name__ == "__main__":
    main()
