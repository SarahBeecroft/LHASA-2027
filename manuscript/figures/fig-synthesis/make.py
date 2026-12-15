#!/usr/bin/env python3
"""Render fig-synthesis: observed vs. missing vs. proposed capabilities (Table 2 synthesis)."""

from __future__ import annotations

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "style"))

import matplotlib.patches as mpatches  # noqa: E402
from lhasa_style import (  # noqa: E402
    ACTOR,
    INK,
    LIGHT,
    MUTED,
    OI,
    apply,
    new_figure,
    save,
)


def _card(ax, x, y, w, h, *, edge, fill, ls="-", lw=1.0, radius=0.006):
    patch = mpatches.FancyBboxPatch(
        (x, y),
        w,
        h,
        boxstyle=f"round,pad=0,rounding_size={radius}",
        facecolor=fill,
        edgecolor=edge,
        linestyle=ls,
        linewidth=lw,
    )
    ax.add_patch(patch)


def _draw_items(ax, x, y_top, w, items, *, fs, line_h, pad_v, gap):
    styles = {
        "observed": ("#006B4E", "#EDF7F3", OI["green"], "-", 1.0),
        "limited": ("#9A4A00", "#FEF5E7", ACTOR["claude"], "--", 1.0),
        "missing": (MUTED, "#F4F5F7", OI["grey"], "--", 1.0),
        "proposed": (OI["blue"], "#F1F7FC", OI["blue"], ":", 1.15),
    }
    cy = y_top
    for glyph, kind, txt in items:
        fg, bg, edge, ls, lw = styles[kind]
        n = txt.count("\n") + 1
        ph = n * line_h + pad_v
        _card(ax, x, cy - ph, w, ph, edge=edge, fill=bg, ls=ls, lw=lw, radius=0.004)
        ax.text(
            x + 0.011,
            cy - ph / 2,
            glyph,
            ha="center",
            va="center",
            fontsize=fs,
            fontweight="bold",
            color=fg,
        )
        ax.text(
            x + 0.021,
            cy - ph / 2,
            txt,
            ha="left",
            va="center",
            fontsize=fs,
            color=INK,
            linespacing=1.14,
        )
        cy -= ph + gap


