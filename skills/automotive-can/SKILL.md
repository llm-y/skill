---
name: automotive-can
description: >
  Understand and harden the attack surface of a vehicle's own in-car network (CAN bus), for the owner's own vehicle or a test bench, using read-only CAN sniffing and standard OBD-II/UDS diagnostic reads. Covers connecting a USB-to-CAN or ELM327 adapter via SocketCAN, listing and decoding CAN traffic (candump, cansniffer), reading standard OBD-II PIDs and diagnostic trouble codes, understanding which ECUs and services are exposed, the risk of aftermarket OBD-II dongles and telematics, and defensive recommendations (gateway segmentation, secured diagnostics, CAN intrusion detection). Read-only and defensive only. Does not send control frames, fuzz, actuate, or do anything that could affect vehicle safety. Kata kunci: keamanan otomotif, CAN bus, OBD-II, UDS, SocketCAN, candump, ELM327, ECU, DTC, permukaan serang, pengerasan, read-only.
license: GPL-3.0
compatibility: >
  Linux dengan can-utils dan SocketCAN; adapter USB-to-CAN (SLCAN/kvaser/dll.) atau ELM327. python-can opsional. HANYA untuk kendaraan
  milik sendiri atau test bench, kendaraan diam dan aman. Membaca saja; tidak mengirim frame kontrol.
---

# Keamanan Jaringan Mobil (CAN Bus) — Baca dan Pertahanan

Panduan bagi agen untuk membantu memahami permukaan serang jaringan di dalam mobil
dan mengeraskannya, pada kendaraan milik sendiri atau test bench. Fokusnya
**membaca dan bertahan**: mengenali apa yang terpapar agar bisa ditutup.

## Keselamatan dan lingkup (wajib)

- Hanya kendaraan **milik sendiri** atau **test bench**, dengan kendaraan **diam,
  rem terpasang, di tempat aman**. Jangan saat berkendara atau di jalan umum.
- **Hanya membaca.** Skill ini tidak mengirim frame kontrol, tidak melakukan
  fuzzing, dan tidak mengaktifkan apa pun. Mengirim frame sembarang ke CAN bisa
  mengganggu sistem keselamatan (rem, kemudi, airbag) atau merusak modul.
- Bila ragu soal dampak, berhenti. Serahkan uji aktif ke lab otomotif berlisensi.

## 1. Sambungkan adapter (SocketCAN)

```bash
# Adapter SLCAN (mis. CANable/USBtin)
sudo slcand -o -s6 /dev/ttyACM0 can0   # -s6 = 500 kbps, lazim untuk OBD-II
sudo ip link set up can0

# Adapter kvaser/peak dan sejenisnya: muncul langsung sebagai can0
ip -details link show can0
```

ELM327 (OBD-II murah) jalan lewat python-OBD atau `can-utils` versi SLCAN; lebih
lambat, cukup untuk diagnostik standar.

## 2. Dengarkan lalu lintas (read-only)

```bash
candump can0                 # semua frame mentah
cansniffer can0              # tampilan ringkas, lihat ID yang berubah
candump -l can0              # rekam ke berkas untuk dianalisis nanti
```

Catat ID arbitrasi yang aktif, lajunya, dan pola data. Ini memetakan modul (ECU)
yang bicara di bus.

## 3. Diagnostik standar (baca)

OBD-II dan UDS punya layanan **baca** yang aman dipakai untuk memahami kendaraan:

- OBD-II PID standar (mode 01): RPM, kecepatan, suhu, status sensor.
- UDS ReadDataByIdentifier (0x22) dan ReadDTCInformation (0x19): baca data dan
  kode kesalahan (DTC).

Pakai pustaka yang menargetkan layanan baca (python-OBD untuk OBD-II;
python-udsoncan hanya untuk layanan baca). Rincian di `references/diagnostik.md`.

**Perhatian:** jangan memakai layanan **tulis**, RoutineControl, atau SecurityAccess untuk
mengubah keadaan kendaraan. Itu di luar lingkup dan berisiko pada keselamatan.

## 4. Pahami permukaan serang (untuk pertahanan)

- **Port OBD-II** sering terhubung ke bus penting tanpa pemisahan. Dongle
  aftermarket yang ditinggal terpasang adalah titik masuk.
- **Telematika dan infotainment** yang terhubung ke bus kritis memperluas serang.
- **Gateway** yang buruk membiarkan pesan lintas-bus tanpa saringan.

## 5. Rekomendasi pengerasan

- Segmentasi bus dengan gateway yang menyaring pesan antar domain.
- Amankan akses diagnostik (UDS SecurityAccess yang kuat; batasi di produksi).
- Cabut dongle OBD-II aftermarket yang tidak dipakai; pilih yang tepercaya.
- Pisahkan infotainment dari bus keselamatan.
- Pertimbangkan CAN intrusion detection (deteksi anomali ID/laju).
- Ikuti panduan keamanan siber kendaraan (mis. ISO/SAE 21434, UNECE R155).

## 6. Laporan

Tulis `laporan.md`: peta modul dan bus, layanan diagnostik yang terbuka, titik
masuk (OBD-II, telematika), dan rekomendasi pengerasan. Tanpa data yang bisa
dipakai menyerang.

## Batas

- Kendaraan sendiri/test bench, diam dan aman, dengan izin.
- Baca saja: tanpa mengirim frame kontrol, fuzzing, atau aktuasi apa pun.
- Tujuan: memahami dan menutup celah, bukan mengendalikan kendaraan.
