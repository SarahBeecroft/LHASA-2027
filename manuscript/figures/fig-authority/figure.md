id: fig-authority
title: Who can advise, act and approve?
takeaway: Shared attribution, local execution authority and human approval are distinct in the observed deployment.
placement: slide-only, optional companion to the existing architecture figure
caption: External AI can advise and the investigator can relay that advice and approve release. Execution remains subject to locally available permissions. A shared GitHub account can obscure which actor posted a record, while optional automated PR review uses a separate identity. Distinct machine identities and automatic activation are proposed extensions.
alt: External AI advice can pass through the investigator to permitted local execution. Two separate cards distinguish a shared GitHub account and an optional bot account. A dotted divider marks proposed distinct machine identities and automatic activation.
sources: 4dc7f1f projects/LHASA-2027/shared/manuscript/main.md (Architecture; Case A, Case C and Case E; Table 2 and Identity and permissions); projects/LHASA-2027/shared/evidence-register.tsv (E06, E09, C-A3, C-E4); projects/LHASA-2027/shared/evidence/self-study/PROTOCOL.md (amendment 2).
owner: Codex
status: Owner re-rendered after Antigravity audit; independent recheck requested.
caveat: Login attribution does not establish effective access or individual authorisation. No dispatcher activity is counted; no automatic activation was observed in Case E.
source: fig-authority/make.py and fig-horizon/svg_diagram.py
renders: fig-authority/out/fig-authority.{svg,pdf,png} and fig-authority/out/fig-authority-slide.{svg,pdf,png}
