# Korpus: 16 artikel EEG di BSPC vol 131–133 (2027)

Sumber: PDF artikel dibaca utuh lewat ScienceDirect (nama = PII ScienceDirect; buka `https://www.sciencedirect.com/science/article/pii/<PII>`).
Dibaca penuh 13 Des 2026. Angka disalin dari tabel/teks; sel yang rusak saat ekstraksi ditandai "~".
Jangan mengutip angka ini di naskah tanpa memeriksa ulang ke PDF.

## A. Artikel acuan utama (paling mirip): S1746809426024547

**"GEVD-stable Riemannian covariance augmentation for small-sample motor imagery EEG decoding"**
(Li, Bu, Tai; Anhui, Cina; BSPC 132, 111896). Received 28 Mei 2026 → revisi 16 Okt → accepted 14 Nov 2026 (~5,5 bulan). 12 halaman, 39 referensi, ejaan Britania.

- **Masalah sinyal**: kovarians kelas dari data kalibrasi sedikit memutar filter CSP (Fig. 1: RMSE spektrum eigen 0,022 pada 25% data).
- **Mekanisme**: VAE di ruang tangen SPD + loss stabilitas GEVD (penalti energi perturbasi off-diagonal berbobot eigengap, diturunkan dari analisis perturbasi orde-1; Proposition 1, bukti di Supplementary) + regulariser dispersi + fusi geodesik AIRM centroid empiris–sintetis → OVR-CSP dibekukan → FBCSP log-var + MLP kecil.
- **Protokol**: within-subject; IV-2a & IV-2b & OpenBMI session-to-session, PhysioNet 5-fold stratified trial-level (+ leave-run-out di Supplementary); 20% train jadi validasi; **tiap rekaman kontinu (termasuk sesi test) distandardisasi per kanal dengan mean/SD rekaman itu sendiri** sebelum epoching — offline, tidak kausal untuk penggunaan online; normalisasi skalar sesudahnya dari trial train saja; tanpa EA/RA; jendela epoch berbeda per dataset (IV-2a [0, 4) s, IV-2b [0, 4,5) s, PhysioNet [0, 3) s, **OpenBMI [0, 8) s — termasuk 4 s sesudah periode imajinasi**).
- **Hasil (Table 3, mean ± SD antar subjek)**: IV-2a 82,83 ± 3,1; IV-2b 85,05 ± 3,3; PhysioNet (4-kelas) 79,78 ± 4,8; OpenBMI 76,74 ± 3,8. Baseline terkuat ATCNet 81,20 / 82,50 / 78,10 / 75,30.
- **Statistik**: Wilcoxon dua-sisi vs ATCNet + koreksi Benjamini–Hochberg (p < 0,01); Table 4 gain berpasangan + CI bootstrap subjek-level 95% (20.000 resample) + W/T/L (mis. IV-2a 1,63 [0,85; 2,45], 8/0/1; PhysioNet 74/5/24); effect size dz 0,756–1,492; Fig. 4 dot-plot selisih per subjek.
- **Eksperimen tambahan**: few-shot 25/50/75/100% (Table 5: 71,0→84,6 vs FBCSP+SVM 63,6→80,8); ablasi komponen (Table 6: FBCSP+SVM 80,8; FBCSP+MLP 81,5; tangent generator 82,2; **paralel**: +dispersion saja 83,0 dan +GEVD loss saja 83,9; full 84,6 — bukan tangga kumulatif); validitas SPD 100% vs generator Euclidean 40% invalid; uji KS deskriptif; Fisher band discriminability (Fig. 6); sudut subspace; **stress test perturbasi** di mana gain hilang (κ=2) dan negatif (κ=3) — batas keberlakuan dilaporkan jujur; kompleksitas (Table 7: 28–49 K params, 0,38 MFLOPs, 0,85 ms CPU, 0,41 ms GPU) + kompleksitas asimtotik (Table 8) + waktu kalibrasi (Table 9: 223 s vs 58 s).
- **Gaya**: kalimat pendek padat, nyaris tanpa kata promosi; tiap klaim diberi cakupan ("in the within-session experiment on BCI-IV 2a"); Limitations eksplisit (subjek baru belum diuji, validitas lokal, bias proksi, tanpa adaptasi online); kode di GitHub; deklarasi GenAI (Gemini/ChatGPT/Codex untuk penyuntingan bahasa); Ethical statement untuk data publik.
- **Celah yang bisa dilampaui**: hanya within-subject (tanpa LOSO/subjek baru); kappa tidak dilaporkan; baseline terbaru hanya CSP-Net (2024) — tidak ada model 2025–2026, foundation model, Mamba, atau TMSANet; angka ATCNet run-ulang 81,20% konsisten dengan README resmi ATCNet (81,10% dengan split train-val-test) — angka ≈85% di paper asli memakai evaluasi tanpa validasi terpisah yang oleh penulisnya sendiri dinyatakan tidak sesuai praktik terbaik; gain 1,4–2,6 pp; biaya kalibrasi +278%; ablasi hanya IV-2a.

