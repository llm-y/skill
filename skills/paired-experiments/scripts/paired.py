#!/usr/bin/env python3
"""Analisis eksperimen berpasangan dengan hasil biner (benar/salah): lengan dasar vs lengan lain pada unit yang sama.

  python3 paired.py hasil.csv [--base A] [--unit tugas] [--arm lengan] [--ok benar] [--round putaran] [--json]

CSV satu baris per percobaan: kolom unit (tugas/soal/partisipan), lengan, hasil (1/0, true/false, ya/tidak), dan opsional putaran.
Pasangan = (unit, putaran) yang ada di kedua lengan. Untuk tiap lengan: proporsi + Wilson 95%. Untuk tiap lengan vs dasar:
- McNemar eksak dua sisi atas pasangan sumbang (b = hanya dasar benar, c = hanya lengan benar);
- sign-flip eksak di tingkat unit (selisih dijumlah atas putaran): putaran dalam satu unit tidak independen, jadi bila ada
  beberapa putaran per unit, inilah p yang dilaporkan sebagai utama;
- Fisher eksak (tidak berpasangan), sebagai pembanding;
- Holm atas semua perbandingan dengan dasar.
Hanya pustaka standar Python.
"""
import argparse, csv, itertools, json, math, random, sys
from collections import defaultdict

YA = {"1", "true", "ya", "yes", "benar", "lulus", "ok", "y"}
TIDAK = {"0", "false", "tidak", "no", "salah", "gagal", "n"}


def wilson(k, n, z=1.959964):
    if n == 0:
        return 0.0, 0.0
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return max(0.0, c - h), min(1.0, c + h)


def mcnemar(b, c):
    n = b + c
    if n == 0:
        return 1.0
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(min(b, c) + 1)) / 2 ** n)


def fisher(a, b, c, d):
    """Tabel [[a, b], [c, d]]; dua sisi: jumlah peluang tabel yang tidak lebih mungkin dari tabel teramati."""
    r1, r2, c1, n = a + b, c + d, a + c, a + b + c + d
    pr = lambda x: math.comb(r1, x) * math.comb(r2, c1 - x) / math.comb(n, c1)
    obs = pr(a)
    return min(1.0, sum(pr(x) for x in range(max(0, c1 - r2), min(r1, c1) + 1) if pr(x) <= obs * (1 + 1e-9)))


def sign_flip(diffs, sims=200_000, seed=1):
    """Uji permutasi tanda di tingkat unit, dua sisi. Eksak bila <= 20 unit berselisih, selain itu Monte Carlo."""
    nz = [d for d in diffs if d]
    if not nz:
        return 1.0
    obs = abs(sum(nz)) - 1e-9
    if len(nz) <= 20:
        hits = sum(abs(sum(s * d for s, d in zip(signs, nz))) >= obs for signs in itertools.product((1, -1), repeat=len(nz)))
        return hits / 2 ** len(nz)
    rnd = random.Random(seed)
    hits = sum(abs(sum(d if rnd.random() < 0.5 else -d for d in nz)) >= obs for _ in range(sims))
    return (hits + 1) / (sims + 1)


def holm(ps):
    order = sorted(range(len(ps)), key=lambda i: ps[i])
    out, run = [0.0] * len(ps), 0.0
    for rank, i in enumerate(order):
        run = max(run, min(1.0, (len(ps) - rank) * ps[i]))
        out[i] = run
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("csv")
    ap.add_argument("--base", help="lengan dasar (bawaan: lengan pertama di berkas)")
    ap.add_argument("--unit", default="unit")
    ap.add_argument("--arm", default="arm")
    ap.add_argument("--ok", default="ok")
    ap.add_argument("--round", default=None, help="kolom putaran (bawaan: 'round' bila ada)")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    with open(a.csv, newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows:
        sys.exit("CSV kosong")
    rnd_col = a.round or ("round" if "round" in rows[0] else None)
    for col in (a.unit, a.arm, a.ok) + ((rnd_col,) if rnd_col else ()):
        if col not in rows[0]:
            sys.exit(f"kolom '{col}' tidak ada; kolom yang ada: {', '.join(rows[0])}")
    res, arms = {}, []
    for i, r in enumerate(rows, 2):
        v = r[a.ok].strip().lower()
        if v not in YA | TIDAK:
            sys.exit(f"baris {i}: nilai '{r[a.ok]}' di kolom {a.ok} bukan 1/0")
        key = (r[a.unit], r[rnd_col] if rnd_col else "")
        arm = r[a.arm]
        if arm not in arms:
            arms.append(arm)
        if (arm, key) in res:
            sys.exit(f"baris {i}: {arm} {key} muncul dua kali; beri kolom putaran (--round)")
        res[(arm, key)] = v in YA
    base = a.base or arms[0]
    if base not in arms:
        sys.exit(f"lengan dasar '{base}' tidak ada; lengan: {', '.join(arms)}")
    out = {"base": base, "arms": {}, "comparisons": []}
    for arm in arms:
        vals = [v for (x, _), v in res.items() if x == arm]
        lo, hi = wilson(sum(vals), len(vals))
        out["arms"][arm] = {"k": sum(vals), "n": len(vals), "p": sum(vals) / len(vals), "ci95": [lo, hi]}
    for arm in arms:
        if arm == base:
            continue
        keys = [k for (x, k) in res if x == base and (arm, k) in res]
        b = sum(res[(base, k)] and not res[(arm, k)] for k in keys)
        c = sum(res[(arm, k)] and not res[(base, k)] for k in keys)
        per_unit = defaultdict(int)
        for k in keys:
            per_unit[k[0]] += res[(arm, k)] - res[(base, k)]
        kb, ka = sum(res[(base, k)] for k in keys), sum(res[(arm, k)] for k in keys)
        n = len(keys)
        comp = {"arm": arm, "pairs": n, "units": len(per_unit), "base_ok": kb, "arm_ok": ka, "only_base": b, "only_arm": c,
                "diff": (ka - kb) / n if n else 0.0, "mcnemar_p": mcnemar(b, c), "sign_flip_p": sign_flip(list(per_unit.values())),
                "fisher_p": fisher(ka, n - ka, kb, n - kb)}
        comp["primary"] = "sign_flip_p" if n > len(per_unit) else "mcnemar_p"
        out["comparisons"].append(comp)
    for comp, h in zip(out["comparisons"], holm([c[c["primary"]] for c in out["comparisons"]])):
        comp["holm_p"] = h
    if a.json:
        print(json.dumps(out, indent=1))
        return
    print(f"Lengan (dasar: {base})")
    for arm, s in out["arms"].items():
        print(f"  {arm}: {s['k']}/{s['n']} = {100 * s['p']:.1f}% (Wilson 95% {100 * s['ci95'][0]:.1f}–{100 * s['ci95'][1]:.1f}%)")
    for c in out["comparisons"]:
        print(f"\n{c['arm']} vs {base}: {c['pairs']} pasangan, {c['units']} unit")
        print(f"  benar {c['base_ok']} -> {c['arm_ok']} (selisih {100 * c['diff']:+.1f} poin); sumbang: hanya {base} {c['only_base']}, hanya {c['arm']} {c['only_arm']}")
        print(f"  McNemar eksak p = {c['mcnemar_p']:.4g}; sign-flip per unit p = {c['sign_flip_p']:.4g}; Fisher (tak berpasangan) p = {c['fisher_p']:.4g}")
        print(f"  utama: {c['primary']}; Holm p = {c['holm_p']:.4g}")


if __name__ == "__main__":
    main()
