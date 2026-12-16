---
name: submission-graphical-abstract
description: >
  Design, generate, and check a graphical abstract for a journal submission (Elsevier and similar): reading size 13 x 5 cm
  (1328 x 531 template, at least 1328 px wide, landscape, TIFF/EPS/PDF/Office), one message, an incumbent -> proposal ->
  result layout with the gap stated and every number labelled with its task and traced to the abstract, text of at least
  7 pt at reading size, contrast of at least 4.5:1, embedded fonts, no logos and no generative-AI artwork. Includes a
  matplotlib generator that refuses to save on overflow, small text, low contrast, or numbers missing from the abstract,
  a checker for finished files from any tool, and observations from 10 recent graphical abstracts in Computer Standards &
  Interfaces. Use when making, redesigning, or auditing a graphical abstract. Kata kunci: graphical abstract, abstrak
  grafis, GA, submisi jurnal, Elsevier, 1328 px.
license: GPL-3.0
compatibility: >
  cek_ga.py: Python 3 pustaka standar + poppler-utils (pdftotext, pdffonts, pdfinfo). ga_template.py: matplotlib (metadata
  PEP 723; jalankan dengan uv run).
metadata:
  checked: "2026-12"
---

# *Graphical abstract*

*Graphical abstract* (GA) adalah satu gambar yang meringkas artikel di halaman ScienceDirect dan daftar isi. GA tidak ada di PDF
artikel. Kebanyakan jurnal Elsevier menganjurkannya, tidak mewajibkannya. Di sampel 100 artikel riset terbaru *Computer Standards &
Interfaces* hanya 10 yang punya GA ([references/contoh-csi.md](references/contoh-csi.md)), jadi GA yang baik sudah membedakan naskah.

Sumber: *Guide for Authors* Elsevier (CSI dan CBM, dicek November–Desember 2026), 10 GA artikel CSI 2025–2027, dan satu GA yang
dibuat dan diunggah lewat sistem submisi Elsevier yang baru (Desember 2026).

## 1. Ketentuan Elsevier

| Elemen | Ketentuan |
| :--- | :--- |
| Ukuran | Lebar ≥ 1328 px; sisi terpanjang horizontal; terbaca pada lebar 13 cm. Templat Elsevier 1328 × 531 px (rasio 2,5, sekitar 13 × 5 cm) |
| Format | TIFF, EPS, PDF, atau MS Office; berkas terpisah di sistem submisi |
| Isi | Ringkas, bergambar, profesional; menonjolkan aspek penting penelitian untuk pembaca lintas bidang |
| Pihak ketiga | Izin untuk materi milik pihak lain |
| AI generatif | Harus sesuai kebijakan GenAI Elsevier untuk jurnal; baca kebijakannya sebelum memakai |

## 2. Rancangan yang bekerja

Model terbaik di sampel CSI ([references/contoh-csi.md](references/contoh-csi.md)) untuk naskah standar dan pengukuran:

```
[satu kalimat pesan, ditulis sebagai temuan]
┌ Incumbent ────┐   ┌ Usulan ─────────┐   ┌ Hasil ────────────────┐
│ standar/alat  │ → │ komponen 1..n   │ → │ label tugas: angka    │
│ bernama       │   │ (diberi kode)   │   │ label tugas: angka    │
│ ───────────── │   │                 │   │ batas/CI              │
│ celahnya      │   │                 │   │                       │
└───────────────┘   └─────────────────┘   └───────────────────────┘
[pita bawah: lingkup studi, atau DOI artefak bila sudah aktif]
```

Aturan:

1. **Satu pesan** di judul GA, ditulis sebagai temuan, bukan sebagai topik.
2. **Incumbent bernama dan celahnya tertulis.** Kotak yang hanya berisi nama standar tanpa celahnya memaksa pembaca menebak.
   Contoh pola: ringkasan di bawah garis pemisah ("*What both leave open*").
3. **Setiap angka diberi label tugas atau kondisinya.** Dua angka dari tugas berbeda yang ditumpuk dalam satu kotak tanpa label akan
   terbaca sebagai satu tugas. Bila usulan punya komponen berkode (M1, C1), beri kode yang sama pada angka yang membuktikannya.
