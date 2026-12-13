---
name: remote-ssh-admin
description: >
  Set up and operate a remote machine over OpenSSH with public-key login only: install and harden sshd on Linux and
  Windows, an SSH config alias, passwordless sudo for an admin account, backups over SSH (rsync, restricted keys), and,
  as an advanced procedure, reinstalling the operating system remotely with nobody at the machine. Use when asked to
  give an agent or user remote admin access, add a server to ~/.ssh/config, back up a remote machine, or wipe and
  reinstall a remote PC. Kata kunci: ssh, openssh, kunci publik, akses admin, sudo, backup, install ulang OS jarak jauh.
license: GPL-3.0
compatibility: OpenSSH 8+ (Linux, macOS, Windows 10/11 OpenSSH Server), Ubuntu/Debian untuk contoh paket.
---

# Akses jarak jauh lewat OpenSSH dengan kunci publik

Tujuan: dari komputer pengelola, `ssh <alias>` masuk tanpa password, login password dimatikan, akun pengelola bisa `sudo` untuk backup
dan pemeliharaan. Setiap langkah yang bisa mengunci diri sendiri diuji dulu dari **sesi kedua** sebelum sesi pertama ditutup.

## 0. Sebelum mulai

- Pastikan izin pemilik mesin. Catat apa yang sudah ada (layanan akses jarak jauh lain, akun, data) sebelum diubah.
- Kunci privat tidak pernah disalin ke mesin lain, ke chat, ke repo, atau ke log. Yang dipindahkan hanya kunci publik (`.pub`).
- Password akun (untuk konsol darurat) disimpan di pengelola sandi atau berkas `600` di komputer pengelola, bukan di repo.

## 1. Kunci di komputer pengelola

```sh
ls ~/.ssh/id_ed25519.pub || ssh-keygen -t ed25519 -C "<nama>@<komputer>"   # passphrase dianjurkan; ssh-agent menyimpannya
```

Satu kunci per komputer pengelola. Kunci khusus (backup otomatis, laporan) dibuat terpisah dan dibatasi (§5).

## 2. Mesin tujuan Linux (Ubuntu/Debian)

```sh
sudo apt-get update && sudo apt-get install -y openssh-server
sudo systemctl enable --now ssh          # nama unit: ssh (Debian/Ubuntu), sshd (Fedora/Arch)
```

Pasang kunci publik dari komputer pengelola (masih memakai password, sekali ini saja):

```sh
ssh-copy-id -i ~/.ssh/id_ed25519.pub <user>@<alamat>
ssh -o PasswordAuthentication=no <user>@<alamat> true && echo "kunci jalan"
```

Matikan login password lewat berkas drop-in (tidak menyentuh `sshd_config` bawaan paket):

```sh
sudo tee /etc/ssh/sshd_config.d/10-kunci-saja.conf >/dev/null <<'CONF'
PasswordAuthentication no
KbdInteractiveAuthentication no
PermitRootLogin prohibit-password
CONF
sudo sshd -t && sudo systemctl restart ssh   # sesi yang sudah terbuka tidak terputus
```

`sshd -t` memeriksa sintaks dulu. Lalu, **tanpa menutup sesi yang ada**, buka sesi baru dengan kunci. Bila gagal, perbaiki dari sesi lama.
Di Ubuntu, `/etc/ssh/sshd_config.d/50-cloud-init.conf` bisa berisi `PasswordAuthentication yes`; berkas pertama yang menyebut opsi yang
menang, jadi beri nama dengan angka lebih kecil (`10-...`) atau hapus baris itu. Cek hasil akhir: `sudo sshd -T | grep -i passwordauth`.

Firewall bila aktif: `sudo ufw allow OpenSSH`.

## 3. Mesin tujuan Windows 10/11

Di PowerShell sebagai Administrator:

```powershell
Add-WindowsCapability -Online -Name OpenSSH.Server~~~~0.0.1.0
Start-Service sshd
Set-Service -Name sshd -StartupType Automatic
Get-NetFirewallRule -Name *OpenSSH* | Select-Object Name, Enabled     # aturan port 22 dibuat saat pemasangan
```

Kunci publik untuk **akun anggota Administrators** tidak dibaca dari `~\.ssh\authorized_keys`, tetapi dari
`C:\ProgramData\ssh\administrators_authorized_keys`, dan berkas itu hanya boleh bisa diakses Administrators dan SYSTEM:

```powershell
Add-Content -Path C:\ProgramData\ssh\administrators_authorized_keys -Value '<isi id_ed25519.pub>'
icacls.exe "C:\ProgramData\ssh\administrators_authorized_keys" /inheritance:r /grant "Administrators:F" /grant "SYSTEM:F"
```

Dari komputer pengelola (Windows tidak punya `ssh-copy-id`), dengan password akun Windows sekali ini. Perintah yang dikirim sama dengan
contoh di dokumentasi Microsoft (*Key-based authentication in OpenSSH for Windows*, bagian *Administrative user*), dengan SID untuk
Administrators agar tetap benar di Windows berbahasa lain:

