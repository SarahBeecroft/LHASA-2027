#!/usr/bin/env python3
"""Render fig-positioning: slide-only related-work scope comparison (not a ranking)."""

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


def build(*, slide: bool) -> None:
    apply(slide=slide)
    if slide:
        fig = new_figure(slide=True)
        fig.text(
            0.03,
            0.945,
            "Positioning Agent Handoffs: workflow systems & federated middleware",
            fontsize=18.5,
            fontweight="bold",
            va="center",
            color=INK,
        )
        fig.text(
            0.03,
            0.903,
            "Slide-only architectural scope comparison from Section Related Work (functional boundaries, NOT a feature-completeness ranking).",
            fontsize=11.0,
            va="center",
            color=MUTED,
        )
        ax = fig.add_axes([0.025, 0.055, 0.95, 0.825])
        fs_hdr, fs_dim, fs_cell = 11.2, 10.6, 9.8
        fig.text(
            0.03,
            0.022,
            "Sources: Related Work and verified primary bibliography. "
            "Agent Handoffs complements SLURM/WMSs above execution pipelines.",
            fontsize=9.6,
            color=MUTED,
        )
    else:
        fig = new_figure("full", h=4.1)
        ax = fig.add_axes([0.0, 0.055, 1.0, 0.94])
        fs_hdr, fs_dim, fs_cell = 6.7, 6.3, 5.8
        fig.text(
            0.005,
            0.012,
            "Scope comparison from Related Work. Slide-only conceptual graphic, not a ranking.",
            fontsize=5.5,
            color=MUTED,
        )

    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    cols = [
        (0.005, 0.165, "Scope\nDimension", ACTOR["git"], "#F2F3F5", 1.0),
        (0.178, 0.197, "Routine Git / GitHub\n(Ram 2013;\nPerez-Riverol 2016)", MUTED, "#F7F8FA", 1.0),
        (0.383, 0.197, "Workflow Systems\n(Pegasus, Nextflow,\nSnakemake, Parsl, CWL)", OI["green"], "#EDF7F3", 1.0),
        (0.588, 0.197, "Federated Middleware\n(Academy;\nKamatar et al. 2026)", ACTOR["external_ai"], "#F9EEF4", 1.0),
        (0.793, 0.202, "Agent Handoffs\n(This Work;\nCoordination Layer)", OI["blue"], "#EAF3FA", 1.8),
    ]

    hdr_top, hdr_h = 0.99, 0.115
    for cx, cw, label, edge, fill, lw in cols:
        _card(ax, cx, hdr_top - hdr_h, cw, hdr_h, edge=edge, fill=fill, lw=lw, radius=0.006)
        ax.text(
            cx + cw / 2,
            hdr_top - hdr_h / 2,
            label,
            ha="center",
            va="center",
            fontsize=fs_hdr,
            fontweight="bold",
            color=INK,
            linespacing=1.18,
        )

    rows = [
        (
            "Primary Problem\nAddressed",
            "Versioned code/text history\nand collaborative software\nissue/PR tracking",
            "Automating well-defined,\nrepeatable task graphs\nacross distributed compute",
            "Stateful programmatic agent\ncoordination across federated\nHPC, labs & data stores",
            "Cross-session & cross-HPC\nscientific deliberation and\ndecision continuity",
        ),
        (
            "Runtime &\nMiddleware",
            "Git repository + hosted\nissue/PR web service",
            "WMS engine + declarative\nworkflow spec + container /\ncluster executor",
            "Dedicated distributed\nmiddleware & stateful\nasynchronous runtime fabric",
            "Zero extra middleware:\nordinary Git branches +\nGitHub issues/PRs",
        ),
        (
            "HPC Execution &\nSchedulers",
            "No native scheduler\nawareness; manual or CI\ntriggered outside issues",
            "Submits & tracks DAG tasks\ndirectly via SLURM / PBS /\ncloud executors",
            "Dispatches & coordinates\nautonomous agent actions\nacross federated endpoints",
            "Sits above SLURM / PBS:\nlocal CLI agents execute in\nsite-authorised workspaces",
        ),
        (
            "Trust & Collaborator\nBoundary",
            "Shared repository access\nacross project contributors",
            "Portable workflow specs &\nconfigured site execution\ncredentials",
            "Authenticated middleware\nendpoints exchanging\nprogrammatic messages",
            "External AI has no shell, FS\nor queue access; investigator\nrelays prompts & gates scope",
        ),
        (
            "Artefact Roles &\nProvenance",
            "Generic repo tree + PR\nhistory; no fixed handoff\nstructure",
            "Pipeline specs + run logs;\nWorkflow Run RO-Crate\narchival provenance",
            "Runtime agent state &\nfederated workflow\nprovenance records",
            "PROJECT.md / shared/ /\nhandoffs/ + off-repo data;\nmutable issues & manual links",
        ),
    ]

    row_h = 0.156
    gap = 0.015
    cy = hdr_top - hdr_h - 0.018
    for dim, c_git, c_wms, c_acad, c_ah in rows:
        vals = [dim, c_git, c_wms, c_acad, c_ah]
        for idx, ((cx, cw, _, edge, _, _), txt) in enumerate(zip(cols, vals)):
            if idx == 0:
                fill, border, fw, fs, lw = "#F2F3F5", ACTOR["git"], "bold", fs_dim, 0.9
            elif idx == 4:
                fill, border, fw, fs, lw = "#EAF3FA", OI["blue"], "normal", fs_cell, 1.4
            else:
                fill, border, fw, fs, lw = "white", LIGHT, "normal", fs_cell, 0.9
            _card(ax, cx, cy - row_h, cw, row_h, edge=border, fill=fill, lw=lw, radius=0.005)
            ax.text(
                cx + cw / 2,
                cy - row_h / 2,
                txt,
                ha="center",
                va="center",
                fontsize=fs,
                fontweight=fw,
                color=INK,
                linespacing=1.20,
            )
        cy -= row_h + gap

    stem = "fig-positioning-slide" if slide else "fig-positioning"
    save(fig, os.path.join(HERE, "out"), stem, slide=slide)


if __name__ == "__main__":
    build(slide=False)
    build(slide=True)
    print("fig-positioning: ok")
