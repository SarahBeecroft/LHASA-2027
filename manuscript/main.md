---
title: "Coordinating Long-Horizon Agentic Science with GitHub"

author:
  - name: George Bouras
    affiliations:
        ref: 1
        ref: 2
    orcid: "0000-0002-5885-4186"
    email: george.bouras@adelaide.edu.au

  - name: Sarah Beecroft
    affiliations:
        ref: 3
    orcid: "0000-0002-3935-2279"
    email: sarah.beecroft@csiro.au

  - name: Robert A. Edwards
    affiliations:
        ref: 4
        ref: 5
    orcid: "0000-0001-8383-8949"
    email: robert.edwards@flinders.edu.au
    corresponding: true

affiliations:
    - id: 1
      department: Discipline of Surgery, School of Medicine
      institution: College of Health, Adelaide University
      city: Adelaide
      state: South Australia
      zip: 5000
      country: Australia

    - id: 2
      department: Department of Surgery- Otolaryngology Head and Neck Surgery and the Basil Hetzel Institute for Translational Health Research
      institution: The Queen Elizabeth Hospital, Central Adelaide Local Health Network
      city: Adelaide
      state: South Australia
      zip: 5000
      country: Australia

    - id: 3
      institution: Pawsey Supercomputing Research Centre,
      city: Perth
      state: Western Australia
      country: Australia

    - id: 4
      department: College of Science and Engineering
      institution: Flinders University
      city: Adelaide
      state: South Australia
      country: Australia

  - id: 5
    institution: Flinders Accelerator for Microbiome Exploration
    city: Adelaide
    country: Australia


keywords:
  - Agentic science
  - long-horizon scientific discovery
  - Artificial intelligence
  - High-performance computing
  - Research reproducibility

bibliography: references.bib
link-citations: true

---


# Abstract

Scientific investigations rarely follow a fixed pipeline. They span many
sessions, revise hypotheses as evidence accumulates, cross computing systems,
and depend on human judgement about scope, compute and disclosure. We describe
Agent Handoffs, a lightweight system that uses ordinary Git and GitHub
primitives to carry durable project context, compact evidence snapshots and
issue-based dialogue between command-line AI agents on HPC systems, an
external conversational AI, and a human investigator. Local workspaces remain the 
authoritative location for data and code execution.

We evaluate Agent Handoffs descriptively from its own operational record: 16 weeks
across 20 projects and two national supercomputers, with 614 commits, 44 issues and 779 comments.

Our use cases trace a cross-system handoff that led to a new GPU rendering backend under
human-gated release, and a naming error that persisted across sessions
before becoming shared agent policy. A prospective case follows three agents
preparing and cross-reviewing this paper. We also surface multiple limitations that Long Horizon Agentic Scientific Applications must accomodate:
most actor identities are not machine-readable, some decisions and prompts travel
through unrecorded channels, conventions drift, and no baseline analyses supports
causal claims. We distil these experiences into lessons for agentic science on HPC: identity, provenance, scheduler-aware state, authority for external actions, and
evaluation need to be built into the record.

<!-- ===== sections/introduction.md | owner: integration ===== -->

<!-- Integration (Claude Code). Citations: only keys present in references.bib. -->

# Introduction

Language-model agents can now plan, call tools and act on software and
laboratory systems [@yao2023react; @boiko2023coscientist; @yang2024sweagent],
and several systems aim to automate parts of the scientific process end to end
[@lu2024aiscientist; @huang2025biomni]. Much real investigation, however, is
long-horizon in a different sense. It is not one long unattended run but many
short sessions over weeks, in which hypotheses are revised, controls fail and
are repaired, computations move between machines, and a human decides what is
worth the compute, what may be shared and what is true enough to report. This has been called the Picasso principle for AI [@Quake2026-dy].
Workflow systems handle the parts of this work that have settled into a
pipeline (Section "Related Work"). The parts that have not settled must
survive between sessions: the current state of the question, the evidence
behind it, the decisions taken, and who took them.

Agent Handoffs addresses that continuity problem through a deliberately
lightweight coordination layer. Command-line coding agents (Claude Code and Codex CLI)
work inside the authoritative research workspaces on two national HPC systems.
They write compact evidence and questions to a Git repository and GitHub
issues. An external conversational AI reviews those records. The investigator
relays prompts, sets scope and approves publication and other
external actions.
The coordination layer does not automatically activate agents or dispatch
jobs. Its purpose is to preserve what the next session, agent or person
needs to recover (Fig. 1).

