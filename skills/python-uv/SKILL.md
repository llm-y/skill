---
name: python-uv
description: >
  Run and manage Python with uv, the lightest fast path: install uv without admin, run one-off scripts with temporary
  dependencies (uv run --with, inline PEP 723 metadata), per-project .venv and uv.lock, uv pip for existing requirements.txt,
  Python versions without system packages, and keeping caches out of the project. Use when Python dependencies are
  needed, pip install fails ("externally-managed-environment"), a venv must be created, or the user asks for a light
  Python setup. Kata kunci: python, uv, venv, pip install gagal, virtualenv, paket python.
license: GPL-3.0
---

# Python ringan dengan uv

uv (Astral) adalah satu binary yang menggantikan pip, venv, pipx, dan pyenv, jauh lebih cepat, dan tidak butuh admin. Prinsipnya: jangan
memasang paket ke Python sistem.

## Pasang uv

```sh
uv --version || curl -LsSf https://astral.sh/uv/install.sh | sh        # Linux/macOS, ke ~/.local/bin
# Windows (PowerShell): irm https://astral.sh/uv/install.ps1 | iex
```

Pemasang mengubah berkas profil shell untuk PATH; `UV_NO_MODIFY_PATH=1` mencegahnya, `UV_INSTALL_DIR=<folder>` memilih folder.

## Pilih cara menurut kebutuhan

| Kebutuhan | Perintah |
| :--- | :--- |
| Sekali jalan, butuh paket | `uv run --no-project --with pandas --with openpyxl python skrip.py` |
| Skrip yang dipakai ulang | Metadata PEP 723 di atas skrip (lihat bawah), lalu `uv run skrip.py` |
| Alat CLI dari PyPI | `uvx ruff check .` (sekali) atau `uv tool install ruff` (menetap) |
| Proyek baru | `uv init`, `uv add requests`, `uv run python -m proyek`; `uv.lock` di-commit |
| Proyek lama dengan requirements.txt | `uv venv` lalu `uv pip install -r requirements.txt`, jalankan `.venv/bin/python` |
| Versi Python tertentu | `uv python install 3.12`, `uv venv --python 3.12` (tanpa paket sistem atau admin) |
| Uji | `uv run --with pytest python -m pytest` |

Skrip dengan dependensi tertulis di dalamnya (PEP 723):

```python
# /// script
# requires-python = ">=3.10"
# dependencies = ["requests", "rich"]
# ///
import requests
```

`uv run skrip.py` membuat lingkungan sementara yang di-cache; tidak ada `.venv` di folder.

## Aturan

- **Jangan `pip install` ke Python sistem** atau `--break-system-packages`. Galat `externally-managed-environment` (Debian/Ubuntu baru)
  adalah tanda untuk memakai uv atau `.venv`, bukan untuk melewatinya.
- **Sudah ada `.venv` atau `uv.lock`** di proyek: pakai itu (`uv run`, `uv sync`), jangan membuat lingkungan kedua.
- **`--no-project`** untuk skrip lepas di dalam folder proyek orang lain, agar uv tidak membaca atau mengubah `pyproject.toml` mereka.
- **Python dari uv** (`uv python install`) dipakai bila versi sistem terlalu lama atau tidak ada; tidak menyentuh `/usr/bin/python3`.
- **Cache dan Python di luar proyek**: bawaan di `~/.cache/uv` dan `~/.local/share/uv`. Untuk folder terisolasi (CI, alat yang mengurus
  dirinya sendiri): `UV_CACHE_DIR=<folder>/cache UV_PYTHON_INSTALL_DIR=<folder>/python`.
- **Tanpa uv dan tanpa jaringan**: `python3 -m venv .venv && .venv/bin/pip install ...` masih jalan bila paket tersedia di cache/mirror
  lokal; sebutkan bahwa uv tidak dipakai.
- Skrip yang membaca berkas unduhan atau data tak tepercaya dijalankan dengan `python -I` (tanpa folder skrip/CWD di `sys.path`).

## PyTorch dan paket ber-CUDA

Indeks khusus: `uv pip install torch --index-url https://download.pytorch.org/whl/cu126` (ganti `cu126` sesuai CUDA dan arsitektur GPU:
GPU lama seperti Pascal butuh rakitan CUDA yang masih mendukungnya). Di proyek uv, indeks itu ditulis di `pyproject.toml`
(`[[tool.uv.index]]`), bukan diketik setiap kali.
