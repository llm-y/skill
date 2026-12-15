# Gaya selingkung BSPC (Guide for Authors + konvensi de facto korpus)

Bagian **[GfA]** = aturan resmi Guide for Authors (diambil 13 Des 2026). Bagian **[Korpus]** =
kebiasaan yang terlihat di 16 artikel terbit. Bila bertentangan, ikuti GfA.

## 1. Format berkas [GfA]

- Word (.docx) satu kolom, atau LaTeX (.tex); dua kolom hanya boleh untuk LaTeX. PDF bukan source file.
- Hapus strikethrough/underline yang tidak bermakna ilmiah.
- Referensi gaya bebas saat submisi asal konsisten; gaya jurnal: **nomor dalam kurung siku** urut kemunculan, mis. "as demonstrated [3,6]". Singkatan jurnal menurut LTWA; sertakan DOI.
- Preprint boleh disitasi bila ditandai "preprint"/nama server + DOI; pakai versi terbit bila sudah ada.
- Software disitasi seperti sumber lain (pencipta, judul, repositori, tanggal, PID, versi).
- Dataset: tambahkan "[dataset]" sebelum referensi data.

## 1b. Template LaTeX/Word [praktik Elsevier]

- LaTeX: kelas `elsarticle` (CTAN / elsevier.com/latex), mis. `\documentclass[preprint,12pt]{elsarticle}` untuk submisi satu kolom, atau `[final,5p,times,twocolumn]` untuk pratinjau tampilan jurnal; gaya pustaka `elsarticle-num` (numerik). Front matter dalam `\begin{frontmatter}`: `\title`, `\author`, `\affiliation`, `\begin{abstract}`, `\begin{highlights}\item …\end{highlights}`, `\begin{keyword} A \sep B \end{keyword}`.
- Gunakan `\cref`/`\ref` dengan awalan tetap "Fig.~\ref{}", "Table~\ref{}", "Eq.~\eqref{}" agar konsisten; `booktabs` untuk tabel (tanpa garis vertikal); `siunitx` untuk angka ± dan satuan.
- Word: satu kolom, gaya heading bernomor, persamaan dengan Equation Editor (bukan gambar), tabel sebagai tabel Word.

## 2. Halaman judul [GfA]

Judul ringkas dan informatif (hindari singkatan kecuali mapan); nama lengkap penulis sesuai
urutan di sistem; afiliasi dengan huruf kecil superskrip + alamat pos lengkap + negara;
satu corresponding author + email; present address sebagai catatan kaki angka.
Corresponding author tunggal (CMPB bahkan tidak menerima ganda; BSPC menuntut satu).

## 3. Judul [Korpus]

Dua pola dominan:
- `Nama: A [sifat] [jenis model] for [tugas]` — mis. "NeuroGuideNet: A functionally-guided hierarchical network … for EEG motor imagery decoding".
- `[Mekanisme] for [kondisi/masalah] [tugas]` tanpa akronim — mis. "GEVD-stable Riemannian covariance augmentation for small-sample motor imagery EEG decoding".

Rekomendasi: pola kedua (mekanisme + masalah + tugas). Ia menyatakan kebaruan, bukan merek.
Hindari kata "novel", "efficient", "robust" kosong di judul. Pastikan berbeda jelas dari judul paper konferensi.

## 4. Abstrak [GfA ≤ 250 kata, tanpa referensi; korpus terukur ≈174–400, median ≈245 — ikuti GfA]

Satu paragraf (bentuk terstruktur juga muncul, tetapi jarang). Gerakan wajib:
1. Masalah sinyal spesifik (1 kalimat).
2. "We propose …" + mekanisme inti (1–2 kalimat).
3. Cara kerja singkat, termasuk apa yang terjadi saat kalibrasi vs inferensi.
4. Protokol + dataset + jumlah subjek + **angka** (akurasi ± atau gain berpasangan dengan baseline terkuat).
5. Bukti pendukung (ablasi, few-shot) dan **batas** (satu klausa).
6. Implikasi (1 kalimat, tanpa hiperbola).

Definisikan setiap singkatan pada kemunculan pertama di abstrak. Angka di abstrak harus identik dengan tabel.

## 5. Keywords [GfA]

1–7 kata kunci bahasa Inggris; hindari frasa dengan "and"/"of"; singkatan hanya yang mapan.
Korpus: median 5 (rentang 4–13; 13 di atas batas GfA), campuran tugas (Motor imagery EEG), metode (Riemannian geometry, Covariance augmentation), dan konsep (Common spatial pattern).

