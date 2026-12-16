---
name: journal-csi
description: >
  Write, position, polish, or check a manuscript for Computer Standards & Interfaces (CSI, Elsevier): how accepted CSI
  papers frame novelty (a measured delta against a named standard, protocol, or tool), the evidence bar of recent papers
  (measurement, uncertainty, repetitions, statistics, released artifacts), Guide for Authors limits (abstract, highlights,
  keywords, research data Option C, generative-AI declaration, vitae), section structure, figure and table rules, and a
  style profile measured from 17 CSI papers (2024-2027). Use when targeting CSI, after a desk reject for lack of novelty
  elsewhere, or when the user mentions Computer Standards & Interfaces, CSI, or asks for gaya penulisan jurnal CSI.
  Kata kunci: CSI, Computer Standards & Interfaces, standar, pengukuran, naskah jurnal, Elsevier, elsarticle.
license: GPL-3.0
metadata:
  journal: Computer Standards & Interfaces
  publisher: Elsevier
  checked: "2026-12"
---

# Naskah untuk *Computer Standards & Interfaces*

Panduan menyusun, memposisikan, memoles, dan memeriksa naskah untuk *Computer Standards & Interfaces* (CSI, Elsevier). Sumbernya:

1. *Guide for Authors* CSI versi langsung, dicetak dari ScienceDirect 15 Desember 2026.
2. 17 artikel CSI terbitan 2024–2027 yang dibaca utuh; daftar dan DOI ada di [references/pembanding.md](references/pembanding.md).
3. Profil gaya 17 artikel itu, diukur dengan `scripts/style_profile.py` dari skill `journal-style` (Desember 2026).
4. Pengalaman satu submisi lewat sistem submisi Elsevier yang baru (Desember 2026).

Ketentuan jurnal bisa berubah. Cek ulang *Guide for Authors* versi langsung sebelum naskah dikirim. ScienceDirect sering menolak bot
(HTTP 403); bila begitu, minta pengguna membukanya dan menempelkan bagian yang perlu. Aturan umum yang berlaku di semua jurnal ada
di skill `journal-style`. Untuk berkas pendamping, pakai skill `submission-highlights`, `submission-cover-letter`, dan
`submission-graphical-abstract`.

Semua pola di §2–§5 adalah **pengamatan** pada artikel yang terbit, bukan aturan resmi. Hanya §1 yang berasal dari *Guide for
Authors*. Kalau sebuah pola dipakai untuk mengklaim sesuatu tentang CSI (misalnya di cover letter), cek ulang ke artikelnya.

## 1. Ketentuan wajib (*Guide for Authors*, dicek 15 Des 2026)

| Elemen | Ketentuan | Catatan |
| :--- | :--- | :--- |
| Review | *Single anonymized*; editor menyaring dulu, lalu minimal dua penelaah | Nama dan afiliasi boleh ada di naskah |
| Abstrak | ≤ 250 kata; tujuan, prosedur, temuan beserta signifikansi statistiknya, kesimpulan; berdiri sendiri; tanpa rujukan | Sisakan beberapa kata cadangan; hitungan sistem bisa berbeda |
| *Highlights* | Wajib saat submisi; 3–5 butir, ≤ 85 karakter termasuk spasi; berkas terpisah yang dapat disunting, nama berkas memuat "highlights" | Isinya menangkap hasil baru dan metode baru. Lihat skill `submission-highlights` |
| *Keywords* | 1–7, bahasa Inggris; hindari kata kunci majemuk dengan "and" atau "of" | Singkatan hanya bila baku di bidangnya |
| *Graphical abstract* | Dianjurkan; ≥ 1328 px lebar, sisi terpanjang horizontal, terbaca pada lebar 13 cm; TIFF/EPS/PDF/MS Office; berkas terpisah | Lihat skill `submission-graphical-abstract` |
| Tabel | Teks yang dapat disunting, bukan gambar; semua dikutip; bernomor urut kemunculan; caption ada; catatan di bawah badan tabel; tanpa garis vertikal dan arsiran | |
| Rumus | Teks yang dapat disunting, bukan gambar; bernomor urut | |
| Lampiran | A, B, …; persamaan, tabel, dan gambar bernomor Eq. (A.1), Table A.1, Fig. A.1 | |
| Supplementary | Dikutip di teks; diunggah bersama naskah; caption ringkas per berkas; tampil apa adanya, tidak di-typeset | Setelah submisi hanya bisa ditambah saat revisi |
| Data | **Option C**: deposit di repositori dan tautan saat submisi, atau pernyataan alasan bila tidak bisa | Tautan di form submisi dicetak apa adanya di artikel |
| Pendanaan | Format baku: "*This work was supported by [funder] [grant numbers xxxx, yyyy]*", plus peran sponsor | Tanpa dana: "*This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.*" |
| AI generatif | Bagian baru sebelum daftar pustaka: *Declaration of generative AI and AI-assisted technologies in the manuscript preparation process*. Kalimat: "*During the preparation of this work the author(s) used [NAME OF TOOL/SERVICE] to [REASON]. After using this tool/service, the author(s) reviewed and edited the content as needed and take(s) full responsibility for the content of the published article.*" | Alat dasar (cek ejaan, tata bahasa, rujukan) tidak perlu dinyatakan. Tulis hanya kegunaan yang benar terjadi, misalnya *writing, language editing, text restructuring, clarity*; jangan mengklaim AI menganalisis bila analisisnya oleh penulis |
| Penulis | CRediT; satu penulis korespondensi; deklarasi *competing interests* | |
| *Vitae* | Biografi ≤ 100 kata per penulis dalam format yang dapat disunting (Word) + pas foto sebagai figur terpisah | Tidak ditegaskan harus saat submisi; bila tidak diunggah, siapkan untuk revisi |
| Referensi | Bernomor dalam kurung siku urut kemunculan, dengan DOI; data diberi penanda "[dataset]"; perangkat lunak disitasi sebagai rujukan tersendiri | Cek setiap DOI dengan skill `scientific-references` |
| LaTeX | Templat `elsarticle`; semua sumber yang dapat disunting + PDF | Sistem submisi baru (Des 2026) meminta satu `.zip` sumber + PDF hasil kompilasi |

