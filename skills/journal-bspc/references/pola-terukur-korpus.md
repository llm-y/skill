# Pola terukur korpus BSPC per bagian naskah (dihitung 23 Des 2026)

Diukur pada 15 artikel EEG BSPC vol 131–133 (2027) yang PDF-nya dibaca penuh, 40 judul *motor imagery* BSPC sejak Jun 2025
(Crossref, ISSN 1746-8094), dan highlights 10 artikel yang disalin dari halaman ScienceDirect (highlights tidak tercetak di
PDF). Angka di bawah adalah hitungan, bukan pendapat; pakai untuk audit per bagian, berurutan seperti di naskah.

## 1. Judul

- Dua pola: `Nama: A …` (sekitar seperempat judul MI, mis. pola `XNet: A novel hybrid EEG motor imagery decoding network`) dan
  `Mekanisme untuk kondisi tugas` tanpa nama (pola artikel acuan Riemannian). Median 12,5 kata; batas wajar 17.
- Setelah titik dua dipakai **huruf kapital** (`XNet: A …`); huruf kecil jarang.
- Nama metode boleh di judul bila didefinisikan di abstrak dan teks; hindari "novel", "efficient", "robust" kosong.

## 2. Abstrak

Satu paragraf tanpa label (abstrak berlabel Background/Methods/Results jarang). Enam gerakan, persis seperti artikel acuan:
(1) masalah sinyal, (2) "We propose/introduce" + mekanisme, (3) apa yang terjadi saat kalibrasi vs inferensi, (4) protokol +
jumlah dataset **dan subjek** + angka, (5) bukti pendukung (ablasi, *few-shot*) dan satu klausa batas, (6) implikasi. Abstrak
yang berbingkai "studi perbandingan" tanpa gerakan 2–3 tidak cocok untuk naskah yang memperkenalkan metode.

## 3. Kata kunci

4–7 (satu artikel 13, di atas batas GfA). Huruf kapital hanya di awal ("Motor imagery", "Brain–computer interface").
Istilah yang muncul berulang di MI: "Motor imagery EEG", "Riemannian geometry", "Common spatial pattern", "Covariance
augmentation", "Cross-session transfer", "Domain adaptation". Gabungkan "Motor imagery" + "EEG" bila slot kurang; ganti kata
umum ("Calibration") dengan frasa spesifik ("Small calibration set").

## 4. Highlights (45 butir, 10 artikel)

- **Semua butir diakhiri titik**; kalimat utuh tanpa "we"; median 80 karakter (60–121; 14 butir melebihi batas GfA 85, jadi
  batas tetap diikuti).
- Pola artikel acuan (5 butir): sasaran/masalah → mekanisme → hasil dengan **jumlah benchmark dan subjek** → hasil saat data
  sedikit → biaya kalibrasi vs inferensi. Pola lain: nama metode di butir pertama, satu atau dua angka kunci per butir, satu
  butir batas atau pekerjaan lanjutan.

## 5. Graphical abstract (tiga contoh)

Tiga gaya: (a) diagram alir lengkap dari akuisisi sampai metrik, (b) diagram arsitektur saja, (c) **tiga panel berlabel**:
A. Background (tantangan + motivasi, dengan ilustrasi), B. Method (langkah bernomor), C. Main results (dua–tiga grafik, masing-
masing berjudul temuan tebal). Pola (c) paling cocok untuk naskah metode + perbandingan. Warna tahap kalibrasi vs uji sama
dengan Fig. 1; lebar ≥ 1328 px; semua teks terbaca pada lebar cetak 13 cm (desain huruf ≥ 9–10 pt pada kanvas ±13 in).

## 6. Pengantar

- Panjang median ±1100 kata (±510–1840); median 16 sitasi (7–41); "we/our" dipakai 9 dari 15.
- Daftar kontribusi bernomor atau berbutir (pola dominan; prosa "First, … Second, …" hanya 1 dari 15). Pembuka paling umum:
  "The main contributions of this study are as follows:" / "Our main contributions are summarized as follows:"; "The
  contributions are:" ada tetapi paling ringkas. **Tiap butir kalimat utuh** berhuruf kapital dan bertitik ("We introduce …",
  "An ablation shows …").
- Daftar pertanyaan riset (i)–(iv) hanya 2 dari 15 dan tidak pernah bersama daftar kontribusi.
- Paragraf susunan bab ("The remainder of this paper is organized …") 7 dari 15.
- Untuk naskah metode: masalah sinyal → keterbatasan keluarga metode → celah → "We introduce …" + pembagian kalibrasi/uji.

## 7. Related work

8 dari 15 punya bab tersendiri (sisanya dilebur ke pengantar); 600–1200 kata (artikel acuan pendek); sebagian, termasuk artikel acuan, memakai
subbab `2.x` per keluarga metode; tiap kelompok ditutup kalimat pembeda ("In contrast, …", "Unlike …"); beberapa memakai tabel
pembanding. Studi lain disebut sebagai pelajaran, bukan bingkai "studi tanpa metode baru".

## 8. Metode

- **Rumus ada di semua artikel**, median ±13 (4–33); notasi formal (∈ ℝ^{C×T}) 13 dari 15; **Algorithm 1** 7 dari 15.
- Urutan: formulasi masalah dan notasi → komponen metode (rumus + "where …") → algoritma → baru dataset/protokol/pembanding.
- Naskah yang memperkenalkan metode tanpa satu rumus pun akan diminta deskripsi formal oleh reviewer.
- Rumus diturunkan dari kode yang benar-benar dijalankan (konstanta, kasus awal, batas jendela), bukan versi buku teks.

## 9. Hasil