## 6. Highlights [GfA — wajib]

Berkas terpisah bernama mengandung "highlights"; **3–5 butir, maks 85 karakter termasuk spasi**.
Pola: satu butir masalah/mekanisme, satu butir metode, dua butir hasil berangka, satu butir efisiensi/batas.
Contoh bentuk (ganti isinya): "Stability loss limits CSP filter rotation under small calibration sets" (70 karakter).

## 7. Graphical abstract [GfA — dianjurkan]

≥1328 px lebar, sisi panjang horizontal, terbaca pada lebar 13 cm; TIFF/EPS/PDF/MS Office.

## 8. Struktur section [Korpus]

```
1. Introduction            (≈1–1,5 halaman; diakhiri daftar kontribusi bernomor 3–4 butir)
2. Related work            (2.x per keluarga metode; 1 tabel perbandingan konsep; subseksi "Scope of the comparison")
3. Methodology             (3.1 Problem formulation → 3.x komponen → Algorithm 1 → kompleksitas/sifat)
4. Experiments             (4.1 Datasets & protocols; 4.2 Baselines & implementation; 4.3 Main comparison;
                            4.4 Few-shot/robustness; 4.5 Ablation; 4.6 Diagnostics/interpretability; 4.7 Computational cost)
5. Discussion              (5.1 kontribusi mekanisme; 5.2 cakupan hasil; 5.3 implikasi kalibrasi/inferensi; 5.x Limitations)
6. Conclusion              (1 paragraf 120–250 kata, angka utama, tanpa klaim baru)
CRediT · Ethical statement · Declaration of generative AI … · Declaration of competing interest ·
Acknowledgements (+ funding sentence) · Appendix A. Supplementary data · Data availability · References
```
Run-in bold paragraph heads ("Perturbation strength and decoding.") lazim di Results/Discussion.
Penomoran 1.1, 1.1.1; abstrak tidak dinomori; rujuk silang dengan nomor ("Section 4.6"), bukan "the text".

## 9. Introduction dan kontribusi [Korpus]

- Corong: BCI MI → tantangan kalibrasi/variabilitas → keluarga metode A (kelebihan, batas) → keluarga B → kesenjangan yang tersisa → **figur motivasi berangka** (acuan: Fig. 1 menunjukkan distorsi spektrum CSP, RMSE 0,022) → "We propose …" → kalibrasi vs inferensi.
- Kontribusi: daftar bernomor 3–4 butir, tiap butir dapat diverifikasi. Butir terakhir berisi bukti berangka ("Paired gains of x–y pp over Z across N benchmarks with M subjects").
- Opsi kuat: tabel kontribusi (Contribution | Addresses | Closest prior work | Key difference) agar kebaruan "dapat diverifikasi langsung".
- Hindari: "To the best of our knowledge, this is the first …" kecuali benar-benar bisa dibuktikan; paragraf buku teks tentang pita EEG.

## 10. Related work [Korpus]

Kelompokkan per keluarga metode (bukan kronologis per paper). Akhiri tiap subseksi dengan satu kalimat pembeda ("Our objective instead constrains …"). Satu tabel perbandingan konsep: Approach | Generated/learned object | Objective | Interface | Inference. Tambahkan subseksi pendek "Scope of the comparison" yang menyatakan apa yang dibandingkan secara eksperimen dan apa yang hanya didiskusikan.

## 11. Sitasi dan rujukan silang [GfA + Korpus, dihitung pada 16 artikel]

Bukti korpus (jumlah kemunculan / artikel yang memakai):
`[n]` 1587/16 · `[n,m]` 139/14 · `[n–m]` 37/11 · `Author et al. [n]` 97/12 · `Fig. n` 361/16 ·
`Figure n` **0** · `Figs. n and m` 7/4 · `Table n` 371/16 · `Tables n and m` 11/7 ·
`Eq. (n)` 71/11 · `Eqs. (n)–(m)` 8/3 · `Equation (n)` **0** · `Section n.n` 169/14 · `Sec.` **0**.

