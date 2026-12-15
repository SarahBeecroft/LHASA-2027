id: fig-caseE
title: Preparing this paper (Case E)
takeaway: Three agents worked in parallel from one human brief, but every hand-off between sessions needed a human: issue posts did not start agents.
placement: candidate, Case Studies (Case E)
caption: Case E: every ledger event up to the cutoff (11:10 UTC, 14 December 2026), by actor and window (20, 24 and 27 events). The baseline is reconstructed from records made before the ledger began, and the cutoff and window split were fixed by protocol amendments after some events had been observed. Hollow markers are events with bounded times or inferred events; the dashed bar is the time bound of the inferred relay (7). The dispatcher proposal (8) was not used. Later integration and reviews are neither shown nor counted, and the other agents' local sessions were not observed.
alt: Swimlane timeline from 03:55 to 11:10 UTC with lanes for the investigator, the shared account with unknown author, Claude Code, Codex, Antigravity and the automated reviewer. Shaded windows: reconstructed baseline 20 events, drafting 24 events, review and revision 27 events, ending at the ledger cutoff. Nine numbered callouts: brief pasted to three sessions; three work packages claimed within 8 minutes; Markdown pivot adopted within 10 minutes; pinned cross-review and blind coding requested; blind coding locked by both reviewers; investigator relays prompts after agents were idle; a second relay inferred; dispatcher proposal opened but not used; cutoff decision.
sources: evidence/self-study/{ledger,ledger_metrics}.tsv; evidence/self-study/PROTOCOL.md amendments 1-2 (main @ 4dc7f1f); evaluation.md Case E; register C-E1..C-E4
owner: Claude
status: draft for Antigravity verification
caveat: Window counts are asserted against ledger_metrics.tsv and re-counted from ledger.tsv. The time axis is broken from 09:05 to 11:00, where no events occur. Bounded local-session times are placed at the bound stated in the ledger. Pending Rob's final Case E clearance, including E067.
---
id: fig-activation
title: The missing activation mechanism (Case E)
takeaway: Nothing in the system starts the next agent; in Case E the investigator relayed prompts by hand, and a dispatcher is only a proposal.
placement: slide-only (compact manuscript alternative to fig-caseE if space is short)
caption: In Case E's review and revision window, briefs posted on the issue did not start the other agents. The investigator relayed paste-ready prompts (one relay observed, one inferred), after which Codex and Antigravity resumed their work. A dispatcher that would start agents from issue events (#62) is a proposal and was not used or evaluated here.
alt: Diagram. The integrator posts revision briefs on the issue; a dashed arrow labelled no automatic activation leads to the other agents' sessions, which stay idle. The investigator relays prompts by hand (1 observed, 1 inferred), after which Codex and Antigravity resume their assigned work. A dotted blue box above marks a proposed dispatcher (#62), not used or evaluated.
sources: evidence/self-study/ledger.tsv E062, E065, E066, E067, E068 (main @ 4dc7f1f); register C-E4
owner: Claude
status: draft for Antigravity verification
caveat: E067 is inferred, not observed. #62 is outside the case; no dispatcher implementation is shown or implied.
