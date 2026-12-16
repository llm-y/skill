---
name: submission-cover-letter
description: >
  Write and check the cover letter of a journal submission so an editor can judge fit and contribution in minutes: scope
  fit in the journal's own aims-and-scope words, the contribution stated as a measured delta against a named standard,
  tool, or protocol, the evidence with numbers, precedent papers from the same journal cited by volume and article number,
  explicit scope limits, data and declarations, and no unhedged first/only claims. Includes a template and a checker that
  keeps .md, .docx, and .pdf copies identical, enforces a page limit and required phrases, and catches leftover
  placeholders. Use when drafting, shortening, or auditing a cover letter before submission or resubmission. Kata kunci:
  cover letter, surat pengantar, submisi jurnal, editor, desk reject, Elsevier.
license: GPL-3.0
compatibility: Python 3 (pustaka standar). Salinan PDF butuh pdftotext dan pdfinfo (poppler-utils).
metadata:
  checked: "2026-12"
---

# Cover letter submisi jurnal

Editor membaca cover letter bersama abstrak dan *highlights* saat menyaring naskah, sering dalam beberapa menit. Tugas surat:
membuat editor yakin dua hal, yaitu **naskah ini masuk ruang lingkup jurnal** dan **kontribusinya jelas dan terukur**, tanpa harus
membuka naskah.

Sumber: surat untuk satu submisi ke *Computer Standards & Interfaces* (Elsevier, Desember 2026) setelah desk reject di jurnal lain
karena "*lack of sufficient novelty*", paket submisi skill `journal-bspc`, dan *Guide for Authors* Elsevier. Kebanyakan jurnal
Elsevier tidak mengatur isi cover letter; yang di bawah adalah praktik, bukan ketentuan.

## 1. Isi berurutan

Templat lengkap: [assets/TEMPLATE.md](assets/TEMPLATE.md).

1. **Kepala surat**: kepada (*Editor-in-Chief*, nama jurnal), perihal (jenis artikel), judul, penulis dan afiliasi, tanggal, penulis
   korespondensi dengan surel.
2. **Paragraf pembuka**: jenis artikel; **kecocokan lingkup dalam kata-kata *aims and scope* jurnal itu sendiri** (kutip butirnya);
   pernyataan bahwa naskah asli dan tidak sedang dipertimbangkan di tempat lain.
3. **Kontribusi sebagai selisih**: incumbent yang bernama (standar, alat, protokol), apa yang **sudah** dilakukannya (kutip
   klausulnya), apa yang belum, dan apa yang diusulkan. Lebih kuat daripada "*we propose a novel...*". Mengakui apa yang sudah
   diatur incumbent membuat celah yang tersisa lebih dipercaya.
4. **Cara celah ditunjukkan**: tabel atau matriks, aturan penilaiannya, dan bukti bahwa masalahnya nyata (misalnya kutipan dari
   penulis incumbent sendiri yang menyebut kebutuhan itu).
5. **Hasil utama dengan angka**: 2–4 angka dengan ketidakpastian atau ukuran sampel, sama persis dengan abstrak.
6. **Preseden di jurnal yang sama**: 3–7 artikel jurnal sasaran, ditulis dengan penulis serta (volume, nomor artikel), masing-masing
   dengan perannya ("*The layout follows X et al. (100, 104206)*"). Artikel yang sama harus disitasi di naskah.
7. **Batas cakupan**: apa yang tidak dicakup naskah, ditulis sebagai fakta, bukan permintaan maaf.
8. **Data, kode, dan deklarasi**: repositori dengan DOI; tautan khusus penelaah bila dataset belum terbit; pendanaan; satu kalimat
   bahwa naskah memuat semua deklarasi yang diminta *Guide for Authors*; pengungkapan publikasi terdahulu atau *preprint* bila ada.
9. **Penutup** dan tanda tangan penulis korespondensi atas nama semua penulis.

Usulan penelaah biasanya diisi di form sistem submisi, bukan di surat. Kriteria umum: 3–5 peneliti aktif dari institusi dan negara
berbeda, tanpa ko-publikasi dengan penulis dalam 5 tahun terakhir; kandidat wajar adalah penulis artikel terbaru di jurnal sasaran
yang paling dekat metodenya.

