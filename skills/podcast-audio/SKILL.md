---
name: podcast-audio
description: >
  Produce natural-sounding Indonesian podcasts and audio dramas locally with text-to-speech (VoxCPM2 and Piper) using the llm-y/filler toolkit, so scripts and voices never leave the company. Covers writing the two-host dialog script (overlap, pauses, per-line expression and backchannel mood), choosing and locking host voices, rendering a podcast or a multi-character drama (narrator, sound effects, music), and checking the result (word error rate, seam continuity). Use when the user wants to create a company podcast, audio drama, voice-over, or narration on their own GPU server instead of a cloud text-to-speech service. Kata kunci: podcast perusahaan, TTS lokal, suara, narasi, drama audio, VoxCPM, Piper, dialog dua host, voice-over.
license: GPL-3.0
compatibility: >
  Butuh GPU NVIDIA (RTX 3060 12 GB cukup) dan Python >= 3.10. Memakai toolkit llm-y/filler
  (git@github.com:llm-y/filler.git) dengan venv berisi voxcpm, piper-tts, faster-whisper, soundfile, numpy, scipy, librosa.
  Bobot VoxCPM2 (~4,7 GB) terunduh otomatis saat render pertama. Semua proses lokal.
---

# Membuat Podcast dan Drama Audio Lokal

Panduan bagi agen untuk menghasilkan podcast dua host dan drama audio dalam bahasa
Indonesia yang terdengar manusiawi, memakai TTS lokal lewat toolkit `llm-y/filler`.
Naskah dan suara tidak keluar ke layanan cloud.

Pakai skill ini saat pengguna ingin membuat podcast, drama audio, narasi, atau
voice-over di server GPU sendiri. Renderer dijalankan lewat `bash`; tugas agen adalah
menulis naskah yang benar formatnya, memilih suara, menjalankan render, lalu memeriksa hasilnya.

## Urutan kerja

1. Pasang toolkit (sekali).
2. Tulis naskah dalam format yang tepat.
3. Pilih dua suara host dan kunci di `podcast.toml`.
4. Render.
5. Cek sebelum dikirim.

Rincian format naskah ada di `references/format.md`.

## 1. Pasang toolkit

```bash
git clone git@github.com:llm-y/filler.git && cd filler
python3 -m venv .venv
.venv/bin/pip install voxcpm piper-tts faster-whisper soundfile numpy scipy librosa
.venv/bin/python -m piper.download_voices --download-dir voices id_ID-news_tts-medium
```

Perlu ruang disk sekitar 9 GB (venv 7,3 GB, bobot VoxCPM2 4,7 GB, faster-whisper 2,9 GB
untuk cek WER). Bobot VoxCPM2 terunduh saat render pertama.

## 2. Tulis naskah

Dua bentuk utama (format lengkap di `references/format.md`):

- **Podcast dua host** (`dialog.txt`): satu baris satu giliran, `A:` dan `B:`.
  Tambahkan `[overlap=0.35]` agar giliran saling memotong dan `[pause=0.6]` untuk jeda.
- **Drama audio** (naskah `.txt` + `.toml`): banyak tokoh plus narator, baris `NAMA: teks`,
  mendukung `[sfx=...]`, `[musik=...]`, `[pan=...]`, `[jauh=...]`.

Contoh podcast singkat:

```
A: Halo, selamat datang di podcast internal kita.
B: [overlap=0.3] Halo semua. Hari ini kita bahas keamanan data, ya.
A: [gaya=serius] Betul. Mulai dari hal paling sering keliru.
B: [sela=kaget] Oh, yang mana tuh?
```

Tulis bahasa Indonesia apa adanya (boleh santai: `nggak`, `udah`). Tulis singkatan
secara penuh (`s.d.` menjadi `sampai dengan`) dan angka penting sebagai kata, agar
tidak salah baca. Satu baris = satu kalimat.

## 3. Pilih dua suara host, lalu kunci

Audisi beberapa kandidat dengan satu kalimat contoh sebelum menyentuh naskah:

```bash
.venv/bin/python vox_filler.py \
  --text "Halo, selamat datang. Kita mulai pelan-pelan, ya." \
  --voice "A young Indonesian man, warm, relaxed, podcast host" \
  --voice "An Indonesian woman in her 30s, clear, friendly, energetic" \
  -o out/audisi
```

Dengarkan `out/audisi_*.wav`, tetapkan satu sebagai **A** dan satu sebagai **B**, lalu
simpan pilihan di `podcast.toml` (`voice_a`/`voice_b`), bukan hanya di riwayat shell,
supaya suara tidak tertukar di render berikutnya.

Syarat pasangan A dan B (teknis, bukan selera):

- Nada dasar berbeda minimal 60 Hz (log render mencetak `nada acuan: A=...Hz, B=...Hz`).
- Tempo atau energi berbeda: satu lebih santai, satu lebih cepat.
- Keduanya terdengar seperti orang Indonesia mengobrol, bukan pembaca berita.

Untuk memakai suara sendiri: siapkan klip bersih 5 sampai 10 detik per host
(`voices/a.wav`, `voices/b.wav`), pakai `--ref-a`/`--ref-b`, dan tetap isi
`--voice-a`/`--voice-b` sebagai acuan gaya.

## 4. Render

```bash
# Podcast (semua aturan wajib sudah menyatu; suara dibaca dari podcast.toml)
.venv/bin/python podcast.py dialog.txt --config podcast.toml \
  --timeline out/podcast.json -o out/podcast.wav

# Monolog / narasi
.venv/bin/python vox_filler.py script.txt --fillers 0.3 --voice "<deskripsi>" -o out/vox

# Drama audio
.venv/bin/python drama.py naskah.txt --config drama.toml -o out/drama.wav
```

Tanpa argumen tambahan pun hasilnya sudah memenuhi aturan wajib: filler (helaan, jeda,
kata pengisi), soundstage (room tone, reverb, dengung, pan), serta overlap dan
backchannel untuk dialog.

## 5. Cek sebelum dikirim

```bash
.venv/bin/python cek_wer.py script.txt out/podcast.wav --fillers 0.3 --seed 42
.venv/bin/python cek_sambungan.py out/podcast.wav out/podcast.json
```

Lolos bila WER di bawah 5 persen, bahasa terdeteksi `id` (prob di atas 0,9), tidak ada
lompatan level lebih dari 15 dB di titik sambung, dan tidak ada potongan di awal atau akhir.

## Aturan yang tidak boleh dilanggar

- **Kunci timbre host** dari klip referensi; jangan pakai `--no-lock` untuk hasil publikasi.
  Tanpa kunci, timbre satu host bisa melompat antar baris.
- **Jangan menolkan `--noise`/`--reverb`**: room tone dan reverb yang membuat dua host
  terdengar di satu ruangan. Untuk drama audio, justru matikan time-stretch/pitch-shift
  (`speed`/`pitch` natural) dan bedakan tokoh lewat deskripsi suara, bukan DSP.
- **`--speed` tetap 0,85 sampai 1,15.** Di luar itu terdengar seperti rekaman dipercepat
  atau diperlambat.
- **Jangan mengejar kontras A dan B lewat ekspresi.** Kontras datang dari pilihan suara;
  ekspresi hanya menggeser tempo dan nada sekitar satu semitone.
- Narator drama tidak diberi efek `[jauh=...]`; suaranya harus dekat dan jelas.

## Privasi

Semua render berjalan di komputer sendiri. Naskah, suara host, dan hasil audio tidak
dikirim ke layanan pihak ketiga. Cocok untuk materi internal perusahaan.
