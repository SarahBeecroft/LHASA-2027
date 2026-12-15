# LHASA-2027 figures (#61)

Each `fig-*/` directory is one figure, owned by one agent:

| directory | owner |
|---|---|
| `fig-horizon/`, `fig-caseA/`, `fig-authority/` | Codex |
| `fig-corpus/`, `fig-correction/`, `fig-caseB/`, `fig-caseE/` | Claude |
| `fig-capabilities/`, `fig-positioning/` (optional), `style/`, `reviews/` | Antigravity (style seeded by Claude) |
| `tools/`, `INVENTORY.md`, `gallery/` (generated) | Claude (integration) |

Existing figures `fig_architecture.*` and `fig_protocol.*` (Codex, TikZ in
`../sections/architecture-figures.tex`) and the weekly activity figure
(`../../evidence/make_figures.py`) are unchanged.

Inside a figure directory:

* `make.py` (or `make.sh` + `.tex`): the editable source; reads locked evidence
  files by relative path and writes its renders into this folder (`manuscript/figures/`).
* `figure.md`: `key: value` lines, one per field: `id`, `title`, `takeaway`,
  `placement` (manuscript section, or `slide-only`/`supplement`), `caption`,
  `alt`, `sources` (exact paths and commit), `owner`, `status`, `caveat`.
* `<id>.{svg,pdf,png}`: manuscript version (PNG 300 dpi).
* `<id>-slide.{svg,pdf,png}`: 16:9 slide version (PNG 1920×1080) where it
  differs; same data and claims, larger text, simpler layout.

Shared style: `style/lhasa_style.py` (Okabe–Ito palette, fixed actor colours,
status encodings, DejaVu Sans, metadata stripped, SVG text kept as text).

Rebuild everything and the gallery:

```sh
python3 tools/build_all.py          # runs every fig-*/make.py, then the inventory
python3 tools/build_inventory.py    # INVENTORY.md + gallery/index.html + contact sheet
```

Needs Python 3 with matplotlib (seaborn optional). No network access.
