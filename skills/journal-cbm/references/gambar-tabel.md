# Gambar dan tabel untuk CBM

## Ketentuan artwork Elsevier

Dicek 25 November 2026 di halaman *Artwork and media instructions* elsevier.com (subhalaman *Sizing*, *Formats*, *Overview*, *Types*).

| Elemen | Ketentuan Elsevier | Praktik yang dianjurkan |
| :--- | :--- | :--- |
| Lebar akhir | 90 mm (satu kolom), 140 mm (1,5 kolom), 190 mm (dua kolom); minimal 30 mm | Rancang tepat pada salah satu lebar itu agar ukuran huruf di berkas sama dengan ukuran cetak |
| Ukuran huruf | ≥ 7 pt pada ukuran akhir; subskrip/superskrip ≥ 6 pt; area berarsir bisa butuh ~10 pt | Semua teks, termasuk anotasi, label sumbu, legenda, dan angka di panel |
| Jenis huruf | Arial/Helvetica, Times, Courier, Symbol; lainnya bisa diganti penerbit | Liberation Sans (metrik sama dengan Arial), tertanam TrueType (matplotlib `pdf.fonttype = 42`); cek `pdffonts` |
| Format | EPS atau PDF untuk vektor; TIFF/JPEG untuk bitmap; Office juga diterima | PDF vektor untuk naskah, PNG 300 dpi untuk pratinjau |
| Resolusi bitmap | Foto 300 dpi, kombinasi 500 dpi, *line art* 1000 dpi | Hanya bagian raster (peta panas, sinyal) yang dirasterkan (`rasterized=True`) di dalam PDF vektor |
| Garis | 0,1–1,5 pt | Garis data 0,6–1,2 pt, garis bantu 0,3–0,5 pt |
| Warna | RGB; palet aman buta warna, kontras cukup, magenta menggantikan merah pada merah-hijau, simulasikan buta warna | Identitas seri juga dibawa label langsung, bentuk penanda, atau pola, tidak hanya warna |
| Penomoran | Urut kemunculan di teks | Di LaTeX urutan diperiksa lewat `\ref` |
| Manipulasi citra | Tidak ada fitur ditambah, dihapus, dipindah, atau dikaburkan | Gambar data dibangun skrip, tidak disunting tangan |

## Pola enam pembanding

Diukur 25 November 2026 dari PDF terbit (`pdftotext -bbox-layout`, `pdfimages -list`, dan pemeriksaan visual).

| Ukuran | Borra24 | Tohka21 | Leinonen24 | DelPup25 | Sonmez26 | Rangaiah26 |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: |
| Gambar / tabel | 8 / 6 | 5 / 5 | 5 / 5 | 7 / 4 | 13 / 13 | 8 / 7 |
| Gambar selebar halaman / satu kolom / di antaranya | 8 / 0 / 0 | 2 / 3 / 0 | 1 / 2 / 2 | 7 / 0 / 0 | 12 / 1 / 0 | 0 / 8 / 0 |

- **Lebar.** Hasil utama dan skema alur selebar halaman (≈ 183 mm di PDF terbit). Satu kolom (≈ 89 mm) untuk satu plot sederhana.
  Paper pendek (8 halaman) bisa satu kolom semua.
- **Raster** di PDF terbit selalu 300 ppi. Kirim vektor bila bisa.
- **Huruf.** Caption dicetak sekitar 7 pt; teks di gambar setara atau lebih besar (≈ 9–11 pt), tidak lebih kecil.
- **Panel** berlabel kiri atas, "(a)" atau "(A)"; satu bentuk per naskah, sama dengan caption.
- **Isi** yang paling sering: diagram batang/kotak per model dengan ukuran sebaran disebut di caption (SD, SEM, IQR, CI 95%); skema alur
  sebagai Gambar 1; matriks kebingungan; kurva ROC/PR.
- **Legenda** di area kosong plot atau di atasnya, tanpa bingkai tebal. Warna seri sama di semua gambar satu naskah.
- **Anotasi angka** hemat, hanya angka kunci.

**Caption** (61 caption pembanding, dicek 18 November 2026): kalimat pertama judul pendek (frasa nomina, diakhiri titik), lalu penjelas:
isi tiap elemen, n, satuan, uji dan koreksinya, rujukan Supplementary. Panel "(a)" atau "Left: … Right: …". Kunci singkatan berformat
sama di semua caption ("D: design and acquisition; …"). Singkatan yang hanya muncul sekali ditulis lengkap. Kode eksperimen internal
tidak dipakai. Panjang: gambar 3–192 kata, tabel 5–93 kata.

## Tabel

- **Caption.** "**Table N**" di satu baris, caption di bawahnya, *di atas* tabel. Di LaTeX `\caption` sebelum `tabular` untuk tabel, sesudah
  `\includegraphics` untuk gambar.
- **Garis.** Hanya horizontal: atas, di bawah kepala kolom, bawah (`booktabs`: `\toprule`, `\midrule`, `\bottomrule`; kepala bertingkat
  `\cmidrule`). Kelompok baris dipisah garis tipis atau jarak.
- **Satuan dan statistik** di kepala kolom: "*Accuracy (%)*", "*F1 (mean ± SD)*", "*Balanced accuracy median [25th–75th]*".
- **Kolom pertama** rata kiri; nama kelompok ditulis sekali di baris pertama kelompoknya. Desimal seragam dalam satu kolom.
- **Penanda.** Nilai terbaik tebal; penanda lain (★, —) dijelaskan di caption.
- **Ukuran.** Kebanyakan satu kolom; > 5–6 kolom data selebar halaman; tabel per subjek ke Supplementary.
- Caption tabel 4–109 kata: judul pendek, arti kolom, n, uji, penanda. Catatan dan singkatan di caption, bukan catatan kaki.

## Aturan kerja

1. Setiap gambar dibangun satu skrip yang membaca berkas hasil (JSON/CSV), bukan angka ketikan; skrip yang sama menulis PDF dan PNG.
2. Satu sumbu y per panel. Garis nol atau peluang digambar bila relevan.
3. Setiap gambar data disertai angkanya: di gambar, caption, atau tabel Supplementary.
4. Perbandingan berpasangan: tampilkan pasangan per unit (titik per partisipan yang dihubungkan, atau selisih per unit).
5. Jalankan generator dengan interpreter yang sama dengan yang membuat berkas ter-commit: versi matplotlib berbeda menghasilkan PNG berbeda.
6. Render halaman naskah dan lihat langsung: tabrakan label, teks terpotong, legenda menutupi data.
7. Tabel hasil dibangun skrip dan disisipkan dengan `\input`. Satu tabel menjawab satu pertanyaan; urutan baris disebut di caption.
8. Tabel boleh `\footnotesize`, tetapi tanpa `\resizebox` (teks yang diskalakan tidak seragam).