**Sitasi**
- Angka dalam kurung siku, berurutan menurut kemunculan pertama: `[12]`, gabungan `[3,6]`, rentang `[5–7]` (en dash, bukan tanda hubung). Jangan author–year.
- Tempatkan sebelum tanda baca, dengan spasi sebelum kurung: "… control commands [1,2]."
- Nama penulis di kalimat selalu disertai nomor: "Kalunga et al. [10] augment …"; dua penulis "Lotte and Guan [5]"; satu penulis "Stewart [34]".
- Sitasi metode/baseline pada **kemunculan pertama** nama: "EEGNet [12], ShallowConvNet, DeepConvNet [13], and ATCNet [14]".
- Dataset disitasi di subseksi Datasets ("BCI Competition IV-2a [36]") **dan** di Data availability dengan URL.
- Sitasi untuk setiap: teorema/turunan pinjaman ("differentiation gives [34]"), pilihan hiperparameter yang mengikuti karya lain ("momentum 0.99, following [35]"), toolkit (pyRiemann, MNE-Python, Braindecode).
- Jangan sitasi beruntun tanpa fungsi ("[1–15]"); tiap sitasi harus menopang klaim spesifik.
- Daftar pustaka gaya Elsevier numerik: `[1] J.R. Wolpaw, N. Birbaumer, …, Title, Abbrev. J. 113 (6) (2002) 767–791, https://doi.org/…`. Sertakan DOI semua entri; arXiv ditandai "arXiv preprint arXiv:xxxx"; tidak ada entri placeholder.
- Komposisi target: 40–55 referensi; ≥30–40% dari 2024–2026; 2–5 artikel BSPC terkait (lihat korpus); karya klasik (Pfurtscheller, Ramoser CSP, Ang FBCSP, Barachant) tetap disitasi untuk dasar.

**Rujukan silang**
- Figur: selalu `Fig. 4` (juga di awal kalimat), jamak `Figs. 3 and 4`, panel `Fig. 7(b)` atau "(b)" di caption.
- Tabel: `Table 3`, `Tables 2 and 3`. Rumus: `Eq. (19)`, `Eqs. (11)–(15)`; di dalam kalimat matematis boleh "(1)" saja ("the CSP GEVD (1) reads …").
- Lainnya: `Section 4.6`, `Algorithm 1`, `Proposition 1`, `Supplementary Section B`, `Supplementary Table A.1`, `Appendix A`.
- Dua pola penempatan:
  1. **Klaim + rujukan dalam kurung** (paling disukai acuan): "The proposed method has the highest mean accuracy on all four benchmarks (Table 3)." / "Most subjects improve, but gains vary substantially (Fig. 4)."
  2. **Tabel/figur sebagai subjek kalimat**: "Table 6 separates the effects of …", "Fig. 5 shows …", "Table 7 reports 0.85 ms CPU inference …".
  Hindari pola deskriptif kosong "Table 3 shows the results of the experiments." — selalu sebut apa yang ditunjukkannya.
- Setiap figur/tabel dirujuk di teks sebelum atau di dekat kemunculannya, berurutan (Fig. 1 sebelum Fig. 2).
- Setiap figur/tabel harus "dibaca" di teks: minimal satu kalimat temuan + satu kalimat interpretasi/cakupan.

## 12. Rumus [GfA + Korpus]

- [GfA] Rumus sebagai teks yang dapat diedit (bukan gambar); variabel *italic*; pecahan kecil pakai solidus (X/Y); pangkat e ditulis exp; rumus display dinomori berurutan.
- Penomoran di kanan dalam kurung `(1)`; hanya rumus yang dirujuk atau inti yang dinomori; rumus inline untuk ekspresi pendek.
- **Rumus adalah bagian kalimat**: diawali frasa pengantar, diakhiri koma/titik sesuai sintaks, dilanjutkan "where …". Pola pengantar korpus: "is obtained by solving", "is defined as", "is computed as", "can be expressed as", "Given …, the … is", "differentiation gives [34]".
- Setelah rumus: "where $\bar{\mathbf{C}}_k$ is the empirical mean covariance of class $k$ and …" — jelaskan **setiap** simbol baru pada kemunculan pertama, termasuk dimensinya ($\mathbf{X}\in\mathbb{R}^{C\times T}$ with $C$ channels and $T$ time samples).
- Notasi: skalar huruf kecil italic, vektor huruf kecil tebal, matriks huruf besar tebal, himpunan/manifold kaligrafi ($\mathcal{S}_{++}$), operator tegak (\operatorname{Log}, \operatorname{tr}, \operatorname{diag}, \operatorname{Var}); indeks yang tidak penting disembunyikan dan dinyatakan ("Class indices … are suppressed for readability"). Tabel notasi bila >15 simbol.
- Setiap konstanta diberi nilai di teks ("$\epsilon = 10^{-6}$ ensures strict positive definiteness") atau tabel hiperparameter.
- Jangan menurunkan ulang rumus buku teks (BatchNorm, ReLU, softmax attention, cross-entropy) — cukup nama + sitasi; reviewer menganggapnya padding (dikritik pada 026054, 026066).
- Klaim teoretis sebagai **Proposition** dengan asumsi eksplisit; bukti di Appendix/Supplementary; teks utama menyatakan cakupan lokalnya dan apa yang **tidak** dijamin.
- Algorithm 1: blok "Require/Input – Output", langkah bernomor yang merujuk Eq. (n), komentar per tahap, memisahkan kalibrasi dan inferensi.

