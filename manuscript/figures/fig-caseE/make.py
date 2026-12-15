#!/usr/bin/env python3
"""fig-caseE: preparing this paper (Case E), from the locked ledger (owner: Claude, #61).

Swimlane of every ledger event up to the cutoff (PROTOCOL.md amendment 2),
shaded by window, with window counts read from ledger_metrics.tsv and
re-counted from ledger.tsv. Post-cutoff events (E072-E078) are not drawn.
Companion fig-activation: the missing activation mechanism (slide/compact).
    python3 make.py
"""
import os
import sys
from datetime import datetime, timezone

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "style"), os.path.join(HERE, "..", "tools")]
from lhasa_style import ACTOR, LABEL, INK, MUTED, LIGHT, OI, apply, new_figure, save  # noqa: E402
from diagram import canvas, box, arrow  # noqa: E402
import evidence  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

L = evidence.ledger()
M = evidence.ledger_metrics()


def T(s):
    return datetime.strptime(s[:19], "%Y-%m-%dT%H:%M:%S").replace(tzinfo=timezone.utc)


CUT = T(M[("cutoff_utc", "all")])
D_END = T(M[("M0_window_end", "prospective:drafting")])
R_START = T(M[("M0_window_start", "prospective:review_revision")])
B_START = T(M[("M0_window_start", "retrospective_baseline")])
D_START = T(M[("M0_window_start", "prospective:drafting")])
N = {w: int(M[("M0_events", ph)]) for w, ph in (("base", "retrospective_baseline"),
                                                ("draft", "prospective:drafting"),
                                                ("rev", "prospective:review_revision"))}
ev = [r for r in L if T(r["time_utc"]) <= CUT]


def window(r):
    if r["phase"] == "retrospective_baseline":
        return "base"
    return "draft" if T(r["time_utc"]) <= D_END else "rev"


cnt = {w: sum(window(r) == w for r in ev) for w in N}
assert cnt == N == {"base": 20, "draft": 24, "rev": 27}, (cnt, N)

LANES = [("human", "Investigator", ACTOR["human"]),
         ("unknown", "Shared account,\nauthor unknown", OI["grey"]),
         ("claude", "Claude Code\n(evidence, integration)", ACTOR["claude"]),
         ("codex", "Codex\n(architecture)", ACTOR["codex"]),
         ("antigravity", "Antigravity\n(related work)", ACTOR["antigravity"]),
         ("bot", "Automated\nreviewer", ACTOR["reviewer_bot"])]
LY = {k: len(LANES) - 1 - i for i, (k, _, _) in enumerate(LANES)}
ACT = {"Rob": "human", "unknown": "unknown", "Claude": "claude", "Codex": "codex",
       "Antigravity": "antigravity", "Codex review bot": "bot"}
KIND = {  # event_type -> (group, marker)
    "human_decision": ("decision", "D"), "human_instruction": ("decision", "D"),
    "human_intervention": ("decision", "D"), "direction_change": ("decision", "D"),
    "project_created": ("decision", "D"), "issue_opened": ("decision", "D"),
    "task_claim": ("claim", ">"), "acknowledgement": ("claim", ">"),
    "output_commit": ("commit", "o"), "integration": ("commit", "o"), "freeze": ("commit", "o"),
    "deliverable_report": ("report", "s"), "review": ("report", "s"), "cross_agent_use": ("report", "s"),
    "correction": ("problem", "X"), "blocker": ("problem", "X"), "unintended_side_effect": ("problem", "X"),
}
GROUPS = [("decision", "D", "human decision, instruction or relay; issue opened"),
          ("claim", ">", "task claim or acknowledgement"),
          ("commit", "o", "output commit, integration or freeze"),
          ("report", "s", "report, review or cross-agent use"),
          ("problem", "X", "correction, blocker or side effect")]

# Broken time axis: 03:50-09:05 linear, 09:05-11:05 compressed out.
BRK0, BRK1 = T("2026-12-14T09:05:00"), T("2026-12-14T11:00:00")
T0 = T("2026-12-14T03:50:00")


def X(t):
    h = (min(t, BRK0) - T0).total_seconds() / 3600
    if t > BRK1:
        h += 0.3 + (t - BRK1).total_seconds() / 3600
    elif t > BRK0:
        h += 0.3
    return h


