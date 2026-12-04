# Macro-financial Country Evaluation

A reproducible country-evaluation project: Python analysis under `scripts/`, outputs under
`results/`, and a Typst slide deck under `slides/`. The layout and workflow follow the
`empirical_finance_projektas` project.

## Layout

```
.
├── data/
│   ├── raw/                 # source data, never edited by hand
│   └── processed/           # cleaned dataset, the single source of truth
├── results/                 # JSON outputs of scripts/
├── scripts/                 # analysis pipeline (uv run python scripts/...)
├── slides/
│   ├── deck.typ             # Typst deck source (16:9, VU wildcat theme)
│   ├── deck.pdf             # built deck (typst compile slides/deck.typ)
│   └── assets/              # figures and theme assets
├── pyproject.toml           # metadata and dependencies (uv)
├── uv.lock                  # committed lockfile; `uv sync` builds .venv
└── README.md
```

## Setup

Requires uv and Typst 0.15 or newer.

```bash
uv sync                       # builds .venv from uv.lock
typst compile --root . slides/deck.typ # builds slides/deck.pdf
```

On NixOS, uv's downloaded CPython cannot execute, and binary wheels need the gcc runtime
library. Use a Nix-provided interpreter and expose `libstdc++`:

```bash
PY=$(nix build --no-link --print-out-paths nixpkgs#python312)/bin/python3.12
UV_PYTHON_DOWNLOADS=never uv sync --python "$PY"
export LD_LIBRARY_PATH="$(nix build --no-link --print-out-paths nixpkgs#stdenv.cc.cc.lib)/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"
uv run python -c "import pandas, numpy, statsmodels, matplotlib; print('ok')"
```

## Commands

```bash
uv run python scripts/<script>.py        # run an analysis script
typst compile --root . slides/deck.typ            # rebuild the deck
typst compile --root . slides/deck.typ '/tmp/deck-qa/{p}.png' --ppi 110   # one PNG per page
```

Scripts resolve their paths from the repository root, so `uv run` works from any directory.

## Conventions

- Dependencies are uv-managed: `pyproject.toml` declares them, `uv.lock` pins them, and
  `[tool.uv] package = false` keeps uv from building the project. Add packages with `uv add`.
- Every script sets `ROOT = Path(__file__).resolve().parents[1]` and reads `data/`,
  `results/` or `slides/assets/` from there.
- Generated artifacts (`results/*.json`, `slides/assets/*.png`, `slides/deck.pdf`) are never
  hand-edited.
- Figures are monochrome by contract: serif type, gray grid, DPI 220, no top or right spines.
- The deck is 16:9 cm, uses the VU palette (burgundy `#7D2035`, gold `#FFD100`), and needs no
  Typst packages.
