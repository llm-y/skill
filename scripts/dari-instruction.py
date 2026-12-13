#!/usr/bin/env python3
"""Bangkitkan skill dari repo llm-y/instruction (sumber tunggal): core dan overlay naskah, buku, revisi, agentic.

  python3 scripts/dari-instruction.py [--sumber ../instruction]   # tulis skills/<nama>/SKILL.md
  python3 scripts/dari-instruction.py --cek                       # exit 1 bila ada skill yang tidak sama dengan sumbernya

Isi berkas instruction tidak diubah, kecuali: frontmatter (name, description berbahasa Inggris) dan satu catatan sumber di depan, dan
tautan relatif `.md` diganti URL mentah GitHub (di dalam skill tautan relatif tidak menunjuk ke mana pun). Menyunting dilakukan di repo
instruction, lalu skrip ini dijalankan, lalu `python3 scripts/bangun.py`.
"""
import re, sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent.parent
RAW = "https://raw.githubusercontent.com/llm-y/instruction/main"
PETA = {
    "manuscript-integrity": ("manuscript/README.md", None,
        "Core academic-integrity rules for any scientific manuscript (journal article, proposal, thesis, dissertation, report): every "
        "citation verified, every number traceable to real data and runs, argument rigour, de-AI prose style, natural Indonesian academic "
        "terms, figures, LaTeX with Tectonic, and a final checklist. Use whenever writing, editing, or checking an academic manuscript; the "
        "manuscript-* skills build on it. Kata kunci: naskah ilmiah, integritas akademik, sitasi, klaim sesuai bukti, de-AI."),
    "manuscript-journal": ("manuscript/journal.md", "manuscript-integrity",
        "Journal or conference article rules on top of manuscript-integrity: overall narrative, IMRaD content per section, methodological "
        "and statistical rigour (leakage, fair baselines, multiple comparisons, ablation, reproducibility pack), publication ethics and "
        "target-journal compliance, handling reviews. Use when writing or polishing a paper for a reputable journal or conference. "
        "Kata kunci: artikel jurnal, paper, IMRaD, jurnal bereputasi, Scopus."),
    "manuscript-proposal": ("manuscript/proposal.md", "manuscript-integrity",
        "Research proposal, thesis, or dissertation proposal rules on top of manuscript-integrity: planned work in future tense, no "
        "fabricated preliminary results, feasibility, risk and fallback narrative, defence preparation. Use when drafting or checking a "
        "research proposal or chapters 1-3 of a thesis/dissertation. Kata kunci: proposal penelitian, disertasi, tesis, bab 1-3."),
    "manuscript-report": ("manuscript/laporan.md", "manuscript-integrity",
        "Research or technical report rules on top of manuscript-integrity: completed work in past tense, consistency between summary, "
        "body, tables and appendices, null results reported, outputs evidenced. Use when writing a research report, final grant report, "
        "or technical report. Kata kunci: laporan penelitian, laporan akhir hibah, laporan teknis."),
    "manuscript-capstone": ("manuscript/capstone.md", "manuscript-integrity",
        "Vocational capstone project report rules on top of manuscript-integrity: partner requirements, staged three-project model and "
        "profiles, engineering evidence (repository, CI, testing, acceptance tests), team contribution, honest limitations. Use when "
        "writing or checking a capstone report (D3/D4/applied bachelor). Kata kunci: capstone, laporan proyek vokasi, D4, sarjana terapan."),
    "manuscript-revision": ("revisi/README.md", "manuscript-integrity",
        "Revising a reviewed manuscript up to camera-ready: archive reviewer comments verbatim, answer point by point with quoted evidence, "
        "keep quotes in the response letter verbatim, cut to page limits without losing content, delete sections and floats safely, report "
        "changes. Use when a paper has reviewer comments, a response letter, or a camera-ready deadline. Kata kunci: revisi naskah, "
        "tanggapan reviewer, response letter, camera-ready."),
    "book-isbn": ("buku/README.md", None,
        "Writing an ISBN book (textbook, monograph, reference, general, literature): ISBN eligibility, front/main/back matter structure, "
        "book narrative, production-readiness audit (no template leftovers), and a self-review verdict. Use when preparing a book "
        "manuscript or checking whether it can get an ISBN. Kata kunci: buku ber-ISBN, buku ajar, monograf, naskah buku."),
    "book-bukupedia": ("buku/template-bukupedia.md", "book-isbn",
        "Bukupedia publisher LaTeX book template: page size and margins, fonts and paragraphs, headings, figures, tables and references in "
        "the template's style, compilation with Tectonic, and a template checklist. Use when a book uses the Bukupedia template. "
        "Kata kunci: template Bukupedia, LaTeX buku, penerbit."),
    "agentic-systems": ("agentic/README.md", None,
        "Building LLM-based agentic systems: human-in-the-loop, explainability, neuro-symbolic and multi-tenant invariants, reproducible "
        "LLM errors, UX for long AI operations, stable pipeline protocols, state-first debugging, deploy verification, and a testing model. "
        "Use when designing or debugging an AI agent or multi-step LLM pipeline. Kata kunci: sistem agentic, agen AI, pipeline LLM, HITL."),
    "agentic-slr": ("agentic/slr.md", "agentic-systems",
        "Systematic literature review (PRISMA) pipelines built with LLMs, on top of agentic-systems: protocol fixed before screening, "
        "human gate for every include/exclude decision, two-layer screening, reproducible runs, deduplication by DOI, PRISMA counts. "
        "Use when building or running an LLM-assisted SLR. Kata kunci: SLR, tinjauan pustaka sistematis, PRISMA, screening."),
}


