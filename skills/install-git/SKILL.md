---
name: install-git
description: >
  Install and minimally configure git on Linux (apt, dnf, yum, pacman, zypper, apk), macOS (Xcode Command Line Tools or
  Homebrew), and Windows (winget), detect when it is missing, and set identity and SSH keys for GitHub without touching
  the user's existing settings. Use when a command fails with "git: command not found" / exit 127, when setting up a new
  machine, or when the user asks to install git. Kata kunci: pasang git, instal git, git tidak ditemukan.
license: GPL-3.0
---

# Memasang git

## Cek dulu

```sh
git --version            # ada: selesai, jangan pasang ulang
command -v git || echo "belum ada"
```

Galat `git: command not found` atau exit 127 berarti belum terpasang (atau tidak di PATH).

## Pasang

| Sistem | Perintah |
| :--- | :--- |
| Debian, Ubuntu, Mint | `sudo apt-get update && sudo apt-get install -y git` |
| Fedora, RHEL 8+ | `sudo dnf install -y git` |
| CentOS 7, RHEL lama | `sudo yum install -y git` |
| Arch, Manjaro | `sudo pacman -S --noconfirm git` |
| openSUSE | `sudo zypper install -y git` |
| Alpine | `sudo apk add git` (atau tanpa `sudo` sebagai root) |
| macOS | `xcode-select --install` (jendela pemasangan Command Line Tools dari Apple; perlu diklik pengguna) atau `brew install git` bila Homebrew ada |
| Windows | `winget install --id Git.Git -e --source winget`, lalu buka terminal baru (PATH baru terbaca di sana) |

- Agent tanpa terminal interaktif tidak bisa mengetik password `sudo`. Coba `sudo -n true`; bila gagal, minta pengguna menjalankan
  perintahnya sendiri (di Claude Code: `! sudo apt-get install -y git`), jangan menebak atau meminta password lewat chat.
- Jangan memasang git dari sumber atau PPA tanpa alasan; paket distro cukup.

## Sesudah dipasang

```sh
git --version
git config --global user.name  >/dev/null || echo "identitas belum diatur"
```

- **Identitas** (`user.name`, `user.email`) adalah data pribadi pengguna: tanyakan, jangan mengarang atau menyalin dari tempat lain.
  `git config --global user.name "<Nama>"` dan `git config --global user.email "<email>"`.
- Jangan mengubah setelan global yang sudah ada (`core.autocrlf`, `init.defaultBranch`, `credential.helper`) tanpa diminta.
- **GitHub lewat SSH**: kunci `ssh-keygen -t ed25519`, tambahkan isi `.pub` di GitHub (Settings, SSH and GPG keys), uji `ssh -T git@github.com`.
  Beberapa akun di satu komputer: alias host di `~/.ssh/config` (`Host github-kerja` + `HostName github.com` + `IdentityFile ...`), remote
  `git@github-kerja:org/repo.git`.
- Windows: `git config --global core.autocrlf true` adalah bawaan pemasang Git for Windows; berkas skrip shell di repo lintas OS lebih aman
  dengan `.gitattributes` (`*.sh text eol=lf`).

## Tanpa hak admin

- Linux tanpa sudo: pakai git bawaan sistem bila ada; atau conda/micromamba (`micromamba install -c conda-forge git`) di folder pengguna.
- Alat yang hanya butuh operasi repo (snapshot, diff) bisa memakai pustaka git murni (gitoxide, dulwich) tanpa program `git`.
