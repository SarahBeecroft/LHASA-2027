"""Build the fig-authority paper and slide variants."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "fig-horizon"))

from svg_diagram import Diagram, BOT, BLUE_BG, EXTERNAL, GOLD_BG, GRAY_BG, HUMAN, MUTED, PURPLE_BG, RULE, SETONIX, render


def authority(slide):
    d = Diagram(slide)
    d.heading("Who can advise, act and approve?", 36)
    d.text(20, 76, "Observed authority and attribution", 25, MUTED)
    d.card(20, 106, 283, 119, "External AI", ["Reviews evidence", "and returns advice"], PURPLE_BG, EXTERNAL)
    d.card(359, 106, 282, 119, "Investigator", ["Can relay advice", "and approve release"], GOLD_BG, HUMAN)
    d.card(697, 106, 283, 119, "Local agents", ["Execute within site", "and harness limits"], BLUE_BG, SETONIX)
    d.path([(306, 165), (353, 165)], arrow=True)
    d.path([(644, 165), (691, 165)], arrow=True)
    d.rect(20, 250, 467, 145, GRAY_BG, RULE)
    d.text(38, 283, "Shared GitHub account", 25, bold=True)
    d.text(38, 321, "Human and agent posts can share", 23)
    d.text(38, 352, "one login, obscuring actor identity.", 23)
    d.rect(513, 250, 467, 145, GRAY_BG, BOT)
    d.text(531, 283, "Separate review bot identity", 25, bold=True)
    d.text(531, 321, "Optional PR reviewer leaves findings", 23)
    d.text(531, 352, "under its own account.", 23)
    d.text(20, 444, "Proposed extensions", 26, bold=True)
    d.path([(20, 460), (980, 460)], dotted=True)
    d.text(20, 500, "Distinct machine identities", 26, bold=True)
    d.text(20, 534, "Scope and attribute agent actions", 23)
    d.text(513, 500, "Automatic activation", 26, bold=True)
    d.text(513, 534, "Issue updates did not start agents", 23)
    return d


if __name__ == "__main__":
    render(Path(__file__).resolve().parent, 'fig-authority', 'Who can advise, act and approve?',
           'External AI advises, the investigator can relay and approve, and local agents execute subject to permissions. Shared account attribution differs from the separate reviewer identity. Machine identities and automatic activation are proposed.', 565, authority)
