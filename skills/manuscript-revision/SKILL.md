---
name: manuscript-revision
description: >
  Revising a reviewed manuscript up to camera-ready: archive reviewer comments verbatim, answer point by point with quoted evidence, keep quotes in the response letter verbatim, cut to page limits without losing content, delete sections and floats safely, report changes. Use when a paper has reviewer comments, a response letter, or a camera-ready deadline. Kata kunci: revisi naskah, tanggapan reviewer, response letter, camera-ready.
license: GPL-3.0
---

> Skill ini dibangkitkan dari llm-y/instruction `revisi/README.md` (https://raw.githubusercontent.com/llm-y/instruction/main/revisi/README.md); sunting di sana, bukan di sini. Rujukan "core" atau "Bagian N" di bawah berarti skill `manuscript-integrity` (atau instruksi proyek bila core itu sudah ada di `AGENTS.md`/`CLAUDE.md`); baca dulu bila belum.

# Instruction: Revisi Naskah & Tanggapan Reviewer (Core)

Aturan kerja saat naskah **sudah direview** dan masuk fase revisi sampai
camera-ready: menjawab komentar reviewer, menulis surat tanggapan, dan
memotong naskah agar muat batas halaman **tanpa kehilangan isi**.

> **Diakses via web?** Folder ini adalah instruction **fase**, bukan jenis
> naskah. Gabungkan dengan integritas isi ilmiah di
> [`../manuscript/README.md`](https://raw.githubusercontent.com/llm-y/instruction/main/manuscript/README.md) (+ satu overlay jenis
> naskahnya: `journal.md` / `proposal.md` / `laporan.md` / `capstone.md`).
> Jangan salin aturan dari sana ke sini.

Prasyarat yang tetap berlaku dan **tidak diulang** di file ini: integritas
sitasi (manuscript Bagian 1), klaim harus sesuai bukti (Bagian 2), gaya de-AI
(Bagian 4–5), standar figure & tabel (Bagian 6).

---

## 1. Arsipkan komentar reviewer apa adanya (WAJIB, lakukan pertama)

1. **Simpan teks asli reviewer verbatim** di file khusus (mis.
   `revisi/komentar-reviewer.md`) sebelum mulai menjawab: apa adanya, tanpa
   diedit, diringkas, atau dinomori ulang. Catat juga nomor tabel/gambar yang
   dipakai reviewer, karena itu penomoran **naskah yang direview**, bukan
   naskah final.
2. **Audit selalu lawan teks asli itu, JANGAN lawan parafrase sendiri.**
   Parafrase menyembunyikan detail permintaan. Contoh nyata: komentar
   "ganti istilah X karena tidak ada uji formalnya" diparafrase jadi "revisi
   istilah X"; parafrase itu tampak sudah dipenuhi padahal klaim yang sama
   masih ada di hipotesis, hanya tanpa labelnya.
3. **Bila teks asli tidak ada, minta ke pengguna.** Tanpa itu, semua audit
   bersandar pada ingatan/parafrase dan tidak bisa dipertanggungjawabkan.

## 2. Menjawab poin reviewer (WAJIB)

4. **Satu poin = satu jawaban eksplisit**, dan sebutkan di mana perubahannya
   ada (bagian/tabel/gambar). Poin yang **ditolak** juga dijawab, dengan
   alasan; jangan didiamkan.
5. **Cek keberadaan kata kunci TIDAK cukup sebagai bukti.** Untuk menyatakan
   sebuah poin terpenuhi, **kutip kalimat naskah yang sebenarnya** dan baca
   konteksnya. `grep` hanya untuk menemukan kandidat, bukan untuk memutuskan.
6. **Jangan mengarang kepatuhan.** Bila permintaan reviewer tidak bisa
   dipenuhi (mis. diminta menyebut *random seed* padahal eksperimen memang
   berjalan tanpa seed), **laporkan apa adanya beserta konsekuensinya** —
   jangan menuliskan angka yang tidak pernah diset.
7. **Perubahan yang TIDAK diminta reviewer wajib didaftar terpisah** di surat
   tanggapan. Reviewer akan membandingkan versi lama dan baru; perubahan tak
   terjelaskan merusak kepercayaan.

## 3. Surat tanggapan: kutipan harus verbatim (WAJIB)

8. **Setiap kutipan naskah di surat tanggapan harus persis sama** dengan
   naskah final. Surat yang mengutip kalimat yang sudah berubah = klaim palsu.
9. **Tiap kali naskah diedit, verifikasi ulang seluruh kutipan surat.** Edit
   sekecil apa pun bisa memutus kutipan. Cocokkan dengan **whitespace
   dinormalisasi** (kutipan sering terpotong ganti baris) dan markup
   dinetralkan, bukan perbandingan mentah.
10. **Angka di surat harus dari build/hasil nyata**, bukan dari ingatan:
    jumlah halaman, jumlah sitasi, jumlah label, hasil uji. Cek ulang tiap
    kali naskah berubah.

## 4. Batas halaman & pemotongan (WAJIB bila ada batas keras)

11. **Pastikan aturannya lebih dulu, jangan diasumsikan:** apakah batas
    halaman **termasuk daftar pustaka**, dan apakah venue menerima
    *supplementary file*. Dua hal ini mengubah strategi total. Bila belum
    jelas, **tanya pengguna** sebelum memotong apa pun.
12. **Potong duplikasi lebih dulu, jangan isi.** Urutan aman: (a) kalimat yang
    mengulang tabel/gambar, (b) kalimat yang mengulang bagian lain, (c) float
    yang menduplikasi float lain, (d) baru pertimbangkan isi.
13. **Jangan memotong angka hasil.** Setelah memotong, **verifikasi setiap
    nilai yang dilaporkan masih ada** di naskah. Pengalaman nyata: memadatkan
    satu paragraf yang mengulang tabel ikut membuang satu-satunya penyebutan
    sebuah akurasi.
14. **Ukur, jangan menebak.** Bandingkan opsi pemotongan dengan build
    percobaan dan ukur sisanya secara kuantitatif; jangan menyimpulkan sebuah
    langkah "cukup" tanpa bukti.

## 5. Menghapus bagian/float dengan aman (WAJIB)

15. **Sebelum menghapus section/tabel/gambar, cek yang hanya hidup di sana:**
    sitasi eksklusif, `\label` yang dirujuk dari luar, dan definisi istilah.
    Menghapus sebuah bagian bisa membuang sitasi karya yang justru diuji oleh
    naskah itu sendiri. Boleh dihapus/digabung, **tapi isinya harus dibawa**.
16. **Penomoran akan bergeser dan merembet.** Menghapus satu section
    menggeser semua nomor section sesudahnya, dan itu merambat ke surat
    tanggapan serta dokumen pendukung. Perbarui semuanya, lalu **verifikasi
    lawan PDF hasil build**, bukan lawan ingatan.
17. **Bila memindahkan isi antar-bagian, cek tidak jadi duplikat baru.**
    Setelah memindahkan, ukur kemiripan kalimat antar-bagian; target: tidak
    ada pasangan kalimat lintas-bagian yang nyaris sama.

## 6. Melaporkan hasil (WAJIB)

18. **Sebelum melaporkan jumlah halaman atau hasil verifikasi: build dari
    bersih.** Hapus artefak build lalu build ulang penuh. Tool build sering
    melewati rebuild dan menyisakan PDF lama — melaporkan angka dari PDF basi
    adalah kesalahan yang mudah terjadi dan sulit terdeteksi.
19. **Laporkan apa yang benar-benar terjadi.** Bila sebuah pemotongan ternyata
    tidak diterapkan, atau sebuah angka yang tadi dilaporkan ternyata salah,
    **koreksi secara eksplisit** — jangan diam-diam diperbaiki.
20. **Jangan menyatakan "selesai" sebelum checklist di bawah lolos.**

---

## Checklist sebelum menyatakan revisi selesai

- [ ] Teks asli komentar reviewer tersimpan verbatim di repo.
- [ ] Tiap poin reviewer dijawab, dengan lokasi perubahannya; poin yang
      ditolak diberi alasan.
- [ ] Tiap klaim "sudah dipenuhi" dibuktikan dengan **kutipan kalimat naskah**,
      bukan sekadar kecocokan kata kunci.
- [ ] Semua kutipan naskah di surat tanggapan diverifikasi **verbatim** ulang
      setelah edit terakhir.
- [ ] Angka di surat (halaman, sitasi, label, hasil uji) sesuai build terakhir.
- [ ] Perubahan yang tidak diminta reviewer didaftar terpisah di surat.
- [ ] Aturan batas halaman (termasuk pustaka? boleh supplementary?)
      dikonfirmasi, bukan diasumsikan.
- [ ] Setelah pemotongan: semua nilai yang dilaporkan masih ada; semua sitasi
      masih tersitasi; tidak ada `\label` yatim atau `\ref` menggantung.
- [ ] Penomoran section/tabel/gambar di surat & dokumen pendukung cocok
      dengan PDF hasil build.
- [ ] Tidak ada pasangan kalimat lintas-bagian yang nyaris sama.
- [ ] Build **dari bersih**: 0 citation undefined, 0 `\ref` undefined,
      0 overfull box, jumlah halaman sesuai batas.
- [ ] Checklist `../manuscript/README.md` Bagian 8 juga sudah dicek.

---

*Disaripatikan dari CLAUDE.md sebuah repo naskah konferensi yang melalui dua
ronde review sampai camera-ready. Aturan di sini bersifat umum; detail
spesifik project sumber tidak disertakan.*