## 2. Aturan isi

- **Setiap klaim di surat diperiksa seperti klaim di naskah.** Angka dihitung ulang dari berkas hasil. Volume dan nomor artikel
  preseden dicek ke PDF atau Crossref (skill `scientific-references`).
- **Tanpa *first/only/state of the art* tanpa pagar.** Klaim "satu-satunya" hanya boleh bila lingkup penelusurannya disebut
  ("*none of the 20 recent papers we read in this journal…*"), dan lebih aman tidak dipakai.
- **Bahasa *aims and scope* jurnal**, bukan bahasa bidang asal. Editor jurnal standar membaca "*critical comments on standards*";
  editor jurnal medis membaca "*clinical decision*".
- **Jangan mengulang abstrak.** Surat menjelaskan mengapa naskah ini cocok dan apa selisihnya; abstrak menjelaskan isinya.
- **Kejujuran yang terukur memperkuat surat.** Cacat yang ditemukan sendiri dan tetap dilaporkan, atau batas klaim yang disebut
  terang, terbaca sebagai ketelitian.
- **Pengalaman desk reject**: bila naskah pernah ditolak karena kebaruan, jangan menyebut jurnal sebelumnya. Bingkai ulang
  kontribusinya sebagai selisih terhadap incumbent yang bernama.

## 3. Panjang dan salinan

- Satu halaman cukup untuk kebanyakan jurnal. Dua sampai tiga halaman masih wajar bila surat memuat bukti celah dan preseden,
  tetapi paragraf pembuka harus sudah memuat lingkup dan kontribusi.
- Surat biasanya ada dalam tiga salinan: sumber `.md`, `.docx` yang dapat disunting, dan `.pdf` yang diunggah. Setiap perubahan
  dimasukkan ke ketiganya. Menambah satu kalimat bisa mendorong surat ke halaman berikutnya, jadi cek ulang jumlah halaman.
- Untuk menghemat ruang, daftar deklarasi cukup ditulis sebagai "*The manuscript carries every declaration the Guide for Authors
  requires*".

## 4. Pemeriksa

```sh
python3 -I scripts/cek_surat.py cover_letter.md Cover_letter.docx Cover_letter.pdf \
    --sampai "## Suggested reviewers" --halaman-maks 3 --wajib "Nama Jurnal" --wajib "10.xxxx/doi-repositori"
```

Pemeriksa gagal (exit 1) bila:

- salinan berbeda isi;
- PDF melebihi `--halaman-maks`;
- ada frasa `--wajib` yang hilang;
- tersisa placeholder seperti `[TITLE]`, `TODO`, `XXX`.

Pemeriksa juga melaporkan jumlah kata dan klaim *first/only* tanpa pagar. Teks PDF dibersihkan dari nomor halaman, *form feed*,
ligatur, dan pemenggalan kata sebelum dibandingkan. Tanpa pembersihan itu, frasa yang terbelah pergantian halaman tampak hilang.

Membuat PDF dari Markdown: `pandoc cover_letter.md -o Cover_letter.pdf --pdf-engine=tectonic` (skill `latex-tectonic`). Bila sumbernya
memuat bagian yang tidak ikut ke PDF (misalnya usulan penelaah), potong dulu sebelum pandoc.

## 5. Daftar periksa

- [ ] Paragraf pembuka memuat jenis artikel, lingkup dalam kata-kata jurnal, dan pernyataan orisinalitas.
- [ ] Kontribusi ditulis sebagai selisih terhadap incumbent bernama; angka utama sama dengan abstrak.
- [ ] 3–7 preseden dari jurnal sasaran dengan (volume, nomor artikel) yang sudah dicek, dan semuanya disitasi di naskah.
- [ ] Batas cakupan dinyatakan.
- [ ] Data: DOI repositori (dan tautan penelaah bila belum terbit); pendanaan; deklarasi.
- [ ] Tanpa *first/only* tanpa pagar; tanpa placeholder.
- [ ] Salinan md/docx/pdf identik dan jumlah halaman sesuai (pemeriksa lulus).
