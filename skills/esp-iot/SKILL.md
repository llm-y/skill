---
name: esp-iot
description: >
  Develop and flash firmware for Espressif IoT boards (ESP32-S3, ESP32-C5, ESP8266) directly over USB: write the program, compile it, upload it to the connected device, and read the serial monitor. Covers choosing the board and toolchain (arduino-cli by default, PlatformIO, or ESP-IDF for the newest chips), finding the USB serial port and fixing permissions, setting flash size and PSRAM for N16R8 boards, compiling, flashing, monitoring, and common WiFi, BLE, and sensor patterns. Use when the user wants to build an IoT program for an ESP32 or ESP8266 board and run it on real hardware connected by USB. Kata kunci: IoT, ESP32, ESP32-S3, ESP32-C5, ESP8266, firmware, mikrokontroler, arduino-cli, PlatformIO, ESP-IDF, flash USB, upload serial, WiFi, BLE, sensor.
license: GPL-3.0
compatibility: >
  Butuh salah satu toolchain: arduino-cli (disarankan, dengan core esp32 dan esp8266), PlatformIO (pio), atau ESP-IDF (idf.py)
  untuk ESP32-C5 dan fitur ESP32-S3 lanjutan. esptool untuk flash tingkat rendah. Akses port USB serial: di Linux pengguna harus di
  grup dialout. Papan terhubung lewat kabel USB data (bukan kabel charge-only).
---

# Firmware IoT ESP32 / ESP8266 lewat USB

Panduan agar agen bisa menulis program untuk papan Espressif, mengompilasinya,
mengunggah (flash) ke papan yang tersambung USB, lalu membaca keluaran serial.
Semua perintah dijalankan lewat `bash` (izin biasa llmy).

Papan yang didukung dan setelannya ada di `references/papan.md`.

## 0. Pastikan papan dan port

```bash
arduino-cli board list        # atau: pio device list
ls /dev/ttyACM* /dev/ttyUSB*  # Linux; Windows: COMx; macOS: /dev/cu.usbmodem*
```

- Papan USB-asli (ESP32-S3, ESP32-C5) biasanya muncul sebagai `/dev/ttyACM0`.
- Papan lewat chip UART (ESP8266 D1 mini: CH340) muncul sebagai `/dev/ttyUSB0`.
- Linux: bila port ada tetapi tak bisa diakses, tambahkan pengguna ke grup
  dialout (`sudo usermod -aG dialout $USER`, lalu login ulang).
- Pastikan hanya satu papan tersambung saat flash, agar tidak salah sasaran.

## 1. Pasang toolchain (sekali)

arduino-cli (jalur paling ringkas untuk S3 dan ESP8266):

```bash
arduino-cli config init
arduino-cli config add board_manager.additional_urls \
  https://espressif.github.io/arduino-esp32/package_esp32_index.json \
  https://arduino.esp8266.com/stable/package_esp8266com_index.json
arduino-cli core update-index
arduino-cli core install esp32:esp32 esp8266:esp8266
```

Untuk ESP32-C5 (chip baru), pakai ESP-IDF (dukungan paling lengkap) atau
arduino-esp32 versi terbaru. Lihat `references/papan.md`.

## 2. Tulis program

Minta hal yang konkret: papan, pin, perilaku, dan cara diuji. Contoh sketch
Arduino (kedip LED, lalu lapor ke serial):

```cpp
void setup() {
  Serial.begin(115200);
  pinMode(LED_BUILTIN, OUTPUT);
}
void loop() {
  digitalWrite(LED_BUILTIN, HIGH); delay(500);
  digitalWrite(LED_BUILTIN, LOW);  delay(500);
  Serial.println("hidup");
}
```

Simpan sebagai `kedip/kedip.ino` (nama folder = nama sketch untuk arduino-cli).

## 3. Kompilasi dan flash

```bash
# ESP32-S3 DevKitC-1 N16R8 (16 MB flash, 8 MB PSRAM oktal)
arduino-cli compile --fqbn "esp32:esp32:esp32s3:FlashSize=16M,PSRAM=opi" kedip
arduino-cli upload  -p /dev/ttyACM0 \
  --fqbn "esp32:esp32:esp32s3:FlashSize=16M,PSRAM=opi" kedip

# ESP8266 Wemos D1 mini (4 MB)
arduino-cli compile --fqbn "esp8266:esp8266:d1_mini" kedip
arduino-cli upload  -p /dev/ttyUSB0 --fqbn "esp8266:esp8266:d1_mini" kedip
```

FQBN dan setelan tiap papan ada di `references/papan.md`. Pakai `FlashSize`/`PSRAM`
yang benar: salah setel membuat papan boot loop.

## 4. Pantau serial

```bash
arduino-cli monitor -p /dev/ttyACM0 -c baudrate=115200
```

Hentikan dengan Ctrl+C. Untuk papan USB-asli, buka monitor beberapa saat setelah
flash agar port muncul kembali.

## PlatformIO (alternatif)

`platformio.ini`:

```ini
[env:esp32s3]
platform = espressif32
board = esp32-s3-devkitc-1
framework = arduino
monitor_speed = 115200
board_build.flash_mode = qio
board_upload.flash_size = 16MB
build_flags = -DBOARD_HAS_PSRAM
```

```bash
pio run -t upload        # kompilasi + flash
pio device monitor
```

## ESP32-C5 (chip terbaru)

ESP32-C5 (RISC-V, WiFi 6 dua pita 2,4 dan 5 GHz, BLE 5) baru, jadi pakai ESP-IDF
yang mendukungnya (v5.4 ke atas) atau arduino-esp32 terbaru:

```bash
idf.py set-target esp32c5
idf.py build
idf.py -p /dev/ttyACM0 flash monitor
```

Cek dukungan terkini di dokumentasi Espressif sebelum menargetkan C5; versi core
yang lama tidak mengenalinya.

## Masalah umum

- **Port tidak ada**: kabel charge-only (ganti kabel data), driver belum ada
  (CH340/CP210x untuk papan UART), atau papan belum masuk mode unduh (tahan
  tombol BOOT lalu tekan RST, lepas BOOT).
- **Permission denied di /dev/ttyUSB0**: grup dialout (langkah 0).
- **Boot loop setelah flash**: FlashSize/PSRAM salah, atau papan "no logo" sebenarnya
  4 MB tanpa PSRAM. Cek dengan `esptool.py --port /dev/ttyACM0 flash_id`.
- **Gagal sinkron saat flash**: tahan BOOT saat upload mulai; turunkan baud upload.

## Keamanan dan kehati-hatian

- Flash itu fisik dan menimpa firmware papan. Pastikan port dan papan benar sebelum
  upload; jangan flash papan yang bukan milik Anda.
- Konfirmasikan port ke pengguna bila ada lebih dari satu perangkat serial.
- Jangan menaruh kredensial WiFi atau kunci di dalam kode yang di-commit; baca dari
  berkas konfigurasi yang diabaikan git.
