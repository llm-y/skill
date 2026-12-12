#!/usr/bin/env python3
"""Profil gaya tulisan: paper pembanding (PDF) dibandingkan dengan naskah (LaTeX atau Markdown), hanya teks utama.

  python3 -I style_profile.py --pdf a.pdf b.pdf ... [--tex folder-naskah] [--md naskah.md] [--json]

PDF dibaca dengan `pdftotext` (poppler-utils), dari "Introduction" sampai "References". Naskah LaTeX: semua `.tex` di folder (atau
berkas yang disebut), tanpa tabel, gambar, persamaan, sitasi, dan perintah. Ukuran: panjang kalimat, kalimat > 35 kata, "we" dan
"our" per 1000 kata, kalimat pasif, hedging, tanda baca, dan kalimat yang diawali transisi. Pola pasif dan hedging berupa regex
sederhana untuk bahasa Inggris: bandingkan naskah dengan pembanding yang diukur dengan skrip yang sama, bukan dengan angka mutlak.
Tanpa dependensi di luar pustaka standar (kecuali pdftotext untuk PDF).
"""
import argparse, json, re, shutil, statistics as st, subprocess, sys
from pathlib import Path

TRANS = ["However", "Furthermore", "Moreover", "In addition", "Additionally", "Therefore", "Thus", "Hence",
         "Notably", "Importantly", "In contrast", "Finally", "First", "Second", "This", "These", "For example"]
HEDGE = r"\b(may|might|could|suggests?|indicates?|likely|appears?|seems?)\b"
PASSIVE = r"\b(is|are|was|were|be|been|being)\s+(\w+ly\s+)?\w+(ed|en|wn|lt|ought)\b"
ORDER = ["abstract", "introduction", "related", "background", "methods", "method", "materials", "results", "discussion", "conclusion"]


def pdf_text(path):
    if not shutil.which("pdftotext"):
        sys.exit("pdftotext tidak ada: pasang poppler-utils (apt) atau poppler (brew)")
    t = subprocess.run(["pdftotext", str(path), "-"], capture_output=True, text=True).stdout
    i = t.find("Introduction")
    j = max(t.rfind("\nReferences"), t.rfind("\nREFERENCES"))
    t = t[max(i, 0):j if j > i else None]
    # Buang kepala halaman, sel tabel, potongan caption: baris < 5 kata.
    t = " ".join(ln for ln in t.splitlines() if len(ln.split()) >= 5)
    return re.sub(r"-\s+(?=[a-z])", "", t)


def tex_text(t):
    t = re.sub(r"(?s)\\begin\{(table\*?|figure\*?|equation\*?|align\*?)\}.*?\\end\{\1\}", " ", t)
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\(cite[tp]?|ref|eqref|autoref|label|input|include)\{[^}]*\}", "[1]", t)
    t = re.sub(r"\\(section|subsection|subsubsection|paragraph)\*?\{[^}]*\}", " ", t)
    t = re.sub(r"\$[^$]*\$", "X", t)
    t = re.sub(r"\\[a-zA-Z]+\*?(\[[^]]*\])?", " ", t)
    t = t.replace("{", "").replace("}", "").replace("~", " ").replace("--", "-")
    return re.sub(r"\s+", " ", t)


def md_text(t):
    t = re.sub(r"(?s)```.*?```", " ", t)
    t = re.sub(r"(?m)^\s*(#|\||!\[).*$", " ", t)
    t = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", t)
    return re.sub(r"\s+", " ", t.replace("*", "").replace("`", ""))


def sentences(t):
    t = re.sub(r"\b(e\.g|i\.e|et al|Fig|Eq|vs|approx|Sect|cf|Ref)\.", r"\1", t)
    return [s for s in re.split(r"(?<=[.!?])\s+(?=[A-Z(\[])", t) if len(s.split()) >= 3]


def profile(t):
    ss = sentences(t)
    words = len(t.split())
    if not ss or not words:
        return None
    lens = [len(s.split()) for s in ss]
    k = 1000 / words
    starts = {w: sum(s.startswith(w + ",") or s.startswith(w + " ") for s in ss) for w in TRANS}
    return {
        "words": words, "sent": len(ss), "mean_len": round(st.mean(lens), 1), "median": st.median(lens),
        ">35w%": round(100 * sum(x > 35 for x in lens) / len(lens), 1),
        "we/1k": round(k * len(re.findall(r"\b[Ww]e\b", t)), 1),
        "our/1k": round(k * len(re.findall(r"\b[Oo]ur\b", t)), 1),
        "passive%": round(100 * sum(bool(re.search(PASSIVE, s)) for s in ss) / len(ss), 1),
        "hedge/1k": round(k * len(re.findall(HEDGE, t)), 1),
        ";/1k": round(k * t.count(";"), 1), ":/1k": round(k * t.count(":"), 1), "()/1k": round(k * t.count("("), 1),
        "trans%": round(100 * sum(v for w, v in starts.items() if w not in ("This", "These")) / len(ss), 1),
        "This%": round(100 * (starts["This"] + starts["These"]) / len(ss), 1),
        "top_trans": [w for v, w in sorted(((v, w) for w, v in starts.items() if v and w not in ("This", "These")), reverse=True)[:5]],
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--pdf", nargs="*", default=[], help="paper pembanding (PDF teks lengkap)")
    ap.add_argument("--tex", nargs="*", default=[], help="folder naskah LaTeX atau berkas .tex")
    ap.add_argument("--md", nargs="*", default=[], help="naskah Markdown")
    ap.add_argument("--json", action="store_true", help="keluaran JSON")
    a = ap.parse_args()
    rows = {}
    for p in map(Path, a.pdf):
        rows[p.stem] = profile(pdf_text(p))
    for p in map(Path, a.tex):
        files = [p]
        if p.is_dir():
            # Folder: hanya bagian teks utama (abstract, introduction, ..., conclusion) bila ada; selain itu semua .tex.
            rank = lambda f: next((i for i, o in enumerate(ORDER) if f.stem.lower() == o or f.stem.lower().startswith(o + "_")), 99)
            files = sorted(p.glob("*.tex"), key=rank)
            files = [f for f in files if rank(f) < 99] or files
        for f in files:
            rows["tex:" + f.stem] = profile(tex_text(f.read_text(errors="replace")))
        if len(files) > 1:
            rows["tex:SEMUA"] = profile(" ".join(tex_text(f.read_text(errors="replace")) for f in files))
    for p in map(Path, a.md):
        rows["md:" + p.stem] = profile(md_text(p.read_text(errors="replace")))
    rows = {n: r for n, r in rows.items() if r}
    if not rows:
        sys.exit("tidak ada teks yang bisa diukur; beri --pdf, --tex, atau --md")
    if a.json:
        print(json.dumps(rows, indent=1))
        return
    keys = [k for k in next(iter(rows.values())) if k != "top_trans"]
    w = max(len(n) for n in rows) + 2
    print("nama".ljust(w) + "".join(k.rjust(10) for k in keys))
    for n, r in rows.items():
        print(n.ljust(w) + "".join(str(r[k]).rjust(10) for k in keys))
    print()
    for n, r in rows.items():
        print(n.ljust(w), ", ".join(r["top_trans"]))


if __name__ == "__main__":
    main()
