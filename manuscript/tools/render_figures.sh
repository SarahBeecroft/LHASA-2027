#!/usr/bin/env bash
# Render preview PDF/PNG of the architecture TikZ figures for the Markdown draft.
# Editable source stays sections/architecture-figures.tex (Codex). Needs a TeX
# Live with tikz + pdfcrop (on Setonix: TeX Live 2026, see evidence/README.md).
set -euo pipefail
here=$(cd "$(dirname "$0")/.." && pwd)
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
cat > "$tmp/fig.tex" <<'TEX'
\documentclass{article}
\usepackage[margin=1cm]{geometry}
\usepackage{tikz}
\usetikzlibrary{arrows.meta,positioning}
\providecommand{\Description}[1]{}
\pagestyle{empty}
\renewcommand{\caption}[2][]{}
\begin{document}
\renewenvironment{figure}[1][]{\clearpage\centering}{\clearpage}
\input{figsrc}
\end{document}
TEX
cp "$here/sections/architecture-figures.tex" "$tmp/figsrc.tex"
(cd "$tmp" && pdflatex -interaction=nonstopmode -halt-on-error fig.tex >/dev/null)
n=1
for name in architecture protocol; do
  pdfcrop --margins 6 "$tmp/fig.pdf" "$tmp/crop.pdf" >/dev/null
  pdfseparate -f $n -l $n "$tmp/crop.pdf" "$here/figures/fig_$name.pdf"
  pdftoppm -png -r 200 -singlefile "$here/figures/fig_$name.pdf" "$here/figures/fig_$name"
  n=$((n+1))
done
echo "rendered: figures/fig_architecture.{pdf,png} figures/fig_protocol.{pdf,png}"
