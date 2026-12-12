---
name: journal-cbm
description: >
  Write, polish, or check a manuscript for Computers in Biology and Medicine (CBM, Elsevier): Guide for Authors limits
  (abstract, highlights, keywords, declarations), section structure, figure and table rules, and a style profile measured
  from six recent CBM papers. Use when targeting CBM, or when the user mentions "Computers in Biology and Medicine",
  compbiomed, elsarticle for CBM, or asks for gaya penulisan / memoles naskah jurnal CBM.
license: GPL-3.0
metadata:
  journal: Computers in Biology and Medicine
  publisher: Elsevier
  checked: "2026-11"
---

# Naskah untuk *Computers in Biology and Medicine*

Panduan menyusun, memoles, dan memeriksa naskah untuk *Computers in Biology and Medicine* (CBM, Elsevier). Sumbernya tiga:

1. *Guide for Authors* CBM versi langsung, dicek November 2026.
2. Enam paper CBM pembanding yang dibaca utuh, dengan profil gaya terukur (lihat [references/pembanding.md](references/pembanding.md)).
3. Ketentuan artwork Elsevier, dicek 25 November 2026.

Ketentuan jurnal bisa berubah. Cek ulang *Guide for Authors* versi langsung sebelum naskah dikirim. ScienceDirect sering menolak bot
(HTTP 403); bila begitu, minta pengguna membukanya dan menempelkan bagian yang perlu.

Aturan umum yang berlaku di semua jurnal (klaim, angka, penanda tulisan AI, alur memoles) ada di skill `journal-style`.

## 1. Ketentuan wajib

| Elemen | Ketentuan | Catatan |
| :--- | :--- | :--- |
| Abstrak | ≤ 250 kata, satu paragraf, tanpa sitasi | Hitung tanpa perintah LaTeX dan sisakan beberapa kata cadangan: hitungan Editorial Manager bisa sedikit berbeda |
| *Highlights* | 3–5 butir, ≤ 85 karakter termasuk spasi; berkas terpisah | Dengan `elsarticle`: `highlights.tex` → `highlights.pdf` |
| *Keywords* | 1–7 | Versi arsip 2024 menyebut 5–10; yang berlaku versi langsung |
| *Graphical abstract* | Dianjurkan; ≥ 1328 px lebar, terbaca pada 13 cm (tinggi:lebar ≈ 0,4); TIFF/EPS/PDF/Office; item terpisah | |
| Deklarasi AI generatif | Judul *Declaration of generative AI and AI-assisted technologies in the manuscript preparation process*; kalimat baku Elsevier tanpa merek alat | "*During the preparation of this work the authors used a generative AI-assisted tool in order to improve the language and readability of the manuscript...*" |
| Etika | *Ethics statement*, juga untuk data publik | "*This study used only public, de-identified datasets...*" |
| Penulis | Satu penulis korespondensi; *CRediT authorship contribution statement* | |
| *Funding* | Tanpa dana: "*This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.*" | |
| *Competing interest* | Selalu ada, juga bila tidak ada konflik | Judul *Declaration of competing interest* |
| Referensi | Bernomor `[n]` urut kemunculan, dengan DOI; `elsarticle-num.bst` | Preprint ditandai; rujuk versi terbit bila sudah ada. Cek setiap DOI dengan skill `scientific-references` |
| Ejaan | Inggris Britania atau Amerika, tidak dicampur | |
| Berkas LaTeX | `elsarticle.cls`, satu folder datar, tanpa *shell-escape* | Editorial Manager menolak subfolder |
| *Section* | Mis. *Biomedical and Biological Signal Processing* untuk EEG | |

## 2. Struktur

Empat dari enam pembanding memakai IMRaD; satu menggabungkan *Results and discussion*. Dua menaruh *Related work* sebagai bab tersendiri.

```
1 Introduction
2 Related work            (bila posisi terhadap studi terdekat perlu tabel)
3 Materials and methods
4 Results
5 Discussion              (memuat subbab Recommendations dan Limitations)
6 Conclusion
Code and data availability
CRediT authorship contribution statement
Ethics statement
Declaration of generative AI and AI-assisted technologies in the manuscript preparation process
Funding
Declaration of competing interest
Acknowledgments           (bila ada)
Appendix A. Supplementary material
References
```

Isi per bagian:

- **Abstrak**, satu paragraf padat angka: konteks dan masalah (1–2 kalimat); celah studi terdekat (1); apa yang diusulkan (1);
  kontribusi "*First, ... Second, ... Third, ...*"; 2–4 angka utama dengan n dan *p*; satu kalimat implikasi praktik. Kontribusi
  wajib terlihat di Abstrak.
- **Introduction** mengikuti CARS: wilayah riset; studi terdahulu dengan angka konkret; celah sebagai syarat yang belum dipenuhi
  bersama; apa yang diusulkan dan pembedanya ("*Unlike ..., the protocol measures ...*"); **daftar kontribusi bernomor (i)–(v)** yang
  menunjuk bagian naskah, ditutup pernyataan ketersediaan kode. Tanpa paragraf peta naskah terpisah. Daftar kontribusi ada di 5 dari 6
  pembanding.
- **Related work** per subtopik, ditutup subbab *Position of ...* dengan tabel pembanding berisi kolom yang bisa dinilai objektif pada
  paper orang lain.
