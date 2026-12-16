#!/usr/bin/env python3
"""Periksa cover letter submisi jurnal: salinan sama, panjang halaman, frasa wajib, sisa placeholder, klaim tanpa pagar.

  python3 -I cek_surat.py cover_letter.md Cover_letter.docx Cover_letter.pdf
  python3 -I cek_surat.py cover_letter.md Cover_letter.pdf --sampai "## Suggested reviewers" --halaman-maks 2 \\
      --wajib "Computer Standards & Interfaces" --wajib "10.1016/j.csi.2026.104170"

Sumber: .md/.txt (markup Markdown dibuang), .docx (word/document.xml), .pdf (pdftotext). Dengan --sampai TEKS, setiap salinan
dipotong pada kemunculan pertama TEKS (mis. bagian usulan penelaah yang tidak ikut ke PDF).

Pemeriksaan (exit 1 bila ada yang gagal):
  - semua salinan berisi teks yang sama (dibandingkan pada huruf dan angka saja; nomor halaman, form feed, dan pemenggalan kata
    di PDF dibuang dulu, karena pdftotext menyisipkan nomor halaman di tengah kalimat yang terbelah halaman);
  - PDF tidak lebih dari --halaman-maks halaman (bila diberikan);
  - setiap --wajib muncul di setiap salinan;
  - tidak ada sisa placeholder: [..], TODO, XXX, ???, <...>.
Dilaporkan tanpa menggagalkan: jumlah kata, dan klaim tanpa pagar (first, only, state of the art, to the best of our knowledge).

Hanya pustaka standar; .pdf butuh pdftotext dan pdfinfo (poppler-utils).
"""
import argparse, re, shutil, subprocess, sys, unicodedata, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
KLAIM = re.compile(r"\b(we are the first|the first to|(?:the )?first (?:study|work|paper|attempt|time)|the only (?:study|work|paper|"
                   r"method|approach|one)|state[- ]of[- ]the[- ]art|to the best of our knowledge)\b", re.I)
# Placeholder: [HURUF BESAR], [kata kata] tanpa angka (mis. [Author One], [email]), [...], TODO, XXX, ???, <isi>.
# Kurung berisi angka tidak ditandai: sitasi [1], [9,13] dan format pendanaan Elsevier "[grant numbers 123/45]".
PLACEHOLDER = re.compile(r"\[(?:[A-Za-z][A-Za-z ,'/-]{1,40}|\.\.\.|…)\]|\bTODO\b|\bXXX\b|\?\?\?|<[a-z][a-z _-]{2,}>")


def baca(path):
    p = Path(path)
    if p.suffix == ".pdf":
        if not shutil.which("pdftotext"):
            sys.exit("pdftotext tidak ada: pasang poppler-utils")
        t = subprocess.run(["pdftotext", str(p), "-"], capture_output=True, text=True).stdout
        t = t.replace("\f", "\n")
        t = re.sub(r"(?m)^\s*\d{1,3}\s*$", "", t)          # nomor halaman di baris sendiri
        return re.sub(r"(\w)-\n\s*(\w)", r"\1\2", t)        # pemenggalan kata di akhir baris
    if p.suffix == ".docx":
        with zipfile.ZipFile(p) as z:
            root = ET.fromstring(z.read("word/document.xml"))
        return "\n".join("".join(x.text or "" for x in par.iter(W + "t")) for par in root.iter(W + "p"))
    t = p.read_text(encoding="utf-8")
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)          # [teks](url) -> teks
    return re.sub(r"(?m)^\s*(#+|[-*]\s|>\s?)|\*\*|__|(?<!\w)[*_](?!\s)|(?<!\s)[*_](?!\w)", "", t)


def huruf(t):
    return re.sub(r"[^0-9a-z]", "", unicodedata.normalize("NFKC", t).lower())   # NFKC: ligatur PDF (ﬁ, ﬃ) jadi huruf biasa


def halaman(pdf):
    if not shutil.which("pdfinfo"):
        return None
    out = subprocess.run(["pdfinfo", str(pdf)], capture_output=True, text=True).stdout
    m = re.search(r"^Pages:\s+(\d+)", out, re.M)
    return int(m.group(1)) if m else None


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("berkas", nargs="+", help="salinan cover letter (.md/.txt/.docx/.pdf)")
    ap.add_argument("--sampai", help="potong setiap salinan pada kemunculan pertama teks ini")
    ap.add_argument("--halaman-maks", type=int)
    ap.add_argument("--wajib", action="append", default=[], help="frasa yang harus ada (boleh berulang)")
    a = ap.parse_args()

    gagal = []
    teks = {}
    for f in a.berkas:
        t = baca(f)
        if a.sampai:
            i = t.find(a.sampai.lstrip("# ").strip()) if a.sampai not in t else t.find(a.sampai)
            if i >= 0:
                t = t[:i]
        teks[f] = t

    acuan_f, acuan = next(iter(teks.items()))
    for f, t in teks.items():
        x, y = huruf(acuan), huruf(t)
        if x != y:
            i = next((k for k in range(min(len(x), len(y))) if x[k] != y[k]), min(len(x), len(y)))
            gagal.append(f"salinan berbeda: {f} vs {acuan_f} (mulai di '...{y[max(0, i - 30):i + 30]}...' "
                         f"vs '...{x[max(0, i - 30):i + 30]}...')")

    for f, t in teks.items():
        datar = " ".join(t.split())
        for w in a.wajib:
            if " ".join(w.split()) not in datar:
                gagal.append(f"{f}: frasa wajib tidak ada: {w!r}")
        for m in PLACEHOLDER.finditer(t):
            gagal.append(f"{f}: sisa placeholder {m.group(0)!r}")
        if f.endswith(".pdf") and a.halaman_maks:
            n = halaman(f)
            if n is None:
                gagal.append("pdfinfo tidak ada: jumlah halaman tidak bisa dicek")
            elif n > a.halaman_maks:
                gagal.append(f"{f}: {n} halaman (> {a.halaman_maks})")

    datar = " ".join(acuan.split())
    print(f"{len(teks)} salinan; {len(datar.split())} kata di {acuan_f}")
    for f in teks:
        if f.endswith(".pdf"):
            print(f"  {f}: {halaman(f)} halaman")
    for m in KLAIM.finditer(datar):
        print(f"  klaim tanpa pagar? '...{datar[max(0, m.start() - 50):m.end() + 50]}...'")
    for g in gagal:
        print("GAGAL:", g)
    print("OK" if not gagal else f"{len(gagal)} masalah")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
