#!/usr/bin/env python3
"""fig-correction: correction-announcing comments and coder agreement (owner: Claude, #61).

Panels: A observed proportions with coding-sensitivity ranges and sampling CI;
B observed vs estimated totals (sampling uncertainty only); C binary-endpoint
Cohen's kappa by stratum. Companion: fig-triggers (trigger counts, n=62).
    python3 make.py
"""
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [os.path.join(HERE, "..", "style"), os.path.join(HERE, "..", "tools")]
from lhasa_style import ACTOR, INK, MUTED, LIGHT, OI, apply, new_figure, save  # noqa: E402
import evidence  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402

A = evidence.adjudicated_summary()
S = evidence.summary()
K = evidence.binary_agreement()

hC, hn = int(A[("header_match", "label", "C")][0]), int(A[("header_match", "label", "C")][1])
sC, sn = int(A[("nonmatch_sample", "label", "C")][0]), int(A[("nonmatch_sample", "label", "C")][1])
ci_lo = float(A[("nonmatch_sample", "proportion_C_exact95_lo", "")][0])
ci_hi = float(A[("nonmatch_sample", "proportion_C_exact95_hi", "")][0])
nonbot = int(S["comments_nonbot_on_issues"]) + int(S["comments_nonbot_on_prs"])
nonmatch = nonbot - hn

# Sensitivity ranges from the 12 flagged items (ADJUDICATION.md, flagged-item section).
adj_md = open(os.path.join(evidence.EV, "coding-kit", "ADJUDICATION.md")).read()
SENS_H = tuple(map(int, re.search(r"\*\*Header C count:\*\* (\d+) to (\d+)", adj_md).groups()))
SENS_S = tuple(map(int, re.search(r"\*\*Non-match sample C count:\*\* (\d+) to (\d+)", adj_md).groups()))
assert SENS_H == (58, 63) and SENS_S == (13, 16)

# Design-based estimate (as in METHODS.md / evaluation.md).
est_extra = sC / sn * nonmatch                     # 157.5
est_total = hC + est_extra                         # 219.5
tot_lo, tot_hi = hC + ci_lo * nonmatch, hC + ci_hi * nonmatch   # 152, 305
assert round(est_extra) == 158 and round(est_total) == 220 and round(tot_hi) == 305
share, share_lo, share_hi = hC / est_total, hC / tot_hi, hC / tot_lo   # .28 (.20-.41)

PAIRS = [("Claude-codex", "Claude Code–Codex", "o"),
         ("Claude-antigravity", "Claude Code–Antigravity", "s"),
         ("codex-antigravity", "Codex–Antigravity", "^")]
STRATA = [("all", "All 139"), ("match", f"Header\nmatches ({hn})"), ("nonmatch", f"Random\nsample ({sn})")]
kap = {(r["pair"], r["stratum"]): float(r["kappa"]) for r in K}
agree = {(r["pair"], r["stratum"]): (int(r["agree"]), int(r["n"])) for r in K}

EST = OI["sky"]
OBS = INK


def panel_a(ax, fs, ms):
    rows = [(1, f"Header matches\n(all {hn}: census)", hC, hn, SENS_H, None),
            (0, f"Random sample\n({sn} of {nonmatch} non-matches)", sC, sn, SENS_S, (ci_lo, ci_hi))]
    for y, lab, c, n, sens, ci in rows:
        if ci:
            ax.plot(ci, [y, y], color=INK, lw=1.0, solid_capstyle="butt")
            for x in ci:
                ax.plot([x, x], [y - 0.1, y + 0.1], color=INK, lw=1.0)
        ax.plot([sens[0] / n, sens[1] / n], [y, y], color=OI["orange"], lw=ms * 1.6, alpha=0.75,
                solid_capstyle="butt", zorder=2)
        ax.plot(c / n, y, "o", color=OBS, ms=ms, zorder=3)
        ax.text(c / n, y + 0.27, f"{c}/{n} ({c / n:.0%})", ha="center", fontsize=fs, weight="bold")
    ax.set_yticks([1, 0], [r[1] for r in rows])
    ax.set_ylim(-0.55, 2.0)
    ax.set_xlim(0, 1)
    ax.set_xticks([0, .25, .5, .75, 1], ["0", "25", "50", "75", "100%"])
    ax.set_xlabel("Coded C (announces a correction)")
    h = [Line2D([], [], color=OI["orange"], alpha=0.75, lw=ms * 1.6),
         Line2D([], [], color=INK, lw=1.0, marker="|", ms=ms * 1.2)]
    ax.legend(h, ["range if the 12 flagged items flip", "exact 95% CI (sampling only)"],
              loc="upper left", bbox_to_anchor=(0.1, 1.0), frameon=False, fontsize=fs - 1,
              handlelength=1.6, borderaxespad=0)


def panel_b(ax, fs):
    ax.barh(0, hC, color=OBS, height=0.55)
    ax.barh(0, est_extra, left=hC, color="white", ec=EST, hatch="///", lw=1.0, height=0.55)
    ax.plot([tot_lo, tot_hi], [0, 0], color=INK, lw=1.0)
    for x in (tot_lo, tot_hi):
        ax.plot([x, x], [-0.12, 0.12], color=INK, lw=1.0)
    ax.text(hC / 2, 0, f"{hC}", ha="center", va="center", color="white", fontsize=fs, weight="bold")
    ax.text(hC / 2, -0.55, "observed\n(header)", ha="center", va="top", fontsize=fs - 1)
    ax.text(hC + est_extra / 2, -0.55, f"≈{est_extra:.0f} estimated\n(non-matches)", ha="center",
            va="top", fontsize=fs - 1, color=INK)
    ax.text(tot_hi + 12, -0.4, f"≈{est_total:.0f} in total (≈{round(tot_lo, -1):.0f}–{tot_hi:.0f}); \nheader matches "
            f"≈{share:.0%} ({share_lo:.0%}–{share_hi:.0%}) of it.\nSampling uncertainty only; assumes accurate "
            "labels;\nnot a validation of classifier recall.", fontsize=fs - 1, va="center", color=INK)
    ax.set_ylim(-1.35, 0.55)
    ax.set_xlim(0, nonbot)
    ax.set_xticks([0, 100, 200, 300, 400, 500, 600, 700, nonbot])
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlabel(f"Correction-announcing comments among the {nonbot} shared-account comments")


