# Audit dan pengerasan Bluetooth

Rujukan untuk `SKILL.md`. Semua untuk perangkat milik organisasi.

## Membaca konfigurasi dengan bluetoothctl

```
bluetoothctl
  info <MAC>
```

Yang dibaca dari `info`:

- **Class**: jenis perangkat (keyboard, audio, dsb.).
- **Paired/Bonded/Trusted**: status hubungan. Hapus yang tidak dikenal
  (`remove <MAC>`).
- **UUIDs**: layanan yang diiklankan (SDP). Layanan yang tidak dipakai sebaiknya
  dimatikan di perangkat.

Status adapter dan mode:

```
bluetoothctl show        # Discoverable, Pairable, versi
bluetoothctl discoverable off
bluetoothctl pairable off
```

## Tingkat keamanan pairing

| Mode | Keterangan | Sikap |
|---|---|---|
| Legacy pairing (BT < 2.1) | PIN lemah | Pensiunkan |
| Just Works (SSP tanpa MITM) | Tanpa verifikasi, rawan MITM | Hindari untuk data sensitif |
| Passkey / Numeric Comparison (SSP + MITM) | Ada verifikasi | Disarankan |
| Secure Connections (BT 4.2+) | Kripto kuat (P-256) | Target pengerasan |

Untuk BLE, utamakan LE Secure Connections dan alamat acak (privacy) agar tidak
mudah dilacak.

## Kerentanan yang diketahui

Catat versi dan firmware tiap perangkat, lalu cek ke advisory vendor dan basis
data CVE. Keluarga kerentanan historis (mis. BlueBorne) memengaruhi stack yang
belum ditambal. Perangkat yang tidak lagi mendapat pembaruan firmware sebaiknya
dipensiunkan dari pemakaian sensitif.

## Pemantauan (terima)

- `btmon` merekam lalu lintas HCI untuk diperiksa (btsnoop, bisa dibuka di
  Wireshark).
- Ubertooth One dan dongle nRF dapat memantau iklan BLE (mode terima) untuk
  menemukan perangkat baru di sekitar.
- Kismet mendukung sumber Bluetooth/BLE untuk survei dan garis dasar.

Semua di sini mode terima dan audit. Jangan memancarkan serangan atau menyadap
komunikasi pihak lain.

## Pengerasan ringkas

1. Matikan Bluetooth bila tidak dipakai; non-discoverable saat dipakai.
2. Secure Connections + MITM; buang legacy dan Just Works untuk data sensitif.
3. Perbarui firmware; pensiunkan perangkat tanpa dukungan.
4. Hapus perangkat paired yang tidak dikenal; jaga daftar perangkat resmi.
5. BLE: alamat acak aktif.
