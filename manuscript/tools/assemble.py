#!/usr/bin/env python3
"""Assemble the authoritative working draft shared/manuscript/main.md.

  python3 tools/assemble.py          # from shared/manuscript/

main.md is GENERATED. Edit the section files (each owned by its work
package), then re-run. Checks: citation keys exist in references.bib, the
abstract is <=250 words, local images exist; also reports TODO markers and an
approximate word count. Exit status 1 on any failed check. Standard library
only; pandoc is not required (it renders main.md later).

Figures (#61 figure round):
  * a line `::: figure fig-xyz` in a section is replaced by the Pandoc
    figure for that id, with caption from figures/<dir>/figure.md (single
    source for captions) and image figures/<dir>/out/fig-xyz.png; its
    Pandoc id is fig:xyz;
  * cross-references are written `Figure {{fig:xyz}}` / `Table {{tbl:xyz}}`
    and numbered here by order of definition, so numbers cannot drift;
    a literal "Figure 3" or "Table 1" in prose is an error.
"""
import os
import re
import sys

M = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))  # shared/manuscript
S = os.path.join(M, "sections")
EVID = os.path.join(M, "..", "evidence", "sections", "evaluation.md")

# (path, owner, heading shift: -1 promotes '##' to '#')
PARTS = [
    (os.path.join(S, "00-front.md"), "integration", 0),
    (os.path.join(S, "introduction.md"), "integration", 0),
    (os.path.join(S, "related-work.md"), "related work (Antigravity)", -1),
    (os.path.join(S, "architecture.md"), "architecture (Codex)", -1),
    (EVID, "evidence audit (Claude)", 0),
    (os.path.join(S, "discussion.md"), "integration", 0),
    (os.path.join(S, "conclusion.md"), "integration", 0),
    (os.path.join(S, "back-matter.md"), "integration", 0),
]

# Architecture figures are Pandoc figures with ids fig:architecture and
# fig:protocol in architecture.md (Codex 1897c39); no anchor rewriting needed.
LEGACY_ANCHORS = ('id="fig-handoff-architecture"', 'id="fig-handoff-protocol"')


def shift_headings(text, shift):
    if not shift:
        return text
    out, fence = [], False
    for line in text.splitlines():
        if line.startswith("```"):
            fence = not fence
        m = re.match(r"^(#{1,6}) ", line)
        if m and not fence:
            n = max(1, len(m.group(1)) + shift)
            line = "#" * n + line[len(m.group(1)):]
        out.append(line)
    return "\n".join(out)


errors, notes = [], []
chunks = []
for path, owner, shift in PARTS:
    rel = os.path.relpath(path, M)
    t = open(path).read().strip("\n")
    if rel.endswith("00-front.md"):
        front = t
    t = shift_headings(t, shift)
    for anchor in LEGACY_ANCHORS:
        if anchor in t:
            errors.append(f"legacy figure anchor {anchor} in {rel}; use a Pandoc figure id")
    # evaluation.md figure path is relative to evidence/sections/
    t = t.replace("](../derived/fig_weekly_activity.pdf)", "](../evidence/derived/fig_weekly_activity.png)")
    chunks.append(f"<!-- ===== {rel} | owner: {owner} ===== -->\n\n{t}")

# Figure directives: caption and image from the figure inventory records.
FIGDIR = os.path.join(M, "figures")
FIGS = {}
for d in sorted(os.listdir(FIGDIR)):
    fm = os.path.join(FIGDIR, d, "figure.md")
    if d.startswith("fig-") and os.path.exists(fm):
        for chunk in open(fm).read().split("\n---\n"):
            r = dict(l.split(":", 1) for l in chunk.strip().splitlines() if ":" in l)
            r = {k.strip(): v.strip() for k, v in r.items()}
            if r.get("id"):
                FIGS[r["id"]] = (d, r)


def _figure(mm):
    fid = mm.group(1)
    if fid not in FIGS:
        errors.append(f"figure directive: unknown id {fid}")
        return mm.group(0)
    d, r = FIGS[fid]
    img = f"figures/{d}/out/{fid}.png"
    return f"![{r['caption']}]({img}){{#fig:{fid[4:]}}}"


chunks = [re.sub(r"^::: figure (fig-[A-Za-z0-9-]+)[ \t]*$", _figure, c, flags=re.M) for c in chunks]

# Case E numbers: filled from the ledger metrics snapshot (generated with the
# cutoff, PROTOCOL.md amendment 1), so text and ledger cannot drift apart.
LM = os.path.join(M, "..", "evidence", "self-study", "ledger_metrics.tsv")
met = {}
if os.path.exists(LM):
    for line in open(LM).read().splitlines()[1:]:
        k, ph, v = line.split("\t")
        met[(k, ph)] = v
def _m(k, ph):
    return int(met[(k, ph)])
if ("cutoff_utc", "all") in met:
    cut = met[("cutoff_utc", "all")]
    FILL = {
        "CUTOFF": cut[11:16] + " UTC on 14 December 2026",
        "BASE_N": _m("M0_events", "retrospective_baseline"),
        "DRAFT_N": _m("M0_events", "prospective:drafting"),
        "REV_N": _m("M0_events", "prospective:review_revision"),
        "BASE_M3": _m("M3_agent_to_agent_addressed_records", "retrospective_baseline"),
        "DRAFT_M3": _m("M3_agent_to_agent_addressed_records", "prospective:drafting"),
        "PRE_USE": _m("M3_cross_agent_use", "retrospective_baseline")
                   + _m("M3_cross_agent_use", "prospective:drafting"),
        "REV_HUMAN": _m("M4_human_decisions_or_interventions", "prospective:review_revision"),
    }
    chunks = [re.sub(r"⟨([A-Z_0-9]+)⟩", lambda mm: str(FILL.get(mm.group(1), mm.group(0))), c)
              for c in chunks]
    notes.append(f"Case E filled from ledger_metrics.tsv (cutoff {cut}): {FILL}")