def panel_c(ax, fs, ms):
    ys = {s: len(STRATA) - 1 - i for i, (s, _) in enumerate(STRATA)}
    off = {p: (1 - i) * 0.2 for i, (p, _, _) in enumerate(PAIRS)}
    for p, lab, m in PAIRS:
        for s, _ in STRATA:
            ax.plot(kap[(p, s)], ys[s] + off[p], m, color=INK, mfc="white" if m != "o" else INK,
                    ms=ms, mew=1.0, label=lab if s == "all" else None, zorder=3)
    for s, _ in STRATA:
        lo = min(kap[(p, s)] for p, _, _ in PAIRS)
        hi = max(kap[(p, s)] for p, _, _ in PAIRS)
        ax.plot([lo, hi], [ys[s], ys[s]], color=LIGHT, lw=ms * 1.4, zorder=1, solid_capstyle="round")
        ax.text(1.03, ys[s], f"{lo:.2f}–{hi:.2f}", va="center", fontsize=fs - 1, color=MUTED)
    ax.set_yticks([ys[s] for s, _ in STRATA], [l for _, l in STRATA])
    ax.set_xlim(0, 1)
    ax.set_ylim(-1.9, 2.5)
    ax.set_xlabel("Cohen's κ, C vs not-C (AI coders)")
    ax.legend(loc="lower right", frameon=False, fontsize=fs - 1, handletextpad=0.3,
              borderaxespad=0.1, labelspacing=0.3)


def figure(slide):
    fs = apply(slide=slide)
    if slide:
        fig = new_figure(slide=True)
        fig.text(0.04, 0.93, "Corrections are visible, and mostly unflagged", fontsize=24, weight="bold",
                 va="center")
        gs = fig.add_gridspec(2, 2, left=0.2, right=0.9, top=0.80, bottom=0.12, wspace=0.55,
                              hspace=0.75, height_ratios=[1.6, 0.8])
    else:
        fig = new_figure("full", h=3.6)
        gs = fig.add_gridspec(2, 2, left=0.17, right=0.93, top=0.93, bottom=0.12, wspace=0.55,
                              hspace=0.8, height_ratios=[1.6, 0.8])
    a, c = fig.add_subplot(gs[0, 0]), fig.add_subplot(gs[0, 1])
    b = fig.add_subplot(gs[1, :])
    ms = 10 if slide else 5
    panel_a(a, fs, ms)
    panel_b(b, fs)
    panel_c(c, fs, ms)
    for ax, t in ((a, "A  Observed, by stratum"), (c, "B  Coder agreement"),
                  (b, "C  Estimated total (sampling uncertainty only)")):
        ax.set_title(t, loc="left", weight="bold", fontsize=fs + 1, pad=6, x=-0.25 if ax is not b else -0.0)
    return fig


save(figure(False), os.path.join(HERE, "out"), "fig-correction")
save(figure(True), os.path.join(HERE, "out"), "fig-correction-slide", slide=True)

# ---- companion: triggers of the 62 header-match corrections (no extrapolation)
TRIG = [("self", "Posting agent's own check", INK, None),
        ("human_or_external_ai_unattributable", "Shared account: human or\nexternal AI, unattributable", OI["grey"], "///"),
        ("automated_pr_review", "Automated PR review", ACTOR["reviewer_bot"], None),
        ("external_ai_review", "External AI, identified in text", ACTOR["external_ai"], None),
        ("human_explicit", "Explicitly named human", ACTOR["human"], None),
        ("other_agent", "Another agent (same system)", INK, "...")]
counts = [int(A[("header_match", "trigger", k)][0]) for k, *_ in TRIG]
assert counts == [31, 13, 9, 4, 4, 1] and sum(counts) == hC


def triggers(slide):
    fs = apply(slide=slide)
    fig = new_figure(slide=True) if slide else new_figure("column", h=2.0)
    if slide:
        fig.text(0.04, 0.93, f"What prompted the {hC} header-match corrections", fontsize=24, weight="bold", va="center")
        ax = fig.add_axes((0.36, 0.14, 0.56, 0.68))
    else:
        ax = fig.add_axes((0.47, 0.24, 0.5, 0.72))
    ys = list(range(len(TRIG)))[::-1]
    for y, (k, lab, col, hatch), n in zip(ys, TRIG, counts):
        ax.barh(y, n, color="white" if hatch else col, ec=col, hatch=hatch, lw=1.0, height=0.62)
        ax.text(n + 0.6, y, str(n), va="center", fontsize=fs)
    ax.set_yticks(ys, [t[1] for t in TRIG])
    ax.set_xlim(0, 36)
    ax.set_xlabel(f"Header-match corrections (n={hC}), trigger as coded;\nheader stratum only, not extrapolated")
    return fig


save(triggers(False), os.path.join(HERE, "out"), "fig-triggers")
save(triggers(True), os.path.join(HERE, "out"), "fig-triggers-slide", slide=True)
print(f"fig-correction: ok (est {est_extra:.1f}/{est_total:.1f}, {tot_lo:.1f}-{tot_hi:.1f}, share {share:.3f} {share_lo:.3f}-{share_hi:.3f})")
