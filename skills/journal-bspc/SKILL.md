---
name: journal-bspc
description: >
  Prepare, audit, and strengthen an EEG decoding manuscript (especially motor imagery / BCI) for Biomedical Signal Processing and Control (BSPC, Elsevier) so it at least matches recently published BSPC papers: novelty position against a measured BSPC corpus, experiment standards (evaluation protocol, leakage, baselines, statistics, complexity, interpretability), comparator numbers per dataset and protocol (BCI IV-2a, IV-2b, OpenBMI, PhysioNet) with protocol flags, Guide for Authors limits and house style (abstract, highlights, keywords, equations, figures, tables, declarations), extending a conference paper into a BSPC article, and a mechanical checker script. Use when writing or revising an EEG manuscript for BSPC, asking whether results are strong enough for BSPC, or preparing a BSPC submission. Kata kunci: BSPC, Biomedical Signal Processing and Control, EEG, motor imagery, BCI, LOSO, naskah jurnal, perluasan paper konferensi.
license: GPL-3.0
metadata:
  journal: Biomedical Signal Processing and Control
  publisher: Elsevier
  checked: "2026-12"
  version: "1.5.1"
---

# journal-bspc — Naskah EEG decoding yang lolos BSPC dan melampaui korpusnya

Skill ini dibangun dari pembacaan penuh 16 artikel EEG yang terbit di BSPC vol 131–133
(2027), Guide for Authors BSPC (diambil 13 Des 2026), dan pemetaan 46 judul motor imagery
(MI) di BSPC 2025–2027. Ia bukan pengganti skill `journal-style` / `manuscript-journal`; ia **lapisan
khusus venue**: apa yang BSPC terima, di mana standar korpusnya, dan di mana korpus itu
lemah sehingga naskah baru bisa lebih kuat.

**Bahasa kerja** mengikuti user (default Indonesia). **Bahasa naskah** Inggris; pilih
satu ejaan (Amerika atau Britania) dan konsisten — BSPC menerima keduanya, tidak campuran.

## Rujukan (baca sesuai kebutuhan, jangan sekaligus)

| File | Isi | Baca saat |
|---|---|---|
| `references/scope-dan-posisi.md` | Aims & scope BSPC, peta 46 judul MI, pola kebaruan yang jenuh vs yang masih segar, uji out-of-scope | Langkah 1 |
| `references/korpus-bspc.md` | Ringkasan korpus: protokol, angka utama, baseline, statistik, kelemahan; **tabel batas angka per dataset**; §F pembanding IV-2a terverifikasi (angka 86–88% tanpa validasi terpisah); §G IV-2b/OpenBMI/PhysioNet bertanda protokol, angka antarpipeline tidak sebanding | Langkah 1 & 3 |
| `references/standar-eksperimen.md` | Bar minimum "melampaui korpus": protokol, leakage, baseline, statistik, ablasi, kompleksitas, interpretabilitas | Langkah 3 |
| `references/gaya-selingkung.md` | Aturan Guide for Authors + konvensi de facto (dihitung pada 16 artikel): template LaTeX/Word, struktur, abstrak, highlights, keywords, **sitasi & rujukan silang** (Fig./Table/Eq./Section), **rumus**, **figur (standar visual + caption)**, **tabel (caption, isi, catatan)**, gaya bahasa + bank frasa, deklarasi | Langkah 4–5 |
| `references/pola-terukur-korpus.md` | **Pola terukur per bagian naskah** (dihitung 23 Des 2026 pada 15 artikel, 40 judul MI, 45 highlight): judul, abstrak enam gerakan, kata kunci, highlights, graphical abstract tiga panel, pengantar dan kontribusi, related work, rumus/Algorithm di Metode, Hasil, Diskusi/kesimpulan, akronim, panah, tabel di dalam margin, paket sumber, cover letter, **Supplementary** (berdiri sendiri: singkatan, pustaka sendiri, nama seragam, CSV per subjek) | Langkah 4–6 (audit per bagian) |
| `references/paket-submisi.md` | Daftar berkas unggahan, cover letter, Supplementary (apa yang dipindah), pernyataan siap pakai, SSRN/co-submission, jalur pasca-keputusan | Langkah 6 |
| `references/perluasan-konferensi.md` | Aturan prior publication BSPC, cara memperluas paper konferensi IEEE dengan aman, cover letter | Langkah 2 |
| `scripts/cek_bspc.py` | Pemeriksa mekanis naskah (.tex/.md/.txt/.docx) terhadap batas BSPC | Langkah 6 |

## Langkah 0 — Input

Minta (daftar bernomor biasa):
1. Naskah jurnal saat ini (.tex/.docx/.md) — atau outline bila belum ada.
2. Paper konferensi asal (PDF) bila naskah adalah perluasan — **wajib** bila ada.
3. Ringkasan metode baru + tabel hasil mentah (per subjek bila ada) + protokol evaluasi.
4. Dataset dan baseline yang sudah dijalankan; apakah kode akan dirilis.

