# Rendering the three conceptual figures

Run from the manuscript's `figures/` directory with Python 3, DejaVu Sans,
Cairo, CairoSVG 2.9.1, Pillow 13.0.0 and pypdf. These are rendering-time
dependencies. Install them in an isolated environment if needed.

```sh
for id in fig-horizon fig-caseA fig-authority; do
    python "$id/make.py"
done
python fig-horizon/make_contact_sheet.py
```

The SVGs contain editable text and vector shapes. The paper PDFs are 6.5 in
wide and paper PNGs 1950 px wide at 300 dpi. The slide variants retain the
same claims and use a separate 16:9 canvas at 1920×1080 px. Cairo outputs
the PDF vectors and pypdf removes the PDF document information dictionary.
Use SVG for editable source when adapting the assets for a deck. At a
two-column final layout, give the paper variants full text width.

The conceptual and authority figures use manuscript claims and carry no
empirical quantities. The Case A source uses the three elapsed windows
and report/plan counts documented in its figure record. Update the drawing
and the figure record together if the underlying manuscript claims change.
Colours follow the actor accents in the shared style seed `5e7bfa5` with
dark labels and light fills. The existing architecture, protocol and
weekly activity figures are separate assets.
