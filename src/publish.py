"""Build the page from a folder of graduate PDFs.

    python3 src/publish.py "folder with the PDFs"

Writes index.html in the repository root. The page is not locked: anyone who can
open it can read every graduate's data. Keep the PDFs outside this folder.
Needs: pip install -r src/requirements.txt
"""
import base64, json, os, re, sys
from collections import Counter
from extract import read_all

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(os.path.dirname(HERE), "index.html")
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

    data = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    out = embed("template.html").replace("/*DATA*/[]", data)
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(out)
    print(f"{len(rows)} graduates written to {OUT}")


if __name__ == "__main__":
    main()
