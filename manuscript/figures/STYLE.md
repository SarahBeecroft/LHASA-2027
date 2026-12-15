# Visual Style Guide — LHASA 2027 Figures & Presentation Graphics

Canonical visual style specification (owned by Antigravity; implements and documents `style/lhasa_style.py`).

## 1. Colourblind-Safe Palette (Okabe–Ito on White)

All backgrounds are pure white (`#FFFFFF`); soft fills use subtle neutral/tinted panels with dark strokes and `#222222` ink (`#6B6B6B` secondary text, `#E9E9E9` light rules).

| Role / System | Hex (`lhasa_style.ACTOR`) | Canonical Label |
|---|---|---|
| Human decision / gate / relay | `#D55E00` (Vermilion) | **Investigator** (prefer over `"Researcher"`) |
| Claude Code (evidence / integration) | `#E69F00` (Orange) | **Claude Code** |
| Codex (architecture) | `#0072B2` (Blue) | **Codex** |
| Antigravity (related work / audit) | `#009E73` (Bluish Green) | **Antigravity** |
| External conversational AI | `#CC79A7` (Reddish Purple) | **External AI** |
| Separately authenticated PR bot | `#999999` (Grey) | **Automated reviewer** |
| Setonix (Pawsey / Slurm) | `#56B4E9` (Sky Blue) | **Setonix** |
| Gadi (NCI / PBS) | `#B8A600` (Darkened Gold) | **Gadi** |
| Shared Git / GitHub layer | `#555555` (Slate Grey) | **Git / GitHub record** |

## 2. Redundant Status Encodings

Never rely on colour alone (`lhasa_style.STATUS`):

- **Observed / Demonstrated:** solid stroke (`-`), filled glyph / card (`#222222` or `#009E73` accent)
- **Inferred / Prospective / Limited:** dashed stroke (`--`), hollow or open glyph (`#B45309` / `#222222`)
- **Missing / Absent / Not observed:** grey dashed/dash-dot stroke (`--` / `-.`), explicit `"missing"` or `"absent"` label
- **Proposed (not implemented):** dotted blue outline (`:`, `#0072B2`), explicitly tagged *"Proposed — not implemented"*

## 3. Manuscript vs. 16:9 Slide Variants

- **Manuscript variants (`out/<id>.{svg,pdf,png}`):**
  - Sized to `WIDTH["full"] = 6.5 in` (or `WIDTH["column"] = 3.33 in`), `8 pt` base (`7.5–9 pt` readable body text at print scale), exported at `300 dpi` PNG alongside editable SVG/PDF.
  - Omit large embedded banner titles inside manuscript plots/diagrams (the LaTeX/Markdown caption provides the title); keep brief inline qualifiers where essential (`"Columns not to scale"`, `"Separate windows, not additive"`).
- **16:9 Slide variants (`out/<id>-slide.{svg,pdf,png}`):**
  - Strictly `SLIDE = (1920/144, 1080/144) in` exported at `144 dpi` (`1920 × 1080 px`), `14–15 pt` base (`>= 11 pt` minimum labels, `22–24 pt` takeaway title).
  - Never crop with `bbox_inches="tight"` on `-slide` exports so aspect remains exactly `16:9`.

## 4. Vector Editability, Metadata & Privacy Hygiene

- Keep editable `<text>` elements in SVG (`svg.fonttype = "none"`) and embed TrueType fonts in PDF (`pdf.fonttype = 42`).
- Strip local user paths, creator hostnames, and timestamps from SVG/PDF metadata (`save()` in `style/lhasa_style.py`).
- Exclude biological target names, unpublished project slugs, staff/maintainer names, raw `/scratch/` paths, and post-cutoff `#62` dispatcher deployment claims.