- **Materials and methods**: metode inti dengan persamaan; data (nama dataset, jumlah partisipan, sumber, *checksum* bila ada);
  pra-pemrosesan dan model yang cukup untuk direplikasi; protokol evaluasi; **subbab statistik tersendiri** (uji, satu/dua sisi,
  keluarga koreksi, *effect size*, perlakuan hasil nol); validasi metode; reprodusibilitas (versi pustaka, *seed*, perangkat keras,
  variasi antar-*run*).
- **Results** hanya fakta, kala lampau, satu subbab per pertanyaan; setiap angka dengan n, arah, dan *p*. Tafsiran ke Discussion.
- **Discussion**: pembuka yang menjawab "*so what*" dengan angka; *Relation to previous work*; hasil tak terduga atau negatif dengan nama
  jelas; **Recommendations** per kelompok pembaca (penulis, reviewer/editor, pengelola perangkat lunak); **Limitations** sebagai subbab
  bernomor.
- **Conclusion**: dua paragraf pendek. Apa yang dibuat dan ditemukan (angka sama dengan Abstrak), lalu satu praktik yang didukung hasil.
  Tanpa sitasi atau angka baru.
- **Code and data availability**: URL setiap sumber data dan kode, dan DOI arsip. Jangan hanya menulis "kode dirilis" tanpa URL.

## 3. Gambar dan tabel

Ringkasnya di bawah; ketentuan teknis lengkap dan pola pembanding di [references/gambar-tabel.md](references/gambar-tabel.md).

- Lebar rancangan tepat 90, 140, atau 190 mm; semua teks ≥ 7 pt pada lebar itu; huruf Arial/Helvetica-kompatibel tertanam (`pdffonts`).
- Vektor (PDF/EPS) bila bisa; bagian raster 300 dpi (*line art* 1000 dpi).
- *Caption* mandiri: kalimat pertama judul pendek (frasa nomina, diakhiri titik), lalu isi tiap elemen, n, satuan, uji dan koreksinya,
  arti warna, dan semua singkatan. Caption tabel di atas tabel, caption gambar di bawah gambar.
- Tabel `booktabs`, hanya garis horizontal, satuan di kepala kolom, nilai terbaik tebal dan artinya dijelaskan di caption.
- Tabel per subjek atau per konfigurasi pindah ke Supplementary.
- Gambar dan tabel hasil dibangun skrip dari berkas hasil, bukan angka ketikan.

## 4. Profil gaya terukur

Diukur dari teks utama enam pembanding dengan `scripts/style_profile.py` di skill `journal-style`.

| Ukuran | Rentang pembanding | Aturan |
| :--- | :--- | :--- |
| Panjang kalimat rata-rata | 23,6–31,4 kata (median ≈ 25) | Target 22–26; pecah kalimat > 40 kata |
| Kalimat > 35 kata | 13–39 % | Pendahuluan boleh lebih panjang, jangan di atas 30 % |
| *we* per 1000 kata | 0–7,1 | Boleh di Methods ("*we used*"); tidak di Abstrak |
| Kalimat pasif | 17–43 % | Wajar di Methods; Results dan Discussion lebih aktif |
| *Hedging* per 1000 kata | 1,1–3,7 | Di Discussion dan Limitations, bukan Results |
| Titik koma per 1000 kata | 0,4–10,8 (4 dari 6 di bawah 2) | Maksimal satu per paragraf |
| Titik dua per 1000 kata | 3,2–12,7 | Hanya untuk daftar atau definisi |
| Kurung per 1000 kata | 9,9–29,4 | Statistik dalam kurung wajar di Results; keterangan panjang dijadikan kalimat |
| Kalimat diawali transisi | 1,7–12,2 % | Variasikan; jangan dua kalimat berturut-turut |
| Kalimat diawali *This/These* | 3,9–12 % | *This* selalu diikuti nomina (*This effect*, bukan *This shows*) |

Transisi yang paling sering di pembanding: *However*, *For example*, *Thus*, *Finally*, *In contrast*, dan *First/Second* untuk daftar.
*Moreover* dan *Additionally* jarang.

## 5. Daftar periksa sebelum kirim

- [ ] *Guide for Authors* versi langsung dicek ulang; status indeks jurnal dicek bila penting bagi penulis.
- [ ] Abstrak ≤ 250 kata; *Highlights* 3–5 butir ≤ 85 karakter; *keywords* ≤ 7.
- [ ] Kontribusi di Abstrak dan di daftar bernomor akhir Pendahuluan.
- [ ] Subbab statistik dan subbab *Limitations* ada.
- [ ] Setiap gambar dan tabel dirujuk berurutan; *caption*-nya mandiri.
- [ ] Gambar 90/140/190 mm, teks ≥ 7 pt, huruf tertanam, palet aman buta warna.
- [ ] Tabel `booktabs` tanpa garis vertikal, satuan di kepala kolom, caption di atas tabel.
- [ ] Pernyataan akhir lengkap dan berurutan (§2); *Code and data availability* memuat URL dan DOI.
- [ ] Deklarasi AI generatif memakai judul dan kalimat versi langsung.
- [ ] Setiap angka di Abstrak, *Highlights*, Pendahuluan, dan Kesimpulan dihitung ulang dari berkas hasil.
- [ ] Semua DOI di daftar pustaka terdaftar dan cocok judulnya (skill `scientific-references`).
- [ ] *Graphical abstract* dan Supplementary diunggah sebagai item terpisah.
