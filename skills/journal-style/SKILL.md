---
name: journal-style
description: >
  General rules for writing and polishing a scientific journal manuscript in English, and a method to build a measured
  style profile for any target journal from comparator papers (style_profile.py: sentence length, passive voice, hedging,
  punctuation, transitions). Use when polishing a paper, matching a journal's writing style, checking claims and numbers
  before submission, or creating a new journal-<name> skill. Kata kunci: gaya penulisan jurnal, memoles naskah, artikel ilmiah.
license: GPL-3.0
---

# Gaya penulisan jurnal: aturan umum dan profil per jurnal

Setiap jurnal punya ketentuan dan gaya sendiri. Skill ini memuat aturan yang berlaku di semua jurnal dan cara mengukur gaya jurnal
sasaran. Ketentuan khusus satu jurnal ada di skill `journal-<singkatan>`, mis. `journal-cbm` untuk *Computers in Biology and Medicine*.
Bila jurnal sasaran belum punya skill, buat dengan langkah di §4.

## 1. Kalimat dan klaim

- Satu kalimat memuat satu klaim. Kalimat dengan dua temuan (*and* plus *whereas*) dipecah.
- Subjek kalimat adalah hal yang diukur, bukan penulis: "*Augmentation raised accuracy by 3.2 points in 18 of 20 subjects.*" (contoh)
- Kalimat topik di awal paragraf memuat temuan, bukan pengumuman ("*Most flaws inflated the score.*", bukan "*In this section, we present...*").
- Kekuatan klaim mengikuti desain. Hasil uji berpasangan boleh "*raised*"; generalisasi ke literatur memakai *indicate*, *can*, *suggest*.
- Hasil nol bukan bukti tidak ada efek ("*a power limitation rather than evidence of equivalence*"); klaim kesetaraan butuh TOST.
- Hasil negatif diberi nama dan dilaporkan setara dengan hasil positif.
- *novel*, *proposed*, *unlike prior* hanya di Abstrak, *Highlights*, dan daftar kontribusi. *better*/*improve* hanya dengan bukti.
- Kalibrasi tentang apa yang bukan klaim paper ditaruh di Limitations atau Conclusion; judul dan pembuka tetap positif.

## 2. Kala, angka, statistik

- Methods: lampau untuk yang dilakukan (*were filtered*), kini untuk definisi (*A mechanism is ...*). Results: lampau. Discussion: kini
  untuk tafsiran, lampau untuk hasil sendiri.
- Dua angka berurutan diberi *respectively*. Partisipan dirujuk *their*. *cannot*, bukan *can not*.
- Selisih skor persen: *percentage points* pada kemunculan pertama, lalu *points*; `%` hanya untuk skor absolut atau proporsi.
- Laporan uji: efek + n + uji + *p*, mis. "*2.4 points in all 20 subjects (sign test, $p = 1.9 \times 10^{-6}$)*"; koreksi `$p_\mathrm{Holm}$`.
  Desain dan uji berpasangan: skill `paired-experiments`.
- Hitungan berpola *X of Y* dan *all N* memakai angka; di prosa biasa angka di bawah 10 dieja. Satu pola per jenis frasa.
- LaTeX: rentang `12.6--18.4`, negatif `$-0.17$`, kutip ``` ``...'' ```.
- **Setiap angka** di Abstrak, *Highlights*, Pendahuluan, dan Kesimpulan dihitung ulang dari berkas hasil, sebaiknya oleh skrip pemeriksa
  yang mencari potongan teks persis. Kalimat berangka dipoles tanpa mengubah potongan itu.

## 3. Istilah dan penanda tulisan AI

- Akronim didefinisikan sekali pada kemunculan pertama (Abstrak dihitung terpisah); yang hanya muncul sekali tidak dibuat akronim.
- Satu konsep, satu istilah, dipakai konsisten. Kode internal proyek (nama eksperimen, sheet, berkas) tidak masuk naskah.
- Hindari: *delve*, *underscore*, *showcase*, *leverage*, *harness*, *pave the way*, *crucial/pivotal/paramount*, *a wide range of*,
  *plays a vital role*, *It is worth noting that*, *In conclusion,*, *Notably,*; *Furthermore/Moreover/Additionally* di awal kalimat
  yang berdekatan; *em dash* (—) di prosa; "*not only ... but also*"; deret tiga kata sifat; kalimat penutup kosong
  ("*This highlights the importance of...*").
- *This/These* selalu diikuti nomina (*This effect*, bukan *This shows*).

## 4. Profil gaya jurnal sasaran

1. **Ketentuan.** Baca *Guide for Authors* versi langsung (bukan arsip). Catat batas Abstrak, *Highlights*, *keywords*, struktur wajib,
   pernyataan akhir, gaya rujukan, format berkas. Halaman penerbit sering menolak bot (403): minta pengguna membukanya.
2. **Pembanding.** Pilih 4–6 paper terbaru di jurnal itu, sebidang dengan naskah, sebaiknya di *section* yang sama. Unduh PDF teks
   lengkap (akses institusi). PDF berhak cipta: jangan di-commit atau diunggah ke repo publik.
3. **Ukur.** `python3 -I scripts/style_profile.py --pdf p1.pdf p2.pdf ... --tex folder-naskah/` (butuh `pdftotext`). Folder LaTeX dibaca
   per bagian bila namanya `abstract.tex`, `introduction.tex`, ..., `conclusion.tex`. Bandingkan naskah dengan **rentang** pembanding,
   bukan angka mutlak: pola pasif dan hedging berupa regex sederhana.
4. **Baca struktur** tiap pembanding: urutan bab, posisi Related work, subbab statistik dan Limitations, daftar kontribusi, pernyataan
   akhir, pola caption, jumlah dan lebar gambar/tabel.
5. **Tulis skill** `journal-<singkatan>` dari [assets/TEMPLATE.md](assets/TEMPLATE.md): ketentuan + tanggal dicek, struktur, tabel
   profil (rentang pembanding), daftar periksa. Cantumkan DOI pembanding dan cek setiap DOI ke Crossref (skill `scientific-references`).

## 5. Alur memoles

1. **Ukur dulu** dengan `style_profile.py`; catat bagian yang keluar dari rentang jurnal sasaran.
2. **Baca utuh** semua bagian sebelum mengedit.
3. **Edit bahasa** dengan penggantian persis (setiap potongan lama muncul tepat sekali). Klaim, angka, dan sitasi tidak diubah;
   perubahan substansi diajukan dulu ke penulis.
4. **Periksa**: pemeriksa angka; batas kata Abstrak dan *Highlights*; kompilasi LaTeX tanpa rujukan tak terdefinisi dan tanpa *overfull*
   baru (bandingkan dengan build sebelumnya); DOI daftar pustaka; render PDF dan lihat halaman yang berubah.
5. **Ukur ulang** dan pastikan masih dalam rentang.
6. Laporkan perubahan di Abstrak, *Highlights*, dan Pendahuluan secara terpisah: bagian itu biasanya dibaca pembimbing atau rekan penulis.