# Callouts: (event id, number, short text)
CALL = [("E004", 1, "Same brief pasted into three sessions (time approximate)"),
        ("E012", 2, "Three work packages claimed within 8 min, one branch each"),
        ("E021", 3, "Markdown pivot; all three agents adapted within 10 min"),
        ("E045", 4, "Pinned cross-review and blind three-way coding requested"),
        ("E054", 5, "Blind coding locked by both reviewers before seeing other labels"),
        ("E065", 6, "Agents idle after issue briefs: investigator relays prompts (observed)"),
        ("E067", 7, "Second relay inferred from a resumed revision (not observed)"),
        ("E068", 8, "Dispatcher proposal opened (#62): design response, not used here"),
        ("E071", 9, "Cutoff decision; later integration and reviews not counted")]


def draw_timeline(fig, rect, fs, slide):
    ax = fig.add_axes(rect)
    xmax = X(CUT) + 0.12
    # windows
    for (a, b, lab, n, fc) in ((B_START, D_START, "Reconstructed\nbaseline", N["base"], "#ececec"),
                               (D_START, R_START, "Drafting", N["draft"], "#f6f6f6"),
                               (R_START, CUT, "Review and revision", N["rev"], "#fbfbfb")):
        ax.axvspan(X(a), X(b), color=fc, zorder=0, lw=0)
        ax.text((X(a) + X(b)) / 2, len(LANES) - 0.25, f"{lab}\n{n} events", ha="center", va="bottom",
                fontsize=fs - 1, weight="bold", color=INK)
    ax.axvline(X(CUT), color=INK, lw=1.0, ls="--")
    ax.text(X(CUT) - 0.04, LY["bot"], "ledger\ncutoff", ha="right", va="center", fontsize=fs - 1)
    for k, lab, col in LANES:
        ax.axhline(LY[k], color=LIGHT, lw=0.6, zorder=1)
    for r in ev:
        lane = ACT[r["actor"]]
        grp, mk = KIND[r["event_type"]]
        col = dict((k, c) for k, _, c in LANES)[lane]
        t = T(r["time_utc"])
        exact = r["time_precision"].startswith("exact")
        inferred = "INFERRED" in r["notes"]
        if r["event_id"] == "E067":   # bounded 07:52:19-08:55:00
            ax.plot([X(T("2026-12-14T07:52:19")), X(T("2026-12-14T08:55:00"))], [LY[lane]] * 2,
                    color=col, lw=1.0, ls="--", zorder=2)
        ax.plot(X(t), LY[lane], mk, ms=(9 if slide else 4.6), mec=col, mew=1.0,
                mfc=("white" if (not exact or inferred) else col), zorder=3,
                ls="none")
    for eid, n, _ in CALL:
        r = next(x for x in ev if x["event_id"] == eid)
        lane = ACT[r["actor"]]
        ax.annotate(str(n), (X(T(r["time_utc"])), LY[lane]), xytext=(0, 9 if not slide else 16),
                    textcoords="offset points", ha="center", va="center", fontsize=fs - 1, weight="bold",
                    bbox=dict(boxstyle="circle,pad=0.18", fc="white", ec=INK, lw=0.6), zorder=4)
    ax.set_yticks([LY[k] for k, _, _ in LANES], [l for _, l, _ in LANES], linespacing=0.95, fontsize=fs - (1 if slide else 0))
    for tl, (_, _, c) in zip(ax.get_yticklabels(), LANES):
        tl.set_color(INK)
    ticks = ["04:00", "05:00", "06:00", "07:00", "08:00", "09:00", "11:10"]
    ax.set_xticks([X(T(f"2026-12-14T{h}:00")) if h != "11:10" else X(CUT) for h in ticks], ticks)
    ax.set_xlim(X(B_START) - 0.1, xmax)
    ax.set_ylim(-0.7, len(LANES) + 1.0)
    ax.set_xlabel("Time (UTC, 14 December 2026); axis broken 09:05–11:00", fontsize=fs - 1)
    xb = X(BRK0) + 0.15
    ax.text(xb, -0.7, "//", ha="center", va="center", fontsize=fs, clip_on=False,
            bbox=dict(fc="white", ec="none", pad=0.5))
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    return ax


def legend_block(fig, rect, fs, slide):
    ax = fig.add_axes(rect)
    ax.axis("off")
    h = [Line2D([], [], marker=m, ls="none", mfc=INK, mec=INK, ms=(9 if slide else 4.6)) for _, m, _ in GROUPS]
    h.append(Line2D([], [], marker="o", ls="none", mfc="white", mec=INK, ms=(9 if slide else 4.6)))
    labs = [g[2] for g in GROUPS] + ["hollow: inexact time or inferred event"]
    ax.legend(h, labs, loc="upper left", frameon=False, fontsize=fs - 1, ncol=1, handletextpad=0.3,
              borderaxespad=0, labelspacing=0.35)
    return ax