## B. Ringkasan 15 artikel lain

| PII (akhir) | Topik / nama | Data & protokol | Angka utama (usulan vs baseline terkuat) | Statistik | Kelemahan utama |
|---|---|---|---|---|---|
| 023724 | Speech MI edge-deployable, kompresi + saliency kausal (Iran) | KaraOne 11-kelas, CHISCO, IV-2a; cross-session 10-shot, LOSO, online sliding | KaraOne 71,6 vs 70,7 (dual-teacher KD); IV-2a 81,6 (FP32 82,0); 18 ms Jetson Nano | Pre-registrasi OSF, non-inferiority, Wilcoxon+Holm, Cohen d + BCa, ANOVA faktorial, 5 seed | Banyak inkonsistensi angka, DOI OSF placeholder, referensi placeholder, irisan tesis; accepted 65 hari |
| 024389 | COPA shared–private emotion (Korea/Stanford) | SEED, SEED-IV; SD + LOSO | SEED SD 86,51 vs 86,13 (n.s.); SI 60,49 (kalah DMMR ~66,4) | Paired t, tanpa koreksi | Gain kecil/n.s., leakage segmen, seed tak dilaporkan |
| 024468 | DA-DST dual-stream + DA-MoE (Cina) | IV-2a, IV-2b, OpenBMI; supervised cross-subject (80% label target) | IV-2a 85,4 κ0,805 vs 84,1 (Holm p=0,074 n.s.); IV-2b 89,3; OpenBMI 82,1 | Wilcoxon + Holm + rank-biserial; 1 seed | Protokol hampir within-subject, n.s. di IV-2a, tanpa Discussion, 25 ref; 12 bulan review |
| 024559 | NeuroGuideNet, prior neuroanatomi (Cina) | IV-2a S1→S2, OpenBMI; + cross-subject grup | IV-2a 84,62 κ0,7950 vs TMSANet 82,79; LOSO 64,98; OpenBMI 82,18 | Wilcoxon tanpa koreksi; 5 run | p di bawah batas Wilcoxon n=9, ablasi hanya IV-2a, kode tak dirilis |
| 026145 | PALMNet progressive window real-time (Cina) | BCI IV-1, SHU 26 subjek + online 2 subjek | BCI4D1 78,93 vs 75,36 (n.s.) | p-value dilaporkan, nama uji tak disebut | Kappa 0,0077 pada akurasi 75,67, bahasa lemah |
| 024870 | NeuroNetV1 kompak 19,6K params, 16 dataset (Cina) | 16 dataset, subject-specific 5-fold | 89–99% per dataset | Wilcoxon + BH pada 5 fold | Loss MSE, leakage, tak ada cross-subject, tak ada limitations |
| 024936 | Reduksi elektroda stres/aritmetika (India) | SAM40, EEGMAT; **nested LOSO** | 0,724–0,765 acc; 2–3 elektroda | Wilcoxon + Cliff's δ | Gain kecil, tanpa baseline DL |
| 025036 | PCL-MECI prototype contrastive emosi (Cina) | FACED, DREAMER, SEED-VII, MPED | SEED-VII 94,13 within | Wilcoxon 10 seed | Leakage window, UDA vs source-only; accepted 2,5 bulan |
| 02519X | Prediksi kejang fusi fitur + HMM (Cina) | CHB-MIT + RS Huashan (etik) | SEN 95,94%, FPR 0,1428/h | Spearman, tanpa uji vs baseline | FPR dari klip terkurasi, angka literatur |
| 025437 | Subtipe kejang wavelet scattering + BiLSTM (India) | TUSZ dkk. | — | — | (lihat PDF) |
| 02567X | SAC dynamic window emosi (Cina) | DEAP, SEED; SD 10-fold | SEED 98,25 vs 97,44 | Paired t per fold | Hanya SD, angka literatur, klaim latensi tanpa timing |
| 025681 | Segmentasi temporal epilepsi ML klasik (Turki) | TE dataset 121 subjek; **nested LOSO** | F1 0,7558; non-nested optimis +2,74 pp | Friedman + Nemenyi | Satu dataset, efek kecil |
| 025723 | Drift workload lintas sesi, faktorial (India, penulis tunggal) | COG-BCI, Neuro2021; semua pasangan sesi, 5 seed | TSES +2,7/+4,4/+3,6 pp | Paired t + Bonferroni + d + Fisher z | Standardisasi seluruh dataset (leakage) |
| 026054 | Transformer emosi SEED-IV/V/VII (India) | LOSO + SD; seed 42 | LOSO 92,04 (meragukan) | t + Wilcoxon 1 dataset | Inti kebaruan tak diablasi, klaim efisiensi tanpa angka |
| 026066 | Rekonstruksi audio dari EEG via diffusion (Cina) | Privat 11 subjek + OpenNeuro | SSIM 0,8569 (LOSO 0,4399) | Paired t | "Peak accuracy" saat training (seleksi pada test) |

