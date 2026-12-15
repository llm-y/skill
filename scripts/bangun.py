#!/usr/bin/env python3
"""Validasi semua skill dan bangun indeks untuk manusia dan agent.

  python3 scripts/bangun.py         # tulis skills.json, llms.txt, index.html, files.txt
  python3 scripts/bangun.py --cek   # gagal (exit 1) bila ada skill tidak sah atau berkas indeks belum diperbarui

Aturan frontmatter mengikuti https://agentskills.io/specification: `name` 1-64 karakter a-z 0-9 dan '-', tidak diawali/diakhiri '-',
tanpa '--', sama dengan nama folder; `description` 1-1024 karakter. Tanpa dependensi di luar pustaka standar.
"""
import hashlib, html, importlib.util, json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://ll.my.id/skill"
REPO = "https://github.com/llm-y/skill"
NAME = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")


def cores():
    """Skill dari llm-y/instruction -> skill core-nya (core menunjuk dirinya sendiri), dari peta di dari-instruction.py. Dipakai pemasang
    (mis. `llmy skill pasang manuscript-journal`) untuk ikut memasang instruksi inti: ke AGENTS.md atau sebagai skill."""
    spec = importlib.util.spec_from_file_location("dari_instruction", ROOT / "scripts/dari-instruction.py")
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return {n: (core or n) for n, (_, core, _) in m.PETA.items()}


def frontmatter(text):
    """YAML sederhana: `kunci: nilai`, nilai satu baris atau blok `>`/`|` yang menjorok. Cukup untuk SKILL.md di repo ini."""
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        return None, text
    data, key = {}, None
    for line in m.group(1).splitlines():
        if key and (line.startswith("  ") or not line.strip()):
            data[key] = (data[key] + " " + line.strip()).strip()
            continue
        k, _, v = line.partition(":")
        key = k.strip()
        v = v.strip()
        if v in (">", "|", ">-", "|-"):
            data[key] = ""
        else:
            data[key] = v.strip('"').strip("'")
            key = None if v else key
    return data, text[m.end():]


def load():
    skills, errs, core_of = [], [], cores()
    for d in sorted((ROOT / "skills").iterdir()):
        if not d.is_dir():
            continue
        f = d / "SKILL.md"
        if not f.exists():
            errs.append(f"{d.name}: SKILL.md tidak ada")
            continue
        text = f.read_text()
        fm, body = frontmatter(text)
        if fm is None:
            errs.append(f"{d.name}: frontmatter YAML tidak ada")
            continue
        name, desc = fm.get("name", ""), fm.get("description", "")
        if not (1 <= len(name) <= 64 and NAME.match(name)):
            errs.append(f"{d.name}: name '{name}' tidak sah (a-z, 0-9, '-', maks. 64)")
        if name != d.name:
            errs.append(f"{d.name}: name '{name}' harus sama dengan nama folder")
        if not 1 <= len(desc) <= 1024:
            errs.append(f"{d.name}: description {len(desc)} karakter (1-1024)")
        if len(text.splitlines()) > 500:
            errs.append(f"{d.name}: SKILL.md {len(text.splitlines())} baris (anjuran spesifikasi < 500)")
        for ref in re.findall(r"\]\(((?:references|scripts|assets)/[^)#\s]+)\)", body):
            if not (d / ref).exists():
                errs.append(f"{d.name}: rujukan {ref} tidak ada")
        files = sorted(p.relative_to(d).as_posix() for p in d.rglob("*") if p.is_file() and "__pycache__" not in p.parts)
        title = re.sub(r"[*_`]", "", next((l[2:].strip() for l in body.splitlines() if l.startswith("# ")), name))
        extra = {"core": core_of[name]} if name in core_of else {}
        skills.append({
            "name": name, "title": title, "description": desc, **extra,
            "url": f"{BASE}/skills/{name}/SKILL.md", "source": f"{REPO}/tree/main/skills/{name}",
            "files": [{"path": p, "url": f"{BASE}/skills/{name}/{p}", "sha256": hashlib.sha256((d / p).read_bytes()).hexdigest()} for p in files],
        })
    names = {s["name"] for s in skills}
    errs += [f"{n}: core {c} tidak ada di skills/" for n, c in core_of.items() if c not in names or n not in names]
    return skills, errs


def llms_txt(skills):
    out = ["# llm-y skill", "",
           "> Kumpulan Agent Skills (SKILL.md, format agentskills.io) dari proyek llmy: rujukan ilmiah tanpa karang, eksperimen "
           "berpasangan, PDF artikel ilmiah, rilis CLI, dan gaya penulisan per jurnal. Deskripsi berbahasa Inggris, isi berbahasa Indonesia.", "",
           f"Indeks mesin: {BASE}/skills.json (name, description, url SKILL.md, daftar berkas + sha256). "
           f"Pasang satu skill: `llmy skill pasang <name>` (llmy, ke .agents/skills proyek; skill ber-`core` juga memasang instruksi intinya), "
           f"atau `curl -fsSL {BASE}/pasang.sh | sh -s <name>` (bawaan ke ~/.claude/skills; SKILL_DIR untuk folder lain), "
           "atau di Claude Code: `/plugin marketplace add llm-y/skill` lalu `/plugin install <name>@llm-y-skills`. "
           "Pilih skill dari description-nya, lalu baca SKILL.md-nya sebelum bekerja.", "", "## Skills", ""]
    out += [f"- [{s['name']}]({s['url']}): {s['description']}" for s in skills]
    out += ["", "## Optional", "", f"- [Repositori]({REPO}): sumber, lisensi GPL-3.0", f"- [Spesifikasi Agent Skills](https://agentskills.io/specification)", ""]
    return "\n".join(out)


