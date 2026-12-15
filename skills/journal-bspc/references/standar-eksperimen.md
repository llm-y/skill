# Standar eksperimen: bar minimum untuk melampaui korpus BSPC

Tiap butir diberi label: **[F]** Fatal bila dilanggar · **[W]** Wajib (standar korpus) · **[P]** Pembeda (jarang di korpus, menaikkan peluang).

## 1. Dataset

- [W] ≥2 dataset publik MI; disarankan 3–4: **BCI IV-2a** (wajib, 9 subj, 22 ch, 4-kelas), **BCI IV-2b** (9 subj, 3 ch bipolar), **OpenBMI/Lee2019** (54 subj, 62 ch), **PhysioNet EEGMMIDB** (103 subj, 64 ch). Kombinasi persis seperti artikel acuan memudahkan perbandingan langsung.
- [P] Total subjek ≥150 (acuan: 175) → gunakan angka ini di abstrak.
- [W] Tabel dataset: subjek, kanal, Fs, kelas, sesi, trial/kelas, jendela epoch (detik relatif onset), split.
- [P] Dataset tambahan berbeda karakter (low-channel, dry-EEG, data klinis/stroke) dengan pernyataan etik.

## 2. Protokol dan leakage

- [F] Protokol dinyatakan eksplisit di Methods **dan** di abstrak; sebutkan juga apa yang *bukan* dicakup (mis. "not calibration-free").
- [F] Split dilakukan **sebelum** windowing/augmentasi; statistik normalisasi, referensi Riemannian, CSP, generator, seleksi fitur, dan hiperparameter hanya dari data train/validasi.
- [F] Tidak memilih epoch/checkpoint dari test ("peak accuracy"); seleksi pakai validasi (mis. 20% stratified dari train).
- [F] Tidak memilih hiperparameter/threshold dari sapuan yang dievaluasi pada test (contoh BSPC: PMSCNN memilih
  α dari puncak akurasi test, AMFTCNet menyimpan checkpoint "highest classification accuracy" tanpa set
  validasi — keduanya 86–88% pada IV-2a, sedangkan TVGNet dengan validasi 20% = 82,07; korpus-bspc.md §F).
- [W] **EA, adaptasi domain, atau pseudo-label yang memakai sesi test tanpa label** = transduktif, setara kelasnya
  dengan normalisasi per rekaman: nyatakan eksplisit, laporkan versi kausal (statistik/referensi hanya dari data
  latih) sebagai hasil utama atau minimal sebagai analisis tambahan (contoh BSPC: FSTAM-net, EAMCCA, CKRLNet;
  korpus-bspc.md §G).
- [W] Bila tabel pembanding memuat angka literatur yang cara seleksinya tidak jelas, beri catatan
  ("reported in original paper") dan nyatakan cara seleksi model sendiri dalam satu kalimat di Methods.
- [W] Protokol utama MI: **session-to-session within-subject** (IV-2a S1→S2; IV-2b S1–3→S4–5; OpenBMI S1→S2).
- [P] Protokol kedua: **LOSO / cross-subject** (subjek baru) — artikel acuan tidak punya ini; ini pembeda terbesar.
- [P] Few-shot/kalibrasi: 10/25/50/75/100% data train, kurva vs baseline.
- [P] Nested tuning (inner loop) dan kuantifikasi optimisme non-nested (contoh korpus 025681, epilepsi: evaluasi non-nested +2,74 pp lebih optimis).
- [F] **Statistik gabungan**: z-score/normalisasi memakai mean/SD seluruh dataset atau gabungan sesi train+test, lalu split sesudahnya — data test ikut membentuk transformasi train.
- [F] **Split acak tingkat trial yang mencampur sesi** (mis. 80/20 dari S1+S2) tanpa dinyatakan sebagai protokol within-session dan tanpa dibandingkan dengan angka protokol yang sama.
- [W] **Standardisasi per rekaman** memakai statistik rekaman itu sendiri (termasuk test) lazim di korpus (artikel acuan melakukannya), tetapi harus **dinyatakan** dan diakui tidak kausal untuk online; yang [F] adalah statistik dari data test yang dipakai untuk melatih/memilih model.
- [W] **Jendela epoch** dinyatakan per dataset; samakan dengan pembanding sebelum membandingkan angka (acuan memakai OpenBMI [0, 8) s yang mencakup 4 s pasca-imajinasi).
- [F] **Kebocoran dari riwayat tuning (khusus perluasan paper konferensi)**: bila hiperparameter versi konferensi dipilih sambil melihat sesi test IV-2a, test itu sudah "terlihat". Nyatakan riwayat tuning, pilih hiperparameter baru hanya dari validasi, dan/atau tambahkan dataset/protokol yang belum pernah disentuh.

