#!/usr/bin/env python3
"""Teks artikel ilmiah dari PDF, per halaman, dengan identitas dokumen, halaman scan ditandai, dan DOI daftar pustaka.

  python3 pdf_teks.py artikel.pdf [--pages 1-3,7] [--find "kata kunci"] [--refs] [--password X]

Memakai PDFium (pypdfium2): urutan kolom dua-kolom dan baris tabel paling utuh di antara 7 alat yang dibandingkan (W05).
Tanpa pypdfium2: `uv run --with pypdfium2 python pdf_teks.py ...` atau `pip install pypdfium2`. Cadangan: `pdftotext` (poppler),
dengan peringatan bahwa urutan kolom bisa tertukar.

Keluaran: `# <judul>` (metadata, bukan nama berkas), penulis, DOI artikel (metadata atau halaman 1 sebelum "References"), lalu
`## Page N` per halaman. Halaman dengan teks < 40 karakter dan berisi gambar ditandai SCAN: isinya tidak boleh ditebak; baca dengan
model vision (gambar halaman: `--image N` menulis PNG).
"""
import argparse, re, shutil, subprocess, sys

DOI = re.compile(r"\b10\.\d{4,9}/[^\s\"'<>{}\]\[,;]+", re.I)
REFS = re.compile(r"(?im)^\s*(?:\d+\.?\s*)?(references|bibliography|daftar pustaka|literature cited)\s*$")


def pages_arg(s, n):
    if not s:
        return list(range(1, n + 1))
    out = []
    for part in s.split(","):
        a, _, b = part.partition("-")
        out += range(int(a), int(b or a) + 1)
    return [p for p in out if 1 <= p <= n]


def with_pdfium(path, password):
    import pypdfium2 as pdfium
    try:
        doc = pdfium.PdfDocument(path, password=password)
    except pdfium.PdfiumError as e:
        if "password" in str(e).lower():
            sys.exit("password salah" if password else "PDF berpassword: minta password ke pengguna, lalu --password")
        raise
    meta = doc.get_metadata_dict()
    texts, scans = [], set()
    for i in range(len(doc)):
        page = doc[i]
        # U+FFFE: tanda pemenggalan kata dari PDFium ("dif\ufffe\nferent") -> kata utuh.
        t = re.sub("\ufffe\\s*", "", page.get_textpage().get_text_range().replace("\r\n", "\n"))
        if len(t.strip()) < 40 and any(o.type == 3 for o in page.get_objects()):  # 3 = FPDF_PAGEOBJ_IMAGE
            scans.add(i + 1)
        texts.append(t)
    return meta, texts, scans, doc


def with_pdftotext(path, password):
    if not shutil.which("pdftotext"):
        sys.exit("butuh pypdfium2 (uv run --with pypdfium2 ...) atau pdftotext (poppler-utils)")
    print("[peringatan: pypdfium2 tidak ada, memakai pdftotext; urutan kolom bisa tertukar]", file=sys.stderr)
    args = ["pdftotext", "-enc", "UTF-8"] + (["-upw", password] if password else []) + [path, "-"]
    out = subprocess.run(args, capture_output=True, text=True)
    if out.returncode:
        sys.exit(out.stderr.strip())
    texts = out.stdout.split("\f")
    if texts and not texts[-1].strip():
        texts.pop()
    scans = {i + 1 for i, t in enumerate(texts) if len(t.strip()) < 40}
    return {}, texts, scans, None


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("pdf")
    ap.add_argument("--pages", help="mis. 1-3,7")
    ap.add_argument("--find", help="hanya paragraf yang memuat semua kata ini")
    ap.add_argument("--refs", action="store_true", help="hanya DOI di daftar pustaka")
    ap.add_argument("--image", type=int, help="tulis gambar halaman N (PNG) untuk model vision")
    ap.add_argument("--password")
    a = ap.parse_args()
    try:
        meta, texts, scans, doc = with_pdfium(a.pdf, a.password)
    except ImportError:
        meta, texts, scans, doc = with_pdftotext(a.pdf, a.password)
    if a.image:
        if doc is None:
            sys.exit("--image butuh pypdfium2")
        out = f"{a.pdf.rsplit('.', 1)[0]}-hal{a.image}.png"
        doc[a.image - 1].render(scale=1100 / doc[a.image - 1].get_width()).to_pil().save(out)
        print(out)
        return
    full = "\n".join(texts)
    m = REFS.search(full)
    body, refs = (full[:m.start()], full[m.end():]) if m else (full, "")
    if a.refs:
        dois = list(dict.fromkeys(d.rstrip(".)") for d in DOI.findall(refs)))
        print(f"{len(dois)} DOI di daftar pustaka" + ("" if m else " (judul References tidak ditemukan: seluruh teks dipindai)"))
        for d in dois or [d.rstrip(".)") for d in DOI.findall(full)]:
            print(d)
        print("Periksa setiap DOI sebelum dikutip (skill scientific-references: cek_doi.py).", file=sys.stderr)
        return
    title = (meta.get("Title") or "").strip()
    doi = next((v for v in (DOI.search(meta.get("Subject", "") + " " + meta.get("Keywords", "")),) if v), None) or DOI.search(texts[0] if texts else "")
    if doi and m and full.find(doi.group(0)) > m.start():
        doi = None
    print(f"# {title or '(judul tidak ada di metadata; lihat halaman 1)'}")
    if meta.get("Author"):
        print(f"Penulis (metadata): {meta['Author']}")
    print(f"DOI: {doi.group(0).rstrip('.)') if doi else '(tidak ditemukan di metadata/halaman 1)'}")
    print(f"Halaman: {len(texts)}" + (f"; SCAN (tanpa lapisan teks): {sorted(scans)}" if scans else ""))
    for n in pages_arg(a.pages, len(texts)):
        t = texts[n - 1]
        if a.find:
            words = a.find.lower().split()
            paras = [p for p in re.split(r"\n\s*\n|(?<=[.:])\n(?=[A-Z])", t) if all(w in p.lower() for w in words)]
            if not paras:
                continue
            t = "\n\n".join(p.strip() for p in paras)
        print(f"\n## Page {n}")
        if n in scans:
            print("[SCAN: halaman ini tidak punya lapisan teks. Jangan menebak isinya; baca gambar halaman dengan model vision (--image).]")
        print(t.strip())


if __name__ == "__main__":
    main()
