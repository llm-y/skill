# Pertanyaan literatur dan penguatan sitasi

## Kapan bertanya

Bila butuh literatur pendukung yang belum ada di bibliografi, **tanya pengguna, jangan mengarang, dan jangan membiarkan klaim tanpa
dukungan.** Titik paling rawan:

- **Pendahuluan / latar belakang:** setiap klaim celah, urgensi, motivasi.
- **Related work / tinjauan pustaka:** posisi tiap kelompok pendekatan, keterbatasannya, pesaing terkuat; jangan menebak state of the art.
- **Metode:** justifikasi pilihan metode, parameter, dan protokol yang mengikuti praktik terdahulu.
- **Pembahasan:** angka pembanding dari paper lain wajib dari sumber nyata, bukan ingatan.
- **Keterbatasan dan riset lanjut:** klaim "masih terbuka" atau "belum pernah diteliti" butuh penelusuran, bukan asumsi.

## Format pertanyaan

- Kalimat tanya terbuka, **bahasa Inggris** (apa pun bahasa naskahnya, agar bisa langsung dipakai di Google Scholar, Scopus, atau alat riset
  AI), disertai terjemahan Indonesia. Satu pertanyaan = satu topik/klaim, maks. ±500 karakter. Jawaban yang diharapkan: penjelasan/sintesis
  dengan referensi (boleh banyak).

```text
[TODO-CITE-<n>] (<manuscript section>, claim: "<claim needing support>")
Question: <open-ended question about what the literature says: how / to what extent / under what conditions / what evidence ...>
Expected answer: explanation + supporting references (DOI/title+year, multiple welcome; include venue & year where possible)
```

Contoh:

```text
[TODO-CITE-3] (Chapter 2, claim: "static fusion remains competitive with adaptive fusion for cross-subject EEG classification")
Question: How does the empirical evidence from 2021-2026 compare static versus adaptive fusion for cross-subject EEG classification,
and under what conditions does each approach win?
Expected answer: explanation + references (DOI/title+year, multiple welcome).
```

- Ajukan **sekaligus** di akhir pengerjaan, urut dari yang paling menentukan (klaim inti/kebaruan dulu).
- Tandai lokasi di naskah dengan penanda ber-ID sama (`% TODO-CITE-3: <ringkasan>`) agar build tetap jalan dan tidak ada sitasi palsu
  sementara menunggu jawaban.
- **Jawaban pengguna adalah bahan sintesis**, bukan daftar sitasi: (a) semua referensinya diverifikasi ke registry sebelum masuk `.bib`,
  (b) klaim yang diambil diatribusikan ke referensi yang tepat, (c) prosanya ditulis ulang mengikuti aturan gaya, tidak disalin mentah.

## Penguatan sitasi menyeluruh

Saat diminta memperkuat dukungan literatur atau menaikkan jumlah sitasi naskah yang sudah ada:

1. **Audit:** daftar semua `\cite`/`\textcite`, kelompokkan per bagian.
2. **Peta celah:** tabel `bagian -> status (cukup / tipis / kosong) -> celah spesifik` (kalimat mana yang belum didukung).
3. **Pertanyaan sintesis:** satu pertanyaan per celah (format di atas), dipetakan eksplisit ke kalimat yang didukungnya.
4. **Target jumlah** dari pengguna (mis. 11 -> 30-40 sitasi) adalah target cakupan celah, **bukan alasan mengarang**. Bila celah nyata lebih
   sedikit, laporkan; jangan memaksakan sitasi yang tidak memperkuat apa pun.
5. **Satu berkas pertanyaan** (mis. `literatur/pertanyaan.md`): blok EN lalu ID, tag topik, hitungan karakter (`[469]`), petunjuk pakai,
   dan pengingat: ID sumber -> DOI -> verifikasi registry -> baru masuk `.bib`.
6. **Integritas:** sitasi memperkuat argumen yang **sudah ada**, tidak menambah klaim baru yang tidak didukung data atau eksperimen.
