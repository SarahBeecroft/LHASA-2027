"""Assemble the three slide PNG previews into a local review contact sheet."""
from pathlib import Path

from PIL import Image

HERE = Path(__file__).resolve().parent


def main():
    figures = ("fig-horizon", "fig-caseA", "fig-authority")
    gallery = Image.new("RGB", (1500, 282), "white")
    for column, name in enumerate(figures):
        with Image.open(HERE.parent / name / "out" / f"{name}-slide.png") as slide:
            gallery.paste(slide.convert("RGB").resize((500, 281), Image.Resampling.LANCZOS),
                          (500 * column, 0))
    gallery.save(HERE / "contact-sheet.png")


if __name__ == "__main__":
    main()
