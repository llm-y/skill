# Papan dan setelannya

Rujukan untuk `SKILL.md`. FQBN untuk arduino-cli, `board` untuk PlatformIO, dan port
USB yang lazim di Linux. Verifikasi flash sebenarnya dengan `esptool.py flash_id`
bila papan tiruan (tanpa logo) tidak sesuai klaim.

## ESP32-S3-DevKitC-1 N16R8

- Chip: ESP32-S3, dua inti Xtensa LX7 240 MHz, WiFi 2,4 GHz + BLE 5.
- Memori: flash 16 MB (N16), PSRAM 8 MB oktal (R8).
- USB: dua port. Port UART (CP2102) langsung jalan dengan setelan bawaan; port USB
  asli butuh CDC dinyalakan.
- arduino-cli FQBN: `esp32:esp32:esp32s3:FlashSize=16M,PSRAM=opi`
  (untuk Serial lewat port USB asli tambahkan `,CDCOnBoot=cdc`).
- PlatformIO: `board = esp32-s3-devkitc-1`, `build_flags = -DBOARD_HAS_PSRAM`,
  `board_upload.flash_size = 16MB`.
- Port: `/dev/ttyACM0` (USB asli) atau `/dev/ttyUSB0` (port UART).

## ESP32-S3 Super Mini (tanpa logo)

- Chip: ESP32-S3 Xtensa LX7, WiFi + BLE 5.
- Memori: umumnya flash 4 MB, sering tanpa PSRAM (cek dengan `esptool.py flash_id`).
- USB: USB asli (CDC). Untuk Serial lewat USB nyalakan `CDCOnBoot=cdc`.
- arduino-cli FQBN: `esp32:esp32:esp32s3:FlashSize=4M,CDCOnBoot=cdc`
  (tambahkan `PSRAM=opi` hanya bila papan benar punya PSRAM).
- PlatformIO: `board = esp32-s3-devkitc-1` dengan `board_upload.flash_size = 4MB`
  dan tanpa `-DBOARD_HAS_PSRAM`.
- Port: `/dev/ttyACM0`.

## ESP32-C5 WiFi6 Kit N16R8

- Chip: ESP32-C5, RISC-V 240 MHz, WiFi 6 dua pita (2,4 dan 5 GHz), BLE 5.
- Memori: flash 16 MB, PSRAM 8 MB.
- USB: USB-Serial-JTAG asli -> `/dev/ttyACM0`.
- Toolchain: ESP-IDF v5.4 ke atas (`idf.py set-target esp32c5`) paling lengkap;
  arduino-esp32 mendukung di versi terbaru (`esp32:esp32:esp32c5`). Chip ini baru,
  jadi core/IDF lama tidak mengenalinya. Cek dokumentasi Espressif untuk versi minimum.
- Dua pita WiFi: untuk memakai 5 GHz, pastikan region dan kanal diatur sesuai aturan
  frekuensi setempat.

## Wemos NodeMCU D1 mini (ESP8266 ESP-12F)

- Chip: ESP8266, satu inti 80/160 MHz, WiFi 2,4 GHz saja (tanpa Bluetooth).
- Memori: flash 4 MB.
- USB: chip UART CH340 -> `/dev/ttyUSB0` (butuh driver CH340 di sebagian OS).
- arduino-cli FQBN: `esp8266:esp8266:d1_mini`.
- PlatformIO: `platform = espressif8266`, `board = d1_mini`.
- Catatan: GPIO dan RAM jauh lebih kecil dari ESP32; pustaka berat (BLE, kamera)
  tidak berlaku. Pin D1/D2 untuk I2C, pin analog tunggal A0 (0 sampai 1 V).

## Pilihan toolchain

| Kebutuhan | Toolchain |
|---|---|
| ESP32-S3 dan ESP8266, paling ringkas | arduino-cli |
| Proyek dengan banyak dependensi, lintas papan | PlatformIO |
| ESP32-C5, fitur chip lanjutan, kendali penuh | ESP-IDF (idf.py) |

Pola kerja sama untuk ketiganya: tulis program, pilih papan/target yang benar,
kompilasi, flash lewat port USB yang benar, lalu pantau serial.