## C. Fakta venue dari korpus

**Norma kuantitatif (diukur dari 16 PDF, 13 Des 2026)**

| Ukuran | Median | Rentang | Artikel acuan 024547 |
|---|---|---|---|
| Halaman terbit | 16 | 10–22 | 12 |
| Kata judul | 12,5 | 9–17 | 10 |
| Kata abstrak (perkiraan, termasuk angka) | ≈245 | 174–400 | ≈211 |
| Keywords | 5 | 4–13 | 5 |
| Figur | 9 | 5–19 | 7 |
| Tabel | 11 | 4–19 | 9 |
| Persamaan bernomor | ≈14 | 1–33 | 20 |
| Referensi | 47 | 25–73 | 39 |
| Porsi referensi ≥2024 | 0,34 | 0,15–0,73 | 0,23 |
| Rujukan "Supplementary" | 6/16 artikel memakai | 5–23 | 23 |

Catatan: beberapa abstrak terbit melebihi 250 kata, tetapi GfA menetapkan ≤250 — ikuti GfA.
Banyak figur/tabel tidak membuat artikel lebih kuat; acuan 024547 padat (7 figur, 9 tabel)
dengan Supplementary ekstensif.

**Anggaran kata yang disarankan (rekomendasi, bukan hasil ukur)** — GfA: Full paper *normally about* 5.000 kata; artikel terbit di korpus umumnya lebih panjang (median 16 halaman), jadi 5.000–6.500 kata teks utama masih wajar bila padat: Introduction 700–900 · Related work 500–800 · Methodology 1.500–2.000 · Experiments & Results 1.500–2.000 · Discussion (termasuk Limitations) 600–900 · Conclusion 120–250.

