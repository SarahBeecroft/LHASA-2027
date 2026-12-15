id: fig-correction
title: Correction-announcing comments and coder agreement
takeaway: Corrections are visible in the shared record, but most correction-announcing comments carry no header, and AI coders agree far less outside the header stratum.
placement: candidate, Operational Evidence (after "Correction-announcing comments are visible")
caption: Correction-announcing comments and coder agreement. (A) Share coded C (announces a correction) in each stratum. Orange bands show the range if the 12 flagged items were coded the other way. The whisker is the exact 95% binomial interval for the random sample and reflects sampling only; the header stratum is a census. (B) Pairwise Cohen's κ between the three AI coders for C versus not-C, by stratum. (C) The 62 observed header-match corrections and the design-based estimate for the non-matching comments. The estimate reflects sampling uncertainty only, assumes accurate labels and does not validate classifier recall.
alt: Three panels. A, dot plot: header matches 62 of 79 (78%), sensitivity range 58 to 63; random sample 14 of 60 (23%), sensitivity 13 to 16, exact 95% CI 13 to 36%. B, Cohen's kappa for three coder pairs: all 139 items 0.73 to 0.76, header matches 0.68 to 0.82, random sample 0.21 to 0.51. C, stacked bar out of 754: 62 observed plus about 158 estimated, about 220 in total (about 150 to 305); header matches about 28% (20 to 41%).
sources: evidence/coding-kit/results/{adjudicated_summary,binary_agreement}.tsv; evidence/coding-kit/ADJUDICATION.md (flagged-item ranges); evidence/derived/summary.tsv (main @ 4dc7f1f); evaluation.md "Correction-announcing comments are visible"; METHODS.md; register E07, E15
owner: Claude
status: draft for Antigravity verification
caveat: The lower bound of the total is 152.3 and is shown as ≈150, as in the text. Kappa uses the harmonised binary endpoint (editorial d78912f); the original C/F/N comparisons stay in METHODS. Provisional until the 12 flagged items are resolved.
---
id: fig-triggers
title: What prompted the 62 header-match corrections
takeaway: Half of the header-match corrections came from the posting agent's own check; most of the rest cannot be attributed under the shared account.
placement: slide-only (or supplement)
caption: Triggers of the 62 adjudicated header-match corrections, as coded: the posting agent's own check 31, unattributable instruction or review under the shared account 13, automated pull-request review 9, external AI identified in the text 4, an explicitly named human 4, another agent on the same system 1. Header stratum only; not extrapolated to other comments.
alt: Horizontal bar chart of six trigger categories for 62 corrections: own check 31, shared account unattributable 13, automated PR review 9, external AI identified 4, explicitly named human 4, another agent on the same system 1.
sources: evidence/coding-kit/results/adjudicated_summary.tsv (trigger rows, header_match) (main @ 4dc7f1f); evaluation.md; register E08
owner: Claude
status: draft for Antigravity verification
caveat: Trigger 'other_agent' was renamed from other_hpc_agent (Rob, #61 7696719760); the one case is same-system and flagged for Rob.
