#!/usr/bin/env python3
"""Periksa DOI dan sitasi tanpa menebak: setiap DOI dicari di Crossref lalu DataCite, judulnya dicocokkan.

  python3 cek_doi.py refs.bib                 # setiap entri ber-DOI: terdaftar? judul cocok? tahun/penulis pertama?
  python3 cek_doi.py naskah.md jawaban.txt    # DOI di teks bebas: terdaftar? (judul dicocokkan dengan teks di sekitarnya)
  python3 cek_doi.py --cite main.tex refs.bib # kunci \\cite di .tex yang tidak ada di .bib
  python3 cek_doi.py --bibtex 10.1000/xyz     # entri BibTeX resmi dari registry (content negotiation doi.org)

Exit 1 bila ada DOI tidak terdaftar, judul .bib tidak cocok, atau kunci \\cite hilang. Di teks bebas, DOI terdaftar yang judulnya
tidak terlihat di sekitarnya ditandai "?" (exit tetap 0): bisa DOI yang ditempel ke rujukan lain, bisa juga DOI tanpa judul. Hanya pustaka standar; butuh internet.
"""
import json, re, sys, time, unicodedata, urllib.error, urllib.parse, urllib.request

UA = "skill-scientific-references/1.0 (cek_doi.py)"
DOI = re.compile(r"\b10\.\d{4,9}/[^\s\"'<>{}\]\[,;]+", re.I)


def get(url, accept="application/json"):
    for i in range(4):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": accept})
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.status, r.read().decode("utf-8", "replace")
        except urllib.error.HTTPError as e:
            if e.code == 429 and i < 3:
                time.sleep(2 ** i * 2)
                continue
            return e.code, ""
        except (urllib.error.URLError, TimeoutError) as e:
            if i == 3:
                return 0, str(e)
            time.sleep(2)
    return 0, ""


def lookup(doi):
    """(sumber, judul, tahun, penulis pertama) atau (None, alasan, None, None)."""
    q = urllib.parse.quote(doi, safe="/")
    st, body = get(f"https://api.crossref.org/works/{q}")
    if st == 200:
        m = json.loads(body)["message"]
        year = next((m[k]["date-parts"][0][0] for k in ("issued", "published-print", "published-online") if m.get(k, {}).get("date-parts", [[None]])[0][0]), None)
        a = (m.get("author") or [{}])[0]
        return "Crossref", " ".join(m.get("title") or [""]), year, a.get("family") or a.get("name")
    st2, body = get(f"https://api.datacite.org/dois/{q}")
    if st2 == 200:
        d = json.loads(body)["data"]["attributes"]
        a = (d.get("creators") or [{}])[0]
        return "DataCite", (d.get("titles") or [{}])[0].get("title", ""), d.get("publicationYear"), a.get("familyName") or a.get("name")
    if st in (404,) and st2 in (404,):
        return None, "tidak terdaftar di Crossref maupun DataCite", None, None
    return None, f"tidak bisa diperiksa (Crossref {st}, DataCite {st2})", None, None


def words(s):
    s = unicodedata.normalize("NFKD", re.sub(r"\\[a-zA-Z]+|[{}$\\]", " ", s or "")).encode("ascii", "ignore").decode().lower()
    return [w for w in re.findall(r"[a-z0-9]+", s) if len(w) > 2]


def same_title(a, b, near=False):
    """Judul registry `b` dianggap sama dengan `a` bila >= 80% katanya ada di `a`. Untuk judul .bib juga sebaliknya (>= 60%);
    untuk teks di sekitar DOI (`near`) hanya arah pertama, karena teksnya lebih panjang dari judul."""
    wa, wb = set(words(a)), set(words(b))
    if not wa or not wb:
        return False
    return len(wa & wb) / len(wb) >= 0.8 and (near or len(wa & wb) / len(wa) >= 0.6)


