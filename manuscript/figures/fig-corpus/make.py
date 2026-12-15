#!/usr/bin/env python3
"""fig-corpus: evidence corpus and coding design (owner: Claude, #61).

All counts are read from the locked evidence tables; see figure.md.
    python3 make.py        # writes out/fig-corpus.{svg,pdf,png} and -slide
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "style"), os.path.join(HERE, "..", "tools")]
from lhasa_style import ACTOR, INK, MUTED, LIGHT, apply, new_figure, save  # noqa: E402
from diagram import canvas, box, arrow  # noqa: E402
import evidence  # noqa: E402

S = evidence.summary()
A = evidence.adjudicated_summary()
ADJ = evidence.adjudication()
LAB = evidence.adjudicated_labels()

total = int(S["comments_total"])
bot = int(S["comments_bot"])
on_issues, on_prs = int(S["comments_nonbot_on_issues"]), int(S["comments_nonbot_on_prs"])
nonbot = on_issues + on_prs
match = int(S["nonbot_comments_correction_header"])
nonmatch = nonbot - match
sample = int(A[("nonmatch_sample", "label", "C")][1])
kit = match + sample
findings = int(S["bot_inline_findings"])
assert total == nonbot + bot and kit == len(LAB) == 139
disputed = len(ADJ)
flagged = sum(r["flag_for_rob"] == "y" for r in ADJ)
unanimous = kit - disputed
hm = {k: A[("header_match", "label", k)][0] for k in "CFN"}
ns = {k: A[("nonmatch_sample", "label", k)][0] for k in "CFN"}
assert (disputed, flagged) == (44, 12)


def draw(ax, fs):
    s, sm = fs, fs - 1
    grey = ACTOR["reviewer_bot"]
    # ---- top row: corpus and selection
    ax.text(0, 61.5, "A  Comments in the frozen record", fontsize=s + 1, weight="bold", va="center")
    box(ax, 0, 38, 16, 20, f"{total}\nconversation\ncomments\n(at freeze)", size=s, weight="bold")
    box(ax, 21, 48.5, 20, 9.5, f"{nonbot} shared-account\n{on_issues} on issues · {on_prs} on PRs", size=sm)
    box(ax, 21, 38, 20, 8, f"{bot} automated-reviewer\ncomments (not coded)", size=sm, edge=grey, color=MUTED)
    arrow(ax, (16, 50), (21, 53.2))
    arrow(ax, (16, 44), (21, 42))
    box(ax, 46, 50, 18, 8, f"{match} correction-\nheader matches", size=sm, weight="bold")
    box(ax, 46, 38, 18, 8, f"{nonmatch} non-matches", size=sm)
    arrow(ax, (41, 54.5), (46, 54.5))
    arrow(ax, (41, 51), (46, 43), rad=0.0)
    box(ax, 69, 50, 15, 8, f"all {match}", size=sm)
    box(ax, 69, 38, 15, 8, f"random {sample}\n(seed 20261214)", size=sm)
    arrow(ax, (64, 54), (69, 54))
    arrow(ax, (64, 42), (69, 42))
    box(ax, 88, 38, 12, 20, f"{kit}-item\ncoding kit\n\nshuffled,\nunlabelled", size=sm, weight="bold")
    arrow(ax, (84, 54), (88, 51))
    arrow(ax, (84, 42), (88, 45))
    box(ax, 0, 31.5, 16, 5, f"Separate population:\n{findings} inline review findings", size=sm - 0.5,
        edge=grey, color=MUTED)
    # ---- bottom row: coding design
    ax.text(0, 28.5, "B  Coding and adjudication", fontsize=s + 1, weight="bold", va="center")
    ax.text(0, 22.5, "Blind reviewers (Codex,\nAntigravity): coded the\nshuffled kit before seeing\nother labels.\n\n"
            "All coders are AI agents;\nagreement is not human\nvalidation.",
            fontsize=sm - 0.5, color=MUTED, va="top", linespacing=1.3)
    cx, cw = 24, 30
    box(ax, cx, 17, cw, 7, "First coder (Claude Code): knew strata;\nC/F/N + trigger on matches, binary on sample",
        size=sm - 0.5, edge=ACTOR["claude"], lw=1.6)
    box(ax, cx, 8.5, cw, 7, "Reviewer (Codex), blind:\nC/F/N + trigger on all 139", size=sm - 0.5,
        edge=ACTOR["codex"], lw=1.6)
    box(ax, cx, 0, cw, 7, "Reviewer (Antigravity), blind:\nC/F/N + trigger on all 139", size=sm - 0.5,
        edge=ACTOR["antigravity"], lw=1.6)
    # kit -> coders (elbow)
    ax.plot([94, 94, cx + cw / 2], [38, 30, 30], color=INK, lw=1.0, zorder=1)
    arrow(ax, (cx + cw / 2, 30), (cx + cw / 2, 24))
    ax_x = 59
    box(ax, ax_x, 2, 17, 20, f"Adjudication\n\n{unanimous} unanimous\n{disputed} disputed,\nresolved by\nwritten rules\n"
        "(adjudicator =\nfirst coder)", size=sm - 0.5)
    for y in (20.5, 12, 3.5):
        arrow(ax, (cx + cw, y), (ax_x, 12 + (y - 12) * 0.45))
    ox, ow = 81, 19
    box(ax, ox, 15.5, ow, 8, f"Header matches (n={match})\nC {hm['C']} · F {hm['F']} · N {hm['N']}", size=sm - 0.5,
        weight="bold")
    box(ax, ox, 6.5, ow, 8, f"Random sample (n={sample})\nC {ns['C']} · F {ns['F']} · N {ns['N']}", size=sm - 0.5,
        weight="bold")
    box(ax, ox, 0, ow, 5.5, f"{flagged} flagged ambiguous:\ninvestigator, pending", size=sm - 1,
        edge=ACTOR["human"], status="inferred")
    arrow(ax, (ax_x + 17, 16), (ox, 19.5))
    arrow(ax, (ax_x + 17, 11), (ox, 10.5))
    arrow(ax, (ax_x + 17, 5), (ox, 2.75), status="inferred", color=ACTOR["human"])
    ax.text(100, -2.2, "C announces a correction · F follows one up · N neither", fontsize=sm - 1,
            color=MUTED, ha="right", va="center")


apply()
fig = new_figure("full", h=4.0)
ax = canvas(fig, 100, 63)
ax.set_ylim(-3.5, 63)
draw(ax, 7)
save(fig, os.path.join(HERE, "out"), "fig-corpus")

apply(slide=True)
fig = new_figure(slide=True)
ax = canvas(fig, 100, 63, rect=(0.04, 0.05, 0.92, 0.80))
ax.set_ylim(-3.5, 63)
fig.text(0.04, 0.93, "What was counted, sampled and coded", fontsize=24, weight="bold", va="center")
draw(ax, 12)
save(fig, os.path.join(HERE, "out"), "fig-corpus-slide", slide=True)
print("fig-corpus: ok")
