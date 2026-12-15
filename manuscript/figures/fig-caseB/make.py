#!/usr/bin/env python3
"""fig-caseB: a persistent error converted into durable policy (owner: Claude, #61).

Abstract level only (Rob's Case B clearance): no project, sequence, control,
partner names or scores. Day offsets are from the first report (day 0) and
match the record (evidence/CASES.md, register C-B1, C-B2): retraction after
18 min; script fixed day 1; caught day 25; tool merged and shared policy
merged day 28. No clock times are shown.
    python3 make.py
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "style"), os.path.join(HERE, "..", "tools")]
from lhasa_style import ACTOR, INK, MUTED, LIGHT, OI, apply, new_figure, save  # noqa: E402
from diagram import canvas, box, arrow  # noqa: E402
from matplotlib.patches import Rectangle  # noqa: E402

# Day offsets (UTC dates from CASES.md): 10-07 = day 0.
DAYS = {"report": 0, "fix": 1, "caught": 25, "merge": 28}
assert DAYS["caught"] - DAYS["report"] == 25 and DAYS["merge"] - DAYS["caught"] == 3


LANES = {"agent": 41, "record": 25.5, "review": 10}
# Ordinal columns (not to scale): (x0, width, axis label)
COLS = [(8.5, 25, "day 0"), (36, 14, "day 1"), (53, 14.5, "day 25"), (70, 14.5, "days 25–28"),
        (86.5, 13.5, "day 28")]


def draw(ax, fs, slide=False):
    s = fs - 1
    for y, lab in ((LANES["agent"], "Executing\nagent"), (LANES["record"], "Durable\nrecord"),
                   (LANES["review"], "Reviewers")):
        ax.add_patch(Rectangle((0, y - 6.5), 100, 13, fc="#f4f4f4", ec="none", zorder=0))
        ax.text(0.8, y, lab, va="center", ha="left", fontsize=s, weight="bold", color=MUTED)
    h = 9.5
    A, R, V = LANES["agent"] - h / 2, LANES["record"] - h / 2, LANES["review"] - h / 2
    # day 0
    box(ax, 8.5, A, 11.5, h, "Reports a\nfailed method\ncontrol", size=s)
    box(ax, 22.5, A, 11, h, "Retracts it:\ninput was\nmislabelled", size=s, weight="bold")
    arrow(ax, (20, LANES["agent"]), (22.5, LANES["agent"]))
    ax.text(21.25, A + h + 1.3, "18 min", ha="center", fontsize=s - 0.5, weight="bold")
    # day 1
    box(ax, 36, A, 14, h, "Fixes the script;\nderived files not\nregenerated", size=s)
    ax.add_patch(Rectangle((40, LANES["record"] - 2.2), 13.5, 4.4, fc="white", ec=MUTED, hatch="////",
                           lw=0.8, zorder=1))
    ax.text(40, LANES["record"] - 4.0, "stale files keep the\nright-looking label", fontsize=s - 0.5,
            va="top", ha="left")
    arrow(ax, (43, A), (43, LANES["record"] + 2.2), color=MUTED)
    # day 25
    box(ax, 53, A, 14.5, h, "Error: re-cites\nthe retracted value\nfrom a stale row", size=s, lw=2.0)
    arrow(ax, (53.5, LANES["record"]), (56, A), color=MUTED)
    box(ax, 53, V, 14.5, h, "Reviewer reading\nthe thread flags\nthe contradiction", size=s,
        edge=ACTOR["reviewer_bot"], status="inferred", lw=1.4)
    arrow(ax, (62, A), (62, V + h), lw=1.2)
    # days 25-28
    box(ax, 70, A, 14.5, h, "① Corrects the\nvalue in the\nthread", size=s, weight="bold")
    arrow(ax, (67.5, V + h / 2), (70, A + h / 2))
    box(ax, 70, R, 14.5, h, "② Project rule\n+ content-hash\ntool", size=s, weight="bold")
    arrow(ax, (77.25, A), (77.25, R + h))
    box(ax, 70, V, 14.5, h, "Automated review:\n2 tool defects,\nfixed before merge", size=s,
        edge=ACTOR["reviewer_bot"], lw=1.4)
    arrow(ax, (77.25, V + h), (77.25, R))
    # day 28
    box(ax, 86.5, R, 13.5, h, "③ Shared policy\nfor every CLI\nagent", size=s, weight="bold",
        edge=ACTOR["human"], lw=1.6)
    ax.text(93.25, R - 1.2, "human-approved edit", ha="center", va="top", fontsize=s - 0.5,
            color=ACTOR["human"])
    arrow(ax, (84.5, LANES["record"]), (86.5, LANES["record"]))
    # ordinal time axis
    y0 = 0.5
    for x0, w, lab in COLS:
        ax.plot([x0, x0 + w], [y0, y0], color=INK, lw=0.8)
        ax.text(x0 + w / 2, y0 - 1.3, lab, ha="center", va="top", fontsize=s)
    ax.text(51.5, y0 - 1.3, "//", ha="center", va="top", fontsize=s, color=MUTED)
    ax.text(100, -6.3, "Columns are ordered, not to scale. Dashed outline: reviewer's identity is not "
            "machine-readable (shared account).\nLater compliance with the rule was not measured.",
            ha="right", va="top", fontsize=s - 1, color=MUTED)


apply()
fig = new_figure("full", h=3.3)
ax = canvas(fig, 100, 49)
ax.set_xlim(0, 100.8)
ax.set_ylim(-11, 48.5)
draw(ax, 7)
save(fig, os.path.join(HERE, "out"), "fig-caseB")

apply(slide=True)
fig = new_figure(slide=True)
fig.text(0.04, 0.93, "A persistent error became durable policy", fontsize=24, weight="bold", va="center")
ax = canvas(fig, 100, 49, rect=(0.03, 0.06, 0.94, 0.78))
ax.set_xlim(0, 100.8)
ax.set_ylim(-11, 48.5)
draw(ax, 12.5, slide=True)
save(fig, os.path.join(HERE, "out"), "fig-caseB-slide", slide=True)
print("fig-caseB: ok")