def callouts(fig, rect, fs):
    ax = fig.add_axes(rect)
    ax.axis("off")
    y = 1.0
    for _, n, txt in CALL:
        ax.text(0, y, f"{n}", fontsize=fs - 1, weight="bold", va="top",
                bbox=dict(boxstyle="circle,pad=0.18", fc="white", ec=INK, lw=0.6))
        ax.text(0.05, y, txt, fontsize=fs - 1, va="top")
        y -= 1.0 / len(CALL)


apply()
fs = 7
fig = new_figure("full", h=4.3)
draw_timeline(fig, (0.17, 0.42, 0.81, 0.52), fs, False)
callouts(fig, (0.02, 0.0, 0.58, 0.29), fs)
legend_block(fig, (0.62, 0.0, 0.37, 0.29), fs, False)
save(fig, os.path.join(HERE, "out"), "fig-caseE")

fs = apply(slide=True)
fig = new_figure(slide=True)
fig.text(0.04, 0.93, "Case E: three agents, one human, no automatic activation", fontsize=24,
         weight="bold", va="center")
draw_timeline(fig, (0.20, 0.395, 0.77, 0.44), 13, True)
callouts(fig, (0.04, 0.02, 0.6, 0.27), 13)
legend_block(fig, (0.615, 0.02, 0.365, 0.27), 13, True)
save(fig, os.path.join(HERE, "out"), "fig-caseE-slide", slide=True)

# ---------------- companion: the missing activation mechanism ---------------
relays_obs = sum(1 for r in ev if r["event_type"] == "human_intervention" and r["event_id"] == "E065")
relays_inf = sum(1 for r in ev if r["event_type"] == "human_intervention" and "INFERRED" in r["notes"])
assert (relays_obs, relays_inf) == (1, 1)


def activation(ax, fs):
    s = fs - 1
    box(ax, 12, 40, 52, 11, "Proposed: a dispatcher that starts agents from issue\nevents (#62). "
        "Not used or evaluated in this case", size=s, edge=OI["blue"], status="proposed", color=OI["blue"])
    arrow(ax, (30, 40), (30, 30.5), status="proposed", color=OI["blue"])
    box(ax, 0, 20, 20, 12, "Integrator posts\nrevision briefs\non the issue", size=s, edge=ACTOR["claude"], lw=1.5)
    box(ax, 40, 20, 22, 12, "Other agents'\nsessions stay idle", size=s, edge=MUTED, status="missing")
    arrow(ax, (20, 28), (40, 28), status="missing", color=MUTED)
    ax.text(30, 26.5, "no automatic\nactivation", ha="center", va="top", fontsize=s, color=MUTED, weight="bold")
    box(ax, 18, 0, 26, 12, f"Investigator relays\nprompts by hand\n({relays_obs} observed, {relays_inf} inferred)",
        size=s, edge=ACTOR["human"], lw=1.5)
    arrow(ax, (8, 20), (18, 6), color=ACTOR["human"], text="paste-ready\nprompts", size=s - 1, toff=(-6, -1),
          tcolor=ACTOR["human"])
    arrow(ax, (44, 6), (80, 22), color=ACTOR["human"])
    box(ax, 80, 20, 20, 12, "Codex and\nAntigravity resume\nassigned work", size=s)


apply()
fig = new_figure("full", h=2.4)
ax = canvas(fig, 100, 52)
ax.set_ylim(-1, 52)
activation(ax, 7.5)
save(fig, os.path.join(HERE, "out"), "fig-activation")
apply(slide=True)
fig = new_figure(slide=True)
fig.text(0.04, 0.93, "The missing piece: nothing starts the next agent", fontsize=24, weight="bold", va="center")
ax = canvas(fig, 100, 52, rect=(0.05, 0.12, 0.9, 0.7))
ax.set_ylim(-1, 52)
activation(ax, 15)
fig.text(0.05, 0.05, "Case E, review-and-revision window. Observed in the ledger except where marked "
         "inferred; the dispatcher is a proposal outside the case.", fontsize=12, color=MUTED)
save(fig, os.path.join(HERE, "out"), "fig-activation-slide", slide=True)
print("fig-caseE: ok", cnt)
