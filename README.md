# Coordinating Long-Horizon Agentic Science with GitHub

Working manuscript for a LHASA 2027 workshop paper. The paper describes
**Agent Handoffs**: a lightweight way for several CLI coding agents, external
AI collaborators and a human investigator to coordinate long-horizon
scientific work across separately authorised HPC systems, using ordinary Git
and GitHub. It evaluates the approach descriptively from its own operational
record.

**Status: working draft.** It has not been submitted. Content, author list and
figure placement are still being finalised.

## Layout

| Path | Contents |
|---|---|
| `manuscript/main.md` | The full draft, **generated** from the section files. Read this one. |
| `manuscript/sections/` | Section sources. Edit these, not `main.md`. |
| `manuscript/references.bib` | Verified references. |
| `manuscript/figures/` | Figures. All rendered figures sit directly in this folder (`<id>.svg/.pdf/.png`, plus a 1920×1080 `<id>-slide` variant). Each `fig-*/` subfolder holds that figure's `make.py` and `figure.md` (caption, alt text, sources, caveats). See `figures/INVENTORY.md` and `figures/STYLE.md`. |
| `manuscript/tools/` | `assemble.py` builds `main.md` and runs checks; `render_preview.sh` makes a PDF preview. |
| `evidence/sections/evaluation.md` | The evaluation section (aggregate evidence and case studies). |
| `evidence/` | Methods, coding codebook, self-study protocol, and aggregate tables used by the text and figures. |

## Build

```sh
cd manuscript
python3 tools/assemble.py              # regenerate main.md and run checks
tools/render_preview.sh preview.pdf    # needs pandoc >= 3 and lualatex
```

Committed figure renders are authoritative. Some figure scripts
(`fig-corpus`, `fig-correction`, `fig-caseE`) read item-level evidence that is
not in this repository, so they cannot be re-rendered from here.

## What is not here

The underlying record is a private repository. Item-level evidence is held back
pending a decision on releasing a pseudonymised evidence artifact. This
includes per-comment labels and links, issue and project tables, the
case-study ledger and chronology, and the claim-to-evidence register. Only
aggregate tables are included.

## Licence

MIT (see `LICENSE`). Cited works remain under their own terms.