- Waktu terima → accepted: 65 hari s.d. 12,7 bulan, median ≈ 6 bulan; semua melalui ≥1 revisi.
- Referensi 25–73 (median 47); 15–73% dari 2024 ke atas (median 34%).
- BSPC disitasi 0–8 kali per artikel (median ≈ 2–3). Menyitasi karya BSPC terbaru lazim.
- Highlights tidak terlihat di PDF (tetapi **wajib** saat submisi menurut guide).
- Deklarasi yang selalu ada: competing interest, data availability; CRediT bila >1 penulis.
  GenAI declaration hanya pada sebagian — guide mewajibkannya bila memakai AI.
- Sisa kalimat rebuttal ("as raised in review") tertinggal di 3 artikel — tanda reviewer menuntut statistik, kontrol leakage, dan hedging.

## D. Tabel batas angka MI (bandingkan **per protokol**, jangan campur)

| Dataset | Protokol | Angka korpus terbaik | Sumber | Catatan |
|---|---|---|---|---|
| BCI IV-2a (4-kelas) | Session-to-session (S1 train → S2 test), within-subject | 86,61% κ0,8215 (EAMCCA, korpus E); 84,62% κ0,795 (NeuroGuideNet) | EAMCCA / NeuroGuideNet | GEVD 82,83 ± 3,1; ATCNet 81,20 (re-run GEVD); TMSANet 82,79. Angka ≥86% tanpa set validasi terpisah — lihat bagian F |
| BCI IV-2a | Within-session split, few-shot | 84,6% (100%); 71,0% (25%) | GEVD Table 5 | — |
| BCI IV-2a | Cross-subject LOSO (tanpa data target) | 66,14% ± 11,64 κ0,544 (TVGNet 2026, validasi subjek sumber); 64,98% κ0,533 (NeuroGuideNet) | TVGNet / NeuroGuideNet | gain TVGNet atas baseline terkuat n.s. |
| BCI IV-2a | Supervised cross-subject 80% label target | 85,4% κ0,805 | DA-DST | bukan protokol standar |
| BCI IV-2b (2-kelas) | Session-to-session (S1–3 → S4–5) | 85,05 ± 3,3% | GEVD | ATCNet 82,50 |
| BCI IV-2b | Supervised cross-subject | 89,3% κ0,786 | DA-DST | — |
| BCI IV-2b | Cross-subject LOSO (tanpa data target) | 79,17% ± 8,69 κ0,583 | TVGNet | EEG-CLT 74,4 |
| PhysioNet (4-kelas) | Lintas subjek LMSO (10 subjek uji/fold) | 63,1% ± 5,4 | EEG-CLT (2027) | LOSO tanpa label target belum ada |
| OpenBMI (2-kelas, 54 subj) | Session-to-session | 76,74 ± 3,8% | GEVD | ATCNet 75,30 |
| OpenBMI | Within-session 100/100 | 82,18% κ0,644 | NeuroGuideNet | — |
| OpenBMI | Cross-subject 6 grup | 82,65% κ0,653 | NeuroGuideNet | — |
| PhysioNet EEGMMIDB (4-kelas, 103 subj) | 5-fold stratified trial-level | 79,78 ± 4,8% | GEVD | ATCNet 78,10 |

**Artikel BSPC 2025–2026 di luar korpus**: lihat bagian F (IV-2a sesi→sesi 86–88% tanpa validasi
terpisah; yang bersih ≈82).

**Peringatan angka eksternal.** Tabel ini hanya korpus BSPC 2027. Reviewer juga dapat menyodorkan
angka yang **dilaporkan paper asli** baseline, yang sering lebih tinggi karena protokol lebih
longgar. Contoh: ATCNet (Altaheri dkk., IEEE TII 19(2), 2023) — README resmi kini melaporkan
81,10% IV-2a dengan split train-val-test dan menyebut skrip evaluasi lamanya "does not align
with current best practices"; angka ≈85% paper aslinya berasal dari evaluasi lama itu.
Wajib: catatan "reported in original paper" untuk baseline utama dan penjelasan selisih
run-ulang vs angka asli (pemilihan model pada test, jendela, filter, budget tuning, seed);
mengutip README resmi seperti ini adalah penjelasan yang kuat.