def link(m, src):
    text, target = m.group(1), m.group(2)
    if re.match(r"[a-z]+:|#", target):
        return m.group(0)
    path, _, frag = target.partition("#")
    full = PurePosixPath(src).parent / path
    parts = []
    for p in full.parts:
        if p == "..":
            parts.pop()
        elif p != ".":
            parts.append(p)
    return f"[{text}]({RAW}/{'/'.join(parts)}{'#' + frag if frag else ''})"


def bangun(nama, sumber_dir):
    src, core, desc = PETA[nama]
    body = (sumber_dir / src).read_text()
    body = re.sub(r"\[([^\]]*)\]\(([^)\s]+\.md(?:#[^)]*)?)\)", lambda m: link(m, src), body)
    if core:
        inti = (f"Rujukan \"core\" atau \"Bagian N\" di bawah berarti skill `{core}` (atau instruksi proyek bila core itu sudah ada di "
                f"`AGENTS.md`/`CLAUDE.md`); baca dulu bila belum.")
    else:
        inti = "Ini core; overlay-nya juga tersedia sebagai skill."
    note = (f"> Skill ini dibangkitkan dari llm-y/instruction `{src}` ({RAW}/{src}); sunting di sana, bukan di sini. {inti}\n\n")
    return f"---\nname: {nama}\ndescription: >\n  {desc}\nlicense: GPL-3.0\n---\n\n{note}{body.lstrip()}"


def main():
    a = sys.argv[1:]
    sumber = Path(a[a.index("--sumber") + 1]) if "--sumber" in a else ROOT.parent / "instruction"
    if not (sumber / "manuscript/README.md").exists():
        sys.exit(f"repo instruction tidak ada di {sumber}; beri --sumber <folder>")
    beda = []
    for nama in PETA:
        isi = bangun(nama, sumber)
        f = ROOT / "skills" / nama / "SKILL.md"
        if not f.exists() or f.read_text() != isi:
            beda.append(nama)
            if "--cek" not in a:
                f.parent.mkdir(parents=True, exist_ok=True)
                f.write_text(isi)
    if "--cek" in a:
        for n in beda:
            print(f"GAGAL {n} tidak sama dengan sumbernya di instruction: jalankan python3 scripts/dari-instruction.py")
        sys.exit(1 if beda else 0)
    print(f"{len(PETA)} skill dari instruction; diperbarui: {', '.join(beda) or '-'}")


if __name__ == "__main__":
    main()