**Mode kerja** (tentukan di awal, sebutkan ke user):

| Kondisi | Mode |
|---|---|
| Naskah ada + hasil (per subjek) ada | **Audit** |
| Naskah ada, hasil per subjek belum ada | **Audit** untuk teks & desain; butir yang butuh hasil (uji, CI, posisi vs korpus) ditulis sebagai rencana |
| Naskah belum ada / hanya outline | **Perencana** |

Aturan gerbang di mode Audit — temuan *Fatal* **tidak** menghentikan pemeriksaan fatal
lainnya:
1. Selalu jalankan Langkah 1, 2 (bila ada paper konferensi), butir **[F]** Langkah 3, dan
   skrip Langkah 6. Laporkan **semua** temuan Fatal dari langkah-langkah itu sekaligus.
2. Bila ada Fatal, **lewati** penyisiran gaya (Langkah 4–5) dan bagian Wajib/Pembeda yang
   rinci; cukup sebutkan 3–5 butir Wajib terpenting. Gaya disisir setelah Fatal diperbaiki.
3. Bila tidak ada Fatal, jalankan semua langkah penuh.
Mode Perencana: semua langkah dijalankan sebagai rencana; Fatal menjadi butir rencana teratas.
Untuk eksperimen yang belum ada, gunakan urutan triase `standar-eksperimen.md` §12.

Paper konferensi:
- tidak ada → lewati Langkah 2 dan sebutkan bahwa langkah itu dilewati;
- ada tetapi PDF tidak diberikan → jalankan Langkah 2 dari isi naskah (sitasi, klaim
  perbedaan, pengungkapan), isi kolom "Paper konferensi" tabel dengan "perlu PDF", dan
  minta PDF-nya; similarity dan daur ulang figur tidak dapat dinilai — katakan itu.

## Langkah 1 — Scope dan posisi kebaruan (gerbang fatal)

Baca `scope-dan-posisi.md` dan `korpus-bspc.md`. Putuskan:

- **Scope**: BSPC = metode pemrosesan sinyal/data untuk kesehatan *dan* penggunaannya untuk
  keputusan/kontrol/umpan balik. EEG decoding MI/BCI jelas in-scope (46 artikel MI dalam
  ±2 tahun). Out-of-scope terjadi bila naskah murni ML generik yang EEG-nya hanya "dataset
  ke-n", tanpa argumen sinyal/fisiologis, atau murni aplikasi tanpa kontribusi metode.
- **Kebaruan**: jenis "hybrid CNN–Transformer/Mamba/GCN baru untuk IV-2a" **sudah jenuh**.
  Naskah harus menjawab dalam satu kalimat: *mekanisme apa yang baru, masalah sinyal apa
  yang diselesaikannya, dan bukti apa yang mengisolasinya* (ablasi terkontrol). Pola yang
  lolos dengan selisih kecil (korpus 1–5 pp; artikel acuan 1,4–2,6 pp): kebaruan yang dimotivasi secara
  matematis/fisiologis + statistik ketat + biaya komputasi dilaporkan (contoh terdekat:
  GEVD-stable Riemannian augmentation, S1746809426024547).
- Uji out-of-scope 5 pertanyaan (`scope-dan-posisi.md`): **ya** = lolos; **parsial**
  (unsur ada tetapi argumennya tidak ditulis) = *Wajib* diperbaiki; **tidak** = *Fatal*.
- Keluarkan **pernyataan posisi** 3 kalimat (gap → mekanisme → bukti) dan daftar 3–5
  artikel korpus yang wajib disitasi/dibandingkan. Bila belum ada angka yang sah, isi
  bagian bukti dengan placeholder bertanda `[isi setelah eksperimen]` — jangan menebak angka.

Tingkat keparahan kebaruan (konsisten dengan Langkah 3):
- *Fatal*: kontribusi hanya nama arsitektur/kombinasi modul **tanpa** masalah sinyal yang
  dinamai dan tanpa motivasi matematis/fisiologis → usulkan reposisi ("pola segar" di
  `scope-dan-posisi.md`).
- *Wajib*: motivasi ada tetapi ablasi yang mengisolasi mekanisme belum ada (Langkah 3).

## Langkah 2 — Integritas perluasan paper konferensi (gerbang fatal)

Baca `perluasan-konferensi.md`. BSPC hanya membebaskan preprint, abstrak, kuliah,
tesis, dan registered report — paper konferensi penuh **tidak** termasuk. Periksa:
pengungkapan di cover letter, sitasi paper konferensi di naskah, porsi materi baru,
tidak ada figur/tabel/teks yang didaur ulang, judul berbeda, dan klaim kebaruan
dirumuskan relatif terhadap paper konferensi, dan versi konferensi **dijalankan ulang**
sebagai baseline pada protokol yang sama (angka yang disalin dari paper konferensi = Fatal
bila protokolnya berbeda). Hasilkan tabel "Konferensi vs Jurnal".