**Sistem submisi baru (submit.elsevier.com, Desember 2026).** Urutan form: jenis artikel; format naskah (Word atau LaTeX); berkas
wajib (*Manuscript*, *Highlights*, *Cover letter*, deklarasi kepentingan lewat alat atau kotak centang); berkas opsional; judul,
abstrak, dan *keywords* diketik ulang (dipisah titik koma); penulis dengan peran CRediT; pendanaan; 3–5 klasifikasi; tautan data.
Sistem lalu membangun PDF gabungan. Bandingkan teksnya dengan PDF kita sebelum menganggap submisi selesai.

## 2. Rumus kebaruan yang diterima

Kebaruan di CSI adalah **selisih terukur terhadap satu standar, protokol, atau alat incumbent yang disebut namanya**, bukan klaim
posisi. Contoh dari pembanding:

| Artikel | Incumbent bernama | Selisih terukur |
| :--- | :--- | :--- |
| Apicella et al. 2026 (104120) | MLPerf Tiny | Energi +15/+16 %, ketidakpastian dibagi 6 sampai 12 |
| del Rey et al. 2027 (104170) | MLCO2, Green Algorithms | RMSE −97 % / −84 % |
| Ou et al. 2025 (103996) | Mixtral-offloading, PreGate, DeepSpeed | "*Limitation 1–3*" incumbent dipetakan ke kontribusi, lalu persen di abstrak |
| Mbasso et al. 2026 (104167) | AES, ChaCha20, NIST PQC | Metrik baru dan tabel perbandingan untuk standardisasi |

Langkah merumuskan:

1. Pilih **satu** incumbent utama (standar ISO/IEC, protokol benchmark, alat ukur, estimator yang dipakai luas) dan sebut namanya
   di judul atau abstrak.
2. Tulis kekurangannya sebagai butir bernomor yang spesifik dan dapat dicek.
3. Petakan setiap kontribusi ke satu kekurangan itu.
4. Ukur *head-to-head*: cara incumbent dan cara usulan pada data yang sama, dengan ketidakpastian atau CI.
5. Taruh angka selisih itu di abstrak dan *highlights*.

Pola lain dari artikel yang mengkritik standar atau validitas:

- **Bukti celah tiga lapis** (Kuric et al. 2024, 103849): hitungan pelaporan di literatur, tabel audit studi terdahulu, lalu
  eksperimen yang menunjukkan praktik itu mengubah hasil. Karya penulis sendiri boleh masuk daftar terdampak; audit diri terbaca
  sebagai kekuatan.
- **Klausa atau metode ditulis normatif** (Seeba et al. 2024, 103776): tiap langkah punya tujuan, masukan, peran, kriteria
  lulus/gagal, dan keluaran; teks aturan lengkap di lampiran.
- **Celah incumbent ditunjukkan dengan matriks** (RADIANCE+ 104206: alat × kriteria biner; Plevnik et al. 104187), dengan aturan
  penilaian per sel.
- **Ambang bukti bisa rendah bila bingkai celahnya kuat**: ada artikel yang lolos dengan satu kasus tanpa statistik inferensial.

