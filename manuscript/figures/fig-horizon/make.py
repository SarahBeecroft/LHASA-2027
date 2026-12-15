"""Build the fig-horizon paper and slide variants."""
from pathlib import Path

from svg_diagram import Diagram, BLUE_BG, GADI, GADI_BG, GRAY_BG, MUTED, RULE, SETONIX, render


def horizon(slide):
    d = Diagram(slide)
    d.heading("The long horizon belongs to the project", 36)
    d.text(20, 75, "Illustrative sequence · time and gaps are not measured", 24, MUTED)
    d.path([(20, 112), (976, 112)], arrow=True)
    d.card(20, 135, 284, 94, "Setonix session", ["Frame the question"], BLUE_BG, SETONIX)
    d.card(358, 135, 284, 94, "Gadi session", ["Run locally"], GADI_BG, GADI)
    d.card(696, 135, 284, 94, "Setonix resumes", ["Recover project state"], BLUE_BG, SETONIX)
    for x, label in [(331, "gap"), (669, "gap")]:
        d.text(x, 189, label, 20, MUTED, center=True)
    for x in (162, 510):
        d.path([(x, 232), (x, 269)], arrow=True)
    d.path([(490, 269), (490, 232)], arrow=True)
    d.path([(838, 269), (838, 232)], arrow=True)
    d.rect(20, 272, 960, 158, GRAY_BG, RULE)
    d.text(38, 308, "Persistent project record", 28, bold=True)
    d.text(38, 346, "Git tracks project context and evidence snapshots", 25)
    d.text(38, 381, "Issues carry dialogue and recorded human decisions", 25)
    d.text(20, 482, "Authoritative data and full analyses stay in site workspaces", 26, bold=True)
    return d


if __name__ == "__main__":
    render(Path(__file__).resolve().parent, 'fig-horizon', 'The long horizon belongs to the project',
           'Three separated sessions across two HPC systems use a durable project record. Authoritative data and full analyses stay in site workspaces.', 510, horizon)
