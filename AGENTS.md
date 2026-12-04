# Project Knowledge Base

## Overview

Macro-financial country evaluation: a Python analysis pipeline (Polars/statsmodels) and a
Typst deck styled on the VU wildcat theme. The scaffold mirrors the layout of
`empirical_finance_projektas`.

## Structure

```
.
├── data/
│   ├── raw/                 # source data; the only true input
│   └── processed/           # cleaned dataset, the single source of truth
├── results/                 # JSON outputs of scripts/
├── scripts/                 # analysis pipeline
├── slides/
│   ├── deck.typ             # deck source; one #slide(...) block per page
│   ├── deck.pdf             # built artifact
│   └── assets/              # chart PNGs and theme assets
├── pyproject.toml           # metadata and dependencies (uv)
└── uv.lock                  # committed lockfile
```

## Commands

```bash
uv sync                                     # .venv from uv.lock (Python 3.12+)
uv run python scripts/<script>.py           # run an analysis script
typst compile --root . slides/deck.typ               # -> slides/deck.pdf
typst compile --root . slides/deck.typ '/tmp/deck-qa/{p}.png' --ppi 110   # page QA
```

## Conventions

- Dependencies are uv-managed: `pyproject.toml` + committed `uv.lock`, `[tool.uv] package =
  false`. Do not `pip install` into `.venv`; add packages with `uv add`.
- Paths are anchored to the repository root: `ROOT = Path(__file__).resolve().parents[1]`.
- Write outputs under `results/` or `slides/assets/`, never into the current directory.
- JSON outputs use `json.dump(..., indent=2, ensure_ascii=False)`.
- Figures are monochrome: serif type, `mathtext.fontset="cm"`, gray `#555555`, grid
  `#dddddd`, DPI 220, no top or right spines.
- Deck style: 16x9 cm pages, top margin 1.85 cm, body 9.5 pt, TeX Gyre Adventor/Heros,
  burgundy `#7D2035` + gold `#FFD100`, pages numbered `n / total`.
- Size figures by one dimension (`width:` for landscape, `height:` for portrait); Typst
  keeps the aspect ratio.

## Anti-patterns

- Never hand-edit `data/processed/*`, `results/*.json`, `slides/assets/*.png`, or
  `slides/deck.pdf`; all are generated.
- Do not hardcode numbers quoted in the deck; read them from the fitted model or the JSON.
- Do not exceed the page body height; Typst silently pushes overflow onto a new page, so
  check the compiled page count.
- Do not phrase findings causally when the design is a cross-section or an observational
  panel.
