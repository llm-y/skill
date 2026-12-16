# skill

Kumpulan [Agent Skills](https://agentskills.io/specification) (`SKILL.md`) dari proyek [llmy](https://ll.my.id): hal-hal yang sudah
diukur atau dipakai sungguhan di proyek itu, ditulis agar agent mana pun (Claude Code, Codex, Gemini CLI, llmy) bisa memakainya.
Katalog: <https://ll.my.id/skill/>.

| Skill | Untuk |
| :--- | :--- |
| [scientific-references](skills/scientific-references/SKILL.md) | Sitasi tanpa karang: cari dulu, BibTeX resmi, cek DOI, `\cite` vs `.bib` |
| [scientific-pdf](skills/scientific-pdf/SKILL.md) | Membaca PDF artikel dua kolom, identitas, halaman scan, DOI daftar pustaka |
| [paired-experiments](skills/paired-experiments/SKILL.md) | Eksperimen lama vs baru berpasangan, pra-registrasi, McNemar, Holm |
| [journal-style](skills/journal-style/SKILL.md) | Aturan umum naskah jurnal dan cara mengukur gaya jurnal sasaran |
| [journal-cbm](skills/journal-cbm/SKILL.md) | *Computers in Biology and Medicine* (Elsevier) |
| [journal-bspc](skills/journal-bspc/SKILL.md) | *Biomedical Signal Processing and Control* (Elsevier), naskah EEG/motor imagery: korpus terukur, pembanding per protokol, pemeriksa naskah |
| [journal-csi](skills/journal-csi/SKILL.md) | *Computer Standards & Interfaces* (Elsevier): rumus kebaruan terhadap incumbent bernama, bobot bukti, profil gaya 17 artikel |
| [submission-highlights](skills/submission-highlights/SKILL.md) | *Highlights* 3–5 butir ≤ 85 karakter berbukti angka, kata kebaruan, salinan sinkron; pemeriksa |
| [submission-cover-letter](skills/submission-cover-letter/SKILL.md) | Cover letter: lingkup, selisih terhadap incumbent, preseden jurnal, batas cakupan; templat dan pemeriksa salinan |
| [submission-graphical-abstract](skills/submission-graphical-abstract/SKILL.md) | *Graphical abstract* 13 × 5 cm: rancangan, generator matplotlib berpengaman, pemeriksa berkas |
| [cli-release](skills/cli-release/SKILL.md) | Rilis CLI lintas platform, installer, uji pasca-rilis |
| [remote-ssh-admin](skills/remote-ssh-admin/SKILL.md) | OpenSSH dengan kunci publik (Linux, Windows), sudo, backup, pasang ulang OS dari jauh |
| [install-git](skills/install-git/SKILL.md) | Memasang git di Linux, macOS, Windows; identitas dan kunci GitHub |
| [latex-tectonic](skills/latex-tectonic/SKILL.md) | LaTeX paling ringan dengan Tectonic, tanpa admin |
| [python-uv](skills/python-uv/SKILL.md) | Python ringan dengan uv: skrip sekali jalan, venv, versi Python |
| [scientific-figures](skills/scientific-figures/SKILL.md) | Gambar dan tabel publikasi: integritas, huruf pada ukuran cetak, booktabs, tanpa diagram AI |

Dibangkitkan dari [llm-y/instruction](https://github.com/llm-y/instruction) (sumber tunggal, jangan disunting di sini):

| Skill | Sumber | Untuk |
| :--- | :--- | :--- |
| [manuscript-integrity](skills/manuscript-integrity/SKILL.md) | `manuscript/README.md` | Core integritas naskah ilmiah |
| [manuscript-journal](skills/manuscript-journal/SKILL.md) | `manuscript/journal.md` | Artikel jurnal/konferensi |
| [manuscript-proposal](skills/manuscript-proposal/SKILL.md) | `manuscript/proposal.md` | Proposal, tesis, disertasi |
| [manuscript-report](skills/manuscript-report/SKILL.md) | `manuscript/laporan.md` | Laporan penelitian/teknis |
| [manuscript-capstone](skills/manuscript-capstone/SKILL.md) | `manuscript/capstone.md` | Laporan capstone vokasi |
| [manuscript-revision](skills/manuscript-revision/SKILL.md) | `revisi/README.md` | Revisi sampai camera-ready |
| [book-isbn](skills/book-isbn/SKILL.md) | `buku/README.md` | Buku ber-ISBN |
| [book-bukupedia](skills/book-bukupedia/SKILL.md) | `buku/template-bukupedia.md` | Template LaTeX Bukupedia |
| [agentic-systems](skills/agentic-systems/SKILL.md) | `agentic/README.md` | Sistem AI agentic |
| [agentic-slr](skills/agentic-slr/SKILL.md) | `agentic/slr.md` | Pipeline SLR (PRISMA) dengan LLM |

## Pasang

```sh
curl -fsSL https://ll.my.id/skill/pasang.sh | sh -s scientific-references journal-cbm   # ke ~/.claude/skills
curl -fsSL https://ll.my.id/skill/pasang.sh | SKILL_DIR=.claude/skills sh -s paired-experiments   # satu proyek
```

Di Claude Code:

```text
/plugin marketplace add llm-y/skill
/plugin install python-uv@llm-y-skills
```

Setiap berkas `pasang.sh` dicek sha256-nya terhadap `files.txt`. Bisa juga menyalin folder `skills/<nama>/` apa adanya, atau mengunggahnya sebagai zip
di Claude.ai (Settings → Capabilities → Skills).

## Untuk agent

- [`llms.txt`](https://ll.my.id/skill/llms.txt): daftar skill dengan deskripsi dan URL `SKILL.md`.
- [`skills.json`](https://ll.my.id/skill/skills.json): indeks mesin (name, title, description, url, berkas + sha256).
- Pilih skill dari `description`, baca `SKILL.md`, lalu berkas di `references/`/`scripts/` hanya bila diperlukan.

## Struktur

```
skills/<nama>/SKILL.md        frontmatter name + description, isi < 500 baris
skills/<nama>/references/     rincian yang dibaca bila perlu
skills/<nama>/scripts/        skrip (Python pustaka standar bila bisa), diuji
skills/<nama>/assets/         templat
scripts/bangun.py             validasi + membangun index.html, llms.txt, skills.json, files.txt,
                              .claude-plugin/marketplace.json
scripts/dari-instruction.py   membangkitkan skill manuscript-*, book-*, agentic-* dari repo instruction
scripts/uji.py                uji validator dan pasang.sh
pasang.sh                     pemasang
```

Menambah skill: lihat [CLAUDE.md](CLAUDE.md).

## Alat luar

Bukan skill di repo ini, tetapi berguna bersama agent:

1. [Graphify](https://github.com/safishamsi/graphify)
   ```txt
   Cara mulai:
    1. Minta Claude Code: "Install Graphify dari GitHub"
    dia lakuin sendiri, lo gak perlu ngetik command apapun
    2. Graphify otomatis install "skill" ke Claude
    Jadi Claude paham command kayak `graphify query` tanpa lo ajarin manual
    3. Jalankan:
    `graphify hook install`
    Graph diperbarui otomatis tiap lo save perubahan. Gratis selamanya.
   ```
2. [Repomix](https://github.com/yamadashy/repomix)
3. [Codegraph](https://github.com/colbymchenry/codegraph)
4. [Market](https://mcpmarket.com/search?type=skills&q=Academic+Paper)

## Lisensi

GPL-3.0 (lihat [LICENSE](LICENSE)).