Ambang "melampaui": unggul secara rata-rata **dan** gain berpasangan per subjek signifikan
(Wilcoxon + koreksi) atas baseline terkuat yang **dijalankan ulang** di split yang sama,
serta tidak tertinggal jauh dari angka terbaik yang dilaporkan untuk protokol itu.
Margin di korpus: 1–5 pp (artikel acuan 1,4–2,6 pp). Bila gain kecil atau tidak signifikan,
ikuti pohon keputusan di `standar-eksperimen.md` §11 — korpus juga menerima gain tidak
signifikan (024468 Holm p = 0,074; 024389; 026145) bila nilai tambahnya jelas dan dilaporkan jujur.

## E. 16 artikel tambahan — prior art lintas subjek/Riemannian (dibaca 13 Des 2026)


| Artikel (PII) | Metode | Protokol | Angka utama | Catatan kritis |
|---|---|---|---|---|
| Li 2024 RCA-SPT (S1746809424001022) **prior art Riemannian alignment** | Translasi tangent space ke rerata Riemannian global + transfer parameter Softmax | Cross-subject, 0/5/10/≥18 label target per kelas | 10 label/kelas: 2a 76,02; 2b 79,17; BNCI2015001 64,39 | Hanya subjek 2a {1,3,7,8,9}; λ dituning pada test; tanpa SD; kode ada |
| Zhang 2022 MSGMTL (S1746809422008898) **prior art** | EA → tangent space → metric learning + MMD + pseudo-label | LOSO multi-source, target tanpa label | 2a L/R 76,77 vs MEKT 76,08 | Subjek Cho2017 <60% dibuang; tanpa statistik; margin ≤0,7 pp |
| Huang 2027 DRJMF (S1746809426018860) | Centroid alignment + tangent space ber-delay + joint NMF | LOSO MTS/STS transduktif | 2a (rerata 6 tugas biner, dihitung) 79,67; 2b 71,19; WCCI 81,41 | Hiperparameter dituning pada target; biner; penulis: "offline" |
| Hosseinzadeh 2026 H-ERL (S1746809426000583) | Re-centering + ensemble prototipe + kNN/SVM | LOSO tanpa label | 2a L/R 85,65 (!) | Hiperparameter dioptimasi per subjek → bocor; angka tidak wajar |
| Morvay 2025 WBT (S174680942501403X) | CSP + optimal transport barycenter | LOSO tanpa label | 2a L/R 71,14 (EA 73,53); 4 kelas 53,97; 2b 70,06 | **Kalah dari EA tetapi diterima**; kode ada |
| Liang 2023 MEIS (S1746809423009898) | Re-centering + MMD + seleksi trial/sumber | Single/multi-source; OpenBMI cross-session | 2a L/R MD 77,16; OpenBMI ≈71,9; online sim 71,07 | ρ dituning pada 1/4 target; kode ada |
| Xu 2023 TLA-ACTL (S1746809423005888) | Transfer lintas-kelas, EA per kelas, distilasi | 2a sesi T saja | 4 kelas 72,48 κ0,633 | Parameter dipilih dengan akurasi target |
| He 2026 CDRDA (S1746809426003162) | Adversarial siklik (CycleGAN) | "LOSO" + sesi target ikut training | 2a 82,56 κ0,767; 2b 89,16 | Label target kemungkinan dipakai; baseline disalin |
| Liu 2025 MAgML (S1746809425007578) | ESN + MAML | LOSO few-shot 1–20 | 2a 61,8–70,5; 2b 70,1–78,4 | "Zero-calibration" padahal fine-tune; tanpa statistik |
| Liu 2026 OSFTL-PL (S1746809425018373) | Online source-free, kernel PA + Hedge | LOSO online tanpa label | CBCIC (10 pasien stroke) mistake rate 26,3% | Kalah dari CoTTA di III-4a; diterima ±2 bulan |
| Meng 2026 EAMCCA (S1746809426018264) | EA + CNN multiscale + atensi | Session-to-session + "cross-subject" tak terdefinisi | 2a S2S 86,61 κ0,822; cross-subj 66,24 | Angka abstrak ≠ tabel |
| Yasmeen 2026 brick net (S1746809426007536) | CNN/atensi atas gambar EEG | "Subject-independent" = gabung trial lalu split acak | 2a (5 kanal) 90 | Bocor; tetap diterima |
| Sharma 2026 (S174680942601880X) | EA + ShallowConvNet + AdaBN + TTA, 3 kanal | Cross-dataset | →2a 66,05; →2b 70,62; →IV-1 73,64 | Ablasi sendiri: EA saja > pipeline |
| Xiong 2024 DFBRTS (S1746809424008553) | Filter bank dikotomis + tangent space + CNN | Session-to-session | 2a 78,16 κ0,711; OpenBMI 71,58 | Tanpa validasi (2000 epoch) |
| Ballı 2026 (S1746809426010141) | CSP + LMNN | Within-subject segmen 1 s | PhysioNet 61→72 | Bocor tingkat trial; kode ada |
| Hajhassani 2025 iRPF (S174680942501016X) | Penolakan artefak Riemannian | Per rekaman (bukan MI) | F1 0,96 (EYEAR) | Statistik baik; **efek pada decoding MI tidak diuji**; kode ada |

