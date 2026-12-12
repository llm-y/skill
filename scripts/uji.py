#!/usr/bin/env python3
"""Uji repo skill: validator bangun.py menolak skill cacat, pasang.sh memasang dan menolak checksum salah, tanpa jaringan.

  python3 scripts/uji.py
"""
import os, shutil, subprocess, sys, tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
gagal = 0


def cek(nama, ok, info=""):
    global gagal
    print(("LULUS " if ok else "GAGAL ") + nama)
    if not ok:
        gagal += 1
        print(info)


r = subprocess.run([sys.executable, "scripts/bangun.py", "--cek"], cwd=ROOT, capture_output=True, text=True)
cek("bangun.py --cek: semua skill sah dan indeks terbaru", r.returncode == 0, r.stdout + r.stderr)

with tempfile.TemporaryDirectory() as t:
    T = Path(t)
    salin = T / "repo"
    shutil.copytree(ROOT, salin, ignore=shutil.ignore_patterns(".git"))
    contoh = salin / "skills/journal-cbm/SKILL.md"
    asli = contoh.read_text()
    for nama, ubah, pesan in [
        ("name beda dengan folder", asli.replace("name: journal-cbm", "name: journal-lain"), "harus sama dengan nama folder"),
        ("name huruf besar", asli.replace("name: journal-cbm", "name: Journal-CBM"), "tidak sah"),
        ("name dua tanda hubung", asli.replace("name: journal-cbm", "name: journal--cbm"), "tidak sah"),
        ("description kosong", asli.replace("description: >", "description:", 1).split("\n", 1)[0] + "\n" + "\n".join(
            l for l in asli.split("\n")[1:] if not l.startswith("  ") or l.startswith("  journal") or l.startswith("  publisher") or l.startswith("  checked")), "description 0"),
        ("tanpa frontmatter", asli.split("---\n", 2)[2], "frontmatter YAML tidak ada"),
        ("rujukan berkas hilang", asli + "\nLihat [x](references/tidak-ada.md).\n", "rujukan references/tidak-ada.md tidak ada"),
    ]:
        contoh.write_text(ubah)
        r = subprocess.run([sys.executable, "scripts/bangun.py", "--cek"], cwd=salin, capture_output=True, text=True)
        cek(f"validator menolak: {nama}", r.returncode == 1 and pesan in r.stdout, r.stdout)
    contoh.write_text(asli)
    (salin / "skills/journal-cbm/references/pembanding.md").write_text("diubah\n")
    r = subprocess.run([sys.executable, "scripts/bangun.py", "--cek"], cwd=salin, capture_output=True, text=True)
    cek("--cek: berkas skill berubah tanpa bangun ulang -> indeks basi", r.returncode == 1 and "files.txt belum diperbarui" in r.stdout, r.stdout)

    # pasang.sh dengan curl tiruan yang menyalin dari salinan repo (sebagai situs).
    situs = T / "situs"
    shutil.copytree(ROOT, situs, ignore=shutil.ignore_patterns(".git"))
    bin_ = T / "bin"
    bin_.mkdir()
    (bin_ / "curl").write_text(f'#!/bin/sh\nout=; while [ $# -gt 1 ]; do [ "$1" = -o ] && out=$2; shift; done\n'
                               f'f={situs}/${{1#https://ll.my.id/skill/}}\n[ -f "$f" ] || exit 22\ncp "$f" "$out"\n')
    (bin_ / "curl").chmod(0o755)
    env = {**os.environ, "PATH": f"{bin_}:/usr/bin:/bin", "HOME": str(T / "home")}

    def pasang(*a, **e):
        return subprocess.run(["sh", str(ROOT / "pasang.sh"), *a], env={**env, **e}, capture_output=True, text=True)

    r = pasang("paired-experiments", "journal-cbm")
    dir_ = T / "home/.claude/skills"
    cek("pasang: dua skill ke ~/.claude/skills, berkas lengkap, skrip bisa dijalankan",
        r.returncode == 0 and (dir_ / "paired-experiments/scripts/paired.py").stat().st_mode & 0o111
        and (dir_ / "journal-cbm/references/pembanding.md").read_text() == (ROOT / "skills/journal-cbm/references/pembanding.md").read_text(),
        r.stdout + r.stderr)
    (dir_ / "journal-cbm/sisa-lama.txt").write_text("x")
    r = pasang("journal-cbm", SKILL_DIR=str(dir_))
    cek("pasang ulang: diganti utuh (berkas lama hilang)", r.returncode == 0 and not (dir_ / "journal-cbm/sisa-lama.txt").exists(), r.stderr)
    r = pasang("tidak-ada")
    cek("pasang: skill tidak ada -> galat dan arahan llms.txt", r.returncode == 1 and "llms.txt" in r.stderr, r.stderr)
    r = pasang("../etc")
    cek("pasang: nama tidak sah ditolak", r.returncode == 1 and "tidak sah" in r.stderr, r.stderr)
    (situs / "skills/journal-style/SKILL.md").write_text("disusupi\n")
    r = pasang("journal-style", SKILL_DIR=str(T / "proyek/.claude/skills"))
    cek("pasang: checksum salah -> tidak dipasang", r.returncode == 1 and "checksum" in r.stderr and not (T / "proyek/.claude/skills/journal-style").exists(), r.stderr)
    r = pasang()
    cek("pasang tanpa nama: petunjuk, exit 2", r.returncode == 2 and "llms.txt" in r.stdout, r.stdout)

r = subprocess.run(["sh", "-n", str(ROOT / "pasang.sh")], capture_output=True, text=True)
cek("sintaks pasang.sh", r.returncode == 0, r.stderr)
print(f"gagal: {gagal}")
sys.exit(1 if gagal else 0)