## 3. Baseline

- [F] Angka baseline dari literatur dengan protokol lain tidak boleh dicampur dalam tabel yang sama tanpa catatan kaki per baris.
- [W] Angka literatur dengan protokol sama pun belum tentu sebanding (pipeline berbeda: baseline EEGNet IV-2b 76,66
  vs 84,34 di dua artikel BSPC). Klaim "melampaui [artikel acuan]" harus didukung run ulang acuan dan baseline di
  pipeline naskah; bila hanya mengutip, tulis posisi per dataset dan bedanya pipeline. Bila angka baseline run ulang
  jauh di bawah literatur, beri penjelasan (split, jendela, seleksi model).
- [W] ≥6–10 baseline **dijalankan ulang** di split, jendela, dan seed yang sama: klasik (CSP+LDA, FBCSP+SVM, TS+SVM/MDM), DL kanonik (EEGNet, ShallowConvNet, DeepConvNet), kuat (ATCNet, EEG-Conformer, FBCNet/IFNet), terbaru 2024–2026 (TMSANet, CTNet, EEG-ConvMamba, atau yang setara).
- [P] Satu baseline foundation/pretrained (LaBraM/CBraMod/EEGPT) bila relevan, atau argumen tertulis mengapa dikecualikan (data di luar kalibrasi subjek).
- [P] Bila metode adalah augmentasi/regularisasi: baseline augmentasi pesaing (geodesic interpolation, RGP-VAE/wrapped Gaussian, GAN/diffusion) di backbone yang sama.
- [W] Supplementary: versi kode, grid tuning, jadwal training tiap baseline.

## 4. Metrik dan pelaporan

- [W] Akurasi **dan Cohen's kappa** (MI), mean ± SD antar subjek; catat chance level (25%/50%).
- [W] Tabel per subjek (main text atau Supplementary).
- [P] Macro-F1; confusion matrix ter-normalisasi baris; ITR bila klaim BCI online.
- [W] Konsistensi: akurasi dan kappa harus koheren (κ = (p−1/K)/(1−1/K) untuk kelas seimbang). Periksa sebelum submit.

## 5. Statistik

