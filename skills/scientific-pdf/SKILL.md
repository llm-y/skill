---
name: scientific-pdf
description: >
  Read scientific articles from PDF reliably: two-column reading order, document identity (title, authors, DOI from
  metadata or page 1, not the file name), page-by-page text, finding passages, extracting the reference list as DOIs, and
  handling scanned pages and password-protected PDFs without guessing. Use when asked to read, summarise, quote, compare,
  or extract data/references from a paper PDF. Kata kunci: baca PDF, artikel ilmiah, jurnal, dua kolom, daftar pustaka.
license: GPL-3.0
compatibility: Python 3.9+ dengan pypdfium2 (pip install pypdfium2, atau uv run --with pypdfium2); cadangan pdftotext (poppler).
---

# Membaca PDF artikel ilmiah

## Alat

Pakai PDFium lewat `scripts/pdf_teks.py` (pypdfium2). Pada pembandingan tujuh alat di proyek llmy (pdftotext, pymupdf4llm, Docling,
PDFium, pdf_oxide, dan dua lainnya) dengan lima artikel dua kolom, PDFium paling baik: urutan kolom benar di 126 dari 128 sambungan,
daftar pustaka utuh, lima artikel dalam sekitar 3 detik.

```sh
python3 -I scripts/pdf_teks.py artikel.pdf                    # identitas + semua halaman (## Page N)
python3 -I scripts/pdf_teks.py artikel.pdf --pages 3-5
python3 -I scripts/pdf_teks.py artikel.pdf --find "sample size"   # paragraf yang memuat semua kata itu
python3 -I scripts/pdf_teks.py artikel.pdf --refs             # DOI di daftar pustaka
python3 -I scripts/pdf_teks.py scan.pdf --image 2             # PNG halaman 2 (lebar 1100 px) untuk model vision
```

Tanpa pypdfium2 terpasang: `uv run --with pypdfium2 python scripts/pdf_teks.py ...` (`--with pillow` juga untuk `--image`).

## Aturan

1. **Identitas dari dokumen, bukan nama berkas.** `paper_final(2).pdf` tidak memberi tahu apa pun. Judul dan penulis dari metadata atau
   halaman 1; DOI artikel dari metadata atau halaman 1 **sebelum** judul References (DOI di daftar pustaka milik karya lain).
2. **Kutip apa adanya, sebut halamannya.** Angka, nama metode, dan kutipan disalin dari teks halaman, dengan nomor halaman PDF.
3. **Halaman scan tidak ditebak.** Halaman dengan teks < 40 karakter yang berisi gambar ditandai SCAN. Isinya dibaca model vision dari
   gambar halaman (`--image`), dan hasilnya ditandai "dibaca dari gambar, bisa salah baca". Tanpa model vision: katakan halaman itu tidak
   terbaca. Halaman yang memang pendek (judul bab, halaman kosong) tanpa gambar bukan scan.
4. **Tabel dibaca per baris.** PDFium mempertahankan baris; kolom dipisah spasi. Cocokkan jumlah kolom dengan kepala tabel sebelum
   menyimpulkan angka; tabel padat yang meragukan dibaca juga dari gambar halaman.
5. **Daftar pustaka -> DOI -> periksa.** `--refs` memberi DOI; sebelum dikutip di tulisan lain, periksa dengan skill
   `scientific-references` (`cek_doi.py`). Entri tanpa DOI dicari judulnya di registry.
6. **PDF berpassword**: minta password ke pengguna; jangan mencoba menebak atau membuka paksa.
7. **Path**: bila pengguna menyebut nama artikel, bukan path, cari PDF yang ada di folder kerja (`ls *.pdf`); jangan mengarang path.

## Halaman padat dan model vision

Halaman sederhana bisa disalin model vision lokal kecil. Halaman padat (tabel besar, dua kolom rapat) butuh model vision besar dan
batas keluaran yang cukup (±4.096 token): bawaan beberapa server memotong salinan tabel panjang. Sebagian model vision kecil mengarang
nama penulis dan angka; bandingkan salinan dengan lapisan teks halaman lain di PDF yang sama sebelum memercayai model itu. Uji model
vision dengan halaman padat, bukan gambar uji sederhana.
