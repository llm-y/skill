# Scope BSPC dan posisi kebaruan

## 1. Aims & scope (ringkasan Guide for Authors, diambil 13 Des 2026)

- BSPC = jurnal resmi EAMBES. Menerbitkan riset orisinal yang memajukan **teori, metodologi,
  dan aplikasi** pemrosesan sinyal/data untuk memahami, memodelkan, dan memperbaiki kesehatan.
- Topik eksplisit yang relevan: pemrosesan EEG/EMG/MEG dll.; ML/DL & statistik untuk sinyal
  biomedis; metode time–frequency, adaptif, nonlinear, data-driven; **BCI dan neuroteknologi**;
  kualitas sinyal, artefak, robustness; sistem real-time/embedded dan validasi klinis/translasi;
  sistem closed-loop/feedback.
- Penekanan pembeda BSPC: bukan hanya analisis sinyal, tetapi **bagaimana hasilnya dipakai
  untuk keputusan, umpan balik, dan kontrol**. Tantangan yang disebut: noise,
  non-stasioneritas, dimensi tinggi, multimodalitas, personalisasi, real-time,
  interpretabilitas, relevansi translasional.
- Jenis artikel: Full paper (~5.000 kata), Short communication (~2.000), Technical note
  (~5.000, ≤5 ilustrasi), Review (~10.000; disarankan kontak EiC), Perspective (undangan).
- Review: **single anonymized** (nama penulis boleh di naskah; sitasi diri boleh terbuka).

## 2. Uji out-of-scope (target: semua "ya"; "parsial" = Wajib diperbaiki, "tidak" = Fatal)

1. Apakah ada **masalah sinyal** yang dinamai (mis. kovarians tidak stabil pada data kecil,
   non-stasioneritas antar-sesi, variabilitas antarsubjek, latensi keputusan) — bukan
   sekadar "akurasi belum optimal"?
2. Apakah metode **memanfaatkan struktur EEG** (spasial/spektral/geometri SPD/ERD-ERS/
   neuroanatomi) dan argumennya ditulis?
3. Apakah ada keterkaitan ke **penggunaan** (kalibrasi lebih singkat, keputusan lebih cepat,
   deployable, kontrol perangkat, rehabilitasi)?
4. Apakah hasil divalidasi pada **data manusia nyata** (dataset publik standar / klinis)?
5. Apakah kontribusi utamanya **metode** (bukan hanya aplikasi pipeline lama ke dataset baru)?

Gagal di 1–2 ⇒ risiko desk reject "out of scope / limited novelty". Gagal di 3 ⇒ tidak fatal,
tetapi tambahkan subseksi implikasi kalibrasi/inferensi (contoh: GEVD paper §5.4).

## 3. Peta MI di BSPC 2025–2027 (46 judul MI dari 100 hasil teratas "motor imagery EEG decoding")

Kluster dan contoh judul (disingkat):
- **Arsitektur hybrid DL (paling jenuh)**: EEG-CLT (CNN-sLSTM-Transformer), CNN–Transformer
  hybrid, STIT-SD (Transformer + self-distillation), DESAnet, EAMCCA, MS-PIFNet,
  Adaptive Frequency-Aware Transformer, EEG-ConvMamba, EEGNeX+SE-TA, cosine convolution,
  modular brick-structured network, dual-layer state space net, FSTAM-net, BAFTCNet,
  EEG-SCConvNet, SAMGCN, TVGNet, NeuroGuideNet, PALMNet, spiking NN (2 judul).
- **Domain adaptation / cross-subject**: dual-regularized joint matching, heterogeneous
  settings, adaptive spatial–temporal attention DA, GCN-multiDA, cyclic deep representation
  DA, ensemble representation subject-independent, DA dual-stream transformer.
- **Fitur/sinyal klasik & seleksi**: principal time–frequency component analysis,
  multi-band CSP-AL-CWT, kolaborasi time period & band, few-shot channel selection
  (wavelet scattering), electrode "fat" reduction, microstate lower-limb.
- **Data kecil / augmentasi / geometri**: GEVD-stable Riemannian covariance augmentation.
- **Aplikasi & sistem**: smart vehicle window, dry EEG + training singkat, rehabilitasi
  lower-limb online, real-time progressive window.
