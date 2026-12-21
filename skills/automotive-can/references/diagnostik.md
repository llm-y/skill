# Diagnostik CAN (baca) dan pengerasan

Rujukan untuk `SKILL.md`. Hanya kendaraan sendiri/test bench, diam dan aman, dan
hanya layanan baca.

## SocketCAN cepat

```bash
# SLCAN (CANable/USBtin), 500 kbps
sudo slcand -o -s6 /dev/ttyACM0 can0 && sudo ip link set up can0
candump can0            # lihat lalu lintas
cansniffer -c can0      # mana ID yang berubah
candump -l can0         # rekam (candump-...log) untuk analisis
```

Laju lazim: 500 kbps (`-s6`) untuk powertrain/OBD-II, 250 kbps (`-s5`) untuk
sebagian body/chassis. Salah laju membuat frame tak terbaca (bukan merusak).

## OBD-II (baca, standar)

Mode 01 memberi data langsung (PID standar):

- 0x0C RPM, 0x0D kecepatan, 0x05 suhu pendingin, 0x11 posisi throttle, dll.
- Mode 03 membaca DTC (kode kerusakan) yang tersimpan.

Pustaka: `python-OBD` (lewat ELM327) atau kirim permintaan OBD-II lewat
`cansend`-nya can-utils **hanya untuk query baca standar** ke ID 0x7DF
(functional) dan membaca balasan di 0x7E8. Jangan menyusun frame ke ID lain.

## UDS (baca saja)

Layanan baca yang aman dipahami:

| Layanan | Kode | Guna |
|---|---|---|
| ReadDataByIdentifier | 0x22 | baca nilai menurut identifier |
| ReadDTCInformation | 0x19 | baca kode kerusakan dan status |
| TesterPresent | 0x3E | jaga sesi (tanpa efek) |

Pustaka `udsoncan` (python) bisa dibatasi ke layanan baca. **Jangan** memakai
WriteDataByIdentifier (0x2E), RoutineControl (0x31), ECUReset (0x11),
InputOutputControl (0x2F), atau SecurityAccess (0x27) untuk mengubah keadaan:
semuanya bisa mengganggu modul atau keselamatan.

## Memahami topologi

Dari rekaman candump, kelompokkan ID menurut modul dan laju. Peta ini menunjukkan
ECU mana yang bicara di bus yang terjangkau dari port OBD-II, yaitu seberapa jauh
sebuah dongle aftermarket bisa menjangkau sistem penting.

## Pengerasan

- Gateway yang menyaring pesan antar domain (jangan biarkan OBD-II menjangkau bus
  keselamatan tanpa saringan).
- UDS SecurityAccess yang kuat; batasi atau kunci layanan tulis di produksi.
- Cabut dongle OBD-II aftermarket yang menganggur; pakai yang tepercaya saja.
- Pisahkan infotainment/telematika dari bus kritis.
- CAN intrusion detection: pantau anomali ID, laju, dan frame yang tak lazim.
- Rujukan standar: ISO/SAE 21434 (rekayasa keamanan siber kendaraan), UNECE R155.
