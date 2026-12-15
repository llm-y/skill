# Memperluas paper konferensi (mis. IEEE Xplore) menjadi artikel BSPC

## 1. Aturan yang berlaku (Guide for Authors BSPC, 13 Des 2026)

- Submission declaration: karya **belum pernah dipublikasikan kecuali dalam bentuk preprint,
  abstrak, kuliah terbit, tesis akademik, atau registered report**. Paper konferensi penuh
  di IEEE Xplore **tidak** termasuk pengecualian itu.
- Naskah dapat diperiksa dengan alat screening (similarity check).
- Preprint (mis. SSRN saat submisi) tidak dihitung sebagai prior publication.
- Kebijakan Elsevier "multiple, redundant or concurrent publication": larangan menerbitkan
  naskah yang menggambarkan **riset yang pada dasarnya sama**; penolakan pra-terbit untuk
  "undisclosed text re-use; undisclosed duplicate or redundant submission" → kuncinya
  **pengungkapan + perbedaan substansial**.
- Hak cipta paper IEEE biasanya dialihkan ke IEEE, tetapi kebijakan hak penulis IEEE umumnya
  mengizinkan penulis memakai ulang figur/tabel/teks miliknya di karya berikutnya dengan sitasi
  penuh (periksa formulir hak cipta konferensi Anda). Jadi larangan memakai ulang di skill ini
  **bukan** aturan hak cipta, melainkan **perlindungan dari tuduhan redundant publication**: figur
  yang dipakai ulang dari konferensi melemahkan klaim kebaruan. Bila benar-benar perlu (mis. skema
  dataset), gambar ulang dan beri keterangan "adapted from [n]".

Kesimpulan praktis: BSPC tidak melarang eksplisit perluasan, tetapi tidak juga membebaskannya.
Perlakukan sebagai **karya baru yang menyitasi paper konferensi**, bukan "versi panjang".

## 2. Syarat substansi (target)

| Aspek | Minimum aman |
|---|---|
| Metode | Kontribusi metode inti berbeda (mis. [Metode-v2] vs [Metode]); bukan hanya hiperparameter |
| Eksperimen | Dataset baru + protokol baru (mis. LOSO, few-shot) + baseline baru + statistik baru |
| Hasil | Semua tabel/figur hasil dihitung ulang; tidak ada tabel/figur yang identik |
| Teks | Ditulis ulang seluruhnya; similarity terhadap paper konferensi rendah (target < 15–20%, tanpa blok kalimat identik) |
| Porsi baru | Mayoritas isi (umum dipakai editor: ≥30–50% materi baru; untuk keamanan anggap ≥50%) |
| Judul & abstrak | Berbeda jelas; abstrak menyatakan mekanisme baru |

Angka 30–50% adalah praktik editor yang umum, **bukan** aturan tertulis BSPC — jangan dikutip sebagai kebijakan.

## 3. Di naskah

- Sitasi paper konferensi di Introduction **dan** Related work, mis.:
  > "A preliminary version of the [Metode] framework was presented at [Konferensi Tahun] [n]. The present work differs in three respects: (i) …; (ii) …; (iii) …."
- Masukkan versi konferensi sebagai **baseline** di tabel hasil (dijalankan ulang di protokol yang sama) — ini bukti paling kuat bahwa versi baru bukan duplikasi.
- Tabel "Konferensi vs jurnal" boleh di cover letter (bukan wajib di naskah).

## 4. Cover letter (wajib mengungkap)

Paragraf contoh (sesuaikan):
> This manuscript extends our conference paper "[judul]" presented at [Konferensi Tahun] and published in [IEEE Xplore] (DOI: …). The conference paper introduced [Metode, ringkas]. The present manuscript proposes [Metode-v2], a substantially different method that [mekanisme baru], and reports new experiments on [datasets/protocols] with [statistical analysis]. No figures or tables are reused, the text has been rewritten, and the conference paper is cited as [n]. A copy of the conference paper is provided as supplementary material for the editor's reference.

Lampirkan PDF paper konferensi sebagai "Supplementary material for editor (not for review)" atau berkas terkait.

## 5. Pertanyaan pra-submisi ke editor (opsional, disarankan)

Email ke kantor editorial (Guide for Authors mencantumkan bspc@elsevier.com untuk kontak Editor-in-Chief; pastikan juga di Editorial Manager): judul kerja, ringkasan 3 butir perbedaan, DOI paper konferensi,
pertanyaan apakah perluasan semacam ini dapat dipertimbangkan. Jangan lampirkan naskah lengkap.

## 6. Tabel kerja "Konferensi vs Jurnal" (isi bersama user)

| Komponen | Paper konferensi ([Metode]) | Naskah jurnal ([Metode-v2]) | Baru? |
|---|---|---|---|
| Masalah yang dirumuskan | | | |
| Mekanisme inti | | | |
| Komponen tambahan | | | |
| Dataset | | | |
| Protokol | | | |
| Baseline | | | |
| Statistik | | | |
| Ablasi | | | |
| Kompleksitas | | | |
| Interpretabilitas | | | |
| Figur/tabel dipakai ulang | | | harus "tidak ada" |

Bila kolom "Baru?" kurang dari separuh baris berisi "ya" untuk baris substantif
(mekanisme, dataset/protokol, hasil), naskah berisiko dianggap redundant → tambah kontribusi sebelum submit.
