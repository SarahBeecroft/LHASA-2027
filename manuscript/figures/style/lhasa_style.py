"""Shared visual style for LHASA-2027 figures (#61).

Provisional seed by Claude (integration); Antigravity owns refinements.
Change colours or sizes HERE, by commit, then re-render every figure, so
all figures stay consistent.

    import sys, os
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "style"))
    from lhasa_style import *
    apply()                      # rcParams
    fig = new_figure("full", h=3.0)
    ...
    save(fig, os.path.join(HERE, "out"), "fig-xyz")          # manuscript
    save(fig2, os.path.join(HERE, "out"), "fig-xyz-slide", slide=True)

Rules: Okabe-Ito colour-blind-safe palette; one fixed colour per actor or
system across all figures; status is encoded redundantly by colour AND
line style/marker fill (observed = solid/filled, inferred = dashed/hollow,
proposed = dotted outline, missing = grey dashed with "missing" label).
Text stays text in SVG (svg.fonttype none) and is embedded as TrueType in
PDF; metadata (creator, date, paths) is stripped for privacy and
reproducibility.
"""
import os
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

# Okabe & Ito (2008)
OI = {
    "black": "#000000", "orange": "#E69F00", "sky": "#56B4E9",
    "green": "#009E73", "yellow": "#F0E442", "blue": "#0072B2",
    "vermillion": "#D55E00", "purple": "#CC79A7", "grey": "#999999",
}

# One colour per actor / system, used in every figure.
ACTOR = {
    "human": OI["vermillion"],          # investigator (decisions, relays)
    "claude": OI["orange"],             # Claude Code
    "codex": OI["blue"],                # Codex CLI
    "antigravity": OI["green"],         # Antigravity
    "external_ai": OI["purple"],        # ChatGPT / external collaborator
    "reviewer_bot": OI["grey"],         # separately authenticated PR reviewer
    "setonix": OI["sky"],               # HPC system 1 (Slurm, AMD)
    "gadi": "#B8A600",                  # HPC system 2 (PBS, NVIDIA); darkened yellow for contrast
    "git": "#555555",                   # Git / GitHub records
}
LABEL = {
    "human": "Investigator", "claude": "Claude Code", "codex": "Codex",
    "antigravity": "Antigravity", "external_ai": "External AI",
    "reviewer_bot": "Automated reviewer", "setonix": "Setonix",
    "gadi": "Gadi", "git": "Git/GitHub record",
}

# Evidence status: colour + redundant line style / fill.
STATUS = {
    "observed": dict(ls="-", fill=True, color="#222222"),
    "inferred": dict(ls="--", fill=False, color="#222222"),
    "proposed": dict(ls=":", fill=False, color=OI["blue"]),
    "missing": dict(ls="--", fill=False, color=OI["grey"]),
}

INK = "#222222"
MUTED = "#6b6b6b"
LIGHT = "#e9e9e9"
FONT = "DejaVu Sans"

# Widths in inches. ACM single-column review text block ~ 6.5 in;
# two-column final ~ 3.33 in per column.
WIDTH = {"full": 6.5, "column": 3.33}
SLIDE = (1920 / 144, 1080 / 144)  # 16:9; 144 dpi -> exactly 1920x1080 PNG


def apply(slide=False):
    base = 15 if slide else 8
    plt.rcParams.update({
        "font.family": FONT, "font.size": base,
        "axes.titlesize": base + 1, "axes.labelsize": base,
        "xtick.labelsize": base - 1, "ytick.labelsize": base - 1,
        "legend.fontsize": base - 1, "axes.edgecolor": INK,
        "axes.labelcolor": INK, "xtick.color": INK, "ytick.color": INK,
        "text.color": INK, "axes.spines.top": False, "axes.spines.right": False,
        "svg.fonttype": "none", "pdf.fonttype": 42, "ps.fonttype": 42,
        "svg.hashsalt": "lhasa-2027", "figure.facecolor": "white",
        "savefig.facecolor": "white", "axes.facecolor": "white",
    })
    return base


def new_figure(width="full", h=3.0, slide=False):
    size = SLIDE if slide else (WIDTH.get(width, width), h)
    return plt.figure(figsize=size)


def save(fig, outdir, name, slide=False):
    """Write <name>.svg/.pdf/.png with metadata stripped."""
    os.makedirs(outdir, exist_ok=True)
    meta_svg = {"Creator": None, "Date": None, "Format": None, "Type": None}
    meta_pdf = {"Creator": None, "Producer": None, "CreationDate": None}
    kw = {} if slide else {"bbox_inches": "tight", "pad_inches": 0.03}
    fig.savefig(os.path.join(outdir, name + ".svg"), metadata=meta_svg, **kw)
    fig.savefig(os.path.join(outdir, name + ".pdf"), metadata=meta_pdf, **kw)
    dpi = 144 if slide else 300
    fig.savefig(os.path.join(outdir, name + ".png"), dpi=dpi, metadata={"Software": None}, **kw)
    plt.close(fig)
