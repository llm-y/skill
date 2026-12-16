#!/usr/bin/env python3
# /// script
# requires-python = ">=3.9"
# dependencies = ["matplotlib>=3.7"]
# ///
"""Graphical abstract tiga panel (incumbent -> usulan -> hasil) pada ukuran baca Elsevier, dengan pemeriksaan sebelum menyimpan.

  uv run ga_template.py konfigurasi.json --out Graphical_abstract [--abstrak abstrak.txt]
  uv run ga_template.py --contoh > konfigurasi.json      # konfigurasi contoh untuk disunting
  (atau python3 -I ga_template.py ... bila matplotlib terpasang untuk interpreter itu, bukan di site-packages pengguna)

Keluaran: <out>.pdf (vektor, huruf tertanam) dan <out>.png (2656 x 1062 px, 2x batas minimum 1328 px).
Kanvas 13,28 x 5,31 cm = rasio templat Elsevier 1328:531, jadi ukuran huruf di sini sama dengan ukuran saat dibaca pada 13 cm.

Skrip berhenti (exit 1) dan tidak menyimpan bila:
  - teks lebih kecil dari 7 pt;
  - ada teks yang keluar dari panelnya atau dari kanvas;
  - kontras warna teks terhadap latar panel < 4,5:1 (WCAG AA);
  - dengan --abstrak: ada angka di panel hasil yang tidak muncul di teks abstrak/naskah (angka GA = angka naskah).

Butuh matplotlib (metadata PEP 723 di atas: `uv run` memasangnya sendiri); huruf STIXGeneral (mirip Times) ikut terpasang bersama matplotlib.
"""
import argparse, json, re, sys
from pathlib import Path

CONTOH = {
    "judul": "One-sentence message of the paper, stated as a finding",
    "kaki": "Scope line: setting, data, hardware",
    "panel": [
        {"judul": "Incumbent", "warna": "grey",
         "baris": ["Named standard A", "Named tool B"],
         "celah": "What both\nleave open"},
        {"judul": "Proposed method", "warna": "blue",
         "butir": [["M1", "first component"], ["M2", "second component"], ["M3", "third component"]]},
        {"judul": "Evaluation on N runs", "warna": "orange",
         "hasil": [{"label": "Task X: error, baseline to proposed", "angka": "12% → 3%", "tag": "M1"},
                   {"label": "Task Y: energy share at equal accuracy", "angka": "0.41", "sub": "95% CI 0.38–0.44"}]},
    ],
}

# Okabe-Ito; teks berwarna memakai versi gelap agar kontrasnya >= 4,5:1 pada latar panel.
WARNA = {"grey": ("#555555", "#F2F2F2", "#333333"), "blue": ("#0072B2", "#EAF3FA", "#005A8C"),
         "orange": ("#E69F00", "#FDF3E1", "#A84A00"), "green": ("#009E73", "#E6F5EF", "#00684A")}
MIN_PT = 7.0