## 13. Figur: penyajian, standar visual, caption [GfA + Korpus + inspeksi visual halaman PDF]

**Standar teknis [GfA]**: berkas terpisah per figur (Figure_1 …); vektor EPS/PDF (font tertanam) untuk grafik dan diagram; foto ≥300 dpi (lebar min. 1063 px satu kolom, 2244 px satu halaman); line art bitmap ≥1000 dpi; grafik/tabel besar boleh XLS; jangan menggabungkan grafik tak berkaitan dalam satu berkas; warna aksesibel; teks tidak terlalu kecil. AI tidak boleh membuat/mengubah citra data primer.

**Standar visual (seperti 024547 dan 024559)**
- Ukuran desain: lebar satu kolom ≈ 90 mm atau satu halaman ≈ 190 mm; font di figur 7–9 pt setelah skala, **serif sama dengan teks** (Times/STIX) atau sans konsisten di semua figur.
- Sumbu: label lengkap dengan satuan dalam kurung — "Accuracy difference: proposed method − ATCNet (pp)", "Frequency Band (Hz)", "Relative angle error (%)"; n dicantumkan di label kategori ("PhysioNet (n = 103)").
- Palet: 2–4 warna ramah buta warna (biru/oranye/abu; hindari merah–hijau berpasangan); metode usulan diberi warna paling kontras dan konsisten di semua figur.
- Ketidakpastian: titik per subjek + mean + **95% CI** (bootstrap) atau error bar yang **didefinisikan** di legenda/caption; garis acuan nol/chance putus-putus.
- Heatmap: nilai dianotasi di sel, colorbar berlabel ("Relative Importance"), normalisasi dinyatakan ("row-normalised to [0, 1]").
- Panel: judul panel "(a) First-order GEVD prediction", "(b) Classification stress test"; skala sumbu sebanding antar-panel bila dibandingkan.
- Diagram framework: alur kiri→kanan, tahap dikelompokkan dalam kotak putus-putus berlabel italic, **kalibrasi vs inferensi** dibedakan warna latar, panah putus-putus untuk sinyal training/objective; tidak ada teks di bawah ~7 pt.
- Topomap: montase 10–20 dengan label elektroda kunci (C3, Cz, C4), colorbar bersatuan, rata-rata subjek (bukan satu subjek pilihan) + n.
- Tanpa judul grafik di dalam plot yang mengulang caption; tanpa efek 3D, bayangan, atau gridline tebal.

**Caption** (korpus: 100 caption, median 14 kata, 15% ≤6 kata = pola lemah; caption terkuat 40–80 kata)
- Anatomi: `Fig. n.` + **judul berupa frasa/kalimat** + deskripsi mandiri: (1) apa yang diplot & data/subjek/protokol, (2) arti tiap tanda (titik, diamond, bar, garis putus, warna, bayangan), (3) n dan jenis interval, (4) bila perlu satu temuan berangka. Diakhiri titik.
- Panel dijelaskan dengan "(a) … (b) …" atau label tebal run-in ("**Calibration (upper panel):** …").
- Contoh bentuk:
  > Fig. 4. Subject-level accuracy differences between the proposed method and ATCNet. Each dot represents one subject after averaging folds and repeated runs within that subject. Diamonds and horizontal bars show the dataset mean and its 95% bootstrap CI; the dashed line marks zero difference. All subjects are shown.
  > Fig. 1. CSP eigenvalue variability under limited training data. Spectra (class 1 vs. rest, μ-band 8–12 Hz) for three representative BCI-IV 2a subjects are estimated from 25% of training data (dashed red) and compared with the full-data reference (solid black). The shaded region marks the difference (mean RMSE = 0.022).
- Hindari caption satu frasa ("Confusion matrix.", "Temporal segmentation of EEG signal.") dan caption yang berisi klaim tanpa angka.

