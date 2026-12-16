---
name: submission-highlights
description: >
  Write and check the Highlights of a journal submission (Elsevier and similar): 3-5 bullets of at most 85 characters
  including spaces, each carrying one new method or measured result with its number, novelty wording (new, novel, proposed,
  improve) that the evidence supports, no unhedged first/only claims, and every copy (LaTeX highlights block, .txt, .docx
  upload) kept identical. Includes a checker script for count, length, copy sync, and numbers traced to the manuscript. Use
  when drafting, shortening, or auditing highlights before submission or revision. Kata kunci: highlights, butir highlights,
  85 karakter, submisi jurnal, Elsevier, kebaruan.
license: GPL-3.0
compatibility: Python 3 (pustaka standar). Membaca naskah PDF butuh pdftotext (poppler-utils).
metadata:
  checked: "2026-12"
---

# *Highlights* naskah jurnal

*Highlights* adalah 3–5 butir pendek yang tampil di halaman artikel dan hasil mesin pencari, terpisah dari PDF. Editor membacanya
di awal penyaringan, bersama abstrak dan cover letter.

Sumber: *Guide for Authors* Elsevier untuk *Computer Standards & Interfaces*, *Computers in Biology and Medicine*, dan *Biomedical
Signal Processing and Control* (dicek November–Desember 2026; ketentuannya sama), serta pengalaman satu submisi lewat sistem
submisi Elsevier yang baru (Desember 2026). Jurnal lain bisa berbeda; cek *Guide for Authors* jurnal sasaran.

## 1. Ketentuan

| Elemen | Ketentuan Elsevier |
| :--- | :--- |
| Kapan | Wajib saat submisi |
| Jumlah | 3–5 butir |
| Panjang | ≤ 85 karakter per butir, **termasuk spasi** |
| Isi | Menangkap hasil baru dan metode baru dari penelitian |
| Berkas | Terpisah dan dapat disunting (`.docx`, `.txt`); **nama berkas memuat kata "highlights"** |

Hitung karakter pada teks seperti tercetak, bukan pada sumber LaTeX: `\%` dihitung satu karakter, `$4.7\times$` menjadi "4.7×".

## 2. Resep satu butir

Satu butir = satu klaim. Bentuk yang paling padat:

```
[Hal baru yang diusulkan]: [hasil terukur dengan angka] [kondisi atau batasnya]
```

Pola yang bekerja (isi diganti, bukan contoh data):

- "*New calibration step cuts energy error from 12% to 3% on two GPUs*" (metode baru + selisih + batas kondisi).
- "*Proposed audit finds near-duplicates in 38 of 400 benchmark test items*" (pemeriksaan baru + hitungan).
- "*Novel checklist extends [standar bernama], which covers 2 of its 8 items*" (posisi terhadap incumbent).
- "*Quantized model keeps 98% of accuracy at 41% of the energy on one edge board*" (temuan berangka + batas).

Aturan:

1. **Turunkan dari daftar kontribusi.** Satu butir per kontribusi atau temuan utama, dengan urutan yang sama dengan Pendahuluan.
2. **Setiap butir membawa bukti**: angka, hitungan, atau perbandingan. Butir yang hanya menyebut kegiatan ("*We study X*") terbuang
   percuma.
3. **Angka sama persis dengan abstrak dan hasil**, dihitung ulang dari berkas hasil, bukan disalin dari draf lama.
4. **Sebut incumbent bila ada** (standar, alat, protokol, baseline). Selisih terhadap sesuatu yang bernama lebih kuat daripada angka
   mutlak.
5. **Batasi cakupan bila klaim bergantung kondisi** ("*on one GPU*", "*on two datasets*").

## 3. Kata kebaruan

Pembimbing dan editor sering meminta *highlights* "menegaskan kebaruan", dengan kata seperti *new*, *novel*, *proposed*, *better*,
*improve*. *Guide for Authors* Elsevier juga meminta *highlights* menangkap hasil dan metode baru. Pakai kata-kata itu di sini,
dengan syarat:

- **Kata kebaruan selalu didampingi bukti di butir yang sama.** "*Novel X improves Y*" tanpa angka tidak lebih kuat daripada tanpa kata
  *novel*.
- *better* dan *improve* hanya bila ada pembanding dan ukurannya.
- **Hindari *first*, *only*, *state of the art*, dan *to the best of our knowledge*** kecuali dipagari ruang lingkup penelusurannya
  dan benar-benar diperiksa. Klaim "satu-satunya" mudah dipatahkan penelaah dengan satu contoh.
- Kata kebaruan di *highlights* tidak berarti boleh dipakai sebagai pemikul klaim di badan naskah. Banyak jurnal pengukuran dan
  standar (misalnya CSI) jarang memakai *novel* di badan teks (lihat skill `journal-csi`).

Variasikan pembuka butir. Lima butir yang semuanya diawali "*Novel…*" terbaca seperti templat.

## 4. Salinan harus sama

*Highlights* biasanya ada di beberapa tempat sekaligus:

- blok `highlights` di `main.tex` (`elsarticle` mencetaknya sebagai halaman tersendiri pada mode *preprint*);
- `highlights.txt` atau `highlights.docx` yang diunggah;
- salinan `.docx` di folder paket submisi.

Perbaikan yang hanya masuk ke satu salinan adalah cacat yang sering terjadi: PDF yang dilihat editor masih memuat butir lama.
Perlakukan semua salinan sebagai satu berkas. Periksa dengan skrip, lalu render halaman *Highlights* di PDF dan baca hasilnya.

## 5. Pemeriksa

```sh
python3 -I scripts/cek_highlights.py main.tex highlights.txt highlights.docx --naskah main.pdf --judul "Judul artikel"
```

Pemeriksa gagal (exit 1) bila:

- jumlah butir di luar 3–5;
- ada butir > 85 karakter;
- salinan berbeda isi atau urutan;
- ada angka di *highlights* yang tidak ditemukan di naskah.

Pemeriksa juga melaporkan berapa butir yang memuat kata kebaruan dan menandai klaim *first/only* tanpa pagar. Dengan `--judul`,
paragraf judul artikel di `.docx` dibuang dari hitungan.

## 6. Daftar periksa

- [ ] 3–5 butir, masing-masing ≤ 85 karakter termasuk spasi (pemeriksa lulus).
- [ ] Tiap butir satu klaim berbukti; angka sama dengan abstrak dan hasil.
- [ ] Kata kebaruan dipakai sesuai brief, dan setiap pemakaiannya didukung bukti di butir yang sama.
- [ ] Tanpa *first/only* tanpa pagar.
- [ ] Semua salinan identik; halaman *Highlights* di PDF sudah dirender dan dibaca.
- [ ] Nama berkas unggahan memuat "highlights" dan berformat yang dapat disunting.
- [ ] Setelah revisi naskah, *highlights* diperiksa ulang: angka yang berubah di hasil sering tertinggal di sini.
