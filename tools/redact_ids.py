"""Repodaki docx/pptx/xlsx/pdf kopyalarından öğrenci numaralarını siler.

Yalnızca bu repodaki dosyalara yazar; yerel orijinallere dokunmaz.
sync_from_local.ps1 sonunda otomatik çalışır. Elle: python tools/redact_ids.py
PDF için PyMuPDF gerekir (pip install pymupdf).
"""
import re
import os
import sys
import zipfile
from pathlib import Path

# Öğrenci numarası biçimleri (numaraların kendisi bu dosyada yazmaz)
ID = r"(?:2000\d{5}|\d{2}LELE\d{3})"
XML_RE = re.compile(r">(\s*)" + ID + r"(\s*)<")
TEXT_RE = re.compile(r"\b" + ID + r"\b")

REPO = Path(__file__).resolve().parent.parent


def redact_office(path):
    with zipfile.ZipFile(path) as z:
        items = [(i, z.read(i.filename)) for i in z.infolist()]
    changed = 0
    out = []
    for info, data in items:
        if info.filename.endswith(".xml"):
            text = data.decode("utf-8")
            new, n = XML_RE.subn(r">\1\2<", text)
            if n:
                changed += n
                data = new.encode("utf-8")
        out.append((info, data))
    if not changed:
        return 0
    tmp = path.with_name(path.name + ".tmp")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as z:
        for info, data in out:
            z.writestr(info, data)
    os.replace(tmp, path)
    return changed


def redact_pdf(path):
    import pymupdf as fitz

    doc = fitz.open(path)
    changed = 0
    for page in doc:
        for match in set(TEXT_RE.findall(page.get_text())):
            for rect in page.search_for(match):
                page.add_redact_annot(rect, fill=(1, 1, 1))
                changed += 1
        if changed:
            page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_NONE)
    if changed:
        tmp = path.with_suffix(".redact.pdf")
        doc.save(tmp, garbage=3, deflate=True)
        doc.close()
        os.replace(tmp, path)
    else:
        doc.close()
    return changed


def main():
    total = 0
    for path in sorted(REPO.rglob("*")):
        if ".git" in path.parts or not path.is_file():
            continue
        ext = path.suffix.lower()
        if ext in (".docx", ".pptx", ".xlsx"):
            n = redact_office(path)
        elif ext == ".pdf":
            n = redact_pdf(path)
        else:
            continue
        if n:
            print(f"silindi {n:2d}  {path.relative_to(REPO)}")
            total += n
    print(f"toplam {total}")


if __name__ == "__main__":
    sys.exit(main())