**Set figur yang direkomendasikan**: (1) motivasi berangka; (2) framework kalibrasi vs inferensi; (3) ilustrasi geometri/modul; (4) selisih per subjek vs baseline terkuat; (5) diagnostik mekanisme; (6) neurofisiologi (topomap/band); (7) batas keberlakuan/sensitivitas. Hindari deretan confusion matrix + ROC berulang per dataset (dikritik pada 026054) — satukan dalam satu figur panel atau pindahkan ke Supplementary.

## 14. Tabel: caption, isi, catatan [GfA + Korpus]

**Aturan [GfA]**: teks dapat diedit (bukan gambar); diletakkan dekat teks atau di akhir; dirujuk berurutan; caption disertakan; catatan di bawah badan tabel; **tanpa garis vertikal dan shading**; jangan menduplikasi hasil yang sudah ada di teks/figur.

**Caption** (di atas tabel): baris "Table n", lalu kalimat yang menyebut **isi + statistik + satuan + protokol + konvensi penanda**.
- "Classification performance (mean accuracy ± standard deviation across subjects) across four MI-EEG benchmarks. Best results are shown in bold."
- "Paired accuracy gains over ATCNet. Intervals are 95% subject-level bootstrap CIs for the mean difference, in pp. W/T/L counts subjects with positive, zero, and negative differences."
- "Few-shot accuracy (%) on BCI-IV 2a under varying training-set sizes (mean ± std across subjects). *Protocol: within-session stratified split, distinct from the session-to-session protocol in Table 3.*"
- "Computational cost and inference latency per trial. All measurements are taken under the same input length (2 s) and hardware (…)."

**Isi tabel hasil utama**
- Baris = metode, dikelompokkan dan diurutkan: klasik → Riemannian → DL kanonik → terbaru (urut tahun); **metode usulan di baris terakhir**, dipisah garis horizontal, ditulis "Ours" atau nama metode.
- Kolom = dataset (dengan superskrip catatan, mis. BCI-IV 2a^a), atau metrik per dataset (Acc | κ | F1).
- Nilai `82.83 ± 3.1` (spasi di sekitar ±); desimal konsisten per kolom (akurasi 2 desimal, SD 1 desimal, kappa 3–4 desimal); satuan di caption, bukan di sel.
- **Bold** = terbaik; underline = kedua terbaik (bila dipakai, nyatakan di caption/catatan).
- Penanda signifikansi sebagai superskrip huruf/asterisk pada nilai usulan, dijelaskan di catatan dengan **nama uji, sisi, koreksi, dan pembanding**.
- Cantumkan n subjek per dataset bila berbeda; baris baseline yang angkanya dari literatur diberi catatan kaki sendiri.
- Tabel per subjek (S1–S9 + Mean ± SD) di teks utama untuk IV-2a/2b atau di Supplementary.

**Catatan di bawah tabel** (huruf superskrip, korpus 43 kali):
- `a` 4-class (chance 25%). `b` 2-class (chance 50%).
- `c` *q* < 0.01 against ATCNet, the best-performing included baseline, using two-sided Wilcoxon signed-rank tests with Benjamini–Hochberg correction across the four datasets.
- Definisi singkatan dan "N/A" ("N/A denotes methods that do not generate additional training samples").

