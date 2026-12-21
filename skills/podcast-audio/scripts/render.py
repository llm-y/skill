"""Render naskah podcast dua host (A/B) dengan VoxCPM2, semuanya lokal.

Pakai: python render.py dialog.txt --a "<deskripsi suara A>" --b "<deskripsi suara B>" -o podcast.wav
Naskah: satu baris satu giliran, "A: teks" atau "B: teks". Baris "[jeda=1.5]" menyisipkan jeda (detik).
"""
import argparse
import re

import numpy as np
import soundfile as sf

JEDA_ANTAR = 0.35  # detik di antara dua giliran


def baca_naskah(path):
    """Daftar ("A"|"B", teks) atau ("jeda", detik)."""
    hasil = []
    for baris in open(path, encoding="utf-8"):
        baris = baris.strip()
        m = re.fullmatch(r"\[jeda=([\d.]+)\]", baris)
        if m:
            hasil.append(("jeda", float(m.group(1))))
            continue
        m = re.match(r"([AB])\s*:\s*(.+)", baris)
        if m:
            # Tanda lain dalam kurung siku tidak diucapkan.
            teks = re.sub(r"\s*\[[^\]]*\]\s*", " ", m.group(2)).strip()
            if teks:
                hasil.append((m.group(1), teks))
    return hasil


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("naskah")
    ap.add_argument("--a", required=True, help="deskripsi suara host A (bahasa Inggris)")
    ap.add_argument("--b", required=True, help="deskripsi suara host B (bahasa Inggris)")
    ap.add_argument("-o", "--keluar", default="podcast.wav")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    import torch
    from voxcpm import VoxCPM
    model = VoxCPM.from_pretrained("openbmb/VoxCPM2", load_denoiser=False)
    sr = model.tts_model.sample_rate
    suara = {"A": args.a, "B": args.b}

    potongan = []
    for siapa, isi in baca_naskah(args.naskah):
        if siapa == "jeda":
            potongan.append(np.zeros(int(isi * sr), dtype=np.float32))
            continue
        # Desain suara VoxCPM2: deskripsi dalam kurung di awal teks.
        torch.manual_seed(args.seed)  # hasil sama tiap render
        wav = model.generate(text=f"({suara[siapa]}){isi}", cfg_value=2.0, inference_timesteps=10)
        potongan.append(np.asarray(wav, dtype=np.float32))
        potongan.append(np.zeros(int(JEDA_ANTAR * sr), dtype=np.float32))
        print(f"{siapa}: {isi[:60]}")
    sf.write(args.keluar, np.concatenate(potongan), sr)
    print(f"Tersimpan: {args.keluar}")


if __name__ == "__main__":
    main()
