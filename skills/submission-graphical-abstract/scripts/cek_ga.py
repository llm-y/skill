#!/usr/bin/env python3
"""Periksa berkas graphical abstract terhadap ketentuan Elsevier sebelum diunggah (GA dari alat apa pun).

  python3 -I cek_ga.py Graphical_abstract.pdf
  python3 -I cek_ga.py Graphical_abstract.pdf Graphical_abstract.png --naskah main.pdf

Ketentuan Elsevier (Guide for Authors, dicek Desember 2026): lebar >= 1328 px, sisi terpanjang horizontal, terbaca pada lebar
13 cm, format TIFF/EPS/PDF/MS Office, berkas terpisah. Rasio templat Elsevier 1328 x 531 (2,5).

Pemeriksaan (exit 1 bila gagal):
  - raster (.png/.jpg/.tif): lebar >= 1328 px dan lanskap;
  - .pdf: lanskap; semua huruf tertanam (pdffonts); tidak ada kata di luar halaman;
  - dengan --naskah (hanya untuk .pdf bertekstur teks): setiap angka di GA muncul di naskah.
Dilaporkan: rasio, format yang tidak dianjurkan (.png/.jpg), dan perkiraan ukuran huruf terkecil pada lebar 13 cm. Perkiraan itu
diambil dari tinggi kotak kata pdftotext dibagi 1,15-1,5 (rentang rasio tinggi kotak : ukuran huruf untuk huruf umum), jadi
bukan ukuran pasti. Rancang di alat pembuatnya dengan huruf >= 7 pt pada ukuran akhir.

Hanya pustaka standar; .pdf butuh pdftotext, pdffonts, pdfinfo (poppler-utils).
"""
import argparse, re, shutil, struct, subprocess, sys
from pathlib import Path

MIN_PX = 1328
LEBAR_BACA_PT = 13 / 2.54 * 72
ANGKA = re.compile(r"(?<![\w.])[-−]?\d+(?:[.,]\d+)*(?:\s?%)?")


def ukuran_raster(p):
    b = p.read_bytes()
    if b[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", b[16:24])
    if b[:2] == b"\xff\xd8":
        i = 2
        while i < len(b):
            if b[i] != 0xFF:
                i += 1
                continue
            m = b[i + 1]
            if m in (0xC0, 0xC1, 0xC2, 0xC3, 0xC5, 0xC6, 0xC7, 0xC9, 0xCA, 0xCB, 0xCD, 0xCE, 0xCF):
                h, w = struct.unpack(">HH", b[i + 5:i + 9])
                return w, h
            i += 2 + struct.unpack(">H", b[i + 2:i + 4])[0]
    if b[:4] in (b"II*\x00", b"MM\x00*"):
        e = "<" if b[:2] == b"II" else ">"
        off = struct.unpack(e + "I", b[4:8])[0]
        n = struct.unpack(e + "H", b[off:off + 2])[0]
        tag = {}
        for k in range(n):
            t, typ, _, val = struct.unpack(e + "HHII", b[off + 2 + 12 * k: off + 14 + 12 * k])
            if typ == 3:
                val = struct.unpack(e + "H", b[off + 10 + 12 * k: off + 12 + 12 * k])[0]
            tag[t] = val
        return tag.get(256), tag.get(257)
    return None


def jalankan(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True).stdout


def cek_pdf(p, naskah, gagal, info):
    for alat in ("pdftotext", "pdffonts", "pdfinfo"):
        if not shutil.which(alat):
            sys.exit(f"{alat} tidak ada: pasang poppler-utils")
    m = re.search(r"Page size:\s+([\d.]+) x ([\d.]+)", jalankan("pdfinfo", str(p)))
    w, h = float(m.group(1)), float(m.group(2))
    info.append(f"{p}: {w / 72 * 2.54:.1f} x {h / 72 * 2.54:.1f} cm, rasio {w / h:.2f} (templat 2,50)")
    if w <= h:
        gagal.append(f"{p}: tidak lanskap")
    fonts = jalankan("pdffonts", str(p)).splitlines()[2:]
    tak = [f.split()[0] for f in fonts if f.split() and f.split()[-5] == "no"]
    if tak:
        gagal.append(f"{p}: huruf tidak tertanam: {tak}")
    bbox = jalankan("pdftotext", "-bbox", str(p), "-")
    kata = [(float(a), float(b), float(c), float(d), t) for a, b, c, d, t in
            re.findall(r'xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">([^<]*)<', bbox)]
    if not kata:
        info.append(f"{p}: tanpa lapisan teks (teks berupa gambar); ukuran huruf dan angka tidak bisa dicek otomatis")
        return
    luar = [t for x0, y0, x1, y1, t in kata if x0 < 0 or y0 < 0 or x1 > w + 0.5 or y1 > h + 0.5]
    if luar:
        gagal.append(f"{p}: kata di luar halaman: {luar[:5]}")
    skala = LEBAR_BACA_PT / w
    tmin = min(y1 - y0 for x0, y0, x1, y1, t in kata) * skala
    info.append(f"{p}: kotak kata terendah {tmin:.1f} pt pada lebar 13 cm, perkiraan huruf {tmin / 1.5:.1f}-{tmin / 1.15:.1f} pt")
    if tmin / 1.15 < 6:
        gagal.append(f"{p}: huruf terkecil diperkirakan < 6 pt pada lebar 13 cm")
    if naskah is not None:
        teks = " ".join(t for *_, t in kata)
        hilang = sorted({x for x in ANGKA.findall(teks) if x.replace("−", "-").rstrip("%").strip() not in naskah})
        if hilang:
            gagal.append(f"{p}: angka tidak ditemukan di naskah: {hilang}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("berkas", nargs="+")
    ap.add_argument("--naskah", help="naskah (.pdf/.tex/.txt/.md) untuk menelusuri angka di GA")
    a = ap.parse_args()
    naskah = None
    if a.naskah:
        q = Path(a.naskah)
        t = jalankan("pdftotext", str(q), "-") if q.suffix == ".pdf" else q.read_text(encoding="utf-8").replace("\\%", "%")
        naskah = {x.replace("−", "-").rstrip("%").strip() for x in ANGKA.findall(" ".join(t.split()))}

    gagal, info = [], []
    for f in a.berkas:
        p = Path(f)
        ext = p.suffix.lower()
        if ext == ".pdf":
            cek_pdf(p, naskah, gagal, info)
        elif ext in (".png", ".jpg", ".jpeg", ".tif", ".tiff"):
            uk = ukuran_raster(p)
            if not uk or not all(uk):
                gagal.append(f"{p}: ukuran piksel tidak terbaca")
                continue
            w, h = uk
            info.append(f"{p}: {w} x {h} px, rasio {w / h:.2f} (templat 2,50)")
            if w < MIN_PX:
                gagal.append(f"{p}: lebar {w} px (< {MIN_PX})")
            if w <= h:
                gagal.append(f"{p}: tidak lanskap")
            if ext in (".png", ".jpg", ".jpeg"):
                info.append(f"{p}: format yang dianjurkan Elsevier TIFF/EPS/PDF/MS Office; unggah PDF/TIFF bila ada")
        else:
            info.append(f"{p}: format {ext} tidak diperiksa")
    for x in info:
        print(x)
    for g in gagal:
        print("GAGAL:", g)
    print("OK" if not gagal else f"{len(gagal)} masalah")
    return 1 if gagal else 0


if __name__ == "__main__":
    sys.exit(main())
