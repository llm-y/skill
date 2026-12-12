# Pra-registrasi: <kode eksperimen> (<tanggal>)

**Pertanyaan.** Apakah <perubahan> menaikkan <ukuran> pada <populasi tugas>?

**Hipotesis.** <baru> > <lama> pada ukuran utama. Dua sisi, α = 0,05.

**Lengan.**
| Lengan | Versi/commit | Beda |
| :--- | :--- | :--- |
| lama | | (dasar) |
| baru | | <satu perubahan> |

**Unit dan putaran.** <N> unit × <R> putaran, dijalankan bergantian lama/baru. Daftar unit dibekukan di <berkas>.

**Lingkungan.** Model <nama, versi>, context <n>, suhu <t>, perangkat <...>, jaringan <...>.

**Ukuran utama.** <kriteria benar yang dinilai mesin>. Penilai divalidasi: gagal pada <contoh salah>, lulus pada <solusi benar>.

**Ukuran sekunder.** <waktu, token, energi, panggilan alat, ...>

**Uji.** McNemar eksak (satu putaran) atau sign-flip per unit (beberapa putaran); Holm atas <daftar perbandingan>.
`python3 -I scripts/paired.py hasil.csv --base lama`

**Aturan pengecualian.** Percobaan gagal karena lingkungan (<429, server mati, ...>) diulang untuk kedua lengan; dicatat.

**Keputusan.**
- signifikan dan biaya wajar -> <jadi bawaan>;
- tidak signifikan, tidak merugikan -> <opsional / dipertahankan tanpa klaim>;
- merugikan -> <dibuang>.
