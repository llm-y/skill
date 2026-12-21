# Spesifikasi skill (lengkap)

Rujukan untuk `SKILL.md`. Mengikuti agentskills.io sebagaimana dibaca llmy.

## Tata letak folder

| Berkas/folder | Wajib | Guna |
|---|---|---|
| `SKILL.md` | ya | Frontmatter + isi instruksi |
| `references/` | tidak | Rincian panjang (Markdown), dirujuk dari SKILL.md |
| `scripts/` | tidak | Skrip pendukung, dijalankan lewat `bash` |
| `assets/` | tidak | Templat atau berkas contoh |

Nama folder = `name` di frontmatter. Satu folder = satu skill.

## Frontmatter SKILL.md

Blok YAML di antara dua baris `---` di paling atas berkas.

| Kolom | Wajib | Aturan |
|---|---|---|
| `name` | ya | `^[a-z0-9]+(-[a-z0-9]+)*$`, 1-64 karakter, tanpa `--`. Sama dengan nama folder. |
| `description` | ya | 1-1024 karakter. Apa + kapan dipakai + kata kunci. Satu-satunya yang dibaca model untuk memilih skill. |
| `license` | tidak | Mis. `GPL-3.0`. Boleh kosong untuk skill privat. |
| `compatibility` | tidak | Alat/jaringan yang dibutuhkan. |

Nilai boleh satu baris, berkutip, atau blok `>`/`|` yang menjorok.

## Aturan muat llmy

- Dibaca dari `.agents/skills` dan `.claude/skills` di akar proyek, lalu di folder
  sama di home. Nama sama: skill proyek menang.
- Untuk skill **baru**, pakai `.agents/skills` (konvensi llmy). `.claude/skills`
  hanya ikut dibaca demi kompatibilitas Claude Code; jangan membuat folder itu
  khusus untuk skill baru.
- Model melihat `name` + `description` di system prompt (bagian per proyek). Isi
  `SKILL.md` dibaca saat skill dipakai lewat tool `skill`.
- Berkas di `references/` dibaca lewat tool yang sama; path relatif tanpa `..`,
  harus di dalam folder skill.
- Skrip di `scripts/` dijalankan lewat `bash` dengan izin biasa (ditanya seperti
  perintah lain); saat diimpor dibuat dapat dijalankan.
- Skill proyek berupa symlink ke luar proyek diabaikan.
- `LLMY_SKILLS=off` mematikan pembacaan skill.

## Contoh minimal

```
rilis-internal/
  SKILL.md
  references/
    langkah.md
```

`SKILL.md`:

```
---
name: rilis-internal
description: >
  Prosedur rilis aplikasi internal kami dan kapan dipakai. Kata kunci: rilis,
  deploy, tag versi, internal.
---

# Rilis Internal

Langkah ringkas di sini; detail di references/langkah.md.
```

## Memasang privat

```bash
llmy skill pasang ./rilis-internal          # folder lokal
llmy skill pasang ./rilis-internal.zip      # arsip (zip/tar.gz)
llmy skill pasang ./rilis-internal -g       # semua proyek
```

Impor murni lokal; tidak ada yang diunggah. Nama folder tujuan diambil dari
frontmatter `name` dan divalidasi.

## Registry internal (opsional)

Untuk berbagi di tim tanpa katalog publik: host `skills.json` internal, set
`LLMY_SKILL_URL` ke alamatnya, lalu `llmy skill pasang <nama>` memasang dari
katalog internal dengan cek sha256. `skills.json` memuat tiap skill: `name`,
`description`, dan daftar berkas dengan sha256-nya.