**Pelajaran venue dari 16 artikel ini**
- BSPC menerima metode yang **tidak unggul** atas baseline sederhana (Morvay < EA; Huang STS kalah di 2b) — bila kontribusi lain jelas.
- Kebocoran (tuning pada target/test, split trial gabungan) **lolos review** di ≥6 dari 16 artikel. Ini peluang untuk kontribusi "evaluasi yang jujur", sekaligus peringatan: reviewer berikutnya bisa lebih ketat.
- Hanya 5/16 merilis kode (Li, Morvay, Liang, Ballı, Hajhassani). Statistik dengan koreksi hanya Huang (FDR), Yasmeen (Bonferroni), Hajhassani (permutasi).
- **Tidak ada** yang menguji: LOSO tanpa data target sama sekali dengan nested selection; kurva kalibrasi k-shot lintas ≥3 dataset; OpenBMI LOSO tanpa label atau PhysioNet lintas subjek; efek penolakan artefak pada decoding MI; adaptasi online Riemannian dengan latensi terukur.

### Tabel batas angka lintas subjek (tambahan untuk tabel D; protokol berbeda — jangan dicampur)

| Dataset | Protokol | Angka jujur di korpus | Angka yang perlu dicurigai |
|---|---|---|---|
| IV-2a 4 kelas | LOSO, target tanpa label | 53,97 (WBT); 60,69 (JDAOT-Mix, dikutip); 64,98 (NeuroGuideNet; di tabel yang sama EEGNet 52,01, EEG-Conformer 61,31, TMSANet 61,95); 66,24 (EAMCCA, protokol tak jelas) | — |
| IV-2a 4 kelas | LOSO + sesi target dipakai | 72,48 (TLA-ACTL); 82,56 (CDRDA) | keduanya memakai info target |
| IV-2a 4 kelas | Few-shot k label | MAgML EEGNet 61,84→68,76, DeepConvNet 63,84→70,45 (1→20 shot); 76,02 (10/kelas, 5 subjek pilihan) RCA-SPT | — |
| IV-2a L/R | LOSO, target tanpa label | 71,14–77,16 (WBT, EA 73,53, MSGMTL 76,77, MEIS 77,16) | 85,65 (H-ERL, tuning per subjek) |
| IV-2b | LOSO | 70,06 (WBT); 71,19 (DRJMF); 77,11 (EAMCCA) | 89,16 (CDRDA, sesi target dipakai) |
| OpenBMI | Lintas subjek, 6 grup × 9 subjek (bukan LOSO) | 82,65 κ0,653 (NeuroGuideNet; EEGNet 75,93) | 82,1 (DA-DST, 80% label target — hampir within-subject) |
| OpenBMI | LOSO tanpa label | **belum ada di korpus** | — |
| PhysioNet | Lintas subjek | **belum ada di korpus** | — |