Hindari *novel*, *first*, *to the best of our knowledge*, dan *state of the art* sebagai pemikul klaim di badan naskah. Di 17
pembanding, *novel* muncul 0–6 kali per artikel, dan *first* selalu dipagari. *Highlights* boleh memakai kata seperti *new*,
*novel*, *proposed*, *improve* bila tiap butir didukung angka (lihat skill `submission-highlights`).

## 3. Bobot bukti pembanding

| Dimensi | Batas bawah yang tetap terbit | Batas atas (patokan untuk melampaui) |
| :--- | :--- | :--- |
| Energi atau kinerja diukur langsung | Sebagian tidak mengukur (GPU-hour, estimasi alat sintesis, angka literatur) | Apicella: amperemeter dikarakterisasi (< 2 %) |
| Ketidakpastian | Umumnya tanpa anggaran | Apicella: GUM/NIST TN 1297, tipe A dan B, perambatan |
| Ulangan | Satu repetisi atau nilai tunggal | del Rey, Pulido: 30 per sel |
| Statistik | Tanpa uji | del Rey: ANOVA, GLM, ukuran efek; Shahriar: bootstrap CI dan κ |
| Artefak | "*on request*" | Repositori ber-DOI (Reguero, del Rey, Shahriar, UGAF-ITS) |
| Pra-registrasi | Tidak ada pada 17 pembanding | – |

Target aman untuk naskah pengukuran: diukur langsung, ketidakpastian dinyatakan, ulangan ≥ 5 per sel atau alasannya, uji dengan
ukuran efek atau CI, artefak ber-DOI. Selebihnya menjadi pembeda.

## 4. Struktur dan panjang

- Bab bernomor desimal sampai tingkat tiga; Bab 1 *Introduction*, bab terakhir *Conclusion(s)* berdiri sendiri.
- Umumnya: Introduction → Background/Related work → Method/Proposal → Setup/Validation → Results → Discussion (dengan keterbatasan)
  → Conclusion. Related work hampir selalu di §2; satu pembanding (Pypen, 104000) menaruhnya sesudah hasil.
- Keterbatasan: subbagian Discussion, bab *Threats to validity*, atau *Scope and limitations*. Dua pembanding tanpa keterbatasan
  sama sekali; jangan ditiru.
- Kontribusi: daftar bernomor di akhir Introduction, RQ dengan kotak jawaban, atau RQ yang dipetakan ke bab. Pilih satu.
- Paragraf peta naskah ("*The rest of the paper is organized as follows*") ada di sekitar dua pertiga pembanding. Bila dipakai, nomor
  babnya harus cocok; satu pembanding terbit dengan peta yang salah.
- Panjang teks utama 5.662–27.013 kata (median 12.241). Referensi 26–243 (median ±48). Tabel 5–37, gambar 4–26.
- Blok akhir selalu memuat CRediT, *Declaration of competing interest*, dan *Data availability*; urutannya bervariasi. Deklarasi AI
  generatif ada di 3 dari 17 dan wajib bila alat AI dipakai.

## 5. Gaya selingkung, gambar, dan tabel

**Yang dibuat penerbit, tidak perlu ditiru di naskah:** font dan dua kolom, "**Table 3**" di baris sendiri, tabel tiga garis, gaya
daftar pustaka. Di sumber `elsarticle` cukup: caption tabel di atas `tabular`, caption gambar di bawah `\includegraphics`, `booktabs`,
tanpa `|` di spesifikasi kolom.

**Seragam di 17 pembanding:**

- Abstrak satu paragraf tanpa sitasi, kala kini untuk apa yang dilakukan naskah. Urutan: konteks → celah ("*However…*") → usulan →
  hasil → implikasi.
- *Keywords* 4–9 (paling sering 6), huruf kecil kecuali kata pertama dan nama diri.
- Tanpa kontraksi.
- Di teks selalu "Fig. N", **tidak pernah "Figure N"**, dan "Table N". Tulis `Fig.~\ref{}` sejak sumber.
- Sitasi bernomor "[n]", gabungan "[9,13,19]", rentang "[17–19]"; nama penulis bila jadi subjek: "del Rey et al. [12] show…".
- Caption tabel frasa nomina diakhiri titik; caption gambar diakhiri titik. Satuan di kepala kolom dan label sumbu dalam kurung:
  "Energy (J)".
- Persamaan diikuti "*where*" yang mendefinisikan setiap simbol.
- Ejaan: 13 dari 17 dominan Amerika; Inggris Britania juga terbit. Yang dinilai konsistensinya.

**Bervariasi (pilih satu dan konsisten):** persona *we* aktif atau pasif penuh; cetak tebal nilai terbaik (jelaskan di caption);
ketidakpastian sebagai kolom terpisah, "M (SD)", atau CI dalam kurung siku.

