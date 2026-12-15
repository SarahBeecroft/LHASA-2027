"""Build the fig-caseA paper and slide variants."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "fig-horizon"))

from svg_diagram import Diagram, BLUE_BG, GADI, GADI_BG, GOLD_BG, GRAY_BG, HUMAN, INK, MUTED, RULE, SETONIX, render


def case_a(slide):
    d = Diagram(slide)
    d.heading("Case A · From peer handoff to local rendering", 34)
    d.text(20, 75, "Elapsed time between records · separate windows, not additive", 24, MUTED)
    d.text(20, 119, "31 min", 31, INK, bold=True)
    d.card(20, 138, 205, 91, "Setonix", ["Prepares inputs"], BLUE_BG, SETONIX)
    d.card(251, 138, 244, 91, "Shared record", ["Branch + issue"], GRAY_BG)
    d.card(520, 138, 201, 91, "Gadi", ["Runs PBS job"], GADI_BG, GADI)
    d.card(764, 138, 216, 91, "Same branch", ["Returns renders"], GRAY_BG)
    for start, end in ((226, 247), (496, 516), (722, 760)):
        d.path([(start, 184), (end, 184)], arrow=True)
    d.path([(20, 250), (980, 250)], RULE)
    d.text(20, 294, "14 min", 31, INK, bold=True)
    d.card(20, 313, 960, 91, "New Setonix rendering project → recorded probe result", [
        "GPU probe finds no hardware OpenGL path on MI250X"
    ], BLUE_BG, SETONIX)
    d.path([(20, 425), (980, 425)], RULE)
    d.text(20, 467, "≈42 h", 31, INK, bold=True)
    d.text(139, 466, "9 agent reports  ·  4 external-AI phase plans", 25)
    d.card(20, 487, 432, 88, "Local implementation", ["Compute backend + validation"], BLUE_BG, SETONIX)
    d.path([(454, 531), (495, 531)], arrow=True)
    d.card(500, 487, 480, 88, "External release", ["Investigator approval before release"], GOLD_BG, HUMAN)
    d.text(20, 617, "The issue recorded the handoff. It did not start the peer agent.", 23, MUTED)
    return d


if __name__ == "__main__":
    render(Path(__file__).resolve().parent, 'fig-caseA', 'Case A: From peer handoff to local rendering',
           'Three separate timing windows trace a Gadi render handoff, a negative Setonix GPU graphics result, and a report and plan loop with local implementation and human-gated release.', 645, case_a)
