"""Read the graduate PDFs and return clean rows. Used by publish.py."""
import contextlib, glob, io, json, os, re, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
import fitz

COLS = ["seq", "code", "name", "faculty", "program", "nationality", "gpa", "grade", "year", "term"]


def page_chars(page):
    """Characters in reading order as (char, x, y), with ligatures un-reversed.

    The PDFs store لا and الله backwards: zero-width letters followed by one wide
    glyph. Reversing each such group restores the correct spelling.
    """
    out = []
    for b in page.get_text("rawdict")["blocks"]:
        for l in b.get("lines", []):
            for s in l["spans"]:
                group = []
                for ch in s["chars"]:
                    x0, y0, x1, y1 = ch["bbox"]
                    group.append(ch["c"])
                    if x1 - x0 < 0.1:
                        continue
                    out += [(c, (x0 + x1) / 2, (y0 + y1) / 2) for c in reversed(group)]
                    group = []
                if group:
                    raise ValueError("ligature without a base glyph")
            out.append((" ", None, None))
    return out


def page_rows(page):
    with contextlib.redirect_stdout(io.StringIO()):
        tables = page.find_tables().tables
    chars = page_chars(page)
    for t in tables:
        for r in t.rows:
            cells = sorted((c for c in r.cells if c), key=lambda c: -c[0])
            texts = [""] * len(cells)
            last = None
            for c, x, y in chars:
                if x is None:
                    if last is not None:
                        texts[last] += " "
                    last = None
                    continue
                for i, (x0, y0, x1, y1) in enumerate(cells):
                    if x0 <= x < x1 and y0 <= y < y1:
                        texts[i] += c
                        last = i
                        break
            yield [re.sub(r"\s+", " ", v).strip() for v in texts]


def read_file(path):
    rows, skipped = [], []
    with fitz.open(path) as doc:
        for n, page in enumerate(doc, 1):
            for v in page_rows(page):
                if len(v) == 10 and re.fullmatch(r"\d{5,}", v[1]):
                    rows.append(dict(zip(COLS, v), source=os.path.basename(path), page=n))
                elif v[:2] != ["م", "كود"]:
                    skipped.append((os.path.basename(path), n, v))
        # Every 7-digit student code in the text must have become a row.
        found = sum(len(re.findall(r"(?<!\d)\d{7}(?!\d)", p.get_text())) for p in doc)
    if skipped or found != len(rows) or [r["seq"] for r in rows] != [str(i) for i in range(1, len(rows) + 1)]:
        raise SystemExit(f"Check {path}: {len(rows)} rows read, {found} codes found, unread: {skipped}")
    return rows


def read_all(folder):
    files = sorted(glob.glob(os.path.join(folder, "**", "*.pdf"), recursive=True))
    if not files:
        raise SystemExit(f"No PDF files in {folder}")
    with ThreadPoolExecutor(max_workers=4) as pool:
        return [r for rows in pool.map(read_in_subprocess, files) for r in rows]


def read_in_subprocess(path):
    """One process per PDF, so the files are read in parallel."""
    p = subprocess.run([sys.executable, os.path.abspath(__file__), path], capture_output=True)
    if p.returncode:
        raise SystemExit(p.stderr.decode("utf-8", "replace"))
    return json.loads(p.stdout)


if __name__ == "__main__":
    print(json.dumps(read_file(sys.argv[1])))
