"""Render editable SVGs and their PDF, PNG and gallery derivatives."""
from html import escape
from pathlib import Path
from io import BytesIO

import cairosvg
from PIL import Image
from pypdf import PdfReader, PdfWriter

# Actor accents follow style/lhasa_style.py at 5e7bfa5. Text stays dark
# over light tints, and actor colours are reinforced by direct labels.
INK, MUTED, RULE = "#222222", "#555555", "#B8BEC3"
SETONIX, GADI = "#56B4E9", "#B8A600"
HUMAN, EXTERNAL = "#D55E00", "#CC79A7"
GIT, BOT = "#555555", "#999999"
BLUE_BG, GADI_BG = "#E6F4FB", "#F7F4DB"
GOLD_BG, PURPLE_BG = "#FCEDE6", "#F9ECF3"
GRAY_BG = "#F0F2F3"


class Diagram:
    def __init__(self, slide):
        self.slide = slide
        self.elements = []

    def rect(self, x, y, w, h, fill, stroke="none", radius=10):
        self.elements.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{radius}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
        )

    def text(self, x, y, label, size=25, color=INK, bold=False, center=False):
        if not self.slide:
            size = round(size * 0.72, 1)
        weight = 700 if bold else 400
        anchor = "middle" if center else "start"
        self.elements.append(
            f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'font-weight="{weight}" text-anchor="{anchor}">{escape(label)}</text>'
        )

    def heading(self, label, size):
        if self.slide:
            self.text(20, 39, label, size, bold=True)

    def path(self, points, color=MUTED, arrow=False, dotted=False):
        marker = ' marker-end="url(#arrow)"' if arrow else ""
        dash = ' stroke-dasharray="2 6"' if dotted else ""
        coordinates = " ".join(f"{x},{y}" for x, y in points)
        self.elements.append(
            f'<polyline points="{coordinates}" fill="none" stroke="{color}" '
            f'stroke-width="3" stroke-linejoin="round"{marker}{dash}/>'
        )

    def card(self, x, y, w, h, title, lines, fill, accent=GIT):
        self.rect(x, y, w, h, fill)
        self.rect(x, y + 10, 5, h - 20, accent, radius=2)
        self.text(x + 16, y + 30, title, 25, bold=True)
        for index, line in enumerate(lines):
            self.text(x + 16, y + 61 + 27 * index, line, 23)

    def svg(self, title, alt, height, slide):
        width, canvas_h = (1200, 675) if slide else (1000, height - 50)
        offset = f"translate(100,{(675-height)/2})" if slide else "translate(0,-50)"
        return (
            f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{canvas_h}" '
            f'viewBox="0 0 {width} {canvas_h}" role="img" aria-labelledby="title desc">'
            f'<title id="title">{escape(title)}</title><desc id="desc">{escape(alt)}</desc>'
            '<defs><marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" '
            'markerWidth="5" markerHeight="5" orient="auto">'
            f'<path d="M 0 0 L 10 5 L 0 10 z" fill="{MUTED}"/></marker></defs>'
            f'<rect width="{width}" height="{canvas_h}" fill="white"/>'
            f'<g transform="{offset}" font-family="DejaVu Sans, sans-serif">'
            + "\n".join(self.elements) + "</g></svg>\n"
        )


def render(directory, slug, title, alt, height, make_diagram):
    """Write editable SVG, PDF at figure width, and PNG at print or slide size."""
    out = Path(directory).resolve().parent  # renders live flat in manuscript/figures/
    for variant in ("paper", "slide"):
        slide = variant == "slide"
        name = slug + ("-slide" if slide else "")
        stem = out / name
        svg = make_diagram(slide).svg(title, alt, height, slide).encode()
        stem.with_suffix(".svg").write_bytes(svg)
        scale = 13.333 * 96 / 1200 if slide else 6.5 * 96 / 1000
        pdf = cairosvg.svg2pdf(bytestring=svg, scale=scale)
        writer = PdfWriter(clone_from=PdfReader(BytesIO(pdf)))
        writer.metadata = None
        with stem.with_suffix(".pdf").open("wb") as file:
            writer.write(file)
        width, dpi = (1920, 144) if slide else (1950, 300)
        png = cairosvg.svg2png(bytestring=svg, output_width=width)
        with Image.open(BytesIO(png)) as image:
            image.save(stem.with_suffix(".png"), dpi=(dpi, dpi))
