# CLAUDE.md

Repo `llm-y/skill`: kumpulan Agent Skills, tayang di `https://ll.my.id/skill/` (GitHub Pages dari `main`, root; `.nojekyll` wajib:
tanpa itu Jekyll mengubah `SKILL.md` ber-frontmatter menjadi HTML dan `.md` mentah tidak tersaji).

## Menulis skill

- Satu folder per skill di `skills/<nama>/`; `name` = nama folder (a-z, 0-9, `-`, maks. 64, tanpa `--`), sesuai agentskills.io.
- `description` (maks. 1024 karakter) **berbahasa Inggris**: apa yang dilakukan + kapan dipakai + kata kunci, diakhiri
  "Kata kunci: ..." berbahasa Indonesia. Agent memilih skill hanya dari teks ini.
- Isi `SKILL.md` **berbahasa Indonesia**, < 500 baris; rincian panjang ke `references/`, dirujuk satu tingkat dari `SKILL.md`.
- `license: GPL-3.0`. `compatibility` hanya bila butuh alat/jaringan tertentu.
- Isinya dari hal yang sudah diukur atau dipakai sungguhan; sebut sumber dan tanggal dicek untuk ketentuan pihak luar (jurnal, API).
- Skill jurnal: `journal-<singkatan>` dari `skills/journal-style/assets/TEMPLATE.md`; aturan umum tetap di `journal-style`.
- Repo ini **publik**: tanpa PDF berhak cipta, data atau hasil penelitian yang belum terbit, nama proyek/naskah pribadi, path lokal,
  kunci, atau nama pembimbing. Contoh kalimat dibuat netral.
- Setiap DOI dicek ke Crossref/DataCite (`skills/scientific-references/scripts/cek_doi.py`).
- Skrip: Python pustaka standar bila bisa (dependensi disebut di `compatibility` dan docstring), dijalankan dengan `python3 -I`,
  dan diuji pada contoh nyata sebelum commit.

## Skill dari repo instruction

`manuscript-*`, `book-*`, `agentic-*` dibangkitkan dari `llm-y/instruction` oleh `scripts/dari-instruction.py` (peta nama -> berkas dan
description ada di skrip itu). **Jangan sunting `SKILL.md`-nya di sini**: sunting berkas di repo instruction, lalu
`python3 scripts/dari-instruction.py` (bawaan membaca `../instruction`) dan `python3 scripts/bangun.py`. CI meng-clone instruction dan
menjalankan `--cek`, jadi skill yang tertinggal dari sumbernya menggagalkan CI. `bangun.py` menulis field `core` (skill inti tiap skill dari
instruction, dari `PETA`) ke `skills.json`: `llmy skill pasang` memakainya untuk ikut memasang instruksi inti (ke `AGENTS.md` atau sebagai skill).
Jangan mengganti nama field itu tanpa mengubah `agent/src/katalog.rs`.

## Sebelum commit

```sh
python3 scripts/dari-instruction.py --cek   # skill dari instruction masih sama dengan sumbernya
python3 scripts/bangun.py    # validasi + index.html, llms.txt, skills.json, files.txt, .claude-plugin/marketplace.json
claude plugin validate .     # bila Claude Code terpasang
python3 scripts/uji.py       # validator dan pasang.sh (tanpa jaringan)
```

Uji baru dibuktikan bisa gagal (mutasi). Halaman dicek di browser sebelum push. CI (`.github/workflows/cek.yml`) menjalankan keduanya.
