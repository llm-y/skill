---
name: manuscript-integrity
description: >
  Core academic-integrity rules for any scientific manuscript (journal article, proposal, thesis, dissertation, report): every citation verified, every number traceable to real data and runs, argument rigour, de-AI prose style, natural Indonesian academic terms, figures, LaTeX with Tectonic, and a final checklist. Use whenever writing, editing, or checking an academic manuscript; the manuscript-* skills build on it. Kata kunci: naskah ilmiah, integritas akademik, sitasi, klaim sesuai bukti, de-AI.
license: GPL-3.0
---

> Skill ini dibangkitkan dari llm-y/instruction `manuscript/README.md` (https://raw.githubusercontent.com/llm-y/instruction/main/manuscript/README.md); sunting di sana, bukan di sini. Ini core; overlay-nya juga tersedia sebagai skill.

# Instruction: Integritas Akademik Penulisan Ilmiah (Core)

Aturan **universal** untuk AI yang menulis, mengedit, atau memeriksa naskah akademik: artikel, laporan, proposal, tesis, disertasi.
Gabungkan dengan SATU overlay, lalu simpan sebagai file instruction AI Anda (`CLAUDE.md`, `AGENTS.md`, dst.; lihat [README root](https://raw.githubusercontent.com/llm-y/instruction/main/README.md)).

| Jenis naskah | Overlay | Sebagai skill |
|---|---|---|
| Artikel jurnal / konferensi | [`journal.md`](https://raw.githubusercontent.com/llm-y/instruction/main/manuscript/journal.md) | `manuscript-journal` |
| Proposal / tesis / disertasi | [`proposal.md`](https://raw.githubusercontent.com/llm-y/instruction/main/manuscript/proposal.md) | `manuscript-proposal` |
| Laporan penelitian / teknis | [`laporan.md`](https://raw.githubusercontent.com/llm-y/instruction/main/manuscript/laporan.md) | `manuscript-report` |
| Capstone vokasi | [`capstone.md`](https://raw.githubusercontent.com/llm-y/instruction/main/manuscript/capstone.md) | `manuscript-capstone` |

**Agent yang membaca skill** (llmy, Claude Code): simpan file ini saja sebagai `AGENTS.md`/`CLAUDE.md`, lalu pasang overlay sebagai skill
(`curl -fsSL https://ll.my.id/skill/pasang.sh | SKILL_DIR=.agents/skills sh -s manuscript-journal`); agent membukanya saat dibutuhkan.

> **Diakses via web?** Ini **core**: ambil juga SATU overlay di atas (tanya bila ragu). Mentah:
> `https://raw.githubusercontent.com/llm-y/instruction/main/manuscript/<file>`. **Rincian prosedur** ada di skill
> `https://ll.my.id/skill/skills/<nama>/SKILL.md`; baca bila bagian di bawah merujuknya.

## 1. Integritas sitasi & bibliografi (WAJIB)

1. **Setiap sitasi punya entri bibliografi**, dan build berakhir dengan **0 "Citation ... undefined"** dan 0 error `.blg`.
2. **Setiap entri diverifikasi ke registry** (Crossref, lalu DataCite untuk DOI arXiv): title, author, venue, volume, halaman, tahun, DOI.
   **Jangan isi metadata dari ingatan.** Entri BibTeX diambil dari registry, bukan diketik.
3. **Dilarang sitasi fabrikasi.** Yang tak bisa diverifikasi ditandai dan dilaporkan ke pengguna.
4. **Literatur pendukung belum ada -> TANYA pengguna** (pertanyaan terbuka EN + ID, sekaligus di akhir, penanda `% TODO-CITE-<n>`),
   jangan mengarang. Penguatan sitasi: sitasi memperkuat klaim yang ada, bukan menambah klaim baru; target jumlah bukan alasan mengarang.

Rincian (format pertanyaan, peta celah, format `.bib`, perintah cek DOI): skill `scientific-references`.

## 2. Integritas klaim & data — klaim HARUS sesuai bukti (WAJIB)

> **Cek kelengkapan bahan dulu:** draf, data mentah, kode, log/hasil eksperimen. Bagian yang bahannya belum ada **tidak ditulis**;
> kekurangannya dilaporkan, bukan ditambal dengan angka atau klaim buatan.

1. **Setiap angka dan klaim hasil tertelusur** ke skrip, berkas data, dan commit yang menghasilkannya.
2. **Deskripsi metode == yang benar-benar dieksekusi** (kode, protokol, jumlah subjek/sampel, parameter). Beda -> perbaiki teks atau
   jalankan ulang.
3. **Klaim validasi/reproduksi dari run aktual**, bukan ditulis tangan.
4. **Tanpa angka ketikan** di skrip plot/analisis; angka mengalir dari data.
5. **Ragu -> tandai INVALID dan lapor**, jangan diteruskan ke naskah.
6. **Hasil metode/pipeline berbeda tidak dicampur.**

## 3. Prinsip argumentasi: ketegangan jadi rigor (WAJIB saat menulis klaim/novelty)

1. **Ketegangan tidak disembunyikan:** bukti yang tampak menentang dibingkai sebagai diagnosis, dan usulan diuji dengan bar yang sama
   (ablasi, baseline *matched-budget / same-protocol*).
2. **Kebaruan = insight/generalitas**, bukan merakit blok yang sudah ada. Kunci SATU kontribusi utama.
3. **Anti-overclaim:** kontribusi tidak bergantung pada satu hasil rapuh; hasil null tetap bernilai; "sederhana sudah cukup" temuan sah.
4. **Mulai dari yang paling sederhana**; kompleksitas ditambah hanya bila ablasi membuktikan manfaatnya.
5. **Antisipasi serangan reviewer/penguji:** kebaruan inkremental, scope, keadilan baseline, koreksi *multiple comparisons*, teori,
   generalisasi melebihi eksperimen.

## 4. Gaya tulisan — de-AI / hindari "AI-tell" (WAJIB saat menulis/mengedit prosa)

Saat merestilisasi: **angka, sitasi, dan klaim tidak diubah**, hanya bentuk kalimat. Ini mengurangi tanda tulisan AI, bukan jaminan lolos
detektor.

1. **Tanpa em-dash (`---`)**; en-dash `--` tetap untuk rentang (`8--12`).
2. **Kata promosi** (*robust, novel, comprehensive, crucial, powerful, seamless*) maks. 2–3 kali per naskah; cek `grep -oic`.
3. **Tanpa pembuka formulaik** (*Moreover, Furthermore, Notably, It is worth noting*; "Selain itu,", "Lebih lanjut,") dan kata khas LLM
   (*delve, leverage, underscore, pivotal, realm, tapestry, intricate, meticulous, showcase*).
4. **Ritme bervariasi**, tanpa deret-tiga dan "not only ... but also" berulang. **Konkret > generik:** angka terverifikasi, bukan
   "significantly improves".
5. **Tanpa nama file/path repo di prosa**; artefak dirujuk lewat DOI/URL di *Data & Code Availability*.

Gaya per jurnal sasaran (profil terukur dari paper pembanding): skill `journal-style` dan `journal-<nama>`.

## 5. Istilah wajar bahasa Indonesia (WAJIB untuk naskah berbahasa Indonesia)

1. **Istilah baku bila lazim** ("pembelajaran mesin"); bila padanannya tidak lazim, **istilah asing dicetak miring** (*overfitting*).
2. **Satu konsep, satu istilah** di seluruh naskah.
3. **Tanpa terjemahan kaku:** "dalam rangka untuk" -> "untuk", "melakukan evaluasi terhadap" -> "mengevaluasi", "hal ini dikarenakan
   oleh" -> "karena".
4. **Tanpa AI-tell Indonesia:** "menggarisbawahi", "menyoroti", "krusial", "signifikan" tanpa uji statistik, pembuka "Dalam era digital...".
5. **KBBI/PUEBI** ("analisis", "metode", "sistem"); **kalimat aktif** lebih disukai daripada pasif berlapis.

## 6. Figure & tabel — standar publikasi (WAJIB saat membuat/mengedit gambar)

1. **Dari skrip + data nyata**, tanpa angka ketikan; sumbu/skala/error bar tidak menyesatkan; caption mandiri.
2. **Vektor atau ≥ 300 dpi; huruf ≥ 8 pt pada ukuran cetak** (kanvas dibuat seukuran tampilnya); warna aman buta warna.
3. **Tabel booktabs** tanpa garis vertikal; desimal sesuai presisi; penanda terbaik didefinisikan di caption.
4. **Tanpa diagram hasil AI generatif**; teks di gambar ikut aturan Bagian 4–5.

Rincian 15 aturan dan checklistnya: skill `scientific-figures`.

## 7. Teknis LaTeX (WAJIB untuk naskah LaTeX)

**LaTeX baku: Tectonic** (unduhan ±10 MB, tanpa admin, paket diunduh sesuai kebutuhan). Belum terpasang -> pasang dulu, jangan gagal
diam-diam. Templat yang gagal di Tectonic (mesinnya XeTeX) -> TinyTeX. Cara pasang: skill `latex-tectonic`.

1. **Build bersih:** 0 sitasi/rujukan undefined, 0 gambar hilang, tanpa error; periksa log.
2. **Rujukan lewat `\ref`/`\cref` dengan `~`**, `\label` sesudah `\caption`, setiap float dirujuk.
3. **Math mode** untuk simbol; tipografi LaTeX (``` ``...'' ```, `\%`, `--`); angka hasil di-`\input` dari berkas buatan skrip.
4. **Satu kalimat per baris; kelas venue tidak di-override.**

## 8. Checklist inti sebelum menyatakan selesai

- [ ] Build bersih: 0 citation/`\ref` undefined, 0 error bibliografi, 0 gambar hilang.
- [ ] Semua entri bibliografi terverifikasi registry; tanpa duplikat; tanpa `TODO-CITE` tersisa; kebutuhan literatur sudah ditanyakan.
- [ ] Kelengkapan bahan dicek di awal; bagian tanpa bahan tidak dikarang.
- [ ] Semua angka/klaim tertelusur ke data dan run nyata; metode di teks == yang dieksekusi.
- [ ] Kata promosi dan AI-tell dicek; tanpa em-dash; (naskah Indonesia) istilah konsisten, KBBI/PUEBI.
- [ ] Gambar/tabel lolos checklist skill `scientific-figures`.
- [ ] Klaim tidak overclaim; antisipasi serangan reviewer tertulis.
- [ ] Checklist overlay juga sudah dicek.

---

*Saripati dari `CLAUDE.md` repo paper IEEE dan repo proposal disertasi. Rincian dipindah ke skill llm-y (ll.my.id/skill) Desember 2026.*