def build(*, slide: bool) -> None:
    apply(slide=slide)
    if slide:
        fig = new_figure(slide=True)
        fig.text(
            0.028,
            0.948,
            "What Agent Handoffs demonstrates — and what is missing or proposed",
            fontsize=20.0,
            fontweight="bold",
            va="center",
            color=INK,
        )
        fig.text(
            0.028,
            0.908,
            "Frozen 15.5-week record (614 commits, 44 issues, 779 comments) & Case E (71 events <= 11:10 UTC). "
            "Proposed items are NOT implemented.",
            fontsize=10.8,
            va="center",
            color=MUTED,
        )
        ax = fig.add_axes([0.025, 0.052, 0.95, 0.835])
        fs_leg, fs_col, fs_row, fs_item = 9.5, 11.4, 10.6, 8.85
        line_h, pad_v, item_gap = 0.0265, 0.013, 0.009
        fig.text(
            0.028,
            0.020,
            "Sources: Table 2 & Discussion (15.5-week retrospective corpus & Case E). Sensitivity [58–63] / [13–16] awaits 12 flagged items. "
            "Proposed extensions are design only.",
            fontsize=9.2,
            color=MUTED,
        )
    else:
        fig = new_figure("full", h=6.3)
        ax = fig.add_axes([0.0, 0.042, 1.0, 0.953])
        fs_leg, fs_col, fs_row, fs_item = 5.15, 6.4, 5.9, 4.95
        line_h, pad_v, item_gap = 0.0255, 0.012, 0.0085
        fig.text(
            0.004,
            0.010,
            "From Table 2 & Discussion (15.5-week corpus & Case E <= 11:10 UTC). "
            "Provisional counts reflect 12 flagged items. Proposed extensions are design requirements only.",
            fontsize=5.2,
            color=MUTED,
        )

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    leg = [
        ("✓", "Demonstrated (solid)", "#006B4E", "#EDF7F3", OI["green"], "-"),
        ("◐", "Prospective / Limited (amber dashed)", "#9A4A00", "#FEF5E7", ACTOR["claude"], "--"),
        ("✗", "Absent / Not observed (grey dashed)", MUTED, "#F4F5F7", OI["grey"], "--"),
        ("→", "Proposed — not implemented (dotted)", OI["blue"], "#F1F7FC", OI["blue"], ":"),
    ]
    lx = 0.004
    widths = [0.205, 0.275, 0.245, 0.250]
    for (g, lbl, fg, fill, edge, ls), w in zip(leg, widths):
        _card(ax, lx, 0.952, w, 0.042, edge=edge, fill=fill, ls=ls, lw=0.95, radius=0.005)
        ax.text(lx + 0.012, 0.973, g, ha="center", va="center", fontsize=fs_leg, fontweight="bold", color=fg)
        ax.text(lx + 0.022, 0.973, lbl, ha="left", va="center", fontsize=fs_leg, color=INK)
        lx += w + 0.006

    x_dom, w_dom = 0.004, 0.140
    w_col = 0.274
    cols = [
        (x_dom, w_dom, "Lifecycle\nDomain", ACTOR["git"], "#F2F3F5"),
        (0.152, w_col, "Observed in Record\n(Demonstrated / Prospective)", OI["green"], "#EDF7F3"),
        (0.434, w_col, "Missing or Limited Today\n(Absent / Record Gaps)", OI["grey"], "#F4F5F7"),
        (0.716, w_col, "Proposed Extensions\n(Not Implemented)", OI["blue"], "#F1F7FC"),
    ]
    hdr_top, hdr_h = 0.940, 0.064
    for cx, cw, ctitle, cedge, cfill in cols:
        _card(ax, cx, hdr_top - hdr_h, cw, hdr_h, edge=cedge, fill=cfill, lw=1.1, radius=0.006)
        ax.text(
            cx + cw / 2,
            hdr_top - hdr_h / 2,
            ctitle,
            ha="center",
            va="center",
            fontsize=fs_col,
            fontweight="bold",
            color=INK,
            linespacing=1.15,
        )

    rows = [
        {
            "domain": "Continuity &\nCross-HPC\nCoordination",
            "h": 0.228,
            "obs": [
                ("✓", "observed", "Durable project context\n(up to 70 d; 16/20 PROJECT.md)"),
                ("✓", "observed", "Cross-HPC branch + route handoff\n(Case A: 31 min; 26 cluster routes)"),
                ("◐", "limited", "Parallel self-allocation (once,\nprospective Case E from 1 brief)"),
            ],
            "mis": [
                ("✗", "missing", "Automatic pickup from issues\n(not observed: human relayed)"),
                ("✗", "missing", "Automatic job dispatch / tracking\n(explicitly not a feature)"),
            ],
            "pro": [
                ("→", "proposed", "Issue-to-session wake path\n(design only; not deployed here)"),
                ("→", "proposed", "Claims & blockers log on issue;\nescaping linter for bot mentions"),
            ],
        },
        {
            "domain": "Correction,\nReview &\nPolicy",
            "h": 0.228,
            "obs": [
                ("✓", "observed", "Visible in-thread corrections\n(62/79 [58–63]; 14/60 [13–16])"),
                ("✓", "observed", "Separate PR review: 47 findings;\n43 replies cite a commit to the flagged file"),
                ("✓", "observed", "Shared-agent policy edit (Case B,\nonce; compliance unmeasured)"),
            ],
            "mis": [
                ("✗", "missing", "Enforced consultation return\n(2/9 [Ask] lack recorded reply)"),
                ("◐", "limited", "Manual recovery: stale outputs,\n12-hour-stale state file, 11 >5 MB"),
            ],
            "pro": [
                ("→", "proposed", "CI checks: required PROJECT.md /\nmanifests, sizes & stale outputs"),
                ("→", "proposed", "Structured return verification\nbefore closing consultations"),
            ],
        },
        {
            "domain": "Identity,\nAuthority &\nProvenance",
            "h": 0.184,
            "obs": [
                ("✓", "observed", "Human gating of external actions\n(Case A: release, filing, licence)"),
                ("✓", "observed", "Git-pinned committed snapshots\n(exact hashes for code & bundles)"),
            ],
            "mis": [
                ("◐", "limited", "Machine-readable identity only for\nseparate bot (754/779 shared)"),
                ("◐", "limited", "Mutable issues & stale local files\n(script fixed without re-run)"),
            ],
            "pro": [
                ("→", "proposed", "Least-privilege machine IDs &\nbound actor/system metadata"),
                ("→", "proposed", "Content-hash inputs + generator\ncommit (PROV-O / RO-Crate)"),
            ],
        },
        {
            "domain": "Compute &\nEvaluation\nTraceability",
            "h": 0.184,
            "obs": [
                ("✓", "observed", "Local Slurm / PBS job submission\n(121 comments mention scheduler)"),
                ("◐", "limited", "Prospective self-study ledger\n(Case E: 20 base / 24 draft / 27 rev)"),
            ],
            "mis": [
                ("✗", "missing", "Scheduler-linked accounting (job IDs\nin prose; no resource totals)"),
                ("◐", "limited", "Low off-header agreement (κ\n0.21–0.51; AI ≠ human check)"),
            ],
            "pro": [
                ("→", "proposed", "Structured manifest job IDs +\nattached sacct / qstat summaries"),
                ("→", "proposed", "Structured post headers (actor,\nsystem, event type, commit)"),
            ],
        },
    ]

    cy = hdr_top - hdr_h - 0.011
    for row in rows:
        rh = row["h"]
        _card(ax, x_dom, cy - rh, 0.990, rh, edge=LIGHT, fill="white", lw=0.9, radius=0.006)
        _card(ax, x_dom + 0.004, cy - rh + 0.006, w_dom - 0.007, rh - 0.012, edge=ACTOR["git"], fill="#F2F3F5", lw=0.8, radius=0.005)
        ax.text(
            x_dom + 0.004 + (w_dom - 0.007) / 2,
            cy - rh / 2,
            row["domain"],
            ha="center",
            va="center",
            fontsize=fs_row,
            fontweight="bold",
            color=INK,
            linespacing=1.18,
        )
        for cx, key in [(0.152, "obs"), (0.434, "mis"), (0.716, "pro")]:
            _draw_items(
                ax,
                cx + 0.004,
                cy - 0.008,
                w_col - 0.008,
                row[key],
                fs=fs_item,
                line_h=line_h,
                pad_v=pad_v,
                gap=item_gap,
            )
        cy -= rh + 0.009

    stem = "fig-synthesis-slide" if slide else "fig-synthesis"
    save(fig, os.path.join(HERE, "out"), stem, slide=slide)


if __name__ == "__main__":
    build(slide=False)
    build(slide=True)
    print("fig-synthesis: ok")
