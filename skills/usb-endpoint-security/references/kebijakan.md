# Kebijakan dan deteksi USB

Rujukan untuk `SKILL.md`. Semua untuk mesin milik organisasi.

## USBGuard (Linux)

Berkas `/etc/usbguard/rules.conf` berisi aturan allowlist. Contoh pola:

```
# Izinkan perangkat yang sudah ada saat kebijakan dibuat (hasil generate-policy)
allow id 1d6b:0002           # hub root
allow id 046d:c52b           # contoh: receiver mouse/keyboard tepercaya

# Tolak keyboard/HID tambahan setelah satu sudah ada: tinjau manual
# (USBGuard tidak menghitung jumlah; terapkan lewat kebijakan + pemantauan)

# Tolak semua yang tidak cocok di atas
block
```

Perintah berguna:

- `usbguard list-devices` melihat status (allow/block) tiap perangkat.
- `usbguard allow-device <id>` / `block-device <id>` untuk keputusan sesaat.
- `usbguard generate-policy` membuat aturan dari perangkat terpasang sekarang.
- Mode `present-controller-policy` dan `insertion-policy` di
  `/etc/usbguard/usbguard-daemon.conf` menentukan sikap terhadap perangkat yang
  sudah ada dan yang baru dicolok (`block` untuk paling ketat).

Untuk fleet: simpan `rules.conf` di manajemen konfigurasi (Ansible, dsb.), jangan
disunting per mesin.

## Windows

- **Device installation restrictions** (Group Policy / Intune): izinkan hanya ID
  perangkat yang disetujui, blokir kelas (mis. jaringan USB) yang tidak dipakai.
- **Microsoft Defender device control** dan **Attack Surface Reduction rules**:
  batasi media yang dapat dieksekusi, blokir autorun.
- Matikan AutoPlay/AutoRun untuk semua drive.
- BitLocker To Go untuk media yang diizinkan.

## macOS

- MDM (profil konfigurasi) untuk membatasi perangkat eksternal dan menonaktifkan
  mount media tak dikenal.
- FileVault untuk enkripsi.

## Sinyal deteksi

| Sinyal | Arti |
|---|---|
| HID/keyboard kedua muncul saat sudah ada satu | kemungkinan rogue HID (BadUSB) |
| Perangkat kelas jaringan USB (CDC-ECM/RNDIS) tak dikenal | kemungkinan rogue adapter untuk MITM |
| Media storage dicolok lalu ada proses baru segera | kemungkinan autorun/berkas berbahaya |
| Perangkat dengan vendor/product acak atau menyamar | perlu ditinjau |

Kirim semua kejadian colok USB (udev/auditd di Linux, event 2003/6416 di Windows)
ke SIEM, dan buat aturan peringatan untuk pola di atas.