**Jenis tabel lain dan kolomnya**
| Tabel | Kolom |
|---|---|
| Perbandingan konsep (Related work) | Approach · Generated/learned object · Objective · Interface · Inference |
| Dataset/input | Dataset · Channels · Hz · Epoch (s) · Samples · Classes · Subjects · Split |
| Gain berpasangan | Dataset · n · Mean [95% CI] · W/T/L · *p*/*q* · effect size |
| Few-shot | Method · 25% · 50% · 75% · 100% |
| Ablasi | Variant · komponen (✓/–) per kolom · Mean Acc (· Δ) |
| Kompleksitas | Method · Params · FLOPs · CPU (ms) · GPU (ms) (· memori) |
| Waktu kalibrasi | Stage · No aug. · With aug. |
| Hiperparameter | Parameter · Value · Selection (validation/fixed) |

## 15. Gaya bahasa [Korpus]

- Persona: "we" dipakai 15/16 artikel (295 kali); "this paper/study/work" juga (183). Pilih "we" untuk keputusan desain dan klaim ("We penalise …"), pasif untuk prosedur ("Each recording is standardised …").
- Tense: present untuk metode, sifat, dan apa yang ditunjukkan tabel/figur ("Table 3 reports …", "the gain widens"); past untuk prosedur eksperimen spesifik ("Five paired repetitions were run …"). Konsisten dalam satu paragraf.
- Kalimat pendek, satu gagasan; angka didahulukan daripada kata sifat ("raises accuracy from 82.2% to 83.9%", bukan "greatly improves").
- Hindari: novel, superior, remarkable, unprecedented, outstanding, exceptional, meticulously, "significantly" tanpa uji.
- **Kalibrasi klaim** (korpus yang lolos revisi penuh dengan ini):
  - cakupan: "on BCI-IV 2a under the within-session protocol", "in the datasets examined here";
  - batas: "does not establish …", "provides a descriptive diagnostic", "should not be interpreted as causal localization";
  - dukungan: "supports", "is consistent with", "suggests" (bukan "proves", "confirms" untuk hasil empiris tunggal).
- Konektor: Specifically, / In contrast, / Consequently, / Moreover, / Notably, / Thus, / Separately,. Penanda hasil: "Three observations emerge. First, … Second, … Third, …".
- Angka & satuan: spasi antara angka dan satuan (8–12 Hz, 0.85 ms, 7.4 pp); en dash untuk rentang; "percentage points (pp)" didefinisikan sekali; *p*, *n*, *q* italic; "n = 9"; ribuan "20,000"; × untuk perkalian; minus sejati (−0.98).
- Singkatan didefinisikan pada kemunculan pertama di abstrak **dan** di badan teks; jangan definisikan ulang.
- Satu ejaan konsisten (acuan Britania: regularisation, generalised, centre; mayoritas korpus Amerika).
- Jangan tinggalkan jejak rebuttal ("as requested by the reviewer", "to address the concern regarding") di teks final.

### Bank frasa per gerakan (rumusan sendiri, isi diganti)
- Masalah: "Limited calibration data distort [statistic], which in turn [consequence on decoding]."
- Gap: "These methods reduce [X] but do not constrain [Y], which determines [Z]."
- Usulan: "We propose [mechanism], which [does what] while [what it preserves]."
- Pemisahan tahap: "[Step A] and [step B] take place during calibration; inference uses [fixed component]."
- Hasil utama: "[Method] has the highest mean accuracy on all [N] benchmarks (Table n); paired gains over [baseline] range from x to y pp."
- Variasi: "Most subjects improve, but gains vary substantially (Fig. n); [k] subjects decline on [dataset]."
- Ablasi: "Adding [component] raises accuracy from a% to b% with the same classifier."
- Batas: "At [condition], the gain interval spans zero; larger shifts can remove the benefit of [component]."
- Biaya: "[Component] adds a median x s of calibration computation, while inference requires y ms on CPU."
- Cakupan: "This trend was evaluated only in [protocol] on [dataset]."
- Limitations: "Transfer to unseen subjects remains untested."

## 16. Discussion dan Limitations [Korpus]

Discussion bukan pengulangan hasil: (i) mekanisme apa yang menjelaskan gain (dengan bukti ablasi), (ii) cakupan dan kondisi hasil, (iii) implikasi untuk kalibrasi/inferensi/deployment (angka biaya), (iv) Limitations sebagai subseksi: tiap butir = apa yang belum diuji + konsekuensi + arah lanjutan. Conclusion merangkum angka, tidak menambah klaim.

## 17. Deklarasi [GfA]

- **CRediT** (14 peran) untuk tiap penulis.
- **Declaration of competing interest** melalui declarations tool (.docx diunggah); bila tidak ada: pilih "I have nothing to declare".
- **Funding**: format standar dengan nomor hibah; bila tidak ada: "This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors."
- **Declaration of generative AI and AI-assisted technologies in the manuscript preparation process** — section baru sebelum References bila memakai AI (bukan untuk cek ejaan dasar). Format: "During the preparation of this work the author(s) used [TOOL] to [REASON]. After using this tool/service, the author(s) reviewed and edited the content as needed and take(s) full responsibility for the content of the published article."
- **Ethical statement**: untuk data publik nyatakan dataset terbuka, de-identifikasi, persetujuan etik oleh pengumpul asli, tidak ada perekrutan baru; untuk data sendiri sertakan nomor persetujuan + informed consent.
- **Data availability** (Option C): deposit data di repositori + link, atau pernyataan alasan; link kode.
- **Sex/gender**: nyatakan bila relevan atau sebagai keterbatasan (SAGER).
- Acknowledgements di section terpisah sebelum References (bukan di halaman judul).
- Checklist submisi: corresponding author, semua berkas (figur, tabel, supplementary), cek ejaan, sitasi ↔ daftar pustaka, izin materi berhak cipta.
