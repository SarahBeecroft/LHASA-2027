## Architecture and Handoff Protocol

Agent Handoffs uses Git for versioned project context and evidence and GitHub issues for asynchronous consultation. The research workspace remains authoritative for source data, complete results, and executable analyses. A local CLI agent works in that workspace and can submit jobs through the site's scheduler when authorised. An external AI collaborator reviews a scoped question and the evidence made accessible to it. The researcher can relay prompts between sessions and record decisions about scope, compute, or dissemination. [The architecture figure](#fig:architecture) shows how those responsibilities and records fit together.

A peer handoff can connect agents in separately authorised HPC workspaces. In the Setonix–Gadi case, a Git branch carried durable context and a GitHub issue route header directed the next agent to the relevant project and evidence. Each agent used its local execution environment and site scheduler (Slurm or PBS). The researcher retained authority over scope and execution in each workspace.

Automated pull-request review was a separate, optional path. An explicit review request on a PR could produce inline findings. Agents could reply with the commit addressing a finding, leaving a record for later verification.

### Persistent records and authority

Each project has a stable directory. Its `PROJECT.md` records the objective, terminology, constraints, and findings worth carrying into later consultations. The `shared/` directory holds reusable artifacts. A directory under `handoffs/` captures evidence for a particular consultation, with a manifest that explains the question, the artifacts and their derivation, and the caveats. A Git revision can identify the exact version of a committed snapshot. Issue bodies and comments preserve the question and discussion on a separate service and can be edited. An issue URL alone therefore cannot pin the version of its text or its linked artifacts.

The requesting agent usually opens the issue in the source project's tracker for GitHub-backed work and in the handoff repository for local work without a tracker. It can link committed source artifacts directly or commit a compact bundle before linking it. The protocol calls for the minimum evidence needed for the consultation and requires checking governance before any material is shared. A private repository still requires appropriate access and data-handling permissions. A path listed in project context can help a local agent resume work without granting the external collaborator access to that path.

### Consultation and resumption

The requesting agent records the current state, the decision under review, supporting evidence, and its own assessment. An external collaborator with access can inspect that material and return an interpretation, critique, or proposed next step. The documented workflow requests a self-contained return prompt addressed to the requesting agent. The researcher can paste it into the CLI session, and the issue may also retain the response or link a small derived artifact. In observed use, a single project issue can hold multiple consultation and progress updates. An issue can therefore outlast any one consultation.

When resuming, a local agent can recover the objective, evidence and open decision from the recorded state, inspect the authoritative workspace, and act within its permissions. Follow-up evidence may prompt another consultation or be incorporated into durable project context. [The protocol figure](#fig:protocol) depicts these steps as a conceptual protocol. Issue updates do not dispatch jobs or reconcile scheduler state. The Git and issue records support reconstruction of documented decisions, with gaps wherever exchanges, edits, workspace state, or execution outcomes were not captured.

![Separately authorised workspaces share versioned context and issue records. External consultation and optional automated PR review provide distinct feedback paths.](figures/fig_architecture.png){#fig:architecture}

![A consultation starts with a scoped decision and can recur when execution or review raises a new question. The arrows represent actions by people or agents.](figures/fig_protocol.png){#fig:protocol}

<!-- Editable source for both figures: sections/architecture-figures.tex. -->
