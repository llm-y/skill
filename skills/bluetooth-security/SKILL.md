---
name: bluetooth-security
description: >
  Inventory and audit a company's own Bluetooth and BLE devices, find vulnerable or misconfigured ones, and harden them. Covers discovering and listing nearby company devices, reading their version, pairing mode and services, spotting always-discoverable devices, weak or legacy pairing (Just Works), outdated firmware with known advisories, and trackable addresses, then recommending fixes (disable when unused, non-discoverable, Secure Connections with MITM protection, firmware updates, removing unknown paired devices). Defensive and authorized use only: for the organization's own devices and premises. Does not inject, flood, spoof-to-attack, or eavesdrop on other parties. Kata kunci: keamanan Bluetooth, BLE, audit, inventaris perangkat, pairing, Secure Connections, rogue peripheral, pengerasan, bluetoothctl, bluez, deteksi.
license: GPL-3.0
compatibility: >
  Linux dengan BlueZ (bluetoothctl, btmon) dan opsional Ubertooth/nRF untuk pemantauan BLE (terima). Hanya untuk perangkat milik
  organisasi, dengan izin. Patuhi aturan frekuensi dan privasi setempat.
---

# Keamanan Bluetooth dan BLE

Panduan bagi agen untuk membantu mendata dan mengaudit perangkat Bluetooth milik
perusahaan, menemukan yang rentan atau salah konfigurasi, lalu mengeraskannya.
Fokusnya **bertahan dan recon pasif**: mengenali permukaan serang agar bisa
ditutup. Skill ini tidak menyerang, membanjiri, memalsukan untuk menyerang, atau
menyadap perangkat pihak lain.

## Risiko Bluetooth yang dicari

- **Selalu dapat ditemukan (discoverable)**: perangkat yang terus menyiarkan diri
  mudah dilacak dan diserang.
- **Pairing lemah**: mode legacy atau Just Works tanpa perlindungan MITM.
- **Firmware usang**: perangkat dengan kerentanan yang sudah ada perbaikannya
  (kelas BlueBorne dan sejenisnya).
- **Peripheral asing**: keyboard, speaker, atau dongle yang tidak terdaftar.
- **Alamat dapat dilacak**: BLE tanpa alamat acak memudahkan pelacakan.

## 1. Inventaris perangkat sendiri

```bash
bluetoothctl
  power on
  scan on            # biarkan beberapa menit; catat perangkat yang muncul
  devices            # daftar MAC + nama
  info <MAC>         # kelas, layanan, status pairing, versi
```

Untuk BLE dan rincian paket, pantau dengan `btmon` (terima):

```bash
sudo btmon -w out/bt.btsnoop
```

Cocokkan hasil dengan daftar perangkat resmi perusahaan. Yang tidak dikenal
ditandai untuk ditinjau.

## 2. Nilai konfigurasi

Untuk tiap perangkat milik perusahaan, periksa:

- Masih discoverable padahal tidak perlu.
- Mode pairing (minta Secure Connections + MITM; hindari Just Works untuk yang
  memegang data sensitif).
- Versi dan firmware: cek ke advisory vendor apakah ada kerentanan diketahui.
- Layanan yang terbuka (SDP): matikan yang tidak dipakai.
- BLE: apakah memakai alamat acak (privacy) atau MAC statis.

Rincian dan contoh ada di `references/audit.md`.

## 3. Pengerasan

- Matikan Bluetooth saat tidak dipakai (kebijakan dan default perangkat).
- Setel non-discoverable kecuali saat pairing.
- Wajibkan Secure Connections dengan perlindungan MITM; buang pairing legacy.
- Perbarui firmware; pensiunkan perangkat yang tidak lagi mendapat perbaikan.
- Hapus perangkat terpasang (paired) yang tidak dikenal.
- Untuk BLE, aktifkan privasi (alamat acak berkala).

## 4. Deteksi perangkat asing

Pantau area kantor secara berkala untuk peripheral Bluetooth baru yang tidak
terdaftar (mis. keyboard atau dongle asing yang bisa jadi titik masuk). Simpan
garis dasar perangkat yang wajar ada, dan tinjau yang menyimpang. Kismet
mendukung sumber Bluetooth untuk pemantauan ini.

## 5. Laporan

Tulis `laporan.md`: daftar perangkat resmi vs asing, konfigurasi tiap perangkat
(discoverable, pairing, firmware), kerentanan yang diketahui, dan rekomendasi
pengerasan. Urutkan menurut risiko.

## Batas

- Hanya perangkat milik organisasi, dengan izin.
- Recon pasif dan audit konfigurasi saja. Tanpa injeksi HID Bluetooth, flooding
  (L2ping dan sejenisnya), spoofing untuk menyerang, atau penyadapan audio/data
  perangkat pihak lain.
- Tujuan: menutup celah, bukan mengeksploitasi.
