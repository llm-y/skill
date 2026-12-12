# Pasang ulang OS lewat SSH, tanpa orang di depan mesin

Prosedur yang berhasil pada Desember 2026: PC Windows 11 (UEFI, Secure Boot aktif, satu NVMe) diganti Ubuntu Server 24.04 hanya lewat
SSH ke Windows. Data di partisi Windows hilang; yang dipertahankan hanya tata letak disk dan ESP.

**Syarat:** persetujuan eksplisit pemilik, semua data yang mau disimpan sudah dibackup dan diverifikasi, SSH admin ke OS lama jalan
(SKILL.md §3), dan mesin lain di jaringan yang sama untuk menerima laporan. Bila salah satu tidak ada, jangan mulai.

## Ide dasar

1. Kecilkan partisi OS lama dan buat **partisi pemasang** FAT32 berlabel `CIDATA` berisi isi ISO Ubuntu Server, seed cloud-init NoCloud
   (`user-data`, `meta-data`, `network-config`), dan `boot/grub/grub.cfg` yang langsung memilih `autoinstall ds=nocloud`.
2. Buat entri boot firmware ke `\EFI\boot\bootx64.efi` (shim bertanda tangan Microsoft, jadi Secure Boot tetap aktif) di partisi itu, dan
   jadikan **boot berikutnya saja** (`bootsequence`). Bila firmware gagal memulainya, boot sesudahnya kembali ke urutan normal (OS lama).
3. Autoinstall memformat hanya partisi OS lama menjadi `/`, memakai ulang ESP, dan memasang kunci SSH pengelola.
4. Sesudah boot pertama OS baru: hapus partisi pemasang dan recovery lama, perbesar `/` secara online, bersihkan entri boot lama.

## Seed autoinstall: bagian penting

```yaml
#cloud-config
users:                      # sesi pemasang: akun rescue berkunci pengelola, untuk memeriksa pemasangan yang macet
  - default
  - name: rescue
    sudo: ALL=(ALL) NOPASSWD:ALL
    lock_passwd: true
    ssh_authorized_keys: [<kunci publik pengelola>]
autoinstall:
  version: 1
  network:                  # cocokkan kartu jaringan menurut MAC; DHCP dengan identitas MAC agar IP dari router tetap
    version: 2
    ethernets: {lan0: {match: {macaddress: "<mac>"}, dhcp4: true, dhcp-identifier: mac}}
  apt: {fallback: offline-install}
  identity: {hostname: <nama>, username: <user>, password: "<hash sha512, dari berkas di luar repo>"}
  ssh: {install-server: true, allow-pw: false, authorized-keys: [<kunci publik pengelola>]}
  storage:
    config:                 # tabel partisi dipertahankan; hanya partisi OS lama yang dihapus
      - {type: disk, id: disk0, path: /dev/nvme0n1, ptable: gpt, preserve: true}
      - {type: partition, id: esp, device: disk0, number: 1, offset: <byte>, size: <byte>, flag: boot, preserve: true, grub_device: true}
      - {type: format, id: esp-fmt, volume: esp, fstype: fat32, preserve: true}
      - {type: partition, id: root, device: disk0, number: 3, offset: <byte>, size: <byte>, preserve: true, wipe: superblock}
      - {type: format, id: root-fmt, volume: root, fstype: ext4, preserve: false}
      - {type: mount, id: root-mnt, device: root-fmt, path: /}
      - {type: mount, id: esp-mnt, device: esp-fmt, path: /boot/efi}
  early-commands: [<lapor install-start>]
  late-commands:
    - curtin in-target -- sh -c "echo '<user> ALL=(ALL) NOPASSWD:ALL' > /etc/sudoers.d/90-<user> && chmod 440 /etc/sudoers.d/90-<user>"
    - <pasang layanan lapor-saat-boot di /target>
    - <lapor install-done>
  error-commands: [<lapor install-ERROR>]
  shutdown: reboot
```

Offset dan ukuran partisi diambil dari OS lama (`Get-Partition` di Windows) dan ditulis persis: `preserve: true` gagal bila tidak cocok.

## Laporan tiap tahap

Mesin yang sedang dipasang tidak bisa ditanya. Setiap tahap (pemasang hidup, mulai, selesai, ERROR, tiap boot OS baru) mengirim satu baris
`<nama> <tahap> ip=<alamat>` ke mesin lain di jaringan lewat SSH dengan **kunci terbatas** (`command="<skrip pencatat>",restrict` di
mesin penerima). Dengan begitu IP dan kemajuan selalu terlihat, juga bila DHCP memberi alamat lain.

## Gladi di QEMU dulu

Sebelum mesin sungguhan: buat disk virtual (raw sparse) dengan **GPT yang sama byte demi byte** (offset dan ukuran tiap partisi, tipe
partisi), ESP berisi pohon `EFI/Microsoft`, partisi OS lama dengan tanda tangan sistem berkas lama, dan partisi pemasang yang diisi sama
persis. Jalankan QEMU + OVMF **Secure Boot dengan kunci Microsoft** (`OVMF_CODE_4M.secboot.fd`, `OVMF_VARS_4M.ms.fd`), disk sebagai NVMe,
kartu jaringan dengan MAC mesin sungguhan, dan seed yang sama. Lulus = pemasangan selesai, OS baru boot, laporan `booted` diterima, dan
SSH dengan kunci pengelola masuk. Ulangi sampai lulus dua kali.

## Langkah di Windows (lewat SSH sebagai admin)

1. Kecilkan C: (`Resize-Partition`) dan buat partisi pemasang FAT32 berlabel `CIDATA`; salin isi ISO + seed + `grub.cfg`; cocokkan
   SHA256 setiap berkas dengan salinan di komputer pengelola.
2. Entri boot sekali:

```powershell
$out = bcdedit /copy "{bootmgr}" /d "Ubuntu installer"
$guid = [regex]::Match(($out -join " "), "\{[0-9a-fA-F-]{36}\}").Value
bcdedit /set $guid device partition=U:
bcdedit /set $guid path \EFI\boot\bootx64.efi
bcdedit /set "{fwbootmgr}" bootsequence $guid
```

3. Jadikan partisi pemasang bertipe ESP (`diskpart`: `set id=c12a7328-f81f-11d2-ba4b-00a0c93ec93b override`), seperti di gladi.
4. `Restart-Computer`, lalu tunggu laporan.

## Sesudah boot pertama (di OS baru, sudo)

```sh
D=/dev/nvme0n1
findmnt -no SOURCE / | grep -q "${D}p3"      # pastikan / memang di partisi yang dikira
sgdisk -d 5 -d 4 $D                          # hapus partisi pemasang dan recovery lama
sgdisk -t 3:8300 $D && partprobe $D || true
growpart $D 3 && resize2fs ${D}p3            # perbesar / sampai akhir disk, online
rm -rf /boot/efi/EFI/Microsoft               # sisa boot OS lama
efibootmgr                                   # hapus entri lama dengan efibootmgr -b <nomor> -B
```

Nomor partisi di atas dari satu mesin; baca tata letak mesin sendiri dulu (`lsblk`, `sgdisk -p`) dan sesuaikan.

## Catatan

- Layanan akses jarak jauh milik OS lama (AnyDesk, Tailscale, cloudflared, dsb.) ikut hilang: siapkan penggantinya di seed bila perlu.
- GPU lama (mis. NVIDIA Pascal) mungkin butuh cabang driver tertentu dan rakitan PyTorch yang masih mendukung arsitekturnya.
- Simpan semua skrip (pembangkit seed, gladi, langkah Windows, langkah sesudah boot) di repo, tanpa kunci dan hash password.
