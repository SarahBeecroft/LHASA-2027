id: fig-architecture
title: Agent Handoffs architecture
takeaway: Separately authorised workspaces share versioned context and issue records; external consultation and optional automated review are distinct feedback paths.
placement: manuscript, System Design (unchanged)
caption: Separately authorised workspaces share versioned context and issue records. External consultation and optional automated PR review provide distinct feedback paths.
alt: Architecture diagram of local workspaces on two HPC systems, a Git/GitHub record, an external AI collaborator, a human investigator and an optional automated PR reviewer.
sources: sections/architecture-figures.tex; tools/render_figures.sh
owner: Codex
status: existing (reviewed in #61 second pass)
caveat: Unchanged by the figure round; PNG preview of the TikZ source. Rendered paths: figures/fig_architecture.{pdf,png}.
png: fig_architecture.png
---
id: fig-protocol
title: Consultation protocol
takeaway: A consultation starts with a scoped decision and can recur when execution or review raises a new question.
placement: manuscript, System Design (unchanged)
caption: A consultation starts with a scoped decision and can recur when execution or review raises a new question. The arrows represent actions by people or agents.
alt: Cyclic protocol diagram from a scoped question through consultation, decision, execution and recorded evidence.
sources: sections/architecture-figures.tex; tools/render_figures.sh
owner: Codex
status: existing (reviewed in #61 second pass)
caveat: Unchanged by the figure round.
png: fig_protocol.png
---
id: fig-weekly
title: Weekly activity
takeaway: Every full week of the 15.5-week window had activity, with wide variation in volume.
placement: manuscript, Operational Evidence (unchanged)
caption: Weekly Git commits, human-account issue and pull-request comments, and the automated reviewer's conversation comments (not its 47 inline findings), 27 Aug–14 Dec 2026 (freeze). Counts are records, not effort.
alt: Weekly time series of commits and comments from late August to mid December 2026.
sources: evidence/make_figures.py; evidence/derived/weekly_activity.tsv
owner: Claude
status: existing
caveat: Unchanged; not yet restyled to the shared palette (optional).
png: ../../evidence/derived/fig_weekly_activity.png