```powershell
# Pengelola Windows (PowerShell)
$authorizedKey = Get-Content -Path $env:USERPROFILE\.ssh\id_ed25519.pub
$remotePowershell = "powershell Add-Content -Force -Path $env:ProgramData\ssh\administrators_authorized_keys -Value '$authorizedKey';icacls.exe ""$env:ProgramData\ssh\administrators_authorized_keys"" /inheritance:r /grant ""*S-1-5-32-544:F"" /grant ""SYSTEM:F"""
ssh <user>@<alamat> $remotePowershell
```

```sh
# Pengelola Linux/macOS: teks perintah yang sama
k=$(cat ~/.ssh/id_ed25519.pub)
ssh <user>@<alamat> "powershell Add-Content -Force -Path \$env:ProgramData\ssh\administrators_authorized_keys -Value '$k';icacls.exe \"\$env:ProgramData\ssh\administrators_authorized_keys\" /inheritance:r /grant \"*S-1-5-32-544:F\" /grant \"SYSTEM:F\""
ssh -o PasswordAuthentication=no <user>@<alamat> whoami        # harus masuk tanpa password
```

Jangan menulis kunci dengan `echo ... > berkas` di PowerShell 5: hasilnya UTF-16; pakai `Add-Content` seperti di atas.

Akun biasa (bukan admin) memakai `C:\Users\<user>\.ssh\authorized_keys`. Kunci admin yang ditaruh di `~\.ssh\authorized_keys`
diabaikan diam-diam, begitu juga `administrators_authorized_keys` dengan ACL yang lebih longgar: penyebab paling umum "kunci ditolak".

Sesi SSH akun anggota Administrators sudah berhak admin penuh (tanpa jendela UAC), jadi `bcdedit`, `diskpart`, dan pengaturan layanan
bisa dijalankan langsung. Periksa dari komputer pengelola: `ssh <alias> "net session >nul 2>&1 && echo admin || echo bukan-admin"`. Uji dengan sesi baru, lalu matikan password di
`C:\ProgramData\ssh\sshd_config` (`PasswordAuthentication no`) dan `Restart-Service sshd`. Shell bawaan SSH adalah `cmd.exe`; untuk
PowerShell: `New-ItemProperty -Path "HKLM:\SOFTWARE\OpenSSH" -Name DefaultShell -Value "C:\Windows\System32\WindowsPowerShell\v1.0\powershell.exe" -PropertyType String -Force`.

## 4. Alias dan akses admin

Di komputer pengelola, `~/.ssh/config`:

```sshconfig
Host <alias>
    HostName <alamat IP atau nama>
    User <user>
    IdentityFile ~/.ssh/id_ed25519
    IdentitiesOnly yes
```

Lalu `ssh <alias>`. Sidik jari kunci host diterima sekali dan tersimpan di `known_hosts`; bila berubah tanpa alasan (OS belum dipasang
ulang), jangan lanjut.

**sudo tanpa password** untuk akun pengelola (agar backup dan pemeliharaan bisa berjalan tanpa interaksi). Lebih aman membatasinya ke
perintah tertentu; akses penuh hanya untuk mesin yang memang dikelola penuh:

```sh
echo '<user> ALL=(ALL) NOPASSWD:ALL' | sudo tee /etc/sudoers.d/90-<user> >/dev/null
sudo chmod 440 /etc/sudoers.d/90-<user> && sudo visudo -c
ssh <alias> sudo -n true && echo "sudo tanpa password jalan"
```

`visudo -c` wajib: berkas sudoers yang rusak bisa mematikan `sudo` sama sekali.

Agar job tetap jalan sesudah sesi SSH ditutup: `sudo loginctl enable-linger <user>` lalu `systemd-run --user --unit=<nama> ...`, atau
`tmux`/`screen`.

## 5. Backup lewat SSH

```sh
# Tarik folder dari mesin jauh, sebagai root di sana (berkas milik user lain ikut), bisa dilanjutkan bila putus:
rsync -aHAX --numeric-ids --partial --info=progress2 --rsync-path="sudo rsync" <alias>:/etc/ ./backup/<alias>/etc/
# Cek ulang tanpa menyalin: tidak ada baris = sama
rsync -ani --rsync-path="sudo rsync" <alias>:/etc/ ./backup/<alias>/etc/
```

- Backup diverifikasi (`rsync -ani`, `rclone check`, checksum) sebelum sumber apa pun dihapus.
- Folder besar: beberapa aliran `rsync` paralel per subfolder mempercepat lewat tautan lambat.
- **Kunci terbatas** untuk otomasi: di `authorized_keys` mesin penerima, kunci itu hanya boleh menjalankan satu perintah:
  `command="/usr/local/bin/terima-laporan.sh",restrict ssh-ed25519 AAAA... laporan-otomatis`. Bocornya kunci itu tidak memberi shell.

## 6. Pasang ulang OS dari jauh (lanjutan)

Mengganti OS (mis. Windows ke Ubuntu Server) tanpa ada orang di depan mesin bisa dilakukan, tetapi satu kesalahan membuat mesin tidak
terjangkau. Prosedur yang sudah berhasil (autoinstall + entri boot sekali + gladi di QEMU dengan disk identik + akun rescue + laporan
tiap tahap) ada di [references/pasang-ulang-os.md](references/pasang-ulang-os.md). Wajib: persetujuan eksplisit pemilik, backup data
yang mau disimpan, dan gladi yang lulus sebelum mesin sungguhan disentuh.
