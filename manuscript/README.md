# Markdown-first drafting (14 December 2026)

Rob's [decision on issue #61](https://github.com/linsalrob/agent-handoffs/issues/61#issuecomment-7687881300) supersedes the earlier drafting workflow below. Write all manuscript prose as Markdown sections, integrate in `main.md`, and use Pandoc-style citation keys backed by `references.bib`. Preserve editable figure sources. Retain `main.tex` and the ACM template as final-submission infrastructure; compile/convert only after content is approved.

# LHASA paper source

Start with main.tex and references.bib. Review mode must be single-column. The attached archive inspected by ChatGPT is acmart v2.22 (2026-11-24), archive comment b6cfd14d2cc3d56ef6758f432701c74445b45593; sample path is acmart-primary/samples/acmmanuscript.tex (not sample/sample-manuscript.tex as stated in the form).

The 9.9 MB supplied ZIP contains generated PDFs, samples and source. To keep this repository small, do not commit generated documentation, PDFs or the whole ZIP. The setup script can stage the original archive locally (preferred) or download the ACM distribution. It verifies the exact attached SHA-256 and refuses a mismatch; if ACM has updated the file, obtain Rob's original copy rather than silently changing versions. The template source subset, if present in vendor-source/, is supplementary, not the full distribution.

```sh
cd manuscript
bash setup-acm.sh /path/to/acmart-primary.zip
latexmk -pdf -interaction=nonstopmode -halt-on-error main.tex
```

Use a current TeX Live supporting the archive's tagged-PDF metadata if needed. The starter deliberately leaves tagged metadata commented pending toolchain validation; see the supplied sample and ACM instructions and enable as applicable. For a preliminary draft only, the installed acmart class may suffice. Check final build with supplied version and current instructions. Keep references verified and add figures (editable sources) as needed. No ACM rights, DOI, ISBN, author roster or final conference details are asserted. Human approval and final compliance review required.

## Markdown working draft (authoritative until Rob approves content)

`main.md` is **generated**. Do not edit it; edit the section files and run
`python3 tools/assemble.py`, which checks citation keys against `references.bib`,
the 250-word abstract limit and image paths.

| section file | owner |
|---|---|
| `sections/00-front.md`, `introduction.md`, `discussion.md`, `conclusion.md`, `back-matter.md` | manuscript integration |
| `sections/related-work.md`, `references.bib` | related work (Antigravity) |
| `sections/architecture.md`, `architecture-figures.tex` | architecture (Codex) |
| `../evidence/sections/evaluation.md` | evidence audit (Claude) |

* Figure previews: `tools/render_figures.sh` renders the TikZ source to `figures/*.{pdf,png}`.
* Figure round (#61): figures live in `figures/fig-*/` (see `figures/README.md` and the generated
  `figures/INVENTORY.md`). Place one in a section with a line `::: figure fig-xyz`; the caption comes
  from its `figure.md`. Cross-reference with `Figure {{fig:xyz}}` / `Table {{tbl:xyz}}`; the assembler
  numbers them by order of definition and rejects literal numbers such as "Figure 3".
* PDF preview: `tools/render_preview.sh` (pandoc + lualatex; output is not committed).
* The LaTeX starter (`main.tex`, `setup-acm.sh`) is unchanged; convert to ACM only after content approval.
