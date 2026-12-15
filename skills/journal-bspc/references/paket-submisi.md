# Paket submisi BSPC, Supplementary, dan jalur pasca-keputusan

Sumber: Guide for Authors BSPC (13 Des 2026) [GfA] + praktik korpus 16 artikel [Korpus].

## 1. Daftar berkas yang diunggah

| Berkas | Aturan | Catatan |
|---|---|---|
| Manuscript (.docx satu kolom atau .tex + PDF) | [GfA] PDF bukan source file | Single anonymized: nama & afiliasi boleh di naskah |
| Highlights (.docx/.txt, nama mengandung "highlights") | [GfA] wajib, 3–5 butir, ≤85 karakter | Cek dengan `cek_bspc.py --highlights` |
| Graphical abstract | [GfA] dianjurkan; ≥1328 px lebar, terbaca pada 13 cm | Versi ringkas Fig. 2 (framework) + satu angka utama |
| Figur terpisah (Figure_1.pdf …) | [GfA] vektor / ≥300 dpi | Nama berkas logis |
| Tabel | Teks yang dapat diedit di naskah | Bukan gambar |
| Supplementary material | [GfA] diunggah bersamaan, tiap berkas dengan caption, dirujuk di teks | Tidak di-typeset — rapikan sendiri |
| Declaration of interest (.docx dari declarations tool) | [GfA] selalu diisi | "I have nothing to declare" bila tidak ada |
| Cover letter | Praktik umum | Lihat §2 |
| Paper konferensi asal (untuk editor) | Lihat `perluasan-konferensi.md` | Tandai "for editor's reference" |

## 2. Cover letter (≤1 halaman)

Isi berurutan:
1. Judul, jenis artikel (Full paper), pernyataan bahwa naskah tidak sedang dipertimbangkan di tempat lain.
2. **Kecocokan scope** (2–3 kalimat) yang memakai bahasa aims & scope BSPC: masalah sinyal, metode, dan penggunaannya untuk kalibrasi/keputusan/kontrol BCI.
3. **Kontribusi** dalam 3 butir berangka, sama dengan Introduction.
4. **Pengungkapan prior publication** (paper konferensi; DOI; perbedaan; tidak ada figur/tabel dipakai ulang).
5. Ketersediaan data & kode (link), etik (data publik/nomor persetujuan), penggunaan AI (bila ada).
6. Kontak corresponding author.

Hindari: ringkasan abstrak ulang, klaim "first"/"state-of-the-art" tanpa angka, daftar reviewer yang berkonflik.
Saran reviewer (bila Editorial Manager memintanya): 3–5 peneliti aktif MI-EEG dari institusi
dan negara berbeda, tanpa ko-publikasi 5 tahun terakhir; kandidat wajar = penulis artikel
korpus/BSPC terbaru yang paling dekat secara metode.

## 3. Supplementary material: apa yang dipindahkan

Artikel acuan 024547 merujuk "Supplementary Section A–L" 23 kali; ini membuat teks utama
padat (12 halaman) tanpa kehilangan ketelitian. Pola yang dipakai:

| Teks utama | Supplementary |
|---|---|
| Proposition + makna dan cakupannya | Bukti lengkap (Section A) |
| Hasil rata-rata per dataset + uji | Tabel per subjek, per fold, per seed |
| Ablasi inti | Ablasi tambahan, varian kontrol (Section I/J) |
| Satu kalimat implementasi baseline | Versi kode, grid tuning, jadwal training tiap baseline (Section F, L.2) |
| Nilai hiperparameter default | Pemindaian sensitivitas satu-parameter (Section E) |
| Protokol utama | Protokol tambahan/preliminer (leave-run-out, alignment; Section H) |
| Ringkasan biaya | Protokol timing dan pengukuran individual (Section K) |
| Arsitektur ringkas | Spesifikasi layer lengkap (Section L.1) |

Aturan: setiap bagian Supplementary dirujuk dari teks utama dengan label stabil
("Supplementary Section B", "Supplementary Table A.1"); klaim utama tidak boleh **hanya**
bergantung pada Supplementary; angka di Supplementary konsisten dengan teks utama.

## 4. Pernyataan siap pakai (isi diganti)

**Data availability**
> The datasets analysed during this study are publicly available: BCI Competition IV-2a and IV-2b (https://www.bbci.de/competition/iv), PhysioNet EEGMMIDB (https://physionet.org/content/eegmmidb) and OpenBMI (https://gigadb.org/dataset/100542). The source code and configuration files are publicly available at https://github.com/[akun]/[repo].

**Ethical statement (data publik)**
> This study uses only publicly available, de-identified EEG datasets collected under institutional ethics approval by the original investigators. No new participants were recruited, and all analyses were performed on previously published, anonymised data in accordance with the Declaration of Helsinki.

**Funding (tanpa dana)**
> This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.

**GenAI** — gunakan format resmi di `gaya-selingkung.md` §17; sebutkan alat dan tujuan spesifik (mis. language editing).

## 5. Opsi saat submisi [GfA]

- **Preprint SSRN gratis**: naskah diunggah setelah lolos desk review; tidak memengaruhi keputusan; perlu persetujuan semua penulis. Preprint tidak dihitung prior publication. Pertimbangkan bila ingin DOI awal; tidak wajib.
- **Co-submission** deskripsi data/metode ke *Data in Brief* atau *MethodsX* (berbayar APC bila diterima) — relevan bila metode usulan punya pipeline/kode yang layak diterbitkan sebagai MethodsX.
- **Open access** atau subscription — APC hanya bila OA.

## 6. Setelah keputusan

- Waktu korpus: received → accepted median ≈ 6 bulan, semua ≥1 revisi. Rencanakan satu putaran major revision.
- Tuntutan reviewer yang terekam dari sisa rebuttal korpus: uji statistik + koreksi, kontrol leakage, protokol cross-subject, efek ukuran, hedging klaim, biaya komputasi. Antisipasi sebelum submit.
- Untuk menulis respons reviewer gunakan skill `manuscript-revision`.
- **Article Transfer Service**: bila ditolak tetapi cocok untuk jurnal Elsevier lain, editor dapat menawarkan transfer (mis. ke *Computer Methods and Programs in Biomedicine*); naskah dinilai ulang secara independen.
- **Appeal**: satu kali per submisi mengikuti Elsevier Appeal Policy; keputusan final.
- Setelah accepted: publishing agreement, proof dikoreksi dalam **2 hari**, perubahan signifikan pada proof hanya dengan izin editor; periksa alt text figur yang dibuat dengan bantuan AI oleh penerbit.
