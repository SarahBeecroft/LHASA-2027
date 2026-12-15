"""Small box-and-arrow helpers on a data-coordinate canvas (seed by Claude).

    ax = canvas(fig, xmax=100, ymax=60)
    b = box(ax, x, y, w, h, "text", edge=ACTOR["claude"], status="observed")
    arrow(ax, (x0, y0), (x1, y1), status="observed")
"""
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
from lhasa_style import INK, MUTED, STATUS


def canvas(fig, xmax=100, ymax=60, rect=(0, 0, 1, 1)):
    ax = fig.add_axes(rect)
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.axis("off")
    return ax


def box(ax, x, y, w, h, text="", edge=INK, face="white", status="observed",
        size=None, weight="normal", lw=1.0, align="center", color=INK, pad=0.6, alpha=1.0):
    """Rounded box with lower-left corner (x, y). Status sets the line style."""
    ls = STATUS[status]["ls"]
    p = FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={pad}",
                       ec=edge, fc=face, lw=lw, ls=ls, alpha=alpha, zorder=2)
    ax.add_patch(p)
    if text:
        if align == "center":
            ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
                    fontsize=size, weight=weight, color=color, zorder=3, linespacing=1.25)
        else:
            ax.text(x + 1.0, y + h / 2, text, ha="left", va="center",
                    fontsize=size, weight=weight, color=color, zorder=3, linespacing=1.25)
    return (x, y, w, h)


def arrow(ax, p0, p1, status="observed", color=INK, lw=1.0, rad=0.0, head=8, text=None,
          size=None, tcolor=MUTED, toff=(0, 0)):
    ls = STATUS[status]["ls"]
    a = FancyArrowPatch(p0, p1, arrowstyle="-|>", mutation_scale=head, color=color,
                        lw=lw, ls=ls, connectionstyle=f"arc3,rad={rad}", zorder=1,
                        shrinkA=0, shrinkB=0)
    ax.add_patch(a)
    if text:
        mx, my = (p0[0] + p1[0]) / 2 + toff[0], (p0[1] + p1[1]) / 2 + toff[1]
        ax.text(mx, my, text, ha="center", va="center", fontsize=size, color=tcolor,
                zorder=3, bbox=dict(fc="white", ec="none", pad=0.5))
    return a
