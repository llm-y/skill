#!/usr/bin/env python3
"""Pemeriksa mekanis naskah untuk Biomedical Signal Processing and Control (BSPC).

Stdlib-only. Masukan: .tex / .md / .txt / .docx. Opsional: berkas highlights.
Pemakaian:
    python -I cek_bspc.py naskah.tex [--highlights highlights.txt]
Keluaran: laporan teks dengan label [OK] / [INFO] / [PERIKSA] / [GAGAL].
Ini pemeriksaan permukaan; tidak menggantikan pembacaan manusia.
"""
import argparse
import re
import sys
import zipfile
from pathlib import Path


def baca(path: Path) -> str:
    if path.suffix.lower() == ".docx":
        with zipfile.ZipFile(path) as z:
            xml = z.read("word/document.xml").decode("utf-8", "ignore")
        xml = re.sub(r"</w:p>", "\n", xml)
        xml = re.sub(r"<w:tab/>", "\t", xml)
        txt = re.sub(r"<[^>]+>", "", xml)
        for a, b in (("&amp;", "&"), ("&lt;", "<"), ("&gt;", ">"), ("&quot;", '"'), ("&apos;", "'")):
            txt = txt.replace(a, b)
        return txt
    return path.read_text(encoding="utf-8", errors="ignore")


def bersihkan_tex(t: str) -> str:
    t = re.sub(r"(?<!\\)%.*", "", t)
    t = re.sub(r"\\(cite|ref|eqref|label)\{[^}]*\}", " ", t)
    t = re.sub(r"\\[a-zA-Z]+\*?(\[[^\]]*\])?", " ", t)
    t = t.replace("{", " ").replace("}", " ")
    return t


def kata(t: str) -> int:
    return len(re.findall(r"[A-Za-z][A-Za-z0-9\-']*|\d+(?:\.\d+)?", t))


def ambil_abstrak(raw: str, is_tex: bool) -> str:
    if is_tex:
        m = re.search(r"\\begin\{abstract\}(.*?)\\end\{abstract\}", raw, re.S)
        if m:
            return bersihkan_tex(m.group(1))
    m = re.search(r"(?im)^\s*#*\s*abstract\s*:?\s*$(.*?)(?=^\s*#*\s*(keywords?|key words|highlights|1\.?\s+introduction|introduction)\b)",
                  raw, re.S | re.M)
    if m:
        return m.group(1)
    m = re.search(r"(?is)abstract[:.\s]+(.{200,3000}?)(?=keywords?|1\.?\s*introduction)", raw)
    return m.group(1) if m else ""


