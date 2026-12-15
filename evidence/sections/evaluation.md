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

**Deployment.** The system has been used by one research group from 27 August
to 14 December 2026 (the freeze date of this analysis), across 20 project
directories that range from infrastructure engineering to microbial genomics
and structural bioinformatics. <!-- E01, E02 --> Requesting agents were Claude
Code and Codex CLI sessions running on two national HPC systems with different
schedulers and accelerators: Setonix (Pawsey; Slurm; AMD MI250X) and Gadi
(NCI; PBS; NVIDIA GPUs). The external collaborator was predominantly ChatGPT.
A separately authenticated automated reviewer (Codex code review) was invoked
on pull requests. Twenty of the 44 issues reference both HPC systems. <!-- E05 -->

**Evidence and freeze.** We analyse the repository as a retrospective
operational record, frozen at one commit (`1a8ca52`; the full hash, cutoff
and inclusion rules are in the artifact's methods supplement). GitHub records count if they were
created at or before that commit's time (14 December 2026, 04:24 UTC).
Extraction ran 30 minutes later, so text edited after creation appears in
its extracted form. A read-only script extracts Git history and the GitHub
issue, comment, pull-request and review records, and emits aggregate tables
without comment text or titles. *Comments* (779) are records from GitHub's
issue-comment interface: 719 human-account comments on issues, 35 on
pull-request conversations, and 25 by the automated reviewer. The reviewer's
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
were coded by three AI coders. The two review agents coded the shuffled,
unlabelled kit blind. The first author's agent had coded earlier, knowing
which stratum each comment came from; it assigned C/F/N and a trigger to
header matches but only a binary label, without trigger, to the sample.
The reviewers assigned C (announces a correction), F (follows up one) or N
(neither), with a trigger for each C. Trigger agreement is conditional on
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

**What cannot be measured.** Three properties of the record limit evaluation,
and we state them up front.

1. *Attribution.* Agents, the external AI's relayed text and the human
   investigator all post under one GitHub identity (754 of 779 comments; 611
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

**Volume and horizon.** Over 15.5 weeks the repository accumulated 614 commits
on 80 distinct days, 44 issues, 779 comments and 16 pull requests. <!-- E01, E03 -->
Every full week had activity, though volume varied widely: 13–129
human-account comments and 3–100 commits per week (Figure {{fig:weekly}}). Individual
issues were mostly short (median span 1.9 days, IQR 0.2–10.4), but 23
accumulated at least 10 comments and 11 were active on five or more distinct
days (max 36 days, 104 comments). Commits to a single project span up to 70
days. <!-- E04 --> These spans show when records were made, not continuous
work or how sessions resumed. Cases A and B show resumption directly. The
record is consistent with a long horizon held mainly in *project* state
across many consultations, rather than in single long-running exchanges.

![Weekly Git commits, human-account issue and pull-request comments, and the
automated reviewer's conversation comments (not its 47 inline findings),
27 Aug–14 Dec 2026 (freeze). Counts are records, not effort.](../../manuscript/figures/fig_weekly_activity.pdf){#fig:weekly}

**Correction-announcing comments are visible** (Figure {{fig:correction}}). Of the 79 header matches, 62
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

::: figure fig-correction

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

Table {{tbl:cases}} summarises three longitudinal cases (A, B, E) and the aggregate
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

**B: A persistent error converted into durable policy** (Figure {{fig:caseB}}). An agent reported a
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

::: figure fig-caseB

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

**E: Preparing this paper (prospective self-study with a reconstructed baseline; Figure {{fig:caseE}}).** The investigator created the
project and its tracking issue, then pasted the same brief into three agent
sessions (Claude Code, Codex and Antigravity). The first author's agent
compiled an event ledger with predefined metrics from the posted records and
its own session; the other agents' local sessions were not observed. This is a participant-observed case with incomplete visibility into the
other agents' work. Codex and Antigravity
also authored sections that they later reviewed. We report three windows
separately <!-- C-E2 -->: a reconstructed *baseline* before the ledger began
(⟨BASE_N⟩ events); a *drafting* stage (⟨DRAFT_N⟩ events); and a
*review and revision* stage, which runs from the investigator's review
decision to the ledger cutoff at ⟨CUTOFF⟩ (⟨REV_N⟩ events). The cutoff and
the split into stages were fixed by dated protocol amendments after some of
these events had been observed. Final integration and delivery of this draft
fall after the cutoff and are not counted.

*Baseline and drafting.* Within eight minutes each agent had claimed a
different work package on the issue and begun work on its own branch. The
branches changed disjoint sets of files. <!-- C-E1 --> The agents worked
largely in parallel. Agent records explicitly addressing another agent
numbered ⟨BASE_M3⟩ in the baseline and ⟨DRAFT_M3⟩ in the drafting stage;
⟨PRE_USE⟩ cited another agent's output. Two agents hit the same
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
not say how it was started. The stage holds ⟨REV_HUMAN⟩ human decisions or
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

::: figure fig-caseE

**Failures and gaps.** The record also shows the following, which we treat as
design requirements rather than anecdotes <!-- D-1..7; D7 is the convention drift under Protocol adherence -->:

- consultation answers that never returned to the shared record;
- an agent that missed an answer held for 11 days in a local continuity file;
- an unrequested agent comment withdrawn for exceeding its remit;
- a monitoring pipeline that silently left a state file 12 hours stale;
- stale filesystem-quota readings;
- external side effects that required human-held credentials.
