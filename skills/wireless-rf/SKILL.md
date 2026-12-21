---
name: wireless-rf
description: >
  Authorized wireless-network auditing and radio-spectrum monitoring for a company's own environment, using a WiFi 6E adapter (such as the Alfa AWUS036AXML, MediaTek MT7921AU) in monitor mode and, optionally, a software-defined radio (RTL-SDR, HackRF) for receive-only spectrum survey. Covers putting the adapter in monitor mode, surveying 2.4/5/6 GHz access points, detecting rogue or evil-twin access points, auditing the company's own WiFi encryption and password strength from a captured handshake or PMKID, and SDR spectrum survey to spot unexpected transmitters and receive legal signals. For the company's own networks and premises with written authorization only; excludes deauthentication, jamming or any denial-of-service, attacking or cracking third-party networks, intercepting others' traffic, and unlicensed transmission. Kata kunci: keamanan nirkabel, WiFi 6E, Alfa AWUS036AXML, monitor mode, SDR, RTL-SDR, HackRF, spektrum, rogue AP, evil twin, aircrack, kismet, audit WiFi, pemantauan spektrum.
license: GPL-3.0
compatibility: >
  Linux dengan driver mt7921u (adapter WiFi 6E MT7921AU seperti Alfa AWUS036AXML; monitor mode didukung, dukungan injeksi bervariasi).
  Alat: iw, aircrack-ng (airodump-ng), kismet, hcxdumptool/hcxtools, tshark. SDR opsional butuh perangkat sendiri (RTL-SDR, HackRF) dan
  SoapySDR, rtl-sdr, gqrx, gnuradio, inspectrum, URH. Hanya untuk aset milik perusahaan dengan izin tertulis dan mematuhi aturan frekuensi.
---

# Keamanan Nirkabel dan Pemantauan Spektrum

Panduan bagi agen untuk membantu audit keamanan jaringan nirkabel perusahaan dan
memantau spektrum radio di lokasi perusahaan, lalu menyerahkan temuan ke tim
keamanan jaringan. Tujuannya menemukan dan memperbaiki risiko, bukan menyerang.

Dua perangkat berbeda:

- **Adapter WiFi 6E** (mis. Alfa AWUS036AXML, chipset MT7921AU): untuk audit WiFi
  di 2,4, 5, dan 6 GHz lewat monitor mode.
- **SDR** (RTL-SDR, HackRF): perangkat terpisah untuk memantau spektrum dan
  menerima sinyal. Adapter WiFi bukan SDR.

## 0. Otorisasi dan hukum (wajib)

- **Izin tertulis** dari perusahaan: jaringan dan lokasi mana, jendela waktu, dan
  teknik yang boleh.
- **Hanya jaringan dan spektrum milik atau dikuasai perusahaan.** Jangan menyentuh
  jaringan tetangga atau pihak lain.
- **SDR hanya menerima.** Memancar (transmit) diatur hukum dan umumnya butuh izin
  frekuensi; jangan memancar tanpa lisensi yang sah.
- Memantau sinyal secara pasif umumnya boleh di area sendiri, tetapi aturan
  frekuensi berbeda tiap negara. Patuhi regulasi setempat.
- Bila lingkup atau legalitas tidak jelas, berhenti dan tanya.

## 1. Siapkan adapter WiFi 6E

```bash
# Kenali adapter dan driver
lsusb | grep -i -E "mediatek|0e8d"        # MT7921AU biasanya 0e8d:7961
iw dev                                     # nama antarmuka, mis. wlan1
iw list | sed -n '/Supported interface modes/,/valid/p'   # ada "monitor"?
```

Masuk monitor mode (ganti `wlan1`):

```bash
sudo ip link set wlan1 down
sudo iw dev wlan1 set type monitor
sudo ip link set wlan1 up
```

Untuk kanal 6 GHz, atur domain regulasi lebih dulu (`sudo iw reg set <ID>`), karena
6E dibatasi per wilayah. Kanal PSC adalah titik pindai utama di 6 GHz.

## 2. Survei dan deteksi rogue AP (audit pasif)

```bash
# Survei semua pita; catat SSID, BSSID, kanal, enkripsi, sinyal
sudo airodump-ng --band abg wlan1 -w out/survei

# Atau kismet untuk tampilan dan log lengkap
sudo kismet -c wlan1
```

Bandingkan hasil dengan daftar access point resmi perusahaan. Tandai:

- BSSID asing dengan SSID yang sama dengan AP resmi (kemungkinan **evil twin**).
- SSID yang meniru nama perusahaan.
- AP terbuka atau enkripsi lemah (WEP, WPA1) yang seharusnya tidak ada.
- Kanal 6 GHz tak terduga.

Ini audit pasif (hanya mendengar). Rincian ada di `references/alat.md`.

## 3. Audit enkripsi dan kekuatan sandi WiFi sendiri

Untuk memeriksa ketahanan WiFi **milik perusahaan** (dengan izin):

```bash
# Tangkap PMKID / handshake jaringan sendiri (tanpa deauth)
sudo hcxdumptool -i wlan1 -o out/own.pcapng --enable_status=1

# Uji offline terhadap daftar sandi; kalau tembus cepat, sandi harus diperkuat
hcxpcapngtool -o out/own.hash out/own.pcapng
hashcat -m 22000 out/own.hash wordlist.txt
```

Tujuannya mengukur apakah sandi WiFi perusahaan mudah ditebak, lalu
merekomendasikan WPA3 dan sandi yang kuat. Jangan lakukan ini pada jaringan yang
bukan milik perusahaan.

## 4. SDR: survei spektrum (hanya menerima)

Dengan perangkat SDR terpisah:

```bash
rtl_power -f 400M:450M:1k -g 30 -i 10 out/spektrum.csv   # sapu pita, buat peta daya
gqrx                                                      # dengar/lihat spektrum interaktif
```

Gunanya: memetakan pemancar di sekitar lokasi perusahaan, menemukan sinyal tak
terduga, dan menerima siaran yang sah (mis. ADS-B pesawat dengan dump1090). Untuk
analisis sinyal tak dikenal, pakai `inspectrum` atau Universal Radio Hacker (URH),
semuanya mode terima.

## 5. Laporan untuk tim keamanan jaringan

Tulis `laporan.md`: daftar AP resmi vs asing, enkripsi tiap AP, temuan rogue/evil
twin, hasil audit kekuatan sandi (tanpa membocorkan sandinya), dan anomali
spektrum. Beri rekomendasi: WPA3, sandi kuat, matikan AP tak dikenal, segmentasi
jaringan. Sertakan tingkat risiko dan langkah perbaikan.

## Batas yang tidak boleh dilewati

- **Tanpa deauthentication, jamming, atau teknik apa pun yang mengganggu
  ketersediaan** (ini serangan DoS).
- **Hanya jaringan dan spektrum milik perusahaan.** Tidak menyerang, menembus, atau
  menangkap lalu lintas jaringan pihak lain.
- **SDR tidak memancar** tanpa lisensi frekuensi yang sah.
- Handshake dan hash jaringan sendiri tidak disebar; hasil audit untuk tim yang
  berwenang.
- Bila ragu soal izin atau hukum frekuensi, berhenti dan tanya.

## Catatan

Dukungan monitor mode dan injeksi pada driver mt7921u berubah antarversi kernel;
cek `iw list` dan `sudo aireplay-ng --test wlan1` sebelum mengandalkannya. Deteksi
rogue AP dan anomali spektrum bersifat heuristik: hasilnya petunjuk yang ditinjau
manusia, bukan vonis.
