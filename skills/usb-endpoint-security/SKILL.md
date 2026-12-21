---
name: usb-endpoint-security
description: >
  Assess and harden a company's own endpoints against malicious USB devices (BadUSB and rogue HID keystroke injection, untrusted mass storage, rogue USB network adapters). Covers understanding how these attacks work, inventorying which USB device classes machines accept, verifying device-control policy, enforcing allowlists with USBGuard on Linux and device-control on Windows and macOS, and detecting suspicious USB insertions in logs. Defensive and authorized use only: for the organization's own fleet, to build countermeasures. Does not generate attack payloads. Kata kunci: keamanan endpoint, USB, BadUSB, HID injection, USBGuard, device control, kontrol perangkat, rogue USB, keystroke injection, pengerasan, deteksi, DevSecOps.
license: GPL-3.0
compatibility: >
  Linux dengan USBGuard, udevadm, auditd untuk pengerasan dan deteksi; Windows lewat Group Policy / Microsoft Defender device control;
  macOS lewat MDM. Perlu hak admin pada mesin yang dikeraskan. Hanya untuk aset milik organisasi.
---

# Keamanan Endpoint terhadap USB Jahat

Panduan bagi agen untuk membantu menilai dan mengeraskan endpoint perusahaan
terhadap serangan lewat USB, lalu menyerahkan rekomendasi ke tim keamanan.
Fokusnya **bertahan**: memahami cara serangan bekerja agar bisa dideteksi dan
diblokir. Skill ini tidak membuat payload serangan.

## Cara serangan USB bekerja (untuk membangun penangkal)

- **BadUSB / rogue HID**: perangkat USB menyamar sebagai keyboard, lalu mengetik
  perintah secepat kilat begitu dicolok. Mesin memercayainya karena keyboard
  dianggap aman. Penangkalnya: jangan percaya HID baru secara otomatis.
- **Mass storage nakal**: flashdisk dengan berkas berbahaya atau autorun.
  Penangkalnya: matikan autorun, pindai, batasi tulis/baca.
- **Rogue USB network adapter**: USB-Ethernet palsu yang menjadi gateway dan
  mengalihkan lalu lintas. Penangkalnya: larang kelas perangkat jaringan USB yang
  tidak dikenal.

## 1. Inventaris: apa yang diterima mesin

```bash
# Perangkat USB saat ini dan kelasnya
lsusb -v 2>/dev/null | grep -E "idVendor|idProduct|bInterfaceClass"
usbguard list-devices          # bila USBGuard terpasang
udevadm monitor --udev --subsystem-match=usb   # pantau colok/cabut langsung
```

Catat kelas perangkat yang benar-benar dibutuhkan (keyboard, mouse, storage
tertentu, dsb.). Sisanya kandidat untuk diblokir.

## 2. Pengerasan dengan allowlist (Linux, USBGuard)

```bash
sudo apt install usbguard
# Buat kebijakan dari perangkat yang SEKARANG tepercaya terpasang
sudo usbguard generate-policy > /etc/usbguard/rules.conf
sudo systemctl enable --now usbguard
```

USBGuard menolak perangkat USB baru kecuali cocok allowlist. Untuk fleet, kelola
`rules.conf` lewat manajemen konfigurasi. Blokir kelas HID tambahan ketika
keyboard sudah ada, dan kelas jaringan USB yang tidak di-allowlist. Rincian aturan
di `references/kebijakan.md`.

## 3. Pengerasan di Windows dan macOS

- **Windows**: Group Policy / Intune untuk device installation restrictions (blokir
  kelas perangkat menurut ID), matikan autorun, aktifkan Microsoft Defender device
  control dan Attack Surface Reduction, BitLocker untuk media yang diizinkan.
- **macOS**: MDM untuk membatasi perangkat, matikan "mount otomatis" media tak
  dikenal, FileVault.
- Semua OS: nonaktifkan port USB yang tidak dipakai (BIOS/UEFI atau kebijakan),
  pakai port blocker fisik di area publik.

## 4. Deteksi

```bash
# Linux: catat setiap colok USB dan tandai HID baru
sudo auditctl -w /dev/ -p rwxa -k usb-dev
journalctl -k | grep -iE "usb .* new .* device|input: .* as .*/input"
```

- Peringatan bila keyboard/HID kedua muncul padahal sudah ada satu (ciri rogue
  HID).
- Kirim log colok USB ke SIEM; buat aturan untuk perangkat kelas jaringan atau
  HID yang tak dikenal.
- EDR modern mencatat dan bisa memblokir perilaku ini.

## 5. Validasi kebijakan (aman, berizin)

Untuk membuktikan kebijakan bekerja, uji dengan perangkat tepercaya di lingkungan
uji: colok perangkat yang seharusnya diblokir dan pastikan USBGuard/Defender
menolaknya, lalu colok yang di-allowlist dan pastikan diterima. Untuk uji
ketahanan terhadap injeksi HID yang sebenarnya, pakai jasa atau perangkat
red-team berlisensi dengan rules of engagement; skill ini tidak membuat payload
injeksi.

## 6. Laporan

Tulis `laporan.md`: mesin mana menerima USB apa, kebijakan yang hilang, dan
rekomendasi (allowlist USBGuard, Defender device control, matikan autorun, blokir
kelas jaringan USB, port blocker). Urutkan menurut risiko dan dampak.

## Batas

- Hanya mesin milik organisasi, dengan izin.
- Tidak membuat payload BadUSB/HID, USB-Ethernet MITM, atau implan serangan.
- Tujuan: deteksi dan pengerasan, bukan eksploitasi.
