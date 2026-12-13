---
name: latex-tectonic
description: >
  Compile LaTeX with the lightest setup: Tectonic, a single binary (10 MB download) with no admin rights that downloads only the
  packages a document uses, runs BibTeX/Biber and reruns automatically. Covers installing it on Linux, macOS, and Windows,
  compiling, reading errors (undefined citations/references), and when to fall back to TinyTeX or TeX Live. Use when
  LaTeX/pdflatex/latexmk is missing, when a .tex file must be built or checked, or when the user wants a light LaTeX
  install. Kata kunci: pasang LaTeX ringan, kompilasi tex, pdflatex tidak ada, Tectonic.
license: GPL-3.0
compatibility: Butuh internet saat kompilasi pertama (unduh paket TeX); sesudah itu dari cache.
---

# LaTeX paling ringan: Tectonic

TeX Live penuh berukuran beberapa GB; Tectonic satu berkas (rilis 0.17.0, Linux x86_64: unduhan 10 MB, binary 26 MB) tanpa admin. Paket TeX diunduh sesuai
kebutuhan dokumen. Di proyek llmy: kompilasi pertama sebuah naskah artikel mengunduh paket sekitar 3 menit; berikutnya ±11 detik.

## Pasang (tanpa admin)

Linux dan macOS, binary resmi dari GitHub Releases ke `~/.local/bin`:

```sh
v=0.17.0
case "$(uname -s)-$(uname -m)" in
  Linux-x86_64)  t=x86_64-unknown-linux-musl ;;
  Linux-aarch64) t=aarch64-unknown-linux-musl ;;
  Darwin-x86_64) t=x86_64-apple-darwin ;;
  Darwin-arm64)  t=aarch64-apple-darwin ;;
esac
mkdir -p ~/.local/bin
curl -fsSL "https://github.com/tectonic-typesetting/tectonic/releases/download/tectonic%40$v/tectonic-$v-$t.tar.gz" | tar -xz -C ~/.local/bin
tectonic --version
```

Atau pemasang resminya (menaruh `tectonic` di folder saat ini): `curl --proto '=https' --tlsv1.2 -fsSL https://drop-sh.fullyjustified.net | sh`.
macOS dengan Homebrew: `brew install tectonic`. Windows: aset `tectonic-<v>-x86_64-pc-windows-msvc.zip` dari halaman rilis yang sama,
ekstrak ke folder di PATH. Bila `~/.local/bin` belum di PATH, lihat skill `cli-release` (§ installer, PATH).

## Kompilasi

```sh
tectonic naskah.tex                                   # naskah.pdf di sebelahnya; BibTeX/Biber dan pengulangan otomatis
tectonic --keep-logs --outdir build naskah.tex        # log (.log, .blg) disimpan untuk diperiksa
tectonic --untrusted naskah.tex                       # mematikan fitur yang tidak aman: untuk naskah dari sumber tak tepercaya
```

Periksa hasilnya, bukan hanya kode keluar:

```sh
grep -E "Citation .* undefined|Reference .* undefined|find a database entry" build/naskah.log build/naskah.blg
```

Kunci `\cite` yang tidak ada di `.bib` dan DOI yang belum diperiksa: skill `scientific-references`.

## Aturan naskah LaTeX

1. **Build bersih menyeluruh, bukan hanya sitasi:** kompilasi sampai stabil (Tectonic mengulang sendiri) dan pastikan **0 undefined**
   untuk sitasi dan rujukan silang (`\ref`/`\cref`), 0 berkas gambar hilang, tanpa error. Periksa log, jangan hanya melihat PDF jadi.
2. **Rujuk lewat `\ref`/`\cref`, bukan manual:** "Figure 3" yang diketik tangan salah saat urutan berubah. Setiap gambar, tabel, dan
   persamaan penting dirujuk di teks; `\label` sesudah `\caption`.
3. **Spasi tak-putus `~`** sebelum rujukan dan sitasi: `Figure~\ref{...}`, `...~\cite{...}`.
4. **Matematika di math mode:** variabel `$n$`, `$\alpha$`; operator tegak (`\mathrm{...}`, `\log`, `\max`); satuan seragam
   (`siunitx`, atau manual dengan spasi tipis `5\,mm`).
5. **Tipografi:** kutip ``` ``...'' ```, `\%`, en-dash `--` untuk rentang, baris kosong untuk paragraf (bukan `\\`).
6. **Angka hasil di teks di-`\input` dari berkas buatan skrip**, bukan diketik, agar tertelusur dan tidak basi.
7. **Satu kalimat per baris** di sumber: diff git per kalimat, revisi mudah ditinjau.
8. **Kelas/templat venue tidak diutak-atik:** jangan override margin, spasi, atau huruf; jangan tinggalkan komentar draf panjang di sumber
   yang diserahkan.

## Kapan bukan Tectonic

- Mesin Tectonic adalah XeTeX, bukan pdfTeX. Kebanyakan naskah dan templat jalan; templat yang memakai fitur khusus pdfTeX atau
  Biber bisa gagal. Uji templat penerbit dengan Tectonic dulu; bila gagal, pakai TinyTeX.
- Naskah yang butuh shell-escape (minted, beberapa paket grafik): mati bawaan di Tectonic (`-Z shell-escape` menyalakannya, tidak untuk
  naskah tak tepercaya); bila paketnya tetap gagal, pakai TinyTeX atau TeX Live.
- Jurnal yang meminta versi TeX Live tertentu, atau server tanpa internet sama sekali (Tectonic perlu mengunduh paket sekali).
- **TinyTeX** (ratusan MB, tanpa admin, `tlmgr install <paket>`) adalah jalan tengah: TeX Live sungguhan tetapi kecil.
- **TeX Live penuh** (`apt install texlive-full`, beberapa GB) hanya bila memang perlu semuanya.

## Catatan

- `latexmk`/`pdflatex` dari sistem tidak dibutuhkan untuk Tectonic; jangan memasang keduanya bila Tectonic cukup.
- Paket yang sudah diunduh disimpan di folder cache pengguna; menghapusnya membuat kompilasi berikutnya mengunduh ulang.
- Editorial Manager (Elsevier) mengompilasi sendiri dengan TeX Live: uji juga dengan `pdflatex` sebelum mengirim bila naskah memakai paket
  yang jarang.