- Subbab lazim: perbandingan utama, *few-shot*/kurva, ablasi, **interpretabilitas terpisah dari ablasi**, biaya komputasi.
- κ di teks utama 6 dari 15; *confusion matrix* 9 dari 15; t-SNE 3 dari 15; uji statistik bernama 11 dari 15.
- GfA: jangan duplikasi isi tabel di teks; paragraf hasil memuat klaim + rentang + rujukan tabel, bukan daftar nilai per dataset.
- Hasil murni fakta; tafsiran ke Diskusi.

## 10. Diskusi, kesimpulan

- Diskusi terpisah 10 dari 15, 900–2300 kata, 3–13 sitasi; subbab umum "Comparison with the state of the art/prior work";
  keterbatasan 7 dari 10; *future work* 5 dari 10 (dan 7 dari 12 kesimpulan).
- Bila metode di bawah angka terbitan pada *split* yang sama, tulis terang dan jelaskan beda resep/seleksi model (lihat
  `korpus-bspc.md` §F); jangan mengulang angka Hasil.
- Kesimpulan satu paragraf 160–250 kata, dibuka "This study introduced/proposed …", memuat angka kunci (artikel acuan ±14
  angka), tanpa klaim baru, ditutup arah lanjutan singkat.

## 11. Akronim, tanda, dan tata letak (temuan audit naskah)

- Akronim didefinisikan pada kemunculan pertama secara terpisah di abstrak, teks utama, **Supplementary yang berdiri sendiri**,
  dan graphical abstract; kepanjangan di caption Fig. 1 tidak menggantikan definisi di teks.
- Tanda panah (→) di korpus muncul terutama di tabel, deskripsi arsitektur, dan singkatan dalam kurung; di prosa lebih
  lazim kata ("trained on session 1, tested on session 2"). Bila dipakai untuk daftar *split*, definisikan sekali
  ("A → B: calibration on A, test on B").
- Tabel tidak boleh melewati margin: `\footnotesize`, `\tabcolsep` 1,6–4 pt, kolom pertama `p{…}` yang membungkus, sel
  "nilai (rincian)" dua baris (`makecell`), tabel lebar `sidewaystable`; baris teks panjang (nama dataset bergaris bawah, URL)
  dengan `microtype`, `xurl`, `\emergencystretch`. Target: nol *Overfull \hbox* di log naskah dan Supplementary.
- Judul rujukan: lindungi huruf besar di `.bib` (`{EEG}`, `{EEGNet}`, `{Riemannian}`); `elsarticle-num` mencetak DOI dan URL
  sekaligus, jadi buang `url` bila `doi` ada.
- Paket sumber LaTeX untuk unggahan: buang komentar `%` (catatan internal, path, keputusan) dan makro draf; uji kompilasi zip di
  folder kosong.

## 12. Cover letter

Paragraf kecocokan *scope* memakai bahasa aims & scope BSPC (non-stasioneritas, metode adaptif, personalisasi, BCI/
neuroteknologi, kegunaan untuk keputusan/kontrol), bukan "the manuscript evaluates …"; kontribusi sama dengan pengantar;
naskah pendamping yang belum dikirim tidak wajib disebut.

## 13. Supplementary material (temuan audit naskah, 23 Des 2026)

- **Isi yang dipindah** (pola korpus): uji berpasangan lengkap per pembanding, nilai di balik kurva/figur, tabel per subjek,
  pilihan implementasi yang tidak disebut artikel acuan, resep latih baseline, protokol tambahan, κ, dan CSV per subjek.
  Klaim utama tidak boleh **hanya** bergantung pada Supplementary.
- **Penomoran dan rujukan:** label tetap S1, S2, … (Section/Table/Figure) atau huruf A–L (artikel acuan merujuk
  "Supplementary Section A–L" 23 kali); setiap bagian dirujuk dari teks utama berurutan. Di LaTeX, `xr-hyper` dengan
  `\externaldocument[S-]{supplementary}` di naskah dan `\externaldocument{manuscript}` di Supplementary; kompilasi
  Supplementary dulu.
- **Berdiri sendiri:** judul = judul naskah ("Supplementary material for …"), kalimat pembuka yang mendefinisikan nama
  metode dan menyatakan bahwa label tanpa S merujuk teks utama, **daftar singkatan** (Supplementary dibaca terpisah dari
  naskah, jadi akronim teks utama tidak dianggap terdefinisi), dan **daftar pustaka sendiri** bergaya sama dengan naskah
  (`elsarticle-num`, nomor [1]…; DOI dicek), bukan rujukan ditulis lengkap di dalam kalimat.
- **Nama seragam di tiga tempat:** nama metode, baseline dan dataset harus sama di tabel naskah, tabel Supplementary dan
  CSV. Buang akhiran sisa versi naskah lain (mis. penanda mode yang tidak ada di naskah ini); baseline yang namanya sama
  tetapi konfigurasinya beda di protokol lain diberi pembeda (mis. "TS+LR (8–32 Hz)"). Setelah mengganti nama, cek ulang
  bahwa angka dan jumlah baris tidak berubah (penggantian nama bisa menggabungkan dua metode internal menjadi satu).
- **CSV per subjek:** kolom eksplisit (protokol, k, dataset dengan **nama seperti di naskah**, kelas MOABB/sumber data,
  metode, alignment, subjek, akurasi), satu baris per subjek per sel tabel, tanpa nama internal proyek; dijelaskan dalam
  satu paragraf di Supplementary.
- **Tata letak:** tabel panjang `longtable` dengan `\footnotesize`, halaman landscape boleh; nol *Overfull \hbox*;
  Supplementary diunggah sebagai PDF (tidak di-*typeset* penerbit), jadi rapikan sendiri.
