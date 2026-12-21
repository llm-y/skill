---
name: podcast-audio
description: >
  Produce Indonesian two-host podcasts and narration locally with open-source text-to-speech (VoxCPM2, Apache-2.0) and check them with local speech recognition (faster-whisper), so scripts and voices never leave the company. Covers writing the dialog script, designing two distinct host voices from text descriptions, rendering with the bundled render.py, and verifying the result with the bundled cek.py (word error rate and detected language). Use when the user wants a company podcast, voice-over, or narration on their own GPU instead of a cloud text-to-speech service. Kata kunci: podcast perusahaan, TTS lokal, suara, narasi, dialog dua host, voice-over, VoxCPM, Whisper.
license: GPL-3.0
compatibility: >
  Butuh GPU NVIDIA (memori 8 GB atau lebih) dan Python >= 3.10, dengan venv berisi voxcpm, faster-whisper, soundfile,
  numpy. Bobot VoxCPM2 dan Whisper large-v3 terunduh otomatis dari Hugging Face saat pertama dipakai. Semua proses lokal.
---

# Membuat Podcast dan Narasi Lokal

Panduan bagi agen untuk menghasilkan podcast dua host atau narasi berbahasa Indonesia
dengan TTS lokal. Naskah dan suara tidak keluar ke layanan cloud.

Komponen (sumber terbuka):

- **VoxCPM2** (OpenBMB, Apache-2.0, boleh komersial): teks menjadi suara 48 kHz,
  mendukung bahasa Indonesia, suara dirancang dari deskripsi teks.
- **faster-whisper** (SYSTRAN, MIT): mendengarkan ulang hasil untuk pemeriksaan.

Dua skrip siap pakai ada di folder skill ini: `scripts/render.py` dan `scripts/cek.py`.
Keduanya diuji pada GPU 12 GB (voxcpm 2.0.3, faster-whisper 1.2.1, Desember 2026).

## Urutan kerja

1. Siapkan lingkungan (sekali).
2. Tulis naskah dengan format yang benar.
3. Rancang dua suara host.
4. Render.
5. Cek sebelum dikirim.

## 1. Siapkan lingkungan

```bash
mkdir podcast && cd podcast
python3 -m venv .venv
.venv/bin/pip install voxcpm faster-whisper soundfile numpy
```

Salin `scripts/render.py` dan `scripts/cek.py` dari folder skill ini ke folder kerja
(baca dengan tool `skill`, tulis dengan `write`).

## 2. Tulis naskah (`dialog.txt`)

- Satu baris satu giliran: `A: teks` atau `B: teks`.
- Baris `[jeda=0.8]` menyisipkan jeda (detik), misalnya di pergantian topik.
- Tanda lain dalam kurung siku di dalam kalimat diabaikan (tidak diucapkan).
- Baris lain (judul, catatan) diabaikan.

```
A: Halo, selamat datang di podcast internal kita.
B: Halo juga. Hari ini kita membahas kata sandi yang aman.
[jeda=0.8]
A: Pertama, jangan pakai kata sandi yang sama untuk banyak akun.
B: Setuju. Pakai pengelola kata sandi supaya mudah diingat.
```

Aturan menulis agar terbaca benar:

- Kalimat pendek, satu gagasan per giliran.
- Angka ditulis sebagai kata ("dua puluh lima"), singkatan ditulis penuh
  ("dsb" menjadi "dan sebagainya", "s.d." menjadi "sampai dengan").
- Istilah asing secukupnya; bila perlu, tulis sebagaimana diucapkan.

Untuk narasi satu suara, pakai `A:` saja di semua baris.

## 3. Rancang dua suara host

Suara dibuat dari deskripsi berbahasa Inggris (jenis kelamin, usia, warna suara, gaya).
Pilih dua deskripsi yang jelas berbeda supaya A dan B mudah dibedakan:

- A: `A young Indonesian man, warm and relaxed podcast host`
- B: `An Indonesian woman in her thirties, clear and friendly`

Uji dulu dengan naskah dua sampai empat baris. Bila suara belum cocok, ubah
deskripsinya, bukan naskahnya. Catat deskripsi terpilih (misalnya di `README` folder
kerja) agar render berikutnya memakai suara yang sama. `--seed` yang sama memberi hasil
yang sama.

## 4. Render

```bash
.venv/bin/python render.py dialog.txt \
  --a "A young Indonesian man, warm and relaxed podcast host" \
  --b "An Indonesian woman in her thirties, clear and friendly" \
  -o podcast.wav
```

Render pertama memuat model (beberapa menit). Sebagai gambaran, naskah empat giliran
selesai sekitar satu menit pada GPU 12 GB dan menghasilkan audio 16 detik. Untuk naskah
panjang, biarkan berjalan sebagai job latar.

## 5. Cek sebelum dikirim

```bash
.venv/bin/python cek.py dialog.txt podcast.wav
```

Lolos (exit 0, tercetak `LOLOS`) bila bahasa terdeteksi `id` dan WER di bawah 5 persen.
Bila belum lolos: cari kata yang salah (biasanya angka, singkatan, istilah asing),
tulis ulang di naskah sebagaimana diucapkan, lalu render ulang. Jangan menyatakan
selesai sebelum `cek.py` lolos.

## Batas dan etika

- Jangan meniru suara orang sungguhan tanpa persetujuan tertulisnya.
- Untuk suara rancangan, sarankan pengguna mencantumkan bahwa suaranya buatan AI.
- Semua proses lokal: naskah, suara, dan audio tidak dikirim ke pihak ketiga.
