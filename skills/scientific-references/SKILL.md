---
name: scientific-references
description: >
  Cite scientific literature without fabrication: search registries before writing (OpenAlex, Crossref), take official
  BibTeX from the DOI registry instead of typing entries, verify every DOI (registered in Crossref/DataCite, title, year,
  first author), check \cite keys against the .bib file, and never claim Scopus/WoS indexing without checking. Use when
  writing a literature review, introduction, related work, bibliography, BibTeX, or answering with references/DOIs.
  Kata kunci: sitasi, daftar pustaka, rujukan, DOI, BibTeX, tanpa halusinasi.
license: GPL-3.0
compatibility: Butuh akses internet (api.openalex.org, api.crossref.org, api.datacite.org, doi.org) dan Python 3.9+.
---

# Rujukan ilmiah tanpa karang

Model bahasa mudah mengarang DOI, menempelkan DOI asli ke judul lain, dan mengetik entri BibTeX dari ingatan. Aturan di sini mencegahnya
lewat langkah yang bisa diperiksa, bukan lewat niat. Pengukuran di agent llmy (model lokal 9B, permintaan menulis paragraf ber-sitasi):
tanpa aturan ini, sebagian besar jawaban memuat DOI karangan atau DOI yang ditempel ke judul lain; mencari ke registry **sebelum** menulis
adalah langkah yang paling banyak menurunkannya, lebih dari memeriksa sesudah menulis.

## Aturan

1. **Cari dulu, tulis kemudian.** Sebelum menulis kalimat ber-sitasi, cari di registry dan pakai hanya karya yang ditemukan. Jangan menulis
   rujukan dari ingatan, sekalipun terasa yakin.
2. **Entri BibTeX dari registry, bukan diketik.** `python3 scripts/cek_doi.py --bibtex <doi> ...` mengambil entri resmi lewat content
   negotiation `doi.org` (Crossref dan DataCite). Boleh membuang field, tidak boleh mengubah title, author, year, doi, journal.
3. **Setiap DOI diperiksa.** Terdaftar di Crossref atau DataCite (DOI arXiv `10.48550/...` ada di DataCite), dan judul registry cocok dengan
   judul yang ditulis. DOI yang tidak terdaftar atau judulnya lain dihapus beserta klaimnya, atau dicari ulang.
4. **Tanpa DOI bukan berarti bebas.** Buku, prosiding lama, laporan: cari judulnya di OpenAlex atau Crossref; tulis hanya bila ditemukan,
   dan sertakan URL rekamannya.
5. **Klaim indeks** ("terindeks Scopus/WoS", kuartil Q1) hanya sesudah dicek ke indeks itu (Scopus Search API butuh kunci). Tanpa kunci,
   tulis "belum diperiksa".
6. **Semua `\cite` ada di `.bib`**, dan kunci yang dipakai sama persis. `\bibitem` atau daftar pustaka yang diketik langsung di `.tex`
   diperlakukan sama dengan entri baru: harus dari registry.
7. **Yang gagal dilaporkan ke pengguna**, tidak disembunyikan: "3 rujukan tidak bisa diverifikasi: ...".

## Alur

```text
permintaan -> kueri Inggris (3-8 kata kunci) -> cari registry -> pilih karya yang relevan (baca judul + abstrak)
          -> ambil BibTeX resmi -> tulis teks + \cite -> cek_doi.py refs.bib dan --cite main.tex refs.bib -> kompilasi LaTeX
```

**Mencari** (rincian dan contoh respons: [references/registry.md](references/registry.md)):

```sh
# OpenAlex: karya ber-DOI, 15 teratas. Kunci gratis (OPENALEX_API_KEY) mencegah kuota harian per IP habis.
curl -s -H "Authorization: Bearer $OPENALEX_API_KEY" \
  "https://api.openalex.org/works?search=paired+evaluation+llm+agents&filter=has_doi:true&per-page=15"
# Crossref: pencarian bibliografis
curl -s "https://api.crossref.org/works?query.bibliographic=paired+evaluation+llm+agents&rows=10"
```

**Memeriksa**:

```sh
python3 -I scripts/cek_doi.py refs.bib                # ok / ! (judul, tahun, penulis pertama beda) / X (tidak terdaftar)
python3 -I scripts/cek_doi.py jawaban.md              # DOI di teks bebas; "?" = judul registry tidak terlihat di sekitar DOI
python3 -I scripts/cek_doi.py --cite main.tex refs.bib
```

Exit 1 berarti ada yang harus diperbaiki sebelum naskah dikirim. Lalu kompilasi (`latexmk`, `tectonic`) dan cari "Citation ... undefined"
di log.

## Literatur yang belum ada: tanya pengguna, jangan mengarang

Bila sebuah klaim (pendahuluan, related work, justifikasi metode, angka pembanding di pembahasan, klaim "belum pernah diteliti") butuh
literatur yang belum ada di `.bib` dan pencarian registry tidak cukup, **tanya pengguna dengan pertanyaan terbuka** dan tandai lokasinya
`% TODO-CITE-<n>`. Format pertanyaan, penguatan sitasi menyeluruh (audit, peta celah, target jumlah), dan cara memakai jawaban pengguna:
[references/pertanyaan-literatur.md](references/pertanyaan-literatur.md).

## Catatan

- Registry kadang lambat atau membalas 429: skrip mengulang dengan jeda. Jangan memeriksa ratusan DOI berulang-ulang dalam satu menit.
- Nama penulis di registry bisa berupa nama lembaga, nama lengkap di satu field, atau beraksen: cocokkan per kata, bukan string utuh.
- Judul registry memakai huruf dan tanda baca berbeda (`{...}`, U+2010, `\&`): bandingkan kata, bukan string mentah.
- Format `.bib`: nama penulis lengkap (`Family, Given and ...`), akronim dilindungi (`{EEG}`), en-dash di halaman (`920--928`), tanpa
  entri ganda (cek menurut DOI dan judul), entri yang tidak dikutip dibersihkan sebelum kirim. `%` tidak dikenal di dalam blok `@{...}`:
  catatan ditulis di luar entri.
- Crossref menganjurkan `?mailto=<email>` (polite pool); pakai email pengguna hanya bila ia setuju.
- Preprint yang sudah terbit: rujuk versi terbit, sebut preprint hanya bila belum ada versi terbit.
- Jurnal sasaran sering meminta DOI di setiap entri; ketentuan gaya per jurnal ada di skill `journal-style` dan `journal-<nama>`.