def luminans(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def kontras(a, b):
    x, y = luminans(a), luminans(b)
    return (max(x, y) + 0.05) / (min(x, y) + 0.05)


def angka(s):
    return [x.replace("−", "-").rstrip("%") for x in re.findall(r"(?<![\w.])[-−]?\d+(?:[.,]\d+)*%?", s)]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("konfigurasi", nargs="?")
    ap.add_argument("--out", default="Graphical_abstract")
    ap.add_argument("--abstrak", help="teks abstrak atau naskah (.txt/.md/.tex) untuk menelusuri angka")
    ap.add_argument("--contoh", action="store_true", help="cetak konfigurasi contoh lalu keluar")
    a = ap.parse_args()
    if a.contoh:
        print(json.dumps(CONTOH, indent=2, ensure_ascii=False))
        return 0
    if not a.konfigurasi:
        ap.error("butuh berkas konfigurasi (atau --contoh)")
    k = json.loads(Path(a.konfigurasi).read_text(encoding="utf-8"))

    gagal = []
    if a.abstrak:
        teks = " ".join(Path(a.abstrak).read_text(encoding="utf-8").replace("\\%", "%").replace("$", "").split())
        ada = set(angka(teks))
        for p in k["panel"]:
            for h in p.get("hasil", []):
                for x in angka(h["angka"] + " " + h.get("sub", "")):
                    if x not in ada:
                        gagal.append(f"angka {x!r} ({h['label']}) tidak ada di {a.abstrak}")
    if gagal:
        print("\n".join("GAGAL: " + g for g in gagal))
        return 1

    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
    plt.rcParams.update({"font.family": "serif", "font.serif": ["STIXGeneral"], "mathtext.fontset": "stix",
                         "pdf.fonttype": 42})

    W, H = 13.28, 5.31                                   # satuan sumbu = cm pada ukuran baca
    fig = plt.figure(figsize=(W / 2.54 + 1e-4, H / 2.54 + 1e-4), facecolor="white")
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
    teks_panel = []                                       # (objek teks, indeks panel atau None, warna latar)

    def tulis(x, y, s, pt, pi, latar="#FFFFFF", **kw):
        if pt < MIN_PT:
            gagal.append(f"teks {s[:30]!r}: {pt} pt (< {MIN_PT})")
        t = ax.text(x, y, s, fontsize=pt, ha=kw.pop("ha", "center"), va=kw.pop("va", "center"), **kw)
        teks_panel.append((t, pi, latar, kw.get("color", "#000000")))
        return t

    tulis(W / 2, 4.88, k["judul"], 8.4, None, weight="bold")
    n = len(k["panel"])
    lebar = [2.6] + [(W - 0.3 - 2.6 - 0.55 * (n - 1)) / (n - 1)] * (n - 1) if n > 1 else [W - 0.3]
    x0, y0, tinggi, kotak = 0.15, 0.55, 3.75, []
    for i, p in enumerate(k["panel"]):
        garis, latar, tinta = WARNA[p.get("warna", "grey")]
        w = lebar[i]
        ax.add_patch(FancyBboxPatch((x0, y0), w, tinggi, boxstyle="round,pad=0,rounding_size=0.12", fc=latar, ec=garis, lw=1.0))
        kotak.append((x0, y0, x0 + w, y0 + tinggi))
        xc = x0 + w / 2
        tulis(xc, 3.95, p["judul"], 8.2, i, latar, weight="bold", color=tinta if i else "#000000")
        if "baris" in p:
            tulis(xc, 2.5, "\n\n".join(p["baris"]), 7.8, i, latar, linespacing=1.25)
        if p.get("celah"):
            ax.plot([x0 + 0.25, x0 + w - 0.25], [1.55, 1.55], color=garis, lw=0.6)
            tulis(xc, 1.05, p["celah"], 7.8, i, latar, weight="bold", color=WARNA["orange"][2], wrap=False)
        for j, (tag, isi) in enumerate(p.get("butir", [])):
            y = 3.43 - j * 0.52
            tulis(x0 + 0.15, y, tag, 7.8, i, latar, ha="left", weight="bold", color=tinta)
            tulis(x0 + 0.75, y, isi, 7.8, i, latar, ha="left")
        hasil = p.get("hasil", [])
        for j, h in enumerate(hasil):
            atas = 3.3 - j * (2.75 / max(len(hasil), 1))
            tulis(xc, atas, h["label"], 7.0, i, latar, linespacing=1.15)
            tulis(xc, atas - 0.6, h["angka"], 10.0, i, latar, weight="bold")
            if h.get("tag"):
                tulis(x0 + 0.25, atas - 0.6, h["tag"], 7.8, i, latar, ha="left", weight="bold", color=WARNA["blue"][2])
            if h.get("sub"):
                tulis(xc, atas - 1.05, h["sub"], 7.6, i, latar, weight="bold")
        if i < n - 1:
            ax.add_patch(FancyArrowPatch((x0 + w + 0.05, 2.425), (x0 + w + 0.5, 2.425), arrowstyle="-|>",
                                         mutation_scale=11, lw=1.4, color="#555555"))
        x0 += w + 0.55
    if k.get("kaki"):
        tulis(W / 2, 0.24, k["kaki"], 7.0, None, color="#555555")

    fig.canvas.draw()
    r = fig.canvas.get_renderer()
    inv = ax.transData.inverted()
    for t, pi, latar, warna in teks_panel:
        (a0, b0), (a1, b1) = inv.transform(t.get_window_extent(r).get_points())
        batas = kotak[pi] if pi is not None else (0, 0, W, H)
        pad = 0.08 if pi is not None else 0.0
        if a0 < batas[0] + pad or a1 > batas[2] - pad or b0 < batas[1] + pad or b1 > batas[3] - pad:
            gagal.append(f"teks keluar dari {'panel ' + str(pi + 1) if pi is not None else 'kanvas'}: {t.get_text()[:40]!r}")
        c = kontras(matplotlib.colors.to_hex(warna), latar)
        if c < 4.5:
            gagal.append(f"kontras {c:.2f}:1 untuk {t.get_text()[:30]!r} (< 4,5:1)")
    if gagal:
        print("\n".join("GAGAL: " + g for g in gagal))
        return 1
    fig.savefig(a.out + ".pdf", facecolor="white")
    fig.savefig(a.out + ".png", dpi=508, facecolor="white")   # 13,28 cm x 508 dpi = 2656 px
    print(f"tulis {a.out}.pdf dan {a.out}.png")
    return 0


if __name__ == "__main__":
    sys.exit(main())