## Langkah 3 — Bar eksperimen: melampaui korpus

Baca `standar-eksperimen.md`. Nilai naskah per butir sebagai **Fatal / Wajib / Pembeda**:
- *Fatal*: leakage (split setelah windowing; normalisasi dengan statistik gabungan seluruh
  dataset/lintas sesi sebelum split; split acak trial yang mencampur sesi train dan test
  tanpa dinyatakan sebagai protokol; pemilihan epoch/hiperparameter pada test — termasuk
  tuning versi konferensi pada sesi test), protokol tidak dinyatakan, angka baseline
  disalin dari protokol lain tanpa catatan, klaim signifikansi tanpa uji yang dinamai,
  klaim prioritas ("the first …") tanpa bukti.
- *Wajib* (standar korpus): minimal 2 dataset publik MI (disarankan 4, sama dengan artikel
  acuan), akurasi + kappa (MI; artikel acuan sendiri tidak melaporkan kappa — itu celahnya) ± SD per subjek,
  baseline modern dijalankan ulang di split sama, ablasi modul + loss, tabel kompleksitas
  (params, FLOPs, latensi), interpretabilitas yang dikaitkan dengan mu/beta & C3/Cz/C4.
- *Pembeda* (yang jarang dimiliki korpus): ≥5 seed, uji Wilcoxon tingkat subjek dengan
  koreksi Holm/BH + effect size + CI bootstrap + W/T/L, protokol ganda (within + LOSO /
  cross-session), ablasi kontrol-ide (mis. prior vs acak), interpretabilitas diuji
  terhadap null, few-shot/calibration curve, batas keberlakuan metode, kode dirilis.

Bandingkan angka user dengan **tabel batas angka** di `korpus-bspc.md` — per protokol,
jangan campur protokol. Bila protokol naskah tidak ada di tabel (mis. split acak lintas
sesi), tulis "tidak sebanding dengan korpus" dan rekomendasikan protokol standar
(session-to-session dan/atau LOSO) sebagai protokol utama — **dan** dengan angka yang dilaporkan paper asli baseline utama.
Bila metode tidak unggul jelas, pilih jalur di `standar-eksperimen.md` §11 (non-inferiority,
trade-off efisiensi, kondisi data sedikit, atau reposisi) alih-alih memaksakan klaim.
Untuk perluasan paper konferensi, periksa kebocoran dari riwayat tuning (§2 file itu).

## Langkah 4 — Gaya selingkung dan bahasa

Audit tiap bagian (judul s.d. cover letter) terhadap angka korpus di `pola-terukur-korpus.md` — bukan selera: mis. highlights diakhiri titik, abstrak enam gerakan tanpa label, kontribusi kalimat utuh, rumus + Algorithm bila naskah memperkenalkan metode, nol *Overfull \hbox*.

Baca `gaya-selingkung.md`. Audit/susun: judul, abstrak (≤250 kata, ada dataset+angka+
protokol), 1–7 keywords, highlights 3–5 butir ≤85 karakter, struktur section, daftar
kontribusi, related work + tabel pembanding, Methods (rumus diperkenalkan dan dijelaskan
"where … denotes …"), Results (frasa rujukan tabel/figur), Discussion (mekanisme,
implikasi, Limitations bernomor), Conclusion (angka, tanpa klaim baru), deklarasi lengkap.
Kalibrasi klaim: korpus yang direvisi penuh hedging; reviewer BSPC menghukum overclaim.

**Prosedur judul & abstrak** (kerjakan terakhir, setelah hasil final):
1. Tulis 3–5 kandidat judul pola "mekanisme + masalah + tugas" (≤ 17 kata; korpus median 12,5);
   buang yang mirip judul paper konferensi atau memakai "novel/efficient/robust" kosong.
2. Abstrak per gerakan `gaya-selingkung.md` §4; isi angka langsung dari tabel final
   (salin, jangan ketik ulang); hitung kata (≤250) dengan `cek_bspc.py`.
3. Highlights 3–5 butir ≤85 karakter diturunkan dari kontribusi; keywords 1–7.
Untuk mutu bahasa Inggris umum, pakai skill `journal-style` sesudahnya;
skill ini hanya menjaga konvensi BSPC.

## Langkah 5 — Sitasi, rujukan silang, rumus, figur, tabel

