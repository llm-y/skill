---
name: paired-experiments
description: >
  Design, run, and analyse a paired before/after experiment with binary outcomes (old vs new version of a prompt, agent,
  model, tool, or pipeline on the same tasks): pre-registration, alternating runs, exact McNemar, unit-level sign-flip,
  Fisher, Wilson intervals, Holm correction, and honest reporting of null results. Use when asked to prove a change helps,
  compare two LLM/agent versions, evaluate A/B on a fixed task set, or report significance. Kata kunci: eksperimen
  berpasangan, uji signifikansi, McNemar, lama vs baru.
license: GPL-3.0
---

# Eksperimen berpasangan dengan hasil biner

Untuk membuktikan perubahan (prompt, kode agent, model, alat) memperbaiki sesuatu: lengan **dasar** dan lengan **baru** dijalankan pada
unit yang sama (tugas, soal, partisipan), hasilnya benar/salah, lalu dibandingkan per pasangan. Tanpa uji signifikansi, jangan klaim
perbaikan. Laporkan juga hasil yang tidak signifikan.

## 1. Pra-registrasi (sebelum menjalankan)

Tulis dulu, simpan dengan tanggal (templat: [references/pra-registrasi.md](references/pra-registrasi.md)):

- pertanyaan dan hipotesis arah ("baru > lama pada ...");
- unit, jumlah putaran, lengan, versi/commit tiap lengan;
- ukuran utama (satu) dan kriteria benar yang bisa dinilai mesin; ukuran sekunder;
- uji utama, satu/dua sisi (bawaan: dua sisi), α = 0,05, keluarga koreksi bila > 1 perbandingan;
- keputusan yang diambil untuk tiap kemungkinan hasil (jadi bawaan / opsional / dibuang).

Mengubah ukuran atau kriteria sesudah melihat hasil dicatat sebagai analisis eksploratif, bukan pengganti uji utama.

## 2. Desain

- **Unit sama, dijalankan bergantian** (dasar, baru, dasar, baru, ...) agar beban server, kuota API, dan suhu GPU terbagi rata.
- **Beberapa putaran per unit** untuk model yang tidak deterministik. Putaran dalam satu unit tidak independen: unit acaknya unit, bukan
  percobaan (lihat §3).
- **Penilai mesin** (uji lulus, jawaban persis, DOI terdaftar), divalidasi dulu: penilai harus gagal pada keluaran yang salah dan lulus pada
  solusi benar. Penilai yang salah menghasilkan efek palsu.
- **Hanya satu hal yang berbeda** antarlengan. Lingkungan (versi model, context, suhu, alat, jaringan) dicatat dan sama.
- **Hindari efek langit-langit/lantai**: bila lengan dasar sudah ~100% (atau ~0%) benar, perubahan tidak bisa terlihat. Pilih tugas yang
  memang sulit bagi lengan dasar, atau tugas yang memicu fitur yang diuji.
- **Simpan data mentah** (transkrip, log, keluaran per percobaan) di tempat yang ikut versi, bukan folder sementara. Samarkan path dan nama
  pengguna.

## 3. Analisis

Data sebagai CSV, satu baris per percobaan: `unit,arm,round,ok`. Lalu:

```sh
python3 -I scripts/paired.py hasil.csv --base lama
```

Keluaran per lengan: k/n dan Wilson 95%. Per lengan vs dasar:

| Uji | Kapan dipakai |
| :--- | :--- |
| McNemar eksak (binomial pada pasangan sumbang) | Uji utama bila satu putaran per unit |
| Sign-flip eksak per unit (selisih dijumlah atas putaran) | Uji utama bila beberapa putaran per unit; skrip memilihnya otomatis |
| Fisher eksak (tak berpasangan) | Pembanding saja; berpasangan lebih kuat bila unitnya sama |
| Holm | Lebih dari satu perbandingan dengan dasar (beberapa lengan, model, atau ukuran utama) |

Baca juga **transkrip yang gagal** di kedua lengan, minimal semua pasangan sumbang. Sering penyebabnya penilai, argumen alat yang bisa
ditoleransi, atau galat lingkungan (kuota 429, server diam), bukan perubahan yang diuji. Percobaan yang gagal karena lingkungan diulang
untuk kedua lengan atau dikeluarkan dari keduanya, dan alasannya dicatat.

## 4. Melaporkan

- Angka mentah dulu: "*benar 18 -> 29 dari 48; pasangan sumbang 2 lawan 13 (McNemar eksak p = 0,0074)*" (contoh), dengan n dan pasangan sumbang.
- p tanpa koreksi dan p Holm bila ada beberapa perbandingan. Sebut bila tidak ada yang signifikan sesudah koreksi.
- Hasil tidak signifikan ditulis apa adanya: "tidak terbukti", bukan "tidak berpengaruh". Kesetaraan butuh uji kesetaraan (TOST).
- Sebut biaya: waktu, token, energi, panggilan tambahan.
- Keputusan sesuai pra-registrasi: fitur yang tidak terbukti membantu tetap opsional; yang tidak merugikan boleh dipertahankan tanpa klaim.
- Simpan catatan kronologis: pertanyaan, desain, commit, hasil, keputusan, termasuk hasil negatif.

## 5. Kesalahan umum

- Menghitung percobaan berulang sebagai independen (p terlalu kecil): pakai sign-flip per unit.
- Menjalankan lengan dasar kemarin dan lengan baru hari ini (server, kuota, versi model berubah).
- Menambah tugas sampai signifikan, atau berhenti saat p < 0,05.
- Satu kali lulus dianggap bukti (terutama untuk perubahan UI atau perilaku model).
- Penilai tiruan (server palsu yang selalu menjawab) dianggap mewakili model asli: kegagalan model asli hanya terlihat di transkrip asli.
