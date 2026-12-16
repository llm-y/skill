#!/usr/bin/env python3
"""Periksa highlights naskah jurnal: jumlah butir, panjang, salinan yang sama, angka yang tertelusur ke naskah.

  python3 -I cek_highlights.py highlights.txt
  python3 -I cek_highlights.py main.tex highlights.txt highlights.docx --naskah main.pdf --judul "Judul artikel"
  python3 -I cek_highlights.py highlights.txt --maks 85 --min 3 --butir-maks 5

Sumber yang dibaca:
  .tex   butir \\item di dalam lingkungan highlights (\\begin{highlights} ... \\end{highlights})
  .txt   satu butir per baris; penanda "-", "*", "•" di depan dibuang
  .md    sama dengan .txt
  .docx  satu butir per paragraf (dibaca dari word/document.xml); paragraf "Highlights" dan --judul dibuang

Pemeriksaan (exit 1 bila ada yang gagal):
  - jumlah butir dalam rentang --min..--butir-maks (bawaan 3..5, ketentuan Elsevier);
  - setiap butir <= --maks karakter termasuk spasi (bawaan 85), dihitung pada teks seperti tercetak;
  - semua salinan berisi butir yang sama persis (urutan ikut dicek);
  - dengan --naskah: setiap angka di highlights muncul di teks naskah (.tex/.txt/.md, atau .pdf lewat pdftotext).
Dilaporkan tanpa menggagalkan: butir tanpa kata kebaruan (new, novel, propose, improve, better) dan klaim tanpa pagar
("first", "only", "state of the art", "to the best of our knowledge").

Hanya pustaka standar; .pdf butuh pdftotext (poppler-utils).
"""
import argparse, re, shutil, subprocess, sys, unicodedata, zipfile
from pathlib import Path
from xml.etree import ElementTree as ET

W = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
BARU = re.compile(r"\b(new|novel|propos\w*|improv\w*|better)\b", re.I)
KLAIM = re.compile(r"\b(first|only|state[- ]of[- ]the[- ]art|to the best of our knowledge|unprecedented)\b", re.I)
ANGKA = re.compile(r"(?<![\w.])[-−]?\d+(?:[.,]\d+)*(?:\s?%)?")


def latex_ke_teks(s):
    """Teks seperti tercetak: cukup untuk menghitung karakter highlights (bukan konverter LaTeX umum)."""
    s = re.sub(r"(?<!\\)%.*", "", s)
    s = s.replace(r"\%", "%").replace(r"\&", "&").replace(r"\_", "_").replace("~", " ").replace(r"\,", " ")
    s = s.replace("---", "—").replace("--", "–")
    s = re.sub(r"\\times\b", "×", s)
    s = re.sub(r"\\(textbf|textit|emph|mathrm|text|texttt)\{([^{}]*)\}", r"\2", s)
    s = s.replace("$", "")
    s = re.sub(r"\\[a-zA-Z]+\*?", "", s)
    s = s.replace("{", "").replace("}", "")
    return " ".join(s.split())


def dari_tex(teks):
    m = re.search(r"\\begin\{highlights\}(.*?)\\end\{highlights\}", teks, re.S)
    if not m:
        sys.exit("lingkungan highlights tidak ditemukan di berkas .tex")
    return [latex_ke_teks(b) for b in re.split(r"\\item\b", m.group(1))[1:] if latex_ke_teks(b)]


def dari_baris(teks):
    out = []
    for ln in teks.splitlines():
        ln = re.sub(r"^\s*([-*•●▪]|\d+[.)])\s+", "", ln).strip()
        if ln and ln.lower() != "highlights":
            out.append(" ".join(ln.split()))
    return out


def dari_docx(path, judul):
    with zipfile.ZipFile(path) as z:
        root = ET.fromstring(z.read("word/document.xml"))
    out = []
    for p in root.iter(W + "p"):
        t = " ".join("".join(x.text or "" for x in p.iter(W + "t")).split())
        if t and t.lower() != "highlights" and t != judul:
            out.append(t)
    return out


def baca_butir(path, judul):
    p = Path(path)
    if p.suffix == ".tex":
        return dari_tex(p.read_text(encoding="utf-8"))
    if p.suffix == ".docx":
        return dari_docx(p, judul)
    return [b for b in dari_baris(p.read_text(encoding="utf-8")) if b != judul]


def teks_naskah(path):
    p = Path(path)
    if p.suffix == ".pdf":
        if not shutil.which("pdftotext"):
            sys.exit("pdftotext tidak ada: pasang poppler-utils")
        return subprocess.run(["pdftotext", str(p), "-"], capture_output=True, text=True).stdout
    t = p.read_text(encoding="utf-8")
    return latex_ke_teks(t) if p.suffix == ".tex" else t


def norm_angka(a):
    return a.replace("−", "-").replace(" ", "").rstrip("%")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("berkas", nargs="+", help="satu atau lebih salinan highlights (.tex/.txt/.md/.docx)")
    ap.add_argument("--naskah", help="naskah (.tex/.txt/.md/.pdf) untuk menelusuri angka")
    ap.add_argument("--judul", default="", help="judul artikel, dibuang bila ada sebagai paragraf di .docx/.txt")
    ap.add_argument("--maks", type=int, default=85)
    ap.add_argument("--min", type=int, default=3)
    ap.add_argument("--butir-maks", type=int, default=5)
    a = ap.parse_args()

    gagal = []
    salinan = {f: baca_butir(f, a.judul) for f in a.berkas}
    acuan_f, acuan = next(iter(salinan.items()))
    for f, butir in salinan.items():
        if [unicodedata.normalize("NFC", b) for b in butir] != [unicodedata.normalize("NFC", b) for b in acuan]:
            gagal.append(f"salinan berbeda: {f} tidak sama dengan {acuan_f}")
            for i in range(max(len(butir), len(acuan))):
                x = acuan[i] if i < len(acuan) else "(tidak ada)"
                y = butir[i] if i < len(butir) else "(tidak ada)"
                if x != y:
                    print(f"  butir {i + 1}:\n    {acuan_f}: {x}\n    {f}: {y}")

    if not a.min <= len(acuan) <= a.butir_maks:
        gagal.append(f"{len(acuan)} butir (harus {a.min}-{a.butir_maks})")
    naskah = " ".join(teks_naskah(a.naskah).split()) if a.naskah else None
    angka_naskah = {norm_angka(x) for x in ANGKA.findall(naskah)} if naskah else set()

    print(f"{len(acuan)} butir dari {acuan_f} ({len(salinan)} salinan)")
    n_baru = 0
    for i, b in enumerate(acuan, 1):
        tanda = []
        if len(b) > a.maks:
            gagal.append(f"butir {i}: {len(b)} karakter (> {a.maks})")
            tanda.append("PANJANG")
        if BARU.search(b):
            n_baru += 1
        if KLAIM.search(b):
            tanda.append(f"klaim '{KLAIM.search(b).group(0)}': pastikan dipagari dan terbukti")
        if naskah is not None:
            hilang = [x for x in ANGKA.findall(b) if norm_angka(x) not in angka_naskah]
            if hilang:
                gagal.append(f"butir {i}: angka {hilang} tidak ditemukan di naskah")
                tanda.append(f"angka tak tertelusur {hilang}")
        print(f"  {i}. [{len(b):3d}] {b}" + (f"   <- {'; '.join(tanda)}" if tanda else ""))
    print(f"kata kebaruan (new/novel/propose/improve/better): {n_baru}/{len(acuan)} butir")

    for g in gagal:
        print("GAGAL:", g)
    print("OK" if not gagal else f"{len(gagal)} masalah")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