- Review: comprehensive review of DL for MI EEG (Mei 2026) — **wajib disitasi**.

Implikasi: editor BSPC melihat "network baru untuk IV-2a" hampir tiap minggu. Kebaruan harus
dinyatakan sebagai **mekanisme + masalah sinyal + bukti terisolasi**, bukan nama arsitektur.

## 4. Pola kebaruan yang masih segar (dan cara membuktikannya)

| Pola | Mengapa segar | Bukti minimum |
|---|---|---|
| Regularisasi/loss yang diturunkan dari teori sinyal (perturbasi GEVD, stabilitas subspace, geometri SPD) | Korpus hanya punya 1 contoh; reviewer suka motivasi formal | Proposisi + ablasi loss on/off dengan modul lain tetap + diagnostik batas keberlakuan |
| Efisiensi kalibrasi (few-shot, kurva 25/50/75/100%) | Masalah praktis BCI; gain membesar saat data sedikit | Kurva training-size vs baseline klasik & DL, uji berpasangan per titik |
| Ketahanan lintas sesi/subjek dengan protokol jujur | Banyak paper memakai protokol "setengah within" | Session-to-session + LOSO, all directional pairs, nested tuning |
| Prior neurofisiologis yang **diuji vs kontrol acak** | NeuroGuideNet menunjukkan prior vs random partition meyakinkan | Ablasi prior vs acak vs hemisfer + topomap mu/beta |
| Deployability terukur (latensi CPU/edge, params ≤50K) | Hanya 1 paper mengukur perangkat edge | Tabel params/FLOPs/latensi CPU-GPU (+ edge bila bisa), biaya kalibrasi |
| Interpretabilitas yang diuji (null model, masking band/kanal, sanity check) | Mayoritas korpus hanya t-SNE/Grad-CAM naratif | Masking band (mu/beta drop) + kanal C3/C4/Cz + uji vs null acak |
| Keputusan/kontrol (early decision, confidence/abstention) | Sesuai penekanan "control" BSPC | Trade-off akurasi–latensi, ITR, coverage–abstention |

## 4b. Prior art yang wajib disitasi untuk kerja Riemannian lintas subjek

- **Li 2024 RCA (S1746809424001022)** — translasi di tangent space ke rerata Riemannian global; paling dekat dengan "alignment Riemannian" apa pun. Klaim kebaruan harus dibedakan secara eksplisit (mis. RCA memakai rerata global dan Softmax ber-label; usulan baru = …).
- **Zhang 2022 MSGMTL (S1746809422008898)** — EA + tangent space + metric learning multi-source.
- **Liang 2023 MEIS (S1746809423009898)** — re-centering + seleksi trial/sumber (negative transfer).
- **Huang 2027 DRJMF (S1746809426018860)** — centroid alignment + tangent space + NMF, transduktif.
- **Hosseinzadeh 2026 H-ERL (S1746809426000583)**, **Morvay 2025 WBT (S174680942501403X)** — re-centering/OT tanpa label.
- **Hajhassani 2025 iRPF (S174680942501016X)** — bila mengklaim ketahanan artefak tanpa membuang trial.
Detail dan celah tiap artikel: `korpus-bspc.md` bagian E.

## 5. Pernyataan posisi (template)

> *Gap*: [masalah sinyal spesifik] menyebabkan [kegagalan terukur, mis. rotasi filter CSP / drift antar-sesi], yang tidak ditangani oleh [keluarga metode A] karena [alasan] maupun [keluarga B] karena [alasan].
> *Mekanisme*: Kami mengusulkan [nama], yang [mekanisme inti satu kalimat], sehingga [efek pada sinyal/statistik].
> *Bukti*: Pada [N] benchmark publik ([daftar], [total] subjek) di bawah [protokol], [nama] memperoleh [angka] dengan gain berpasangan [x–y pp, CI] atas [baseline terkuat]; ablasi menunjukkan [komponen kunci] menyumbang [z pp], dengan biaya [latensi/params].

Uji kalimat posisi: bila nama arsitektur dihapus dan kalimatnya masih bermakna, posisinya kuat.
