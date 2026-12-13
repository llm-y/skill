---
name: manuscript-proposal
description: >
  Research proposal, thesis, or dissertation proposal rules on top of manuscript-integrity: planned work in future tense, no fabricated preliminary results, feasibility, risk and fallback narrative, defence preparation. Use when drafting or checking a research proposal or chapters 1-3 of a thesis/dissertation. Kata kunci: proposal penelitian, disertasi, tesis, bab 1-3.
license: GPL-3.0
---

> Skill ini dibangkitkan dari llm-y/instruction `manuscript/proposal.md` (https://raw.githubusercontent.com/llm-y/instruction/main/manuscript/proposal.md); sunting di sana, bukan di sini. Rujukan "core" atau "Bagian N" di bawah berarti skill `manuscript-integrity` (atau instruksi proyek bila core itu sudah ada di `AGENTS.md`/`CLAUDE.md`); baca dulu bila belum.

# Overlay: Proposal Penelitian, Disertasi & Tesis

Overlay untuk proposal penelitian, disertasi, dan tesis. **Pakai bersama
[`README.md`](https://raw.githubusercontent.com/llm-y/instruction/main/manuscript/README.md) (core)** — aturan integritas, de-AI, istilah, dan
figure ada di sana; file ini hanya menambah yang spesifik proposal/karya
akhir studi.

> **Adaptasi aturan core untuk fase proposal:** aturan "setiap angka
> tertelusur ke run nyata" (core Bagian 2) berlaku untuk angka dari
> LITERATUR dan data pendahuluan; proposal BELUM punya hasil eksperimen
> sendiri. Karena itu: JANGAN menulis (apalagi mengarang) angka hasil untuk
> eksperimen yang belum dijalankan — tulis sebagai **target/hipotesis**
> dengan dasar sitasi. Saat fase eksperimen dimulai, aturan penuh core
> Bagian 2 langsung berlaku.

---

## P1. Struktur mengikuti template institusi (WAJIB)

1. **Ikuti template resmi prodi/institusi secara harfiah** — urutan bab,
   penomoran, margin, gaya sitasi, halaman pengesahan. Simpan template di
   repo dan rujuk (mis. `{Template_Proposal_Institusi.docx}`).
   Ketidakpatuhan format adalah temuan termudah bagi penguji.
2. **Struktur lazim proposal** (sesuaikan dengan template): BAB 1 Pendahuluan
   (latar belakang, rumusan masalah, pertanyaan riset, tujuan, batasan/scope,
   kontribusi), BAB 2 Tinjauan Pustaka (positioning, bukan katalog), BAB 3
   Metodologi (rencana eksperimen, jadwal, risiko).
3. **Rumusan masalah → pertanyaan riset → tujuan → metode harus saling
   mengunci satu-ke-satu.** Setiap pertanyaan riset punya metode yang
   menjawabnya dan kriteria keberhasilan yang terukur; tidak ada tujuan
   yang menggantung tanpa rencana eksperimen.
4. **Konsistensi internal:** istilah, notasi, dan klaim identik di semua bab;
   ringkasan/abstrak konsisten dengan body. Istilah kunci yang sudah
   disepakati (daftar istilah) berlaku juga di gambar dan tabel.

## P2. Rencana eksperimen & feasibility (WAJIB di metodologi)

1. **Rencana eksperimen konkret, bukan aspirasi:** dataset yang SUDAH
   dipastikan bisa diakses, baseline yang akan dilawan (dan protokolnya),
   metrik + kriteria keberhasilan terukur, rencana ablasi, dan uji statistik
   yang akan dipakai — ditulis SEBELUM eksperimen dijalankan.
2. **Scope realistis untuk durasi studi.** Penguji menyerang feasibility:
   petakan tahapan ke timeline (per semester), tandai jalur kritis, dan
   definisikan scope minimum yang tetap layak lulus bila tahap opsional
   gagal.
3. **Rencana risiko & narasi cadangan:** untuk tiap tahap, tulis "bila hasil
   null/negatif, apa yang tetap menjadi kontribusi?" (selaras core Bagian 3
   poin 3). Kontribusi tidak boleh bergantung pada satu hasil rapuh.
4. **Data pendahuluan (bila ada) tunduk aturan penuh:** angka preliminary
   harus dari run nyata yang tertelusur — lebih baik sedikit tapi jujur
   daripada banyak tapi tak bisa dipertanggungjawabkan di sidang.
5. **Etika penelitian direncanakan di depan:** kebutuhan ethics
   approval/IRB, informed consent, dan penanganan data pribadi dinyatakan
   di metodologi, bukan diurus belakangan.

## P3. Persiapan sidang (WAJIB menjelang sidang)

1. **Kuasai setiap kata di naskah:** mampu menjelaskan setiap angka (dari
   sumber/run mana), setiap sitasi (pernah dibaca, bukan tempelan), setiap
   pilihan desain (mengapa X bukan Y), dan setiap batasan. Pertanyaan
   penguji paling umum: "mengapa metode ini?", "apa yang terjadi jika
   asumsi X dilanggar?", "apa kontribusi ilmiahnya dalam satu kalimat?",
   "apa bedanya dengan paper Z?".
2. **Siapkan slide cadangan** untuk pertanyaan yang bisa diantisipasi
   (core Bagian 3 poin 5): ablasi detail, statistik lengkap, perbandingan
   dengan karya yang tidak masuk slide utama, dan justifikasi feasibility.
3. **Latih jawaban "tidak tahu" yang jujur:** "belum kami uji, tapi dugaan
   kami X karena Y" jauh lebih selamat daripada mengarang di depan penguji.
4. **Simulasikan serangan penguji** pada klaim novelty dan scope (core
   Bagian 3): kebaruan inkremental, scope berlebih, keadilan baseline,
   kedalaman teori. Setiap vektor harus sudah punya jawaban tertulis di
   naskah, bukan hanya jawaban lisan.

## P4. Checklist proposal/disertasi/tesis

- [ ] Format 100% sesuai template institusi (urutan bab, sitasi, pengesahan).
- [ ] Rumusan masalah ↔ pertanyaan riset ↔ tujuan ↔ metode saling mengunci
      satu-ke-satu dengan kriteria keberhasilan terukur.
- [ ] Tidak ada angka hasil untuk eksperimen yang belum dijalankan; semua
      target ditulis sebagai hipotesis bersitasi.
- [ ] Rencana eksperimen konkret: dataset terkonfirmasi aksesnya, baseline +
      protokol, metrik, ablasi, uji statistik.
- [ ] Timeline realistis dengan jalur kritis dan scope minimum layak lulus;
      narasi cadangan bila hasil null.
- [ ] Kebutuhan ethics approval/consent sudah dinyatakan di metodologi.
- [ ] (Sidang) Setiap angka, sitasi, dan pilihan desain bisa
      dipertanggungjawabkan lisan; slide cadangan siap.
