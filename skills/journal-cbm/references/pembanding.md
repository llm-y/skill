# Enam paper CBM pembanding

DOI dicek ke Crossref (13 Desember 2026): judul lengkap, volume, dan nomor artikel cocok.

| Kode | Paper | Rujukan | Pola yang ditiru |
| :--- | :--- | :--- | :--- |
| Borra24 | *SpeechBrain-MOABB: An open-source Python library for benchmarking deep neural networks applied to EEG signals* | CBM 182 (2024) 109097, doi:10.1016/j.compbiomed.2024.109097 | Paper *toolkit*: bab arsitektur sendiri, cuplikan kode, keterbatasan sebagai subbab |
| Sonmez26 | *Comparative evaluation of tabular-to-image deep learning pipelines for EEG-based epileptic seizure recognition: A comprehensive benchmark with statistical analysis and explainable AI* | CBM 214 (2026) 111896, doi:10.1016/j.compbiomed.2026.111896 | Kontribusi (i)–(v), statistik berpasangan + Holm + *effect size*, hasil negatif "terbatas", pernyataan akhir lengkap |
| DelPup25 | *The role of data partitioning on the performance of EEG-based deep learning models in supervised cross-subject analysis: A preliminary study* | CBM 196 (2025) 110608, doi:10.1016/j.compbiomed.2025.110608 | Pedoman praktik bernomor di Discussion, skala bukti disebut eksplisit |
| Leinonen24 | *Empirical investigation of multi-source cross-validation in clinical ECG classification* | CBM 183 (2024) 109271, doi:10.1016/j.compbiomed.2024.109271 | Related work terpisah, metrik untuk menilai metode evaluasi itu sendiri |
| Rangaiah26 | *Duplicate leakage and evaluation integrity on a public synthetic sleep-health tabular dataset: A methodological case study* | CBM 216 (2026) 111943, doi:10.1016/j.compbiomed.2026.111943 | Kalibrasi klaim sampai ke judul subbab, hasil negatif sebagai kontribusi |
| Tohka21 | *Evaluation of machine learning algorithms for health and wellness applications: A tutorial* | CBM 132 (2021) 104324, doi:10.1016/j.compbiomed.2021.104324 | Penjelasan konsep evaluasi, uji hipotesis yang benar |

PDF-nya berhak cipta dan tidak disertakan. Untuk mengukur ulang profil gaya, unduh PDF teks lengkap lewat akses institusi, lalu:

```sh
python3 -I <skill journal-style>/scripts/style_profile.py --pdf Borra24.pdf Sonmez26.pdf ... --tex folder-naskah/
```

## Contoh kalimat dari pola pembanding

- Hasil nol bukan bukti kesetaraan (Sonmez26): "*a power limitation ... rather than evidence of equivalence*". Pakai TOST bila
  mengklaim kesetaraan.
- Hasil negatif sebagai kontribusi (Rangaiah26): "*a tested negative result*".
- Kalibrasi apa yang bukan klaim paper, di Limitations atau Conclusion (Borra24): "*not intended as a replacement or competitor*".
- Skala bukti eksplisit (DelPup25): "*more than 100,000 models*".
- Rujukan Supplementary di caption (Sonmez26): "*Table S22 of the Supplementary Material*".