4. **Angka GA = angka abstrak**, termasuk batas atau CI bila klaimnya bergantung pada batas itu.
5. **Ukuran baca 13 cm**: rancang kanvas tepat 13,28 × 5,31 cm, sehingga ukuran huruf di alat pembuat sama dengan ukuran saat dibaca.
   Teks ≥ 7 pt, angka utama sekitar 10 pt tebal.
6. **Kontras teks ≥ 4,5:1** terhadap latar kotak. Warna Okabe-Ito untuk garis dan isian; teks berwarna memakai versi gelapnya.
7. **Tanpa logo institusi, ikon berlebihan, atau tangkapan layar.** Kotak kecil yang terlalu banyak tidak terbaca pada 13 cm.
8. **Tanpa gambar dari generator AI.** Tipografi rusak dan ejaan keliru mudah dikenali (dua dari sepuluh GA sampel CSI).
9. **Vektor (PDF) dengan huruf tertanam**; PNG 2× (2656 px) sebagai cadangan bila sistem meminta gambar.
10. **DOI artefak di pita bawah hanya bila sudah aktif.** DOI dataset yang baru terbit saat artikel diterima ditambahkan saat itu
    (GA baru tampil setelah artikel terbit).

## 3. Membuat dengan templat

```sh
uv run scripts/ga_template.py --contoh > ga.json        # sunting judul, panel, angka
uv run scripts/ga_template.py ga.json --out Graphical_abstract --abstrak abstrak.txt
```

Konfigurasi berisi `judul`, `kaki`, dan `panel`. Setiap panel boleh memuat:

- `baris` (daftar nama);
- `celah` (teks di bawah garis pemisah);
- `butir` (pasangan kode dan isi);
- `hasil` (label, angka, `tag` kode, dan `sub` untuk batas atau CI).

Skrip **tidak menyimpan** dan keluar dengan kode 1 bila:

- ada teks keluar dari panel;
- ada teks lebih kecil dari 7 pt;
- kontras teks di bawah 4,5:1;
- ada angka di panel hasil yang tidak muncul di `--abstrak`.

Keluarannya PDF vektor dengan huruf STIX (mirip Times) tertanam, plus PNG 2656 × 1062 px.

Templat sengaja sederhana. Bila tata letaknya tidak cocok, salin skripnya dan pertahankan empat pemeriksaan di atas. Pemeriksaan
itulah yang menangkap cacat yang lolos dari mata: label terlalu lebar untuk panel 2,6 cm, teks yang menempel tepi kotak, dan angka
yang tertinggal setelah hasil berubah.

## 4. Memeriksa GA dari alat apa pun

```sh
python3 -I scripts/cek_ga.py Graphical_abstract.pdf Graphical_abstract.png --naskah main.pdf
```

Pemeriksa gagal (exit 1) bila:

- raster kurang dari 1328 px atau tidak lanskap;
- PDF tidak lanskap atau ada huruf yang tidak tertanam;
- ada kata di luar halaman;
- perkiraan huruf terkecil di bawah 6 pt pada lebar 13 cm;
- dengan `--naskah`, ada angka GA yang tidak ditemukan di naskah.

Ukuran huruf PDF hanya diperkirakan dari kotak kata pdftotext. GA dari PowerPoint atau gambar raster tidak punya lapisan teks, jadi
ukuran huruf dan angkanya harus dicek dengan mata pada render 13 cm.

Setelah lulus, render dan perbesar tiap bagian (`pdftoppm -r 300 -png`). Pemeriksa tidak melihat teks yang bertumpuk di dalam kotak
atau teks yang terlalu dekat garis.

## 5. Daftar periksa

- [ ] Satu pesan; incumbent dan celahnya tertulis; tiap angka berlabel tugas dan sama dengan abstrak.
- [ ] Kanvas rasio 2,5 pada ukuran baca 13 cm; teks ≥ 7 pt; kontras ≥ 4,5:1.
- [ ] PDF vektor, huruf tertanam; PNG ≥ 1328 px bila perlu.
- [ ] Tanpa logo, tanpa gambar generator AI, tanpa materi pihak ketiga tanpa izin.
- [ ] `cek_ga.py` lulus; render diperbesar dan dibaca.
- [ ] Setelah revisi naskah, GA dibangun ulang: angka yang berubah sering tertinggal di GA.