header = ("<!-- GENERATED by tools/assemble.py; DO NOT EDIT. Edit the section files and\n"
          "re-run. Authoritative working draft per Rob's Markdown-first decision (#61). -->\n\n")
body = header + "\n\n".join(chunks) + "\n"
# YAML front matter must be first for pandoc: move it above the banner.
m = re.search(r"<!-- ===== sections/00-front.md[^\n]*\n\n(---\n.*?\n---\n)", body, re.S)
if m:
    body = m.group(1) + "\n" + body.replace(m.group(1), "", 1)

# --- checks ---------------------------------------------------------------
bib = open(os.path.join(M, "references.bib")).read()
keys = set(re.findall(r"@\w+\{([^,\s]+),", bib))
visible = re.sub(r"<!--.*?-->", "", body, flags=re.S)
cited = set(re.findall(r"@([A-Za-z0-9_:-]+)", " ".join(re.findall(r"\[[^\]]*@[^\]]*\]", visible))))
missing = sorted(cited - keys)
if missing:
    errors.append(f"citation keys not in references.bib: {missing}")
unused = sorted(keys - cited)
if unused:
    notes.append(f"bib entries not cited in main.md ({len(unused)}): {', '.join(unused)}")

ab = re.search(r"# Abstract\n(.*?)\n# ", visible, re.S)
abw = len(re.findall(r"\b[\w'’-]+\b", ab.group(1))) if ab else 0
(errors if abw > 250 or not ab else notes).append(f"abstract words: {abw} (limit 250)")

for img in re.findall(r"!\[[^\]]*\]\(([^)]+)\)", visible):
    if not os.path.exists(os.path.join(M, img)):
        errors.append(f"missing image: {img}")

# Figure/table numbering by order of definition (pandoc numbers figures and
# tables in order; no crossref filter is used). Cross-references are written
# {{fig:id}} / {{tbl:id}} and filled here; literal numbers are rejected.
fig_ids = re.findall(r"!\[[^\]]*\]\([^)]*\)\{#(fig:[^}\s]+)", visible)
tbl_ids = re.findall(r"^: (?:(?!\n\n).)*?\{#(tbl:[^}\s]+)\}", visible, re.M | re.S)
NUM = {x: i + 1 for i, x in enumerate(fig_ids)}
NUM.update({x: i + 1 for i, x in enumerate(tbl_ids)})
for ref in sorted(set(re.findall(r"\{\{((?:fig|tbl):[^}\s]+)\}\}", visible))):
    if ref not in NUM:
        errors.append(f"cross-reference {{{{{ref}}}}} has no definition")
body = re.sub(r"\{\{((?:fig|tbl):[^}\s]+)\}\}", lambda mm: str(NUM.get(mm.group(1), mm.group(0))), body)
visible = re.sub(r"<!--.*?-->", "", body, flags=re.S)
for path, owner, shift in PARTS:
    src = open(path).read()
    for mm in re.finditer(r"\b(Figure|Table) [0-9]+\b", re.sub(r"<!--.*?-->", "", src, flags=re.S)):
        errors.append(f"literal '{mm.group(0)}' in {os.path.relpath(path, M)}; write "
                      "'Figure {{fig:id}}' / 'Table {{tbl:id}}'")
unref = [x for x in fig_ids + tbl_ids if not re.search(r"\{\{%s\}\}|\(#%s\)" % (re.escape(x), re.escape(x)),
                                                     re.sub(r"<!--.*?-->", "", "\n".join(chunks), flags=re.S))]
if unref:
    notes.append(f"defined but never cross-referenced: {unref}")
notes.append(f"figure order: {fig_ids}; table order: {tbl_ids}")

# Privacy scan: terms the clearance keeps out of the manuscript. The term list
# is private and is NOT in this public repository: put one regular expression
# per line in tools/private-terms.txt (git-ignored). Without it, only generic
# path patterns are checked and a note says so.
PRIVATE = [r"/scratch/", r"/g/data", r"/software/projects", r"/home/"]
_pt = os.path.join(M, "tools", "private-terms.txt")
if os.path.exists(_pt):
    PRIVATE += [l.strip() for l in open(_pt) if l.strip() and not l.startswith("#")]
else:
    notes.append("privacy scan: tools/private-terms.txt absent; generic path checks only")
for pat in PRIVATE:
    for m in re.finditer(pat, visible):  # case-sensitive: slugs and names are capitalised
        errors.append(f"privacy scan: '{m.group(0)}' appears in main.md")
        break

ph = sorted(set(re.findall(r"⟨[A-Z_0-9]+⟩", visible)))
if ph:
    errors.append(f"unfilled placeholders (fill at the Case E cutoff): {ph}")

todos = len(re.findall(r"TODO", body))
notes.append(f"TODO markers: {todos}")
words = len(re.findall(r"\b[\w'’-]+\b", re.sub(r"\|[^\n]*\|", "", visible)))
notes.append(f"approx. prose words (excl. tables, comments): {words}")

with open(os.path.join(M, "main.md"), "w") as fh:
    fh.write(body)
print("wrote main.md")
for n in notes:
    print("note:", n)
for e in errors:
    print("ERROR:", e)
sys.exit(1 if errors else 0)