def bib_entries(text):
    out = []
    for m in re.finditer(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", text):
        start, depth, i = m.end(), 1, m.end()
        while i < len(text) and depth:
            depth += {"{": 1, "}": -1}.get(text[i], 0)
            i += 1
        body = text[start:i - 1]
        f = {}
        for fm in re.finditer(r"(\w+)\s*=\s*", body):
            j = fm.end()
            if j < len(body) and body[j] in "{\"":
                close, d, k = ("}" if body[j] == "{" else "\""), 1, j + 1
                while k < len(body) and d:
                    if body[j] == "{":
                        d += {"{": 1, "}": -1}.get(body[k], 0)
                    elif body[k] == "\"":
                        d = 0
                    k += 1
                f[fm.group(1).lower()] = body[j + 1:k - 1]
            else:
                f[fm.group(1).lower()] = re.match(r"[^,\n]*", body[j:]).group(0).strip()
        out.append((m.group(1).lower(), m.group(2), f))
    return out


def check_bib(path):
    bad = 0
    for kind, key, f in bib_entries(open(path, encoding="utf-8", errors="replace").read()):
        if kind in ("string", "comment", "preamble"):
            continue
        doi = (f.get("doi") or "").strip().removeprefix("https://doi.org/").removeprefix("http://dx.doi.org/")
        if not doi:
            print(f"?   {key}: tanpa DOI (cek manual lewat pencarian judul di OpenAlex/Crossref)")
            continue
        src, title, year, first = lookup(doi)
        if not src:
            bad += 1
            print(f"X   {key}: {doi} {title}")
            continue
        notes = []
        if not same_title(f.get("title", ""), title):
            bad += 1
            notes.append(f"judul registry: \"{title}\"")
        if year and f.get("year", "").strip().isdigit() and abs(int(f["year"]) - int(year)) > 1:
            notes.append(f"tahun registry {year}")
        if first and words(first) and not set(words(first)) & set(words(f.get("author", ""))):
            notes.append(f"penulis pertama registry {first}")
        print(("!   " if notes else "ok  ") + f"{key}: {doi} ({src})" + ("; " + "; ".join(notes) if notes else ""))
    return bad


def check_text(path):
    text = open(path, encoding="utf-8", errors="replace").read()
    bad = 0
    for doi in dict.fromkeys(d.rstrip(".)") for d in DOI.findall(text)):
        src, title, _, _ = lookup(doi)
        if not src:
            bad += 1
            print(f"X   {doi}: {title}")
            continue
        i = text.find(doi)
        near = text[max(0, i - 400):i + 100]
        ok = same_title(near, title, near=True)
        print(("ok  " if ok else "?   ") + f"{doi} ({src}): \"{title}\"" + ("" if ok else " - judul ini tidak terlihat di sekitar DOI; cek apakah DOI ditempel ke rujukan lain"))
    return bad


def check_cite(tex, bib):
    keys = {k for _, k, _ in bib_entries(open(bib, encoding="utf-8", errors="replace").read())}
    text = re.sub(r"(?<!\\)%.*", "", open(tex, encoding="utf-8", errors="replace").read())
    cited = {k.strip() for g in re.findall(r"\\[a-zA-Z]*cite[a-zA-Z]*\*?(?:\[[^\]]*\])*\{([^}]*)\}", text) for k in g.split(",") if k.strip()}
    missing = sorted(cited - keys)
    for k in missing:
        print(f"X   \\cite{{{k}}} tidak ada di {bib}")
    print(f"{len(cited)} kunci dikutip, {len(missing)} hilang, {len(keys - cited)} entri .bib tidak dikutip")
    return len(missing)


def main():
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help"):
        print(__doc__)
        return 0
    if a[0] == "--bibtex":
        for doi in a[1:]:
            st, body = get("https://doi.org/" + urllib.parse.quote(doi, safe="/"), accept="application/x-bibtex; charset=utf-8")
            print(body.strip() if st == 200 else f"% {doi}: tidak ada entri BibTeX resmi (HTTP {st})")
        return 0
    if a[0] == "--cite":
        return 1 if check_cite(a[1], a[2]) else 0
    bad = sum(check_bib(p) if p.endswith(".bib") else check_text(p) for p in a)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