- [F] Klaim "outperforms/significant" tanpa uji statistik.
- [W] Unit analisis = subjek. Uji berpasangan **Wilcoxon signed-rank dua-sisi** vs baseline terkuat (dan vs semua baseline sebagai keluarga).
- [W] Koreksi multipel (Holm atau Benjamini–Hochberg) — sebutkan keluarga ujinya.
- [P] Effect size (dz, rank-biserial, atau Cliff's δ) + **CI bootstrap 95% subjek-level** untuk mean gain + **W/T/L** (menang/seri/kalah per subjek).
- [P] ≥5 seed; rata-rata seed di dalam subjek sebelum uji.
- [W] Waspadai batas Wilcoxon: n=9 dua-sisi exact minimum p = 0,0039. Jangan laporkan p lebih kecil dari yang mungkin; untuk IV-2a/2b andalkan CI bootstrap dan W/T/L, dan dataset besar (OpenBMI, PhysioNet) untuk kekuatan uji.

## 6. Ablasi

- [W] Hapus modul satu per satu + hapus tiap term loss, dengan backbone/klasifier akhir **tetap** (pisahkan efek klasifier dari efek ide).
- [P] **Ablasi kontrol-ide**: ganti komponen inti dengan versi "bodoh" (prior vs acak, AIRM vs Euclidean, loss GEVD vs L2 biasa, fusi geodesik vs konveks).
- [P] Ablasi di ≥2 dataset (korpus hampir selalu hanya IV-2a).
- [W] Sensitivitas hiperparameter utama (bobot loss, rasio augmentasi, dimensi laten, jendela).

## 7. Kompleksitas dan deployability

- [W] Tabel: params, FLOPs per trial, latensi inferensi CPU & GPU (input sama, hardware disebut, warm-up + n repetisi), memori.
- [P] Biaya kalibrasi/training (median n repetisi) — artikel acuan melaporkan; ikuti.
- [P] Kompleksitas asimtotik per tahap; latensi di perangkat edge (Raspberry Pi/Jetson) bila klaim real-time.

## 8. Interpretabilitas dan validasi neurofisiologis

- [W] Kaitkan dengan ERD/ERS: mu (8–12/13 Hz) & beta (13–30 Hz), C3/Cz/C4, kontralateral.
- [P] **Kuantitatif**: masking band (penurunan akurasi saat mu/beta dihapus vs band kontrol), masking kanal, topomap pola CSP/saliency rata-rata subjek, uji terhadap null (shuffle/random), sanity check (randomisasi bobot).
- [W] t-SNE hanya pelengkap; sertakan metrik klaster di ruang asli (silhouette) dan hedge "qualitative".

## 9. Batas keberlakuan (pembeda kuat)

- [P] Diagnostik kapan metode **tidak** membantu (artikel acuan: gain hilang pada pergeseran kovarians besar). Reviewer BSPC memberi nilai tinggi pada kejujuran ini.
- [W] Subseksi Limitations bernomor dengan cakupan bukti (protokol mana yang belum diuji).

## 9b. Pelaporan pra-pemrosesan EEG (wajib lengkap; reviewer menanyakan yang hilang)

Per dataset: jumlah subjek & eksklusi (alasan), kanal & montase, referensi, Fs asli → resampling,
filter (jenis, orde, pita, zero-phase atau tidak), notch, penanganan artefak (ICA/threshold/
tidak ada — **nyatakan bila tidak ada**), re-referencing, alignment (EA/RA atau tidak), jendela
epoch relatif onset (detik; endpoint inklusif/eksklusif), jumlah trial per kelas setelah
eksklusi, normalisasi (statistik dari mana), augmentasi (diterapkan juga ke baseline?).
Acuan 024547 menyatakan eksplisit apa yang **tidak** dilakukan ("No additional notch filter,
common-average re-referencing, Euclidean alignment, or Riemannian alignment is applied").

## 9c. Templat detail implementasi

Optimizer + learning rate + weight decay; batch size; epoch & kriteria berhenti; seleksi
checkpoint (validasi, bukan test); jumlah seed dan cara agregasi; hiperparameter default dan
cara memilihnya (grid pada validasi); waktu training; hardware (GPU/CPU model); versi
perangkat lunak (Python, PyTorch, MNE, pyRiemann, Braindecode/MOABB). Baseline: sumber kode,
versi, tuning yang sama-adil. Taruh rincian panjang di Supplementary.

## 9d. Menulis statistik di dalam kalimat

- Sebutkan uji, sisi, unit, koreksi, dan pembanding sekali di Methods ("Subject-level two-sided Wilcoxon signed-rank tests against the strongest baseline, with Benjamini–Hochberg correction across datasets").
- Di Results: angka efek dulu, lalu ketidakpastian, lalu uji: "Paired gains over ATCNet range from 1.44 to 2.55 pp, with positive 95% CIs and BH-adjusted *q* < 0.01 on every dataset (Table 4)."
- Format: *p* = 0.012 (tiga desimal); *p* < 0.001 (jangan "p = 0.000"); laporkan statistik uji bila ruang cukup (*W* = 3, *z* = −2.43); effect size dengan simbolnya (*d*_z = 0.76; *r* = 0.56); CI sebagai "[0.85, 2.45]".
- Jangan menulis "significantly" tanpa uji; jangan menyebut tren non-signifikan sebagai temuan.
- Laporkan juga hasil yang tidak signifikan dan subjek yang memburuk (W/T/L) — korpus yang paling kuat melakukannya.

## 9e. Pelaporan khusus MI

- **Chance level adjusted**: dengan sedikit trial uji, chance empiris lebih tinggi dari 1/K (Müller-Putz dkk., 2008). Laporkan ambang signifikansi chance (mis. binomial, α = 0.05) per dataset, terutama per subjek.
- **ITR** wajib bila mengklaim BCI online/real-time/keputusan cepat: ITR (bits/min) = [log2 K + P log2 P + (1−P) log2((1−P)/(K−1))] × 60/T, dengan T durasi per keputusan (detik, termasuk jeda bila relevan). Sitasi Wolpaw dkk. (2002).
- **Keseimbangan kelas & penolakan trial**: laporkan jumlah trial per kelas setelah eksklusi; IV-2a memiliki trial bertanda artefak — nyatakan dibuang atau dipertahankan, dan samakan untuk semua baseline.
- **Metrik per kelas**: confusion matrix ter-normalisasi baris + recall per kelas (lidah/kaki sering terendah di IV-2a); bahas kelas yang lemah.

## 10. Reproduksibilitas

- [W] Data availability: link semua dataset publik (Option C: deposit atau pernyataan).
- [P] Kode + konfigurasi di GitHub/Zenodo saat submisi (bukan "upon request").
- [W] Seed, versi pustaka (PyTorch, MNE, pyRiemann), GPU/CPU.
- [P] Paket reproduksi: berkas lingkungan terkunci (`requirements.txt`/`environment.yml` dengan versi), daftar seed, **indeks split** per subjek/fold disimpan, skrip satu-perintah per tabel, lisensi; arsipkan rilis GitHub ke Zenodo untuk DOI (buat DOI saat submisi, perbarui rilis saat revisi; cantumkan DOI versi di Data availability).

## Daftar cek ringkas "melampaui GEVD-stable (S1746809426024547)"

1. Empat dataset yang sama + protokol session-to-session yang sama → bandingkan angka langsung.
2. Tambah kappa + LOSO/subjek baru (tidak ada di acuan).
3. Sertakan acuan itu sendiri (atau komponennya) sebagai baseline bila kode tersedia (GitHub RiemCSP).
4. Gain berpasangan dengan CI bootstrap + W/T/L + Holm/BH; ≥5 seed.
5. Ablasi kontrol-ide di ≥2 dataset.
6. Biaya: latensi ≤ ~1 ms CPU atau argumen trade-off; laporkan biaya kalibrasi.
7. Diagnostik batas keberlakuan + Limitations jujur.

## 11. Pohon keputusan bila metode tidak unggul jelas

Korpus menerima gain kecil/tidak signifikan (024468, 024389, 026145) bila klaimnya disesuaikan.
Pilih satu jalur dan tulis klaim sesuai jalur itu — jangan menutupi hasil.

1. **Unggul signifikan di ≥ sebagian besar dataset** → klaim superioritas berpasangan, laporkan dataset yang tidak signifikan apa adanya.
2. **Setara akurasi, unggul di dimensi lain** (latensi, params, waktu kalibrasi, data kalibrasi lebih sedikit, robustness lintas sesi) → uji **non-inferiority** dengan margin yang ditetapkan sebelum melihat hasil (mis. δ = 1 pp; contoh korpus 023724), lalu uji superioritas pada dimensi yang unggul.
3. **Unggul hanya saat data sedikit / kondisi tertentu** → jadikan kondisi itu klaim utama (kurva few-shot, stress test), akui hasil setara pada data penuh.
4. **Tidak unggul** → reposisi sebagai studi analisis/batas (mekanisme, kapan metode gagal, rekomendasi protokol; contoh korpus 025723, 025681), atau pertimbangkan Short communication / Technical note.
Dalam semua jalur: W/T/L, CI, dan subjek yang memburuk tetap dilaporkan.

## 12. Triase bila komputasi atau hasil terbatas

Urutan pengerjaan (berhenti di mana pun, naskah tetap koheren):
1. IV-2a session-to-session, 5 seed, metode usulan + set baseline minimum: **FBCSP+SVM, TS+SVM (pyRiemann), EEGNet, ATCNet, satu model 2024–2026, dan versi konferensi** — pakai implementasi MOABB/Braindecode dengan budget tuning yang sama.
2. Uji berpasangan + CI + W/T/L; tabel kompleksitas (murah).
3. Ablasi inti + ablasi kontrol-ide di IV-2a.
4. OpenBMI (54 subjek — kekuatan statistik terbesar per biaya) dan IV-2b (3 kanal, murah).
5. LOSO pada IV-2a dan OpenBMI.
6. PhysioNet (103 subjek; paling mahal), few-shot, interpretabilitas kuantitatif, baseline tambahan.
Perkiraan biaya: catat GPU-jam per (dataset × metode × seed) dari run pertama IV-2a, lalu kalikan; IV-2a ≈ 9 subjek, OpenBMI ≈ 6× subjek IV-2a, PhysioNet ≈ 11×.