Ikuti `gaya-selingkung.md` §11–§15. Periksa per objek, bukan sekilas:
- **Sitasi**: setiap nomor yang dikutip ada di daftar pustaka dan sebaliknya; numerik [n] urut kemunculan, rentang dengan en dash, "Author et al. [n]", tiap
  baseline/dataset/toolkit disitasi pada kemunculan pertama, DOI lengkap, tanpa placeholder.
- **Rujukan silang**: "Fig. n" (artikel terbit selalu "Fig."; di naskah pakai "Fig." juga agar konsisten — skrip menandai "Figure n" sebagai PERIKSA), "Table n", "Eq. (n)", "Section n.n";
  tiap figur/tabel dirujuk berurutan dan "dibaca" dengan klaim + angka, bukan "Table 3 shows the results".
- **Rumus**: bagian dari kalimat, tiap simbol didefinisikan sekali beserta dimensinya,
  notasi konsisten, tanpa turunan buku teks, Proposition dengan asumsi.
- **Figur**: standar visual (font, satuan sumbu, n, palet, CI, garis acuan, panel) dan
  caption mandiri (judul + apa yang diplot + arti tanda + n/interval + temuan).
- **Tabel**: caption menyebut isi + statistik + satuan + protokol + konvensi bold; urutan baris
  klasik→terbaru→usulan terakhir; ± berspasi; desimal konsisten; catatan huruf a/b/c
  (chance level, uji + koreksi + pembanding); tanpa garis vertikal. Set figur minimum: Fig. 1 framework
(caption mandiri), diagram modul, hasil per subjek (dot/paired plot vs baseline terkuat),
confusion matrix, interpretabilitas fisiologis (topomap/band), sensitivitas
hiperparameter. Set tabel minimum: perbandingan konsep (related work), dataset & protokol,
hasil utama (mean ± SD, catatan bold/underline/asterisk + uji), uji berpasangan (gain,
CI, W/T/L), ablasi, kompleksitas. Untuk pembuatan figur pakai skill `scientific-figures` (atau matplotlib dengan standar §13).

## Langkah 6 — Pemeriksaan mekanis dan paket submisi

Skrip ada di folder skill ini (`<folder skill>/scripts/cek_bspc.py`; folder skill = lokasi
SKILL.md ini). Jalankan dengan path absolut:
```bash
python -I "<folder skill>/scripts/cek_bspc.py" <naskah.tex|.md|.txt|.docx> [--highlights highlights.txt]
```
Skrip stdlib-only (docx dibaca via zipfile). Ia mengecek: jumlah kata abstrak, keywords,
highlights, section deklarasi, butir ketelitian (kappa, seed, uji, koreksi, CI, LOSO,
ablasi, kompleksitas, leakage), konvensi rujukan (Fig./Eq./Section), format sitasi,
spasi angka–satuan, caption figur/tabel, garis vertikal tabel, DOI & entri placeholder di
daftar pustaka, kecocokan nomor sitasi ↔ daftar pustaka, section Discussion/Limitations,
jumlah dataset, tanda normalisasi gabungan/split acak, klaim kosong (novel, state-of-the-art,
efficient, robust), sitasi BSPC, konsistensi angka abstrak vs isi, sisa TODO/rebuttal.
Hasil [PERIKSA] adalah petunjuk, bukan vonis — verifikasi manual.

Lalu susun paket dengan `paket-submisi.md` (highlights, graphical abstract, cover letter,
Supplementary, deklarasi) dan periksa integritas dengan skill `manuscript-integrity`; untuk revisi setelah keputusan editor gunakan `manuscript-revision`.

## Format laporan

1. **Vonis** satu paragraf: siap / perlu kerja / reposisi — dan alasan utamanya.
2. **Fatal** — semua, dari Langkah 1, 2, 3 [F], dan skrip → tindakan konkret per butir.
3. **Wajib** yang belum terpenuhi → tindakan + estimasi kerja (bila ada Fatal: 3–5 terpenting saja).
4. **Pembeda** yang direkomendasikan, diurutkan dari dampak/biaya terbaik (lewati bila ada Fatal).
5. **Posisi vs korpus**: tabel angka user vs batas korpus per dataset & protokol, plus angka
   asli baseline utama; bila tidak unggul jelas, jalur yang dipilih dari §11 standar eksperimen.
6. **Konferensi vs Jurnal** (bila ada paper konferensi): tabel Langkah 2 + kalimat pengungkapan.
7. **Perbaikan teks** spesifik (kalimat lama → kalimat baru) bila naskah ada; bila ada
   Fatal, batasi pada kalimat yang menyangkut Fatal (klaim, protokol, pengungkapan).
8. **Keluaran skrip**: ringkasan GAGAL dan PERIKSA yang relevan (bukan salinan penuh).

Jangan mengarang angka, sitasi, atau hasil. Bila user belum punya hasil untuk suatu
butir, tulis sebagai rencana eksperimen, bukan sebagai temuan.