**Gambar (153 gambar dari 17 artikel).** Median 8 gambar per artikel. 46 % berupa diagram atau tangkapan layar tanpa data, hanya
15 % yang menampilkan ketidakpastian atau sebaran. Untuk naskah pengukuran, gambar hasil utama sebaiknya menampilkan ketidakpastian
dan setiap seed, vektor, palet aman buta warna, teks ≥ 7 pt pada lebar kolom akhir (satu kolom 90 mm, dua kolom 190 mm). Caption
artikel energi dan metrologi panjang dan menjelaskan panel, singkatan, satuan, dan arti *error bar*; klaim tetap di teks. Rincian
teknis: skill `scientific-figures`.

**Cacat yang lolos ke versi terbit (jangan ditiru):** rujukan ke lampiran yang tidak ada; peta bab salah; "Tabel 5" dan "The Table 4
compares"; "*significantly*" tanpa uji; dua gambar identik dengan caption berbeda; sumbu batang terpotong; teks salah eja khas
generator gambar AI; kosakata promosi (*delve*, *comprehensive*, *novel*).

## 6. Profil gaya terukur

Diukur dari teks utama 17 pembanding dengan `scripts/style_profile.py` di skill `journal-style`. Bandingkan naskah dengan skrip yang
sama, bukan dengan angka mutlak.

| Ukuran | Rentang (kuartil 1–3) | Median | Aturan |
| :--- | :--- | :--- | :--- |
| Panjang kalimat rata-rata | 19,7–35,6 (23,0–29,8) | 23,8 kata | Target 22–26; di atas 28 terasa berat |
| Kalimat > 35 kata | 7,9–42,2 % (12,9–23,1) | 15,9 % | Jangan di atas 25 % |
| *we* per 1000 kata | 0–10,9 (1,3–6,2) | 4,1 | Pilih aktif atau pasif, jangan dicampur dalam satu bagian |
| Kalimat pasif | 13,9–45,4 % (20,5–32,0) | 24,9 % | Wajar di Methods |
| *Hedging* per 1000 kata | 1,1–5,8 (1,5–3,9) | 2,3 | Di Discussion dan keterbatasan, bukan Results |
| Titik koma per 1000 kata | 0,2–25,6 (0,8–2,9) | 1,4 | 12 dari 17 di bawah 2 |
| Titik dua per 1000 kata | 3,0–14,7 (4,0–8,9) | 5,9 | Untuk daftar dan definisi |
| Kurung per 1000 kata | 6,2–29,7 (13,2–21,5) | 15,8 | |
| Kalimat diawali transisi | 0,3–15,2 % (3,3–10,5) | 7,4 % | Variasikan |
| Kalimat diawali *This/These* | 3,0–17,1 % (6,2–10,4) | 7,9 % | *This* diikuti nomina |

Transisi paling sering di pembanding: *However* (14 dari 17), *For example* (10), *Therefore* (9), *In contrast* (9), *Finally* (7).

## 7. Daftar periksa sebelum kirim

- [ ] *Guide for Authors* versi langsung dicek ulang.
- [ ] Incumbent bernama muncul di judul atau abstrak; tiap kontribusi dipetakan ke satu kekurangannya.
- [ ] Selisih *head-to-head* dengan ketidakpastian ada di abstrak dan *highlights*.
- [ ] *novel/first/to the best of our knowledge* tidak memikul klaim di badan naskah.
- [ ] Pembanding CSI terdekat disitasi dan pembedanya ditulis.
- [ ] Generalisasi dibatasi ke kondisi yang diuji (perangkat keras, model, tugas).
- [ ] Abstrak ≤ 250 kata; *keywords* ≤ 7 tanpa "and"/"of"; *highlights* 3–5 butir ≤ 85 karakter.
- [ ] "Fig.~\ref" di seluruh teks; caption diakhiri titik; satuan dalam kurung; satu ejaan; tanpa kontraksi.
- [ ] Tabel dapat disunting, dikutip berurutan, catatan di bawah badan tabel, tanpa garis vertikal.
- [ ] Blok akhir lengkap: CRediT, *competing interest*, *funding* format baku, *data availability*, deklarasi AI generatif.
- [ ] Data di repositori dengan tautan (Option C). Bila DOI baru aktif setelah terbit, beri tautan khusus penelaah di naskah dan isi
      form data dengan DOI, karena tautan di form dicetak apa adanya.
- [ ] Setiap angka di abstrak, *highlights*, Pendahuluan, dan Kesimpulan dihitung ulang dari berkas hasil.
- [ ] Untuk LaTeX: zip sumber diuji kompilasi dari folder kosong dan teksnya sama dengan PDF yang diunggah.
- [ ] *Vitae* dan pas foto siap (unggah saat submisi atau paling lambat saat revisi).