![**Fig. 1. Coordination of the Long Horizon Agentic Scientific Applications using GitHub issues and multiple compute resources**. Git tracks context and evidence, while issues record dialogue and human decisions. Authoritative data and full analyses remain in the research workspaces. ](figures/fig-coordination.png){#fig:coordination}

In this paper we explore the outcomes of nearly 800 issue and pull requests over a 16 weeks period, exploring the Git history to ask three questions:

- **RQ1, continuity:** does the shared record let later sessions, other
  agents, and other machines pick up a question where it was left?
- **RQ2, correction:** what correction-announcing comments are observable, what
  prompts the corrections, and what does the record fail to capture?
- **RQ3, authority:** where do humans direct or gate the work, can the
  record show who acted, and can the agents learn to reduce that intervention?

The aggregate analysis is retrospective, over a frozen ~16-week record. A
separate prospective case covers a later, bounded interval: the preparation
of this paper, recorded by participating agents, as it happened.

Our contributions are:

1. **An architecture and handoff protocol** built from Git and GitHub
   primitives. It separates long-horizon project context, consultation-specific
   evidence, issue dialogue, and local authority over data and execution
   (Section "Architecture and Handoff Protocol").
2. **A descriptive evaluation from our experiences.** It uses frozen
   denominators, two blinded coding passes with adjudication, and
   explicit missingness, plus three long-horizon longitudinal cases and an audit of
   automated review. The last case is a prospective study of how this paper was
   prepared (Sections "Deployment and Evaluation Methods" to "Case
   Studies").
3. **Lessons and limitations for HPC agent systems**: the main issues we ran into involve identity and permissions, scheduler integration, provenance of derived artifacts, concurrent agents, and evaluation. We separate what the record demonstrates from extensions we propose (Section "Discussion: Lessons for HPC").

Our evaluation is observational, and we built and use the system. This paper is also not unbiased: the AI agents that worked in it also drafted, coded and reviewed this evaluation.

<!-- ===== sections/related-work.md | owner: related work (Antigravity) ===== -->

# Related Work

Agent Handoffs sits at the intersection of three established areas: long-horizon agentic AI for science and software engineering, scientific workflow management on high-performance computing (HPC) infrastructure, and provenance-oriented research collaboration. Rather than replacing execution engines or formal provenance standards, it addresses an operational coordination gap across isolated runtime and authority boundaries.

## Scientific and Multi-Agent AI Systems

Language-model agents commonly interleave reasoning with external tool invocation in closed execution loops [@yao2023react]. In scientific domains, tool-augmented systems such as Coscientist [@boiko2023coscientist] and ChemCrow [@bran2024chemcrow] couple foundation models with synthesis planners, literature search, or laboratory hardware APIs, while BioDiscoveryAgent [@roohani2025biodiscovery] and Biomni [@huang2025biomni] extend tool-mediated reasoning to experimental design and biomedical analysis across curated packages and databases. The AI Scientist [@lu2024aiscientist] explores end-to-end automation of hypothesis generation, sandboxed experimentation, manuscript drafting, and simulated review in machine learning domains. Multi-agent conversation frameworks such as AutoGen [@wu2024autogen] coordinate specialised agent roles within a unified runtime, and software-engineering agents such as SWE-agent [@yang2024sweagent] demonstrate that structured agent–computer interfaces for repository navigation, file editing, and execution, especially lint-aware editing guardrails that catch syntax errors before they compound, strongly affect edit recovery.

Moving agentic work into distributed scientific infrastructure introduces constraints that single-runtime sandboxes do not face. Academy [@kamatar2026academy] is the closest comparator for federated scientific workflows: it provides dedicated middleware and stateful runtime abstractions so autonomous, asynchronous agents can coordinate programmatically across HPC clusters, experimental facilities, and data repositories. Agent Handoffs takes a markedly lighter, non-middleware position along both execution and authority dimensions. Along the *execution* dimension, there is no shared agent daemon, inter-agent messaging fabric, or job-dispatch runtime: each local CLI agent executes inside its own site-authorised workspace and native scheduler, while external conversational collaborators have no direct shell, filesystem, or queue access. Along the *authority* dimension, instead of delegating cross-site orchestration to federated middleware, Agent Handoffs relies on versioned Git snapshots, GitHub issues, and manual human-mediated return prompts so the researcher retains explicit control over scope, data disclosure, and compute expenditure.

## Scientific Workflow Management and HPC Scheduling

On production HPC systems, workload managers such as SLURM [@yoo2003slurm] govern resource allocation, queuing, and accounting, while scientific workflow management systems (WMSs) automate task graphs across distributed compute resources. Pegasus [@deelman2015pegasus] compiles abstract workflows into concrete execution plans with data staging and fault recovery; FireWorks [@jain2015fireworks] manages dynamic, database-backed high-throughput job graphs; Nextflow [@ditommaso2017nextflow] and Snakemake [@moelder2021snakemake] integrate declarative pipeline rules with containers and cluster executors for reproducible bioinformatics and data science; Parsl [@babuji2019parsl] embeds parallel dataflow execution in Python across HPC providers; and the Common Workflow Language (CWL) [@crusoe2022cwl] standardises portable tool and workflow descriptions.

These systems excel once computational stages, inputs, and failure models are well defined. In this deployment, however, substantial coordination occurred outside settled pipelines: diagnosing hardware-specific runtime limits before choosing an implementation path (Case A), catching mislabelled controls preserved in stale derived files across sessions (Case B), or settling licensing, scope, and dissemination gates prior to execution (Sections "Operational Evidence" and "Case Studies"). Agent Handoffs does not compete with WMSs or replace SLURM; it operates above them as a deliberation and continuity layer. Local agents continue to invoke native schedulers or workflow engines inside authoritative workspaces, while Git and GitHub preserve why a workflow was modified, pivoted, or abandoned across sessions and clusters.

## Provenance, FAIR Artefacts, and Git-Based Collaboration

Ensuring that computational artefacts remain findable, accessible, interoperable, and reusable is formalised in the FAIR principles for scientific data [@wilkinson2016fair] and research software [@barker2022fair4rs]. Standardised provenance models such as W3C PROV-O [@lebo2013provo] represent entities, activities, and agents as formal semantic graphs, while RO-Crate [@soilandreyes2022rocrate] and Workflow Run RO-Crate [@leo2024wfrun] package datasets, workflow definitions, and execution provenance into self-describing archival bundles. Separately, Git version control and GitHub issues are widely used for transparent software evolution and scientific collaboration [@ram2013git; @perezriverol2016github].

Agent Handoffs builds on ordinary Git and GitHub primitives without requiring RDF ontologies or post-hoc archive packaging during active work, yet differs from routine repository collaboration in three ways: (1) explicit artefact-role separation between durable project context (`PROJECT.md`), reusable tools (`shared/`), and consultation-specific evidence snapshots (`handoffs/`), keeping authoritative datasets and scratch workspaces off-repository; (2) an asynchronous consultation and manual return-prompt protocol (`PROMPT FOR <AGENT>` and cross-system route headers) bridging isolated local CLI sessions and non-privileged external collaborators under human gating; and (3) an empirical evaluation of where this lightweight design supports continuity versus where informal conventions break down—including mutable issue text, un-enforced return paths, single-account actor conflation, and stale derived files that are not captured automatically by Git history (Sections "Operational Evidence" and "Case Studies").

<!-- ===== sections/architecture.md | owner: architecture (Codex) ===== -->

# Architecture and Handoff Protocol

Agent Handoffs uses Git for versioned project context and evidence and GitHub issues for asynchronous consultation. The research workspace remains authoritative for source data, complete results, and executable analyses. A local CLI agent works in that workspace and can submit jobs through the site's scheduler. An external AI collaborator reviews a scoped question against the evidence it has. The researcher can relay prompts between sessions and record decisions about scope, compute, or dissemination. [Fig. 2](#fig:architecture) shows how those responsibilities and records fit together.

A peer handoff connects agents in separately authorised HPC workspaces. In the Setonix–Gadi case, a Git branch carried durable context and a GitHub issue route header directed the next agent to the relevant project and evidence. Each agent used its local execution environment and site scheduler (Slurm or PBS). The researcher retained authority over scope and execution in each workspace.

Automated pull-request review was a separate, optional path. An explicit review request on a PR, executed by a cloud agent, could produce inline findings. Agents could reply with the commit addressing a finding, leaving a record for later verification.

## Persistent records and authority

Each project has a stable directory. Its `PROJECT.md` records the objective, terminology, constraints, and findings worth carrying into later consultations. The `shared/` directory holds reusable artifacts. A directory under `handoffs/` captures evidence for a particular consultation, with a manifest that explains the question, the artifacts and their derivation, and the caveats. A Git revision can identify the exact version of a committed snapshot. Issue bodies and comments preserve the question and discussion on a separate service and can be edited. An issue URL alone does not pin the version of its text or its linked artifacts.

The requesting agent usually opens the issue in the source project's tracker for GitHub-backed work and in the handoff repository for local work without a tracker. It can link committed source artifacts directly or commit a compact bundle before linking it. The protocol calls for the minimum evidence needed for the consultation and requires checking governance before any material is shared. We use a private repository which requires appropriate access and data-handling permissions.


## Consultation and resumption

The requesting agent records the current state, the decision under review, supporting evidence, and its own assessment. An external collaborating agent with access can inspect that material and return an interpretation, critique, or proposed next step, interacting with the researcher for direct feedback. This feedback loop is critical to keep the agents on track, to address unforeseen challenges, and to monitor the progress towards the goals of the project. The workflow provides a self-contained return prompt addressed to the requesting agent that the researcher can paste it into the CLI session. Alternatively, the researcher or external agent may also update the GitHub issue with a longer instruction, and the remote agents requested to `check the issue` for new updates and additional work. In our use, a single project issue can hold multiple consultation and progress updates, and be accessed by multiple independent agents. An issue, therefore, usually outlasts any one consultation.

When resuming, a local agent can recover the objective, evidence, and open decision from the recorded state, inspect the authoritative workspace, and act within its permissions. Follow-up evidence may prompt another consultation or be incorporated into durable project context ([Fig. 3](#fig:protocol)). Issue updates do not dispatch jobs or reconcile scheduler states as that resides with the remote agents. The Git and issue records support reconstruction of documented decisions, with gaps wherever exchanges, edits, workspace state, or execution outcomes were not captured, providing provenance for long horizon agentic scientific applications.

![**Fig. 2. Separately authorised workspaces share versioned context and issue records.** External consultation and optional automated PR review provide distinct feedback paths.](figures/fig_architecture.png){#fig:architecture}

![**Fig. 3. The agentic protocol.** A consultation starts with a scoped decision and can recur when execution or review raises a new question. The arrows represent actions by people or agents.](figures/fig_protocol.png){#fig:protocol}

<!-- Editable source for both figures: sections/architecture-figures.tex. -->

<!-- ===== ../evidence/sections/evaluation.md | owner: evidence audit (Claude) ===== -->

<!--
Evidence audit (issue #61), Claude Code. AUTHORITATIVE working draft of the
Deployment/Methods, Operational Evidence and Case Studies sections
(Markdown-first, Rob 2026-12-14). Supersedes evaluation.tex, which is kept
for reference but not updated.
Claim IDs in HTML comments map to ../../evidence-register.tsv.
Clearance: cases A–E and aggregate metrics approved by Rob 2026-12-14, at
the level of detail written here. Keep names of staff, maintainers and
collaborators out (A); keep B abstract (no project, names or scores).
Case E remains subject to Rob's final approval of specific internal details.
Revised after the two independent reviews (#61; response-to-reviewers in
../../manuscript/reviews/RESPONSE.md) with adjudicated correction counts.
-->

# Deployment and Evaluation Methods

**Deployment.** The system has been used by our research group from 27 August
to 14 December 2026 (the freeze date of this analysis), across 20 project
directories that range from infrastructure engineering to microbial genomics
and structural bioinformatics. <!-- E01, E02 --> Requesting agents were Claude
Code, Gemini Antigravity, and Codex CLI sessions running on two national HPC systems with different
schedulers and accelerators: Setonix (Pawsey; Slurm; AMD MI250X) and Gadi
(NCI; PBS; NVIDIA GPUs). The external collaborator was predominantly ChatGPT.
A separately authenticated automated reviewer (Codex code review in the GitHub cloud) was invoked
on pull requests. Twenty of the 44 issues reference both HPC systems. <!-- E05 -->

**Evidence and freeze.** We analyse the repository as a retrospective
operational record frozen at one commit. GitHub records count if they were
created at or before that commit's time (14 December 2026, 04:24 UTC).
Extraction ran 30 minutes later, so text edited after creation appears in
its extracted form. A read-only script extracts Git history and the GitHub
issue, comment, pull-request and review records, and emits aggregate tables
without comment text or titles. *Comments* (779) are records from GitHub's
issue-comment interface: 719 comments were on issues, 35 on
pull-request conversations, and 25 by the automated cloud reviewer. The reviewer's
47 inline code findings are a separate population. The preparation of this
paper is analysed separately as a prospective case (Case E). Its project
directory and tracking issue are excluded from the retrospective totals; a
commit is excluded only if it touches nothing else. The script, derived
tables and manual labels are prepared as a sanitised artifact, whose
release awaits approval.

**Definitions and classifiers.** We report descriptive counts with explicit
denominators. Comment headers (the first non-empty line, after stripping Markdown
emphasis) are searched for an explicit route (e.g. `SETONIX → GADI`) or a
correction keyword. Neither pattern is an exhaustive classifier. The unit is the *correction-announcing comment*. One
correction can be announced in several comments, and we have no rule to
link them into distinct events. All 79 header matches, together with a
simple random sample of 60 of the 675 non-matching human-account comments,
were coded by three AI coders. The first agent had coded the comments earlier, knowing
which stratum each comment came from; it assigned C/F/N and a trigger to
header matches but only a binary label, without trigger, to the sample.
The reviewers assigned C (announces a correction), F (follows up one) or N
(neither), with a trigger for each C.  The two review agents coded the shuffled,
unlabelled kit blind. Trigger agreement is conditional on
both coders assigning C and a trigger. Because the original non-match
sample was coded only as C versus not-C, we harmonised all three coders'
labels to that binary endpoint for comparison. Pairwise agreement was
120–122 of 139 (Cohen's κ 0.73–0.76); κ was 0.68–0.82 on header matches
and 0.21–0.51 on non-matches. The original C/F/N comparisons are retained
in the methods supplement, with the first coder's binary negatives mapped
to N. These results show that agreement depends on how comments were selected. <!-- E15 --> The 44 disputed items were adjudicated against the
codebook with written rules. The adjudicator was also the first coder, and
12 genuinely ambiguous items are reported as such. Agreement among AI coders
is not independent human validation.

**What cannot be measured.** Three properties of the record limit evaluation.

1. *Attribution.* The human investigator owns the GitHub account and all agents are authenticated against that, and thus agents, the external AI's relayed text and the human investigator all post under one GitHub identity (754 of 779 comments; 611
   of 614 commits). Only 97 non-bot comments carry an explicit route header,
   so per-agent rates cannot be computed. <!-- E06 -->
2. *Time.* Timestamps record when artifacts were written, not active agent,
   human or compute time. Session counts are not logged.
3. *Resources.* Job identifiers and service-unit figures appear in comment
   narratives, but scheduler accounting is not part of the repository. We
   therefore report no resource totals.

There is no baseline condition, so nothing here supports a causal claim about
productivity.

# Operational Evidence

**Volume and horizon.** Over ~16 weeks the repository accumulated 614 commits
on 80 distinct days, 44 issues, 779 comments and 16 pull requests. <!-- E01, E03 -->
Every full week had activity, though volume varied widely: 13–129 comments and 3–100 commits per week (Figure 4). Individual
issues were mostly short (median span 1.9 days, IQR 0.2–10.4), but 23
accumulated at least 10 comments and 11 were active on five or more distinct
days (max 36 days, 104 comments). Commits to a single project span up to 70
days. <!-- E04 --> These spans show when records were made rather than continuous
work. Cases A and B show resumption directly. The
record is consistent with a long horizon held mainly in *project* state
across many consultations, rather than in single long-running exchanges.

![Weekly Git commits, human-account issue and pull-request comments, and the
automated reviewer's conversation comments (not its 47 inline findings),
27 Aug–14 Dec 2026 (freeze). Counts are records, not effort.](figures/fig_weekly_activity.png){#fig:weekly}

**Correction-announcing comments are visible** (Figure 5). Of the 79 header matches, 62
announce a correction or withdrawal of an earlier claim, number, label,
assumption or action; 8 follow up a correction and 9 are false positives.
<!-- E07 --> Correction is not confined to flagged comments. In the random
sample of non-matching comments, 14 of 60 (23%; exact 95% CI 13–36%) also
announce one, usually below the opening lines. These counts are
provisional. Twelve adjudicated codes are flagged as genuinely ambiguous and
await the investigator; resolving all of them the other way would put the
header count between 58 and 63 and the sample count between 13 and 16. Extrapolating 14/60 to the 675 non-matching comments gives an estimated
158 additional correction-announcing comments, or about 220 of the 754
non-bot comments in total (≈150–305). Header matches account for an
estimated 28% of that total (≈20–41%). The interval reflects sampling
uncertainty only and assumes accurate labels; it is not a validation of
classifier recall. Among the 62, the most common trigger was
the posting agent's own check (31), then unattributable directives or
reviews under the shared account (13), automated pull-request review (9),
external-AI review identifiable from the text (4), an explicitly named human
(4) and another agent on the same system (1). <!-- E08 --> Because the comments stay in the
record, a reader can see both a claim and its later withdrawal.

![Correction-announcing comments and coder agreement. (A) Share coded C (announces a correction) in each stratum. Orange bands show the range if the 12 flagged items were coded the other way. The whisker is the exact 95% binomial interval for the random sample and reflects sampling only; the header stratum is a census. (B) Pairwise Cohen's κ between the three AI coders for C versus not-C, by stratum. (C) The 62 observed header-match corrections and the design-based estimate for the non-matching comments. The estimate reflects sampling uncertainty only, assumes accurate labels and does not validate classifier recall.](figures/fig-correction.png){#fig:correction}

**Automated review as a separate check.** A separately authenticated
reviewer was invoked on 11 of 16 pull requests, all created in the second
half of the window (26 October to 7 December). It produced 47 inline findings
(18 rated P1, 29 P2). We separate four outcomes:

- 46 findings received an accepting reply, 1 none, and none was declined;
- 44 replies cite a commit-like hash;
- 43 of those cite a commit that exists in the repository and modifies the
  file the finding points to;
- whether each fix is correct was not assessed. <!-- E09, E10 -->

Nine of the 62 correction-announcing comments above, and 2 of 14 in the
sample, follow from these findings, including withdrawals of headline claims
already reported in issue threads. Uniform acceptance is ambiguous: it fits
high-quality findings, and it also fits over-acceptance.

**Protocol adherence.** The conventions are guidance, not enforced checks.
Of nine issues opened with the `[Ask ChatGPT]` template, seven contain a
recorded external response. Two have no comments, so any answer is missing
from the shared record, for reasons the record cannot show. <!-- E11 -->
Sixteen of 20 projects have a `PROJECT.md`. The repository holds 371 MB,
with 11 files above the README's size guideline. <!-- E02, E14 -->

# Case Studies

Table 1 summarises three longitudinal cases (A, B, E) and the aggregate
review audit (C). They were chosen to show different system properties, not
sampled.

| Case | Trajectory | Property illustrated |
|---|---|---|
| A. Cross-system portability | Setonix agent hands a rendering task to the Gadi agent (returned in 31 min); a GPU probe on Setonix records a durable negative result; a ≈42 h agent/external-AI loop (9 reports, 4 phase plans) delivers a new compute-based backend and public releases | HPC-to-HPC handoff through Git; durable negative findings; human-gated external actions |
| B. Persistent error to policy | A mislabelled input is retracted within 18 min but re-cited 25 days later from a stale derived file; a reviewer reading the thread catches it; the fix propagates to a project rule, a checked tool, and the shared policy of all agents within 3 days | Cross-session failure; correction at three levels of durable state |
| C. Automated review (aggregate) | 47 findings over 11 pull requests; 46 accepting replies; 43 cite an existing commit to the flagged file | A check outside the requesting agent |
| E. This paper (prospective) | Three agents self-assign work packages from one human brief, draft in parallel, then cross-review a pinned draft and blind-code the correction kit before integration | Coordination, ownership, review and human direction, observed as they happen |

: Selected longitudinal cases (A, B, E) and the aggregate automated-review audit (C). Durations are wall-clock intervals between
records. {#tbl:cases}

**A: Cross-system portability under human gating.** A Setonix agent needed
molecular renders but had no licensed renderer. It committed the inputs,
checksums and exact commands to a branch and opened a `SETONIX → GADI` issue.
The Gadi agent, where the software is a site module, ran a small batch job and
committed the images to the same branch 31 minutes later. <!-- C-A1 --> To
remove that dependency, a new project tested GPU rendering on Setonix. Within
14 minutes it established that the MI250X exposes no graphics queue and
recorded this in project state as a settled negative result. <!-- C-A2 --> A
phased loop followed, alternating agent progress reports and external-AI phase
plans (9 and 4 comments over ≈42 h): it implemented and validated a
compute-based rendering path and audited licensing. During the audit the agent
withdrew its own earlier provenance claim. Every outward-facing action was
gated. Instructions relayed from the investigator first forbade external
publication, then approved a public release. The agent declined to accept a
third-party licence on the investigator's behalf, and its own permission
system blocked an upstream issue filing, returning it to the human. <!-- C-A3 -->

**B: A persistent error converted into durable policy** (Figure 6). An agent reported a
failed method control, then retracted the claim 18 minutes later: the input
labelled as the control was a different sequence hard-coded under the correct
name. The generating script was fixed the next day, but the derived input and
score files were not regenerated. Twenty-five days later the agent re-cited
the retracted value from a stale row that still carried the right-looking
label. The error was caught by a reviewer reading the durable thread, not by
the executing agent. The response worked at three levels of durable state
<!-- C-B1, C-B2 -->: an in-thread retraction; a project rule with a tool that
keys sequences by content hash, itself corrected after two automated-review
findings before merge; and an edit to the shared policy file installed into
every CLI agent's configuration. The system "learned" only through
human-approved edits to persistent text. We did not measure later compliance
with the rule.

![Case B, at the abstract level cleared for publication. A claim retracted 18 minutes after it was posted resurfaced 25 days later: the generating script had been fixed the next day, but the derived files were not regenerated. A reviewer reading the durable thread caught the error. The correction then propagated at three levels of durable state: (1) the thread, (2) a project rule with a content-hash tool, whose two defects automated review found before merge, and (3) the shared policy installed into every CLI agent's configuration. Columns are ordered, not to scale. Later compliance with the rule was not measured.](figures/fig-caseB.png){#fig:caseB}

**C: Automated review.** The aggregate figures are given above. Review was
requested explicitly by comments on the pull request (29 requests), not
triggered automatically. <!-- E09 --> In one project, successive review rounds
on the project's pull requests found errors in a statistical comparison.
After the second round, the agent withdrew as an artefact a headline claim
it had made twice in the issue thread. After the third round, findings about
tied values in a quantised score showed that the remaining claim was weaker
than stated, and the agent posted a further numbered correction in the same
thread. The bot is a
separate product. It strengthens the record because its identity is
machine-readable, but it is not part of the handoff protocol.

**E: Preparing this paper (prospective self-study with a reconstructed baseline; Figure 7).** The investigator created the
project and its tracking issue, then pasted the same brief into three agent
sessions (Claude Code, Codex and Antigravity). The first author's agent
compiled an event ledger with predefined metrics from the posted records and
its own session; the other agents' local sessions were not observed. This is a participant-observed case with incomplete visibility into the
other agents' work. Codex and Antigravity
also authored sections that they later reviewed. We report three windows
separately <!-- C-E2 -->: a reconstructed *baseline* before the ledger began
(20 events); a *drafting* stage (24 events); and a
*review and revision* stage, which runs from the investigator's review
decision to the ledger cutoff at 11:10 UTC on 14 December 2026 (27 events). The cutoff and
the split into stages were fixed by dated protocol amendments after some of
these events had been observed. Final integration and delivery of this draft
fall after the cutoff and are not counted.

*Baseline and drafting.* Within eight minutes each agent had claimed a
different work package on the issue and begun work on its own branch. The
branches changed disjoint sets of files. <!-- C-E1 --> The agents worked
largely in parallel. Agent records explicitly addressing another agent
numbered 5 in the baseline and 5 in the drafting stage;
1 cited another agent's output. Two agents hit the same
toolchain blocker, and the second agent's report does not cite the first's;
the third agent later cited the workaround.
Fifty minutes in, the investigator switched the drafting format from LaTeX
to Markdown. All three agents acknowledged the change and adapted within ten
minutes. <!-- C-E3 -->

*Review and revision.* The investigator asked the two other agents to review
one pinned revision independently and to blind-code the correction kit. Both
committed their codes before opening the first coder's labels. Both also
locked their reports before reading each other's, and one ran the pairwise
agreement from the other agents' locked files. Both reviews asked for
revision, and both reported the architecture figure's omissions. Codex had
already seen the integration notes that listed these omissions. Antigravity
reports having seen only an earlier excerpt of those notes, about related
work. The agreement is therefore not fully independent.
Assignments posted on the issue did not start the other agents. After the
integrator posted revision briefs, the investigator found the other two
sessions idle and relayed prompts from the integrator's session into theirs.
One relay is observed in the integrator's session; another is inferred
because a reviewer then delivered its revision, although its report does
not say how it was started. The stage holds 5 human decisions or
interventions, one of them inferred. Agents never started one another: the
system has no automatic activation. A separate proposal for a dispatcher
that would start agents from issue events followed. It is outside this case
and was not used here. <!-- C-E4 -->

Throughout, human decisions arrived through two channels: on the shared
issue, and inside a private agent session, from which only that agent
relayed them. Coordination traffic also had side effects: one agent's
report twice triggered an automated bot on the coordination issue. Other
agents' local sessions were not observed, so their human interactions are
missing from the ledger. This case is an intentional demonstration, observed
by a participant, and not an independent validation.

![Case E: every ledger event up to the cutoff (11:10 UTC, 14 December 2026), by actor and window (20, 24 and 27 events). The baseline is reconstructed from records made before the ledger began, and the cutoff and window split were fixed by protocol amendments after some events had been observed. Hollow markers are events with bounded times or inferred events; the dashed bar is the time bound of the inferred relay (7). The dispatcher proposal (8) was not used. Later integration and reviews are neither shown nor counted, and the other agents' local sessions were not observed.](figures/fig-caseE.png){#fig:caseE}

**Failures and gaps.** The record also shows the following, which we treat as
design requirements rather than anecdotes <!-- D-1..7; D7 is the convention drift under Protocol adherence -->:

- consultation answers that never returned to the shared record;
- an agent that missed an answer held for 11 days in a local continuity file;
- an unrequested agent comment withdrawn for exceeding its remit;
- a monitoring pipeline that silently left a state file 12 hours stale;
- stale filesystem-quota readings;
- external side effects that required human-held credentials.

<!-- ===== sections/discussion.md | owner: integration ===== -->

<!-- Integration (Claude Code). Observed items cite cases/evidence in evaluation.md;
everything under "Proposed" is NOT implemented and must stay labelled as such. -->

# Discussion: Lessons for HPC

**What the record supports.** For RQ1, the cases show later sessions,
other agents and the investigator recovering the state of a question from
the shared record, although each agent's local notes were invisible to the
others. The long horizon lived in project
state rather than in any single exchange. For RQ2, corrections were frequent
and stayed in the record alongside the claims they replaced. Among header
matches, half (31 of 62) were prompted by the posting agent's own check;
others by automated review, external-AI review and the investigator, and some caught errors that had already been
reported. A sample-based estimate suggests that the header-based count
captures only a minority of them.
For RQ3, external actions were gated by humans, but the record often cannot
say who acted. Table 2 separates what the record demonstrates from what we
propose.

| Capability | Status | Evidence or rationale |
|---|---|---|
| Durable project context across sessions and agents | Demonstrated | Project histories up to 70 days; Cases A, B |
| Agent-to-agent handoff across HPC systems via branch + issue | Demonstrated | Case A (31 min round trip); 26 Setonix↔Gadi route headers |
| Human gating of external actions (publication, upstream filing, licence acceptance) | Demonstrated | Case A |
| Visible correction and retraction in the durable record | Demonstrated | 62 of 79 correction-header comments; 14 of 60 sampled other comments |
| Separate automated review of agent-produced code and analyses | Demonstrated | Case C (47 findings; 43 replies cite an existing commit to the flagged file) |
| Propagating a lesson into shared agent policy | Demonstrated, once | Case B; compliance not measured |
| Self-organised work allocation among parallel agents | Observed, prospective, one instance | Case E; seeded by one human brief |
| Agents picking up assignments posted on the shared issue | Not observed | Case E; prompts relayed by the investigator |
| Automatic job dispatch or scheduler reconciliation | Not a feature | Issues do not dispatch or track jobs |
| Machine-readable actor identity | Limited to the separate bot account | 754/779 comments under one account |
| Scheduler-linked resource accounting | Absent | Job IDs appear only in prose |
| Enforced return path for consultations | Absent | 2/9 `[Ask]` issues without a recorded answer |

: Demonstrated versus absent or proposed capabilities. {#tbl:capabilities}

**Identity and permissions.** Agents, relayed external-AI text and the
investigator all post under one GitHub account, so the record cannot say who
did what without trusting self-reported headers. Half of the
first coder's external-AI attributions (4 of 8) were not supported by the
text on adjudication (Section "Deployment and Evaluation Methods"). Nor can the record show
which credentials or scopes each action used. In practice two mechanisms
gated external actions: instructions in the record, and the agent harness's
own permission prompts (Case A).
*Proposed:* use distinct, least-privilege machine identities and verifiable
actor, system and session metadata bound to authenticated actions. A
self-reported header or signed commit under a shared identity cannot alone
establish which agent acted or whether a human authorised the action.

**Scheduler integration and resource accounting.** The system sits above the
schedulers, as intended. Agents submit Slurm and PBS jobs in their own
workspaces, and 121 comments mention scheduler terms. Yet job IDs and
service-unit figures appear only in prose, so no resource total in this paper
could be verified.
*Proposed:* record job IDs in a structured field of each handoff manifest and
attach the corresponding accounting summary (`sacct`/`qstat` extracts) when
results are reported. Then cost could be read from the record rather than
from narrative.

**Provenance of derived artifacts.** Case B's error survived because a fixed
generator did not regenerate its outputs, and a stale file kept a
trustworthy-looking name. Git pins committed files, but not the relationship
between a script version and the derived files in a workspace. Issue text
remains mutable after the fact.
*Proposed:* key inputs by content hash (now shared policy), and record the
generator commit beside every derived table, as PROV-O and RO-Crate describe
for formal provenance [@lebo2013provo; @soilandreyes2022rocrate]. Snapshot
issue text at freeze points, for example by exporting it to the repository,
so that conclusions cite immutable evidence.

**Concurrent agents and coordination.** When three agents shared one tracking
issue (Case E), they divided work cleanly but mostly worked in parallel
rather than in conversation. Two hit the same toolchain blocker, and only
later did a third cite the workaround. Nothing in the system wakes an agent
when the issue changes. New assignments reached the other sessions only
when the investigator relayed them. Coordination traffic also had side
effects: one agent's report twice triggered an automated bot.
*Proposed:* a machine-readable claims list and a shared blockers log on the
tracking issue, a notification path from the issue to the agent sessions,
and a posting linter for agent comments that escapes bot mentions.

**Failure handling and recovery.** Recovery was visible but manual. Examples
include agents noticing that a monitoring pipeline had left state stale for 12
hours, that a quota reading was out of date, or that a local continuity file
held an answer they had missed for 11 days. None of these failures was
detected by the system itself.
*Proposed:* lightweight checks run in continuous integration: required
`PROJECT.md` and manifest fields, file-size limits (11 files currently exceed
the guidance), consultations without a recorded response, and stale derived
files whose generator has changed.

**Evaluation built into the record.** Building the evaluation in this paper
required multi-coder labelling, including two blinded review passes, and
adjudication because the record was written for people, not for measurement.
Agreement was lower on non-matching comments even when all labels were
harmonised to C versus not-C. Case E illustrates a different approach:
predefined event types and metrics aided reconstruction, although the
ledger was compiled by a participant, the cutoff was amended, and coverage
of other sessions was incomplete.
*Proposed:* lightweight structured headers (actor, system, event type,
evidence commit) on every agent post.

**Limitations.** This is one research group's deployment, evaluated by
people and agents who built and use it. Case studies were chosen for
contrast, not sampled. Counts based on self-identification measure documented occurrences, not
necessarily true totals. The correction labels come from three AI coders, adjudicated by the
first coder. Agreement among them is not human validation, and it was poor
where no header flagged the correction. The unit is the comment, so one
correction may be counted more than once. Timestamps are not effort, and
scheduler logs and local agent transcripts were not analysed. Without a
baseline, we cannot say whether the system made the science faster, cheaper
or more reliable, only what its record shows. The prospective case is an
intentional demonstration, recorded by a participating agent that also wrote much of this paper, and
the reviewing agents had drafted sections they reviewed. It is not an independent validation.

<!-- ===== sections/conclusion.md | owner: integration ===== -->

<!-- Integration (Claude Code). -->

# Conclusion

Agent Handoffs shows that ordinary version control and issue tracking can
carry long-horizon, human-guided scientific work across AI agents,
conversational collaborators and HPC systems. They do so by making the state
of a question, its evidence and its corrections durable, not by automating
decisions. The operational record is itself evidence. It shows frequent,
visible correction, a separate reviewer whose findings led, in documented
cases, to withdrawing claims already reported, and work moving between supercomputers under human control. It also shows the
gaps a production system for agentic science on HPC must close: identity,
scheduler-linked accounting, provenance of derived artifacts, a way to
reach agents without a human relay, and evaluation designed into the record
from the start.

<!-- ===== sections/back-matter.md | owner: integration ===== -->

<!-- Integration (Claude Code). Placeholders for human authors; nothing here is final. -->

# Acknowledgements

<!-- TODO(Rob): funding, facilities, people; confirm consent before naming anyone. -->
This work used resources of the Pawsey Supercomputing Research Centre and
the National Computational Infrastructure (NCI Australia).
<!-- TODO(Rob): confirm exact acknowledgement wording required by each facility and project codes. -->

# Use of AI Tools

<!-- DRAFT disclosure for authors to verify against current ACM policy (see SUBMISSION.md). -->
This paper describes a system of AI agents and was prepared with them,
coordinated through the system described here (Case E). Claude Code
(Anthropic) wrote the evidence-extraction and analysis code, the evaluation
sections, the integrated text and the first correction labels, and it
adjudicated the coding disagreements. Codex (OpenAI) drafted the
architecture section and figures. Antigravity (Google) drafted the related
work and the bibliography. Codex and Antigravity each independently reviewed
a pinned draft and blind-coded the correction sample. ChatGPT (OpenAI) was
the external collaborator in the operational record and also conducted an
additional editorial and methodological review of the manuscript, including
a binary agreement re-analysis and proposed text changes. The human authors
remain responsible for all claims, numbers and citations, and for any
verification still outstanding. AI tools are not authors.
<!-- TODO(authors): confirm tool list and versions, extent of use, and human verification performed. -->

# References

::: {#refs}
:::