def ambil_keywords(raw: str, is_tex: bool):
    if is_tex:
        m = re.search(r"\\begin\{keyword\}(.*?)\\end\{keyword\}", raw, re.S)
        if m:
            items = re.split(r"\\sep|;|,", m.group(1))
            return [i.strip() for i in items if i.strip()]
    m = re.search(r"(?im)^\s*#*\s*key\s*words?\s*[:\-—]?\s*(.*)$", raw)
    if not m:
        return None
    line = m.group(1).strip()
    if not line:
        nxt = raw[m.end():].strip().splitlines()
        line = nxt[0] if nxt else ""
    items = re.split(r"[;,·•]", line)
    return [i.strip() for i in items if i.strip()]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("naskah")
    ap.add_argument("--highlights")
    a = ap.parse_args()

    p = Path(a.naskah)
    if not p.exists():
        sys.exit(f"Berkas tidak ada: {p}")
    raw = baca(p)
    is_tex = p.suffix.lower() == ".tex"
    teks = bersihkan_tex(raw) if is_tex else raw
    low = re.sub(r"\s+", " ", teks.lower())
    out = []

    def lapor(status, pesan):
        out.append(f"[{status}] {pesan}")

    # 1. Abstrak
    ab = ambil_abstrak(raw, is_tex)
    if not ab.strip():
        lapor("PERIKSA", "Abstrak tidak terdeteksi otomatis — periksa manual (≤250 kata).")
    else:
        n = kata(ab)
        lapor("OK" if n <= 250 else "GAGAL", f"Abstrak {n} kata (batas GfA 250).")
        if not re.search(r"\d+(\.\d+)?\s*%|\d+\.\d+", ab):
            lapor("PERIKSA", "Abstrak tanpa angka hasil — korpus terkuat menaruh angka & dataset di abstrak.")
        if not re.search(r"(?i)bci|iv[- ]?2a|openbmi|physionet|eegmmidb|dataset|benchmark", ab):
            lapor("PERIKSA", "Abstrak tidak menyebut dataset/benchmark.")
        if not re.search(r"(?i)session|subject|loso|leave-one|cross-|within-", ab):
            lapor("PERIKSA", "Abstrak tidak menyebut protokol evaluasi.")
        if re.search(r"\[\d+", ab):
            lapor("GAGAL", "Abstrak mengandung sitasi — GfA meminta tanpa referensi.")
        if re.search(r"(?i)\b(background|objectives?|methods|results|conclusions?)\s*:", ab):
            lapor("PERIKSA", "Abstrak berlabel (Background/Methods/Results/...) — korpus BSPC hampir selalu satu paragraf "
                             "tanpa label (pola-terukur-korpus.md §2).")
        # angka abstrak muncul di badan?
        sisa = teks.replace(ab, " ")
        hilang = [x for x in set(re.findall(r"\d+\.\d+", ab)) if not re.search(r"(?<![\d.])" + re.escape(x) + r"(?![\d])", sisa)]
        if hilang:
            lapor("PERIKSA", f"Angka abstrak tidak ditemukan di badan naskah: {', '.join(sorted(hilang))}")

    # 2. Keywords
    kw = ambil_keywords(raw, is_tex)
    if kw is None:
        lapor("GAGAL", "Keywords tidak ditemukan (GfA: 1–7).")
    else:
        lapor("OK" if 1 <= len(kw) <= 7 else "GAGAL", f"Keywords {len(kw)} butir: {'; '.join(kw)[:200]}")
        multi = [k for k in kw if re.search(r"\b(and|of)\b", k, re.I)]
        if multi:
            lapor("PERIKSA", f"Keyword dengan 'and'/'of' (GfA menyarankan dihindari): {multi}")

    # 3. Highlights
    if a.highlights:
        hl = [re.sub(r"^\s*(?:[-•*]|\d+[.)])\s*", "", l).strip() for l in baca(Path(a.highlights)).splitlines() if l.strip()]
        hl = [l for l in hl if not re.match(r"(?i)^highlights?$", l)]
        lapor("OK" if 3 <= len(hl) <= 5 else "GAGAL", f"Highlights {len(hl)} butir (GfA 3–5).")
        for l in hl:
            if len(l) > 85:
                lapor("GAGAL", f"Highlight {len(l)} karakter (>85): {l[:90]}")
        tanpa_titik = [l for l in hl if not l.rstrip().endswith(".")]
        if tanpa_titik:
            lapor("PERIKSA", f"{len(tanpa_titik)} highlight tanpa titik di akhir — semua 45 highlight korpus diakhiri titik.")
        if "highlight" not in Path(a.highlights).name.lower():
            lapor("PERIKSA", "Nama berkas highlights harus mengandung kata 'highlights'.")
    elif is_tex and re.search(r"\\begin\{highlights\}", raw):
        isi = re.search(r"\\begin\{highlights\}(.*?)\\end\{highlights\}", raw, re.S).group(1)
        hl = [bersihkan_tex(x).strip() for x in re.split(r"\\item", isi)[1:]]
        panjang = [h for h in hl if len(h) > 85]
        lapor("OK" if 3 <= len(hl) <= 5 and not panjang else "GAGAL",
              f"Highlights (dalam .tex) {len(hl)} butir; >85 karakter: {len(panjang)} (GfA: 3–5, ≤85; tetap unggah berkas terpisah)")
    else:
        lapor("INFO", "Highlights tidak diperiksa (gunakan --highlights). GfA: wajib, 3–5 butir ≤85 karakter.")

    # 3b. Rumus dan algoritma (korpus: rumus di semua artikel, median ±13; Algorithm 1 di 7 dari 15)
    if is_tex:
        n_eq = len(re.findall(r"\\begin\{(equation|align|gather|multline)\}", raw))
        alg = bool(re.search(r"\\begin\{algorithm\}", raw))
        lapor("OK" if n_eq >= 4 else "PERIKSA", f"Rumus bernomor: {n_eq} (korpus median ±13, minimum 4); Algorithm: "
              f"{'ada' if alg else 'tidak ada'} (7 dari 15 artikel korpus).")

    # 4. Deklarasi
    dekl = {
        "CRediT authorship contribution statement": r"credit|author(ship)? contribution",
        "Declaration of competing interest": r"competing interest|conflict of interest",
        "Data availability": r"data availability|data and code availability",
        "Declaration of generative AI": r"generative ai|ai-assisted",
        "Funding sentence": r"funding|grant|did not receive any specific grant",
        "Ethical statement": r"ethic|helsinki|informed consent",
        "Acknowledgements": r"acknowledg",
    }
    for nama, pola in dekl.items():
        lapor("OK" if re.search(pola, low) else "PERIKSA", f"{nama}: {'ada' if re.search(pola, low) else 'tidak terdeteksi'}")

    # 5. Ketelitian eksperimen
    rigor = {
        "Cohen's kappa": r"kappa|κ",
        "Seed/ulangan": r"\bseeds?\b|repeated (runs|five|5|ten)|independent runs",
        "Uji Wilcoxon / berpasangan": r"wilcoxon|paired t|permutation test",
        "Koreksi multipel": r"holm|benjamini|bonferroni|false discovery",
        "Effect size / CI": r"effect size|cohen'?s d|rank-biserial|cliff|confidence interval|\bci\b|bootstrap",
        "W/T/L atau per-subjek": r"w/t/l|per-subject|subject-level|each subject",
        "Protokol session-to-session": r"session-to-session|cross-session|session 1 for training",
        "Protokol LOSO/cross-subject": r"leave-one-subject|loso|cross-subject|subject-independent|unseen subject",
        "Ablasi": r"ablation",
        "Kompleksitas (params/FLOPs)": r"\bflops\b|\bmacs\b|trainable parameters|number of parameters|\bparams\b|\d(?:\.\d+)?\s?[km] param",
        "Latensi inferensi": r"latency|inference time|\d\s?ms\b",
        "Kontrol leakage dinyatakan": r"leak|training (partition|data|trials) only|fitted on the (retained )?training|before (windowing|segmentation)",
        "Neurofisiologi mu/beta/C3/C4": r"\bmu\b|μ rhythm|beta band|\bc3\b|\bc4\b|\bcz\b|\berd\b|\bers\b|erd/ers|sensorimotor",
        "Limitations": r"limitation",
        "Kode dirilis": r"github|zenodo|code (is|are) (publicly )?available",
    }
    for nama, pola in rigor.items():
        ada = re.search(pola, low)
        lapor("OK" if ada else "PERIKSA", f"{nama}: {'ada' if ada else 'tidak terdeteksi'}")

    # 6. Sitasi BSPC & referensi
    nbspc = len(re.findall(r"biomed\.? signal process\.? control|biomedical signal processing and control", low))
    lapor("OK" if nbspc >= 2 else "PERIKSA", f"Sitasi BSPC terdeteksi: {nbspc} (korpus 0–8 per artikel, umumnya 1–4).")
    _i = max(raw.rfind("\nReferences"), raw.rfind("\\begin{thebibliography}"), raw.rfind("\nREFERENCES"))
    if _i > 0:
        tahun = [int(y) for y in re.findall(r"\b(19[89]\d|20[0-2]\d)\b", raw[_i:])]
        if tahun:
            baru = sum(1 for y in tahun if y >= 2024)
            lapor("INFO", f"Tahun ≥2024 di daftar pustaka: {baru} dari {len(tahun)} kemunculan (korpus: median 34% referensi dari 2024 ke atas).")

    # 6b. Kelengkapan DOI di daftar pustaka
    idx = max(raw.rfind("References"), raw.rfind("\\begin{thebibliography}"), raw.rfind("REFERENCES"))
    if idx > 0:
        refs = raw[idx:]
        entri = re.findall(r"(?m)^\s*(?:\[\d+\]|\\bibitem)", refs)
        ndoi = len(re.findall(r"(?i)doi\.org/|\bdoi\s*[:=]?\s*10\.|\b10\.\d{4,9}/", refs))
        if entri:
            lapor("OK" if ndoi >= 0.8 * len(entri) else "PERIKSA",
                  f"Daftar pustaka: {len(entri)} entri, DOI terdeteksi {ndoi} (GfA: sertakan DOI bila ada; korpus median 47 referensi)")
        if re.search(r"(?i)\bauthors?,|et al\., in: proc\. conf\.|\bxxxx\b|placeholder", refs):
            lapor("GAGAL", "Daftar pustaka berisi entri placeholder (mis. 'Authors', 'Proc. Conf.', 'xxxx')")
        # kecocokan nomor sitasi <-> daftar pustaka (format numerik)
        nomor_ref = {int(x) for x in re.findall(r"\[(\d+)\]", refs)}  # di mana pun (PDF dua kolom)
        dikutip = set()
        for grup in re.findall(r"\[(\d+(?:\s*[,–-]\s*\d+)*)\]", raw[:idx]):
            if re.search(r"(?<!\d)0(?!\d)", grup):  # interval matematis [0, 1], bukan sitasi
                continue
            for bag in re.split(r"\s*,\s*", grup):
                ab_ = re.split(r"\s*[–-]\s*", bag)
                if len(ab_) == 2 and ab_[0].isdigit() and ab_[1].isdigit() and int(ab_[1]) - int(ab_[0]) < 50:
                    dikutip.update(range(int(ab_[0]), int(ab_[1]) + 1))
                elif bag.strip().isdigit():
                    dikutip.add(int(bag))
        if nomor_ref and dikutip:
            tanpa_entri = sorted(dikutip - nomor_ref)
            tak_dikutip = sorted(nomor_ref - dikutip)
            if tanpa_entri:
                # teks hasil ekstraksi PDF dua kolom sering memotong daftar pustaka -> hanya PERIKSA
                lvl = "PERIKSA" if p.suffix.lower() == ".txt" else "GAGAL"
                lapor(lvl, f"Sitasi tanpa entri di daftar pustaka: {tanpa_entri[:15]}")
            if tak_dikutip:
                lapor("PERIKSA", f"Entri daftar pustaka tidak pernah dikutip: {tak_dikutip[:15]}")
            if not tanpa_entri and not tak_dikutip:
                lapor("OK", f"Nomor sitasi cocok dengan daftar pustaka ({len(nomor_ref)} entri)")
    if is_tex and "\\bibitem" in raw:
        kunci_bib = set(re.findall(r"\\bibitem(?:\[[^\]]*\])?\{([^}]+)\}", raw))
        kunci_cite = {k.strip() for g in re.findall(r"\\cite[pt]?\*?(?:\[[^\]]*\])?\{([^}]+)\}", raw) for k in g.split(",")}
        if kunci_cite - kunci_bib:
            lapor("GAGAL", f"\\cite tanpa \\bibitem: {sorted(kunci_cite - kunci_bib)[:15]}")
    elif is_tex and re.search(r"\\bibliography\{", raw):
        lapor("PERIKSA", "Daftar pustaka dari .bib — periksa DOI di berkas .bib / hasil kompilasi")

    # 7. Kebersihan (hanya badan naskah, tanpa daftar pustaka)
    cut = max(raw.rfind("\nReferences"), raw.rfind("\\begin{thebibliography}"), raw.rfind("\\bibliography{"), raw.rfind("\nREFERENCES"))
    badan = raw[:cut] if cut > 0 else raw
    for pola, pesan in [
        (r"\bTODO\b|\bTBD\b|XXX|\?\?", "Sisa TODO/TBD/??"),
        (r"(?i)as (requested|suggested|raised) by (the )?reviewer|in (the )?review(er)? comment", "Jejak rebuttal di teks"),
        (r"(?i)\bnovel\b", "Kata 'novel'"),
        (r"(?i)\b(superior|remarkabl[ey]|unprecedented|outstanding|exceptional(ly)?|meticulous(ly)?)\b", "Kata promosi"),
        (r"(?i)to the best of our knowledge|for the first time|\b(?:is|are|was|be) the first\b|\bthe first (?:to|study|work|method|framework|attempt|approach)\b|\bfirst-ever\b", "Klaim prioritas ('first') — pastikan dapat dibuktikan"),
        (r"(?i)significantly (outperform|improv|better)", "'significantly' — pastikan disertai uji statistik"),
        (r"(?i)\bstate[- ]of[- ]the[- ]art (performance|results?|accuracy)\b|\bachiev\w* state[- ]of[- ]the[- ]art\b", "Klaim 'state-of-the-art' — sebut protokol dan pembanding, atau hapus"),
        (r"(?i)\b(?:is|are|method is|approach is)\s+(?:highly\s+)?(?:efficient|robust)\b|\b(?:efficient|robust) and (?:efficient|robust)\b", "Klaim kosong 'efficient/robust' — dukung dengan angka (params, latensi, varians lintas subjek)"),
        (r"(?i)\b(?:useful|applicable|beneficial|promising|suitable|valuable|benefit|enable|facilitate)\w*\s+(?:for|in|to)\s+(?:\w+\s+){0,2}(?:clinical|stroke|rehabilitation|patients?|real-world)\b", "Klaim klinis — tanpa data pasien, tulis sebagai potensi + sebut di Limitations"),
    ]:
        n = len(re.findall(pola, badan))
        if n:
            lapor("PERIKSA", f"{pesan}: {n} kali")

    # 7b. Konvensi sitasi & rujukan silang (korpus: Fig. 361x, Figure 0x; Eq. (n) 71x, Equation 0x)
    badan_konv = badan.replace("\\vspace", "").replace("\\hspace", "")
    for pola, pesan in [
        (r"\bFigure(?:\s+|~)(?:\d|\\ref)", "'Figure n' — pakai 'Fig. n' (konvensi BSPC, juga di awal kalimat)"),
        (r"\bEquation\s*\(?\d", "'Equation (n)' — pakai 'Eq. (n)' / 'Eqs. (n)–(m)'"),
        (r"\bEq\.\s*\d|\bEq\.~?\\ref\{", "'Eq. n' tanpa kurung — pakai 'Eq. (n)' (LaTeX: Eq.~\\eqref{})"),
        (r"\bSec\.\s*\d", "'Sec. n' — pakai 'Section n.n'"),
        (r"\([A-Z][A-Za-z\-]+(?: et al\.)?,? (?:19|20)\d{2}[a-z]?\)", "Sitasi author–year — BSPC memakai nomor [n]"),
        (r"\[\d+\s?-\s?\d+\]", "Rentang sitasi dengan tanda hubung — pakai en dash [5–7]"),
        (r"et al\.\[\d", "'et al.[n]' tanpa spasi — tulis 'et al. [n]'"),
        (r"\w\[\d+(?:[,–-]\s?\d+)*\]", "Sitasi menempel pada kata — beri spasi sebelum '['"),
        (r"(?<![\\{a-zA-Z])\d+(?:\.\d+)?(?:Hz|ms|s|pp|dB|µV|uV|MB|GB)\b(?!\})", "Angka menempel pada satuan (mis. 12Hz) — beri spasi (LaTeX: \\SI{12}{\\hertz} atau 12~Hz)"),
        (r"\d±\d|\d\s±\d|\d±\s\d|\d\\pm\d", "'±' tanpa spasi di kedua sisi"),
        (r"(?i)\bp\s?=\s?0(?:\.0+)?(?![.\d])", "p = 0.000 — tulis p < 0.001"),
    ]:
        n = len(re.findall(pola, badan_konv))
        if n:
            lapor("PERIKSA", f"{pesan}: {n} kali")

    # 7d. Desain & struktur
    lb = re.sub(r"\s+", " ", badan.lower())
    if re.search(r"(?:z-score|normali[sz]\w*|standardi[sz]\w*)[^.]{0,80}(?:whole|entire|all the|full) (?:data ?set|data|recordings?)|(?:whole|entire|full) data ?set[^.]{0,60}(?:mean|standard deviation)", lb):
        lapor("GAGAL", "Normalisasi dengan statistik seluruh dataset terdeteksi — leakage bila sebelum split (standar-eksperimen §2)")
    if re.search(r"random(?:ly)? split|random \d+\s?/\s?\d+|\d+\s?/\s?\d+ random|randomly (?:divided|partitioned)", lb) and re.search(r"both sessions|across sessions|all sessions|two sessions", lb):
        lapor("GAGAL", "Split acak yang mencampur sesi terdeteksi — tidak sebanding dengan protokol session-to-session korpus")
    nama_ds = {"IV-2a": r"iv[- ]?2a|2a dataset|dataset 2a", "IV-2b": r"iv[- ]?2b|dataset 2b", "OpenBMI": r"openbmi|lee2019|korea university",
               "PhysioNet": r"physionet|eegmmidb", "HGD": r"high[- ]gamma", "SHU": r"\bshu\b", "BCI IV-1": r"iv[- ]?1\b|dataset 1 of bci"}
    ds = [n for n, pl in nama_ds.items() if re.search(pl, lb)]
    lapor("OK" if len(ds) >= 2 else "PERIKSA", f"Dataset MI terdeteksi: {', '.join(ds) or 'tidak ada'} (standar: ≥2, disarankan 4)")
    if not re.search(r"(?mi)^\s*(?:#+\s*|\\section\*?\{|\d+\.?\s+)(?:results and )?discussions?\b", badan):
        lapor("PERIKSA", "Section Discussion tidak ditemukan (korpus: 10/16 punya Discussion atau Results and discussion; artikel acuan punya Discussion terpisah)")

    # 7c. Caption figur & tabel
    capf = re.findall(r"(?m)^\s*(?:\\caption\{|)\s*(?:Fig\.|Figure)\s*\d+[.:]\s*(.+)$", raw)
    if is_tex:
        capf = []
        for env in re.findall(r"\\begin\{figure\*?\}(.*?)\\end\{figure\*?\}", raw, re.S):
            m = re.search(r"\\caption(?:\[[^\]]*\])?\{(.*)\}", env, re.S)
            if m:
                capf.append(bersihkan_tex(m.group(1)))
    pendek = [c for c in capf if kata(c) <= 6]
    if capf:
        lapor("OK" if not pendek else "PERIKSA",
              f"Caption figur terdeteksi {len(capf)}; ≤6 kata: {len(pendek)} (korpus: median 14 kata; caption satu frasa = pola lemah)")
    if is_tex:
        tabs = re.findall(r"\\begin\{table\*?\}(.*?)\\end\{table\*?\}", raw, re.S)
        if tabs:
            vline = sum(1 for t in tabs if re.search(r"\\begin\{(?:tabular\*?|tabularx)\}(?:\{[^}]*\})?\{(?:[^{}]|\{[^{}]*\})*\|", t))
            lapor("OK" if not vline else "GAGAL", f"Tabel {len(tabs)}; dengan garis vertikal: {vline} (GfA: tanpa garis vertikal)")
            tanpa_cap = sum(1 for t in tabs if "\\caption" not in t)
            if tanpa_cap:
                lapor("GAGAL", f"Tabel tanpa caption: {tanpa_cap}")
            nostat = 0
            for t in tabs:
                c = re.search(r"\\caption(?:\[[^\]]*\])?\{(.*?)\}\s*(\\label|\\begin|\\centering|$)", t, re.S)
                penjelas = c.group(1) if c else ""
                if "tablenotes" in t:
                    penjelas += " " + t[t.find("tablenotes"):]
                if c and re.search(r"\\pm|±", t) and not re.search(r"(?i)mean|std|standard deviation|\bsd\b", penjelas):
                    nostat += 1
            if nostat:
                lapor("PERIKSA", f"{nostat} caption tabel tidak menjelaskan statistik (mean ± SD across subjects …) padahal tabel memakai ±")
    if re.search(r"(?i)\bours\b|proposed", raw) and not re.search(r"(?i)chance", raw):
        lapor("PERIKSA", "Chance level (25%/50%) tidak disebut — korpus mencantumkannya di catatan tabel")

    # 8. Urutan rujukan figur/tabel
    for lab, pola in (("Fig.", r"\bFig(?:ure)?s?\.?\s*(\d+)"), ("Table", r"\bTables?\s*(\d+)")):
        seq, seen = [], set()
        sumber = badan
        if is_tex:  # urutan dari label yang dirujuk
            sumber = re.sub(r"\\(?:ref|cref|autoref)\{(fig|tab)[^}]*?(\d+)\}", lambda m: ("Fig. " if m.group(1) == "fig" else "Table ") + m.group(2), badan)
        for m in re.finditer(pola, sumber):
            k = int(m.group(1))
            if k not in seen:
                seen.add(k)
                seq.append(k)
        if seq:
            urut = seq == sorted(seq)
            lapor("OK" if urut else "PERIKSA", f"{lab} pertama kali dirujuk dengan urutan {seq[:20]}{'' if urut else ' — tidak berurutan'}")

    # 9. Ejaan campuran (pasangan kata spesifik; pola sufiks umum memberi alarm palsu)
    pasangan = [("behaviour", "behavior"), ("colour", "color"), ("favour", "favor"), ("centre", "center"),
                ("analyse", "analyze"), ("modelling", "modeling"), ("labelled", "labeled"),
                ("normalis", "normaliz"), ("regularis", "regulariz"), ("generalis", "generaliz"),
                ("optimis", "optimiz"), ("characteris", "characteriz"), ("standardis", "standardiz"),
                ("visualis", "visualiz"), ("minimis", "minimiz"), ("artefact", "artifact"), ("organis", "organiz")]
    suf = r"(?:e|ed|es|er|ers|ing|ation|ations)?\b"  # bentuk kata kerja/nomina, bukan 'characteristic', 'organism'
    def hitung(stem):
        tail = suf if stem.endswith(("is", "iz")) else r"\w*"
        return len(re.findall(r"(?i)\b\w*" + stem + tail, badan))
    br = sum(hitung(b) for b, _ in pasangan)
    am = sum(hitung(a) for _, a in pasangan)
    if br and am and min(br, am) / max(br, am) > 0.15:
        lapor("PERIKSA", f"Ejaan campuran Britania ({br}) vs Amerika ({am}) — pilih satu.")

    lapor("INFO", f"Panjang naskah ≈ {kata(teks)} kata (Full paper ≈ 5.000 kata di luar referensi; korpus median 16 halaman terbit, 9 figur, 11 tabel, 47 referensi).")

    print(f"== cek_bspc: {p.name} ==")
    for baris in out:
        print(baris)
    gagal = sum(1 for b in out if b.startswith("[GAGAL]"))
    print(f"\nRingkasan: {gagal} GAGAL, {sum(1 for b in out if b.startswith('[PERIKSA]'))} PERIKSA.")
    return 1 if gagal else 0


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    sys.exit(main())
