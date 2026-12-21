---
name: skill-authoring
description: >
  Author a new Agent Skill for llmy following the agentskills.io convention: the folder layout, the SKILL.md frontmatter (name, description, optional license and compatibility), writing a focused instruction body with reference files and helper scripts, the naming rules, what the model actually sees, and installing it (from the public catalog, or as a private local folder or .zip). Use when the user wants to create, scaffold, structure, or fix a skill, or asks how a skill or its folder/zip should be formatted. Kata kunci: skill, SKILL.md, Agent Skills, frontmatter, membuat skill, konvensi skill, skill privat, folder skill, .agents/skills, pasang skill, authoring.
license: GPL-3.0
---

# Membuat Agent Skill untuk llmy

Panduan bagi agen untuk membuat skill baru yang rapi sesuai standar Agent Skills
(agentskills.io) yang dibaca llmy. Formatnya sama untuk skill publik maupun
privat; yang berbeda hanya tempat penyimpanannya.

## Di mana membuatnya (WAJIB)

Saat membuat skill baru, buat foldernya di:

- `.agents/skills/<nama>/` di akar proyek (hanya proyek ini), **atau**
- `~/.agents/skills/<nama>/` (semua proyek, setara opsi `-g`).

Pakai `.agents/skills`, **JANGAN membuat folder `.claude/skills` yang baru**.
`.claude/skills` hanya ikut dibaca demi kompatibilitas dengan Claude Code; bila
folder itu sudah ada, skill tetap berjalan, tetapi untuk skill baru taruh di
`.agents/skills`. Buat foldernya bila belum ada; jangan menaruh skill di luar
kedua lokasi itu.

## Isi folder (atau isi zip) sebuah skill

```
nama-skill/            <- nama folder = frontmatter "name"
  SKILL.md             <- WAJIB: frontmatter + isi instruksi
  references/          <- opsional: rincian panjang, dirujuk satu tingkat dari SKILL.md
    format.md
  scripts/             <- opsional: skrip pendukung (dijalankan lewat bash)
    jalan.py
  assets/              <- opsional: templat/berkas contoh
    templat.md
```

Hanya `SKILL.md` yang wajib. Spesifikasi lengkap frontmatter dan aturan muat ada
di `references/spesifikasi.md`.

## Langkah membuat

1. **Pilih nama**: huruf kecil, angka, dan tanda hubung (tanpa diawali/diakhiri
   hubung, tanpa `--`), 1-64 karakter. Nama folder HARUS sama dengan `name` di
   frontmatter. Buat folder itu di `.agents/skills/<nama>/` (atau
   `~/.agents/skills/<nama>/`), bukan `.claude/skills`.
2. **Tulis frontmatter** di `SKILL.md`:

```
---
name: prosedur-rilis-internal
description: >
  Apa yang dilakukan skill ini dan KAPAN dipakai, plus kata kunci.
  Maksimal 1024 karakter. Hanya baris ini yang dibaca model untuk memilih skill.
compatibility: >
  (opsional) alat atau jaringan yang dibutuhkan.
---
```

3. **Tulis isi** di bawah frontmatter: instruksi langsung dan jelas, idealnya di
   bawah 500 baris. Rincian panjang dipindah ke `references/` dan dirujuk dari
   SKILL.md.
4. **Tambah pendukung bila perlu**: berkas di `references/` (Markdown), skrip di
   `scripts/` (Python/shell), templat di `assets/`.
5. **Validasi**: nama sah dan sama dengan folder; frontmatter punya `name` dan
   `description`.

## Menulis `description` yang tepat

Ini bagian terpenting: model hanya melihat `name` dan `description` untuk
memutuskan memakai skill. Sebutkan **apa** yang dilakukan, **kapan** dipakai, dan
**kata kunci** yang mungkin muncul di permintaan. Hindari kalimat umum.

## Memasang

- **Privat/lokal** (paling umum untuk perusahaan): taruh folder di
  `.agents/skills/<nama>/` (per-proyek) atau `~/.agents/skills/<nama>/` (semua
  proyek), atau impor dari folder/arsip:

  ```bash
  llmy skill pasang ./nama-skill          # folder
  llmy skill pasang ./nama-skill.zip      # atau .tar.gz
  llmy skill pasang ./nama-skill -g       # untuk semua proyek
  ```

- **Katalog**: untuk berbagi, terbitkan ke katalog (publik ll.my.id/skill, atau
  registry internal lewat `LLMY_SKILL_URL`), lalu `llmy skill pasang <nama>`.

llmy membaca ulang skill tiap pesan, jadi skill baru berlaku pada giliran
berikutnya.

## Yang boleh dan tidak

- **Jangan** menaruh kunci, kata sandi, atau token di `SKILL.md`: isinya terkirim
  ke model saat skill dipakai. Baca rahasia dari berkas konfigurasi yang
  diabaikan git.
- `description` jangan membocorkan rahasia; baris itu selalu dikirim ke model.
- Isi dari hal yang benar-benar dipakai; untuk ketentuan pihak luar sebut sumber
  dan tanggal dicek.
- Skrip di `scripts/` sebaiknya memakai pustaka standar bila bisa, dan dijalankan
  dengan aman (di llmy tetap lewat izin `bash`).

## Rahasia dan model

Untuk skill yang isinya rahasia perusahaan, pakai model lokal: isi `SKILL.md`
tidak akan keluar komputer. Dengan model cloud, isi skill yang dipanggil ikut
terkirim ke penyedia.