## F. Pembanding IV-2a sesi→sesi di luar korpus (14 Des 2026, terverifikasi visual ke PDF)

Pencarian: Crossref ISSN 1746-8094, 74 artikel MI sejak Jun 2025 → saring abstrak → 8 dibaca penuh.
Semua angka dicocokkan ke PDF (halaman tercatat saat audit). Semua BSPC.

| Tahun (vol) | Metode, penulis pertama | IV-2a 4-kelas | Seleksi model | Statistik | PII |
|---|---|---|---|---|---|
| 2025 (108) | AMFTCNet, Huang | 87,77 ± 7,45 | **checkpoint "highest classification accuracy" dipakai untuk test, tanpa set validasi** | tidak ada | S1746809425004276 |
| 2026 (128) | EAMCCA, Meng (korpus E) | 86,61, κ0,8215 | 200 epoch tetap; validasi "dimonitor" | paired t | S1746809426018264 |
| 2026 (119) | SCL-AMNet, Deng | 86,46, κ0,81 | tidak dijelaskan | p per baseline (0,0019 < batas Wilcoxon dua sisi n=9; uji tak disebut) | S1746809426004246 |
| 2026 (113) | PMSCNN, Zhang | 86,24 (tanpa SD; κ ditulis 81,68%) | **threshold α dipilih dari puncak akurasi test (Fig. 9)** | tidak ada | S1746809425017458 |
| 2026 (119) | FSTAM-net, Fu | 86,07 ± 8,54, κ0,81 | tidak dijelaskan; EA | p < 0,01 vs baseline | S1746809426004702 |
| 2025 (106) | CKRLNet, Guo | 83,53 ± 11,40, κ0,7579 | — | paired t per baseline | S1746809425002678 |
| 2026 (119) | BAFTCNet, Chen | 83,30 ± 8,08, κ0,778 | protokol campuran (dua tahap + 5-fold) | "p test" per baseline | S1746809426004015 |
| 2027 (132) | **GEVD, Li (acuan A)** | **82,83 ± 3,1** | **20% train = validasi** | Wilcoxon + BH, CI bootstrap, effect size | S1746809426024547 |
| 2026 (116) | TVGNet, Yao | 82,07 ± 9,43, κ0,756 | **20% train = validasi** | p per baseline (p=0,0001, uji tak disebut) | S1746809426001552 |
| 2026 (127) | PTFCA, Zhou | 79,6 ± 10,9 (S1→S2, 5 seed); 84,2 ± 9,9 CV dalam sesi | — | paired t | S1746809426016034 |

**Pelajaran untuk audit naskah:**
- Kelompok 86–88% tidak punya set validasi terpisah; dua terbukti memilih di test (AMFTCNet checkpoint,
  PMSCNN threshold). Yang protokol seleksinya bersih (TVGNet, Li 2027) ≈82. Selisih ~3–4 pp = optimisme
  seleksi, polanya sama dengan ATCNet (≈85 evaluasi lama vs 81,10 README resmi).
- Jangan jadikan 86–88% target yang wajib dilampaui. Naskah wajib menyatakan cara seleksi model dan,
  bila membandingkan dengan angka ini, menandainya "reported in original paper; model selection on the
  evaluation session not excluded" atau menjalankan ulang dengan protokol sendiri.
- Statistik di kelompok ini lemah (p per baseline tanpa koreksi, nama uji sering hilang, p di bawah batas
  Wilcoxon n=9). Statistik model Li 2027 tetap standar minimum.

