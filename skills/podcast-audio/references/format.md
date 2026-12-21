# Format naskah

Rincian format `dialog.txt` (podcast) dan naskah drama. Ringkasannya ada di `SKILL.md`.

## Podcast dua host (`dialog.txt`)

Satu baris satu giliran. Penutur `A:` atau `B:`. Direktif ditulis dalam kurung siku di
awal baris, boleh digabung.

```
A: Halo, selamat datang di podcast internal.
B: [overlap=0.3] Halo. Hari ini soal keamanan data.
A: [pause=0.4][gaya=tawa] Hahaha, siap, mulai pelan-pelan.
```

- `[overlap=0.35]`: giliran ini mulai 0,35 detik sebelum giliran sebelumnya selesai,
  sehingga terdengar saling menyahut.
- `[pause=0.6]`: jeda 0,6 detik sebelum baris ini.
- `...` di dalam kalimat: jeda pendek sekitar 0,45 detik.
- Baris diawali `#`: komentar, tidak dibacakan.

## Ekspresi per baris (`[gaya=...]`)

| `[gaya=...]` | Efek | Untuk |
|---|---|---|
| `santai` (default) | tempo dan nada normal | obrolan biasa |
| `serius` | tempo 0,95, nada -0,5 st | pembahasan inti |
| `tegas` | tempo 1,03, nada -0,3 st | penekanan, menutup kalimat |
| `pelan` | tempo 0,90 | bagian penting |
| `cepat` | tempo 1,08 | selaan cepat |
| `tanya` | nada +0,5 st | kalimat bertanya |
| `kaget` | tempo 1,06, nada +0,8 st | terkejut |
| `tawa` | tempo 1,02, nada +0,3 st | tertawa kecil |
| `kesal` | tempo 1,02, nada -1,0 st | mengeluh |
| `semangat` | tempo 1,06, nada +0,6 st | ajakan, penutup |
| `bisik` | tempo 0,94, nada -0,2 st | setengah berbisik |

Default semua baris lewat `--gaya serius` atau `gaya = "serius"` di `podcast.toml`; baris
dengan `[gaya=...]` tetap menimpa. Alias diterima: `ketawa` menjadi `tawa`, `kesel` menjadi
`kesal`, `marah` menjadi `ngegas`, `tenang` menjadi `kalem`, `sedih` menjadi `pelan`.

## Mood sahutan (`[sela=...]`)

Sahutan pendek di tengah kalimat, diucapkan host lawan bicara.

| `[sela=...]` | Contoh | Nada |
|---|---|---|
| `auto` (default) | campuran santai, senang, kalem, tawa | netral hangat |
| `santai` / `kalem` | "Iya.", "Betul juga." | datar |
| `seneng` | "Wah, iya!", "Asik." | +0,5 st |
| `ceria` | "Nah, kan!" | +0,8 st |
| `tawa` | "Hahaha, iya." | +0,3 st |
| `kaget` | "Oh, gitu?" | +0,8 st |
| `ngegas` | "Lho, kok gitu?" | tempo 1,10 |
| `ngambek` | "Yah, gitu deh." | -0,8 st |
| `serius` | "Hmm, menarik." | turun sedikit |
| `bisik` | "Pssst, iya." | pelan |

Mode `auto` tidak pernah mengambil `ngambek`/`ngegas` sendiri: dua mood itu harus diminta
eksplisit, karena bila muncul acak terdengar seperti bertengkar. Satu baris hanya dapat
satu sahutan.

## Drama audio (`drama.py`)

Narator dan lebih dari dua aktor. Tokoh didefinisikan di `drama.toml` pada
`[karakter.NAMA]` (deskripsi suara, tempo, nada). Naskah berformat `NAMA: teks`.

```
NARATOR: Di sebuah kantor, pagi yang biasa saja.
BUDI: [sfx=pintu] Selamat pagi, semuanya.
SARI: [pan=-0.3] Pagi, Budi.
NARATOR: [musik=tegang] Tapi hari itu tidak biasa.
```

Direktif per baris:

- `[sfx=nama]`: efek suara dari folder `sfx/`.
- `[musik=nama]` dan `[musik-stop]`: musik latar dari folder `musik/`.
- `[pan=-1..1]`: posisi kiri-kanan di panggung stereo.
- `[jauh=0..1]`: kesan jarak (lebih jauh, lebih kecil dan beraung). Jangan diberikan ke
  narator; suara narator harus dekat dan jelas.

Untuk drama, matikan time-stretch dan pitch-shift (biarkan `speed`/`pitch` natural,
`kontras_nada=0`), dan bedakan tokoh lewat deskripsi suara serta `timesteps` lebih tinggi
(sekitar 32). Adegan telepon: selesaikan dulu efek suaranya, baru penelepon bicara.

## Pengaturan di `.toml`

Pilihan yang mahal untuk diingat disimpan di `podcast.toml` (atau `drama.toml`): `voice_a`,
`voice_b`, `speed`, `pitch`, `cfg` (ekspresivitas, 2,0 netral), `gaya`, `seed` (isi sama
= hasil bisa diulang), `noise` (room tone dBFS, jangan dinolkan), dan `kontras_nada`
(beda nada minimal A dan B dalam Hz). Argumen CLI menimpa file ini.
