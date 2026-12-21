# Perangkat dan alat

Rujukan untuk `SKILL.md`. Semua penggunaan mengandaikan izin tertulis dan aset milik
perusahaan.

## Adapter WiFi 6E

| Hal | Keterangan |
|---|---|
| Contoh | Alfa AWUS036AXML (kelas AXE3000, tri-band) |
| Chipset | MediaTek MT7921AU |
| Pita | 2,4 GHz, 5 GHz, 6 GHz (WiFi 6E) + Bluetooth |
| Driver Linux | `mt7921u` (ada di kernel mainline; monitor mode didukung) |
| USB id | biasanya `0e8d:7961` (cek `lsusb`) |

Catatan:

- **Monitor mode** didukung driver mt7921u. **Injeksi paket** bergantung versi
  kernel dan firmware; verifikasi dengan `sudo aireplay-ng --test wlan1`.
- **6 GHz** butuh domain regulasi yang benar (`iw reg set <ID>`). Kanal yang
  dipindai klien di 6 GHz adalah kanal PSC (Preferred Scanning Channels).
- Bila antarmuka tidak muncul, cek `dmesg | grep mt7921` untuk firmware yang gagal
  dimuat (`linux-firmware` perlu terpasang).

## Perangkat SDR (terpisah; adapter WiFi bukan SDR)

| Perangkat | Jangkauan | Catatan |
|---|---|---|
| RTL-SDR (v3/v4) | ~24 MHz sampai 1,7 GHz | Murah, hanya terima; cukup untuk survei dan belajar |
| HackRF One | 1 MHz sampai 6 GHz | Bisa terima dan pancar; pancar diatur hukum, jangan tanpa lisensi |
| Airspy / SDRplay | bervariasi | Terima, dinamis lebih baik untuk sinyal lemah |

Alat perangkat lunak (semuanya mode terima untuk tujuan di sini):

- `rtl_sdr`, `rtl_power` (peta daya spektrum), `SoapySDR` (lapisan abstraksi).
- `gqrx`, `gnuradio` (analisis dan dengar interaktif).
- `inspectrum`, Universal Radio Hacker (URH): analisis sinyal digital.
- `dump1090` (ADS-B pesawat), aplikasi penerima siaran yang sah.

## Sinyal yang sah diterima

Pemantauan pasif dan penerimaan siaran yang sah umumnya boleh (cek aturan setempat):
ADS-B pesawat (1090 MHz), siaran radio FM/DAB, sinyal cuaca, dan perangkat ISM milik
perusahaan sendiri. Jangan mencoba memecah enkripsi atau menerima komunikasi pribadi
pihak lain.

## Alat audit WiFi

- `iw`, `aircrack-ng` (airodump-ng untuk survei), `kismet` (survei dan deteksi).
- `hcxdumptool` + `hcxtools` (tangkap PMKID/handshake jaringan sendiri tanpa deauth).
- `hashcat` mode 22000 (uji kekuatan sandi WPA jaringan sendiri secara offline).
- `tshark`/`wireshark` (analisis paket yang ditangkap di jaringan sendiri).

## Kaitan dengan bab lain

Deteksi evil-twin dan BTS palsu juga dibahas sebagai aplikasi Android di bab pemantau
sinyal. Temuan audit WiFi diserahkan ke tim keamanan jaringan, seperti temuan pentest
web diserahkan ke DevSecOps.