## G. Pembanding IV-2b, OpenBMI, PhysioNet + tanda protokol (14 Des 2026, terverifikasi ke PDF)

Tanda: ✓ validasi dari data latih · ⛔ seleksi di test ·
⚠️T sesi test tanpa label ikut dipakai (normalisasi per rekaman, EA, adaptasi domain) · ⚠️L label target ·
❓ seleksi tak dijelaskan · ✗ protokol lain (sesi tercampur, dalam sesi, jendela tumpang tindih).

| Dataset (protokol acuan A) | Acuan A | Pembanding bersih ✓ | Tertinggi lain (tanda) | Tidak sebanding |
|---|---|---|---|---|
| IV-2a S1→S2 | 82,83 ± 3,1 (✓, ⚠️T) | TVGNet 82,07 ± 9,43 | AMFTCNet 87,77 (⛔); EAMCCA 86,61, FSTAM-net 86,07, CKRLNet 83,53 (⚠️T) | MS-PIFNet (✗) |
| IV-2b S1–3→S4–5 | 85,05 ± 3,3 (✓, ⚠️T) | **TVGNet 87,10 ± 9,78; EEG-CLT 87,1 ± 9,2** | FSTAM-net 89,61, EAMCCA 89,42, CKRLNet 88,52 (⚠️T); AMFTCNet 88,26 (⛔) | CD3Net 89,21, MViT (✗); DA-DST 89,3, GCN-multiDA 87,79 (⚠️L) |
| OpenBMI S1→S2 | 76,74 ± 3,8 (✓, ⚠️T, jendela [0,8) s) | PTFCA 74,1 ± 14,1 (gabung dua arah) | SCL-AMNet 72,59, DFBRTS 71,58 (❓) | NeuroGuideNet 82,18, PTFCA-CV 81,2 (✗ dalam sesi); DA-DST 82,1 (⚠️L) |
| PhysioNet 4 kelas, 5-fold trial | 79,78 ± 4,8 | — tidak ada | — | Ballı 71,54 (2 kelas); DSCNN-ELM 97,88 (✗ bocor) |

**Pelajaran untuk audit naskah:**
- **Angka mentah antarartikel tidak sebanding walau protokol sama**, karena pipeline (normalisasi, jendela, filter)
  berbeda. Contoh: baseline yang sama di IV-2b — EEGNet 76,66 (tabel acuan A) vs 84,34 (TVGNet); ATCNet 82,50 vs
  83,30–87,96. Acuan A "di bawah" pembanding bersih di 2b (85,05 vs 87,1) tetapi gain-nya dalam pipeline sendiri
  signifikan (+2,55 pp atas ATCNet, W/T/L 9/0/0). Bukti metode yang sah = gain atas baseline yang dijalankan ulang
  di pipeline yang sama, bukan peringkat angka tabel.
- **SD antar-subjek kecil (3–5) pada acuan A juga ada di baseline-nya** (ATCNet ±4,2 di 2b), sedangkan artikel lain
  ±8–10: sifat pipeline, bukan keunggulan metode. Jangan menargetkan SD kecil.
- **EA/adaptasi domain yang menyentuh sesi test** (FSTAM-net, EAMCCA, CKRLNet) dan **normalisasi per rekaman**
  (acuan A) sama-sama transduktif (⚠️T). Lazim di BSPC, tetapi harus dinyatakan; versi kausal (statistik hanya dari
  data latih) menjadi pembeda.
- Klaim "melampaui [artikel acuan]" hanya kuat bila acuan dijalankan ulang di pipeline naskah. Bila hanya mengutip
  angka, tulis posisinya per dataset (setara/di bawah/di atas) beserta tanda protokolnya.
- Celah terbuka: LOSO tanpa label target untuk OpenBMI dan PhysioNet 4 kelas belum ada di BSPC; batas LOSO bersih
  IV-2a 66,14 dan IV-2b 79,17 (TVGNet, gain n.s.).