def index_html(skills):
    e = html.escape
    rows = []
    for s in skills:
        files = "".join(f'<li><a href="skills/{e(s["name"])}/{e(f["path"])}">{e(f["path"])}</a></li>' for f in s["files"])
        rows.append(f'''    <article class="skill" id="{e(s["name"])}" data-name="{e(s["name"])}">
      <h2><a href="#{e(s["name"])}">{e(s["name"])}</a></h2>
      <p class="judul">{e(s["title"])}</p>
      <p class="desc">{e(s["description"])}</p>
      <pre><code>curl -fsSL {BASE}/pasang.sh | sh -s {e(s["name"])}</code></pre>
      <details><summary>Berkas ({len(s["files"])})</summary><ul>{files}</ul></details>
    </article>''')
    return f'''<!doctype html>
<html lang="id">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>llm-y skill: kumpulan SKILL.md</title>
  <meta name="description" content="Kumpulan Agent Skills (SKILL.md) dari proyek llmy. Indeks untuk agent: llms.txt dan skills.json.">
  <link rel="alternate" type="application/json" href="skills.json" title="Indeks skill (JSON)">
  <link rel="alternate" type="text/plain" href="llms.txt" title="llms.txt">
  <link rel="stylesheet" href="style.css">
</head>
<body>
  <main>
    <h1>llm-y skill</h1>
    <p>Kumpulan <a href="https://agentskills.io/specification">Agent Skills</a> (<code>SKILL.md</code>) dari proyek <a href="https://ll.my.id">llmy</a>.
      Deskripsi berbahasa Inggris agar mudah dipilih agent; isi berbahasa Indonesia.</p>
    <p><strong>Untuk agent:</strong> baca <a href="llms.txt">llms.txt</a> atau <a href="skills.json">skills.json</a>, pilih skill dari
      <code>description</code>, lalu ambil <code>SKILL.md</code> dan berkas di daftarnya (sha256 tersedia).</p>
    <p><strong>Pasang di <a href="https://ll.my.id">llmy</a>:</strong> <code>llmy skill pasang &lt;nama&gt;</code> (atau <code>/skill</code> di chat)
      memasang ke <code>.agents/skills</code> proyek; skill dari <a href="https://ll.my.id/instruction/">instruction</a> ikut memasang
      instruksi intinya ke <code>AGENTS.md</code> bila proyek belum punya. llmy juga menawarkan skill yang cocok dengan permintaan.</p>
    <p><strong>Pasang (agent lain):</strong> <code>curl -fsSL {BASE}/pasang.sh | sh -s &lt;nama&gt;</code> memasang ke <code>~/.claude/skills/&lt;nama&gt;</code>;
      folder lain lewat <code>SKILL_DIR</code>, mis. <code>SKILL_DIR=.agents/skills</code>. Di Claude Code:
      <code>/plugin marketplace add llm-y/skill</code> lalu <code>/plugin install &lt;nama&gt;@llm-y-skills</code>.
      Sumber: <a href="{REPO}">{REPO}</a> (GPL-3.0).</p>
    <label for="cari">Cari skill</label>
    <input id="cari" type="search" placeholder="mis. doi, pdf, jurnal, statistik" autocomplete="off">
    <p id="jumlah" aria-live="polite">{len(skills)} skill</p>
{chr(10).join(rows)}
  </main>
  <script src="cari.js"></script>
</body>
</html>
'''


def main():
    skills, errs = load()
    for e in errs:
        print("GAGAL", e)
    out = {
        "skills.json": json.dumps({"name": "llm-y skill", "homepage": BASE + "/", "repository": REPO, "spec": "https://agentskills.io/specification",
                                   "install": f"curl -fsSL {BASE}/pasang.sh | sh -s <name>", "skills": skills}, ensure_ascii=False, indent=1) + "\n",
        "llms.txt": llms_txt(skills),
        "index.html": index_html(skills),
        # Claude Code: /plugin marketplace add llm-y/skill, lalu /plugin install <nama>@llm-y-skills (satu plugin per skill).
        ".claude-plugin/marketplace.json": json.dumps({
            "name": "llm-y-skills", "description": "Agent Skills dari proyek llmy (deskripsi Inggris, isi Indonesia)",
            "owner": {"name": "llm-y", "url": REPO},
            "plugins": [{"name": s["name"], "source": f"./skills/{s['name']}", "description": s["description"]} for s in skills],
        }, ensure_ascii=False, indent=1) + "\n",
        # Untuk pasang.sh (sh tanpa pengurai JSON): nama, path, sha256 dipisah tab.
        "files.txt": "".join(f"{s['name']}\t{f['path']}\t{f['sha256']}\n" for s in skills for f in s["files"]),
    }
    stale = [n for n, t in out.items() if not (ROOT / n).exists() or (ROOT / n).read_text() != t]
    if "--cek" in sys.argv:
        for n in stale:
            print(f"GAGAL {n} belum diperbarui: jalankan python3 scripts/bangun.py")
        sys.exit(1 if errs or stale else 0)
    if errs:
        sys.exit(1)
    for n in stale:
        (ROOT / n).parent.mkdir(parents=True, exist_ok=True)
        (ROOT / n).write_text(out[n])
    print(f"{len(skills)} skill; diperbarui: {', '.join(stale) or '-'}")


if __name__ == "__main__":
    main()
