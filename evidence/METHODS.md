# Evidence audit: methods, definitions and limitations

Work package: **Evidence audit** (issue #61), Claude Code (Opus 5.5) on Setonix.
Status: **draft for Rob's review**. Nothing here is cleared for publication
until marked so in `../evidence-register.tsv`.

## Freeze

| item | value |
|---|---|
| Repository | `linsalrob/agent-handoffs` (private) |
| Freeze commit | `1a8ca525ca6bb710c1d8b7353dda42a26dc630c8` ("adding slides") |
| Cutoff | `2026-12-14T04:24:36Z` (author/committer time of the freeze commit) |
| Extraction | `2026-12-14T04:54:44Z`, `extract_evidence.py` v1.2.0 (`derived/summary.tsv`) |
| Inclusion | records with `created_at <= cutoff` (inclusive), filtered in code |
| Excluded | project `LHASA-2027` and issue #61: the prospective self-study (Case E, `CASES.md`) is kept out of retrospective totals so no event is double-counted. This removes 3 commits, 1 issue and 1 project. A commit is excluded only if **every** file it touches is under an excluded project; commits that touch both excluded and other paths, and commits with no file list (merges), are kept. |
| Window | first commit 2026-08-27 → cutoff (≈15.5 weeks) |

Only GitHub records created at or before the cutoff are counted. This
excludes the LHASA coordination comments on #61 itself, which were
posted after the freeze.

## Sources and reproduction

```sh
cd projects/LHASA-2027/shared/evidence
python3 extract_evidence.py --repo ../../../.. --freeze 1a8ca52 \
    --cache <dir OUTSIDE the repo> --out derived --labels correction_labels.tsv \
    --exclude-project LHASA-2027 --exclude-issue 61
python3 make_figures.py derived
```

* Git: `git log 1a8ca52 --name-only`, `git ls-tree -r -l 1a8ca52`.
* GitHub REST API via authenticated `gh`, read-only: issues, issue comments,
  pull requests, PR reviews, PR inline review comments.
* The raw API cache holds full comment bodies, so it is kept outside the
  repository and is not committed. Only derived tables, with no comment
  bodies or titles, are committed. Issues and PRs are identified by number
  only. The `project` column in `issues.tsv`/`projects.tsv` holds internal
  project slugs, which must **not** appear in the manuscript without clearance.
* Re-running against the live API later will give different numbers unless the
  cutoff filter is kept (it is applied in code). Comments edited or deleted
  after the cutoff will also differ; edit history is not captured. The
  cached bodies are those returned at extraction (04:54:44Z), 30 minutes
  after the cutoff, so an edit made in that interval would be included.
  Text-based labels therefore describe comment text as of extraction, not
  as first posted.

## Definitions

| term | definition used |
|---|---|
| project | a directory `projects/<name>/` at the freeze, excluding LHASA-2027 (20) |
| handoff directory | `projects/<p>/handoffs/<id>/` at the freeze (30, in 12 projects) |
| issue | GitHub issue, excluding PRs and #61 (44) |
| comment | a record from the issues-comments endpoint, which returns both issue comments and **pull-request conversation** comments: 779 = 719 non-bot on issues + 35 non-bot on PRs + 25 by the review bot (24 on PRs, 1 on an issue). `issues.tsv` sums issue threads only (720) |
| bot finding (population) | separate endpoint (pulls-comments): 47 inline review comments that open a thread; not included in the 779 |
| issue span | issue creation → last comment before cutoff, wall-clock days. **Not effort.** |
| active day | distinct UTC calendar date with ≥1 record (commit, or issue/comment) |
| header | first non-empty line of a comment, markdown emphasis stripped |
| route header | header matching `<SRC> → <DST>` (or `->`), e.g. `CLAUDE → CHATGPT`, `GADI → SETONIX` |
| correction header | header matching `CORRECTION_RE` (correct\*, withdraw\*, retract\*, wrong, bug, error, artefact, …) |
| evidence link | link to a `blob/`, `tree/`, `commit/` or `pull/` URL in this repository |
| scheduler reference | body mentions Slurm/PBS terms (`slurm`, `sbatch`, `qsub`, `pbs`, `job id`, `sacct`, `qstat`). **Mention only; not resource use.** |
| bot finding | inline PR review comment opened by `chatgpt-codex-connector[bot]` (Codex automated review); priority from its `P1`/`P2` badge |
| accepted reply | first non-bot reply to a finding opening with fixed/confirmed/correct/agreed/"you are right" |
| `PROMPT FOR` block | the README's return-prompt convention (`### PROMPT FOR <AGENT>`) |

## Classifier validation (manual)

**Correction headers** (all 79 regex matches labelled by hand, by comment ID,
in `correction_labels.tsv`):

| label | meaning | original (Claude) | **adjudicated** |
|---|---|---|---|
| C | announces a correction/withdrawal of an earlier claim, number, label, assumption or action | 61 | **62** |
| F | follow-up to an already-announced correction (acceptance, applying it) | 11 | **8** |
| N | false positive (keyword in another sense, e.g. a statistical "size correction", "CpG error" signal) | 7 | **9** |

Adjudicated precision of the header pattern: correction-related (C+F)
70/79 = 89%; correction-announcing (C) 62/79 = 78%.

**Unit.** Every count is of **correction-announcing comments**. One
correction can be announced in more than one comment (for example by the
agent that found it and again by the issue author), and one comment can
announce several. Distinct correction *events* would need a linkage rule we
do not have, so none are reported.

**Non-match sample.** 60 comments were drawn at random (seed `20261214`,
simple random sample without replacement) from the 675 non-bot comments that
did *not* match. On the original single-coder pass (`recall_sample_labels.tsv`,
binary) 6 reported a correction in the body. After three-coder adjudication
**14/60 (23%; exact Clopper–Pearson 95% CI 13–36%)** announce a correction,
and 2 more are follow-ups. Most of the missed corrections sit below the
opening of long comments, or inside unsigned directives.

*Design-based estimate (label as such wherever used).* Scaling the sample
proportion to the 675 non-matches gives about 158 further
correction-announcing comments (95% CI ≈ 90–243). Together with the 62
header matches that is about 220 (≈ 150–305). Header matches would then be
about 28% of all such comments (≈ 20–41%). These figures assume a correctly
drawn random sample and adjudicated labels that are accurate. The interval
reflects sampling error only, not coding error. The 62 is an observed
count, not a lower bound on a well-defined total, and we report no
classifier "recall" figure, because the denominator is itself an estimate.

**Correction trigger** (C only). The original pass judged triggers from
each comment's opening text; adjudication read the full comment and its
thread (`coding-kit/ADJUDICATION.md`, rule R3: external-AI attribution
needs text that identifies the external AI).

| trigger | header matches: original (C=61) | **adjudicated (C=62)** | non-match sample, adjudicated (C=14) |
|---|---|---|---|
| self (posting agent's own check) | 36 | **31** | 7 |
| human or external AI, not distinguishable | 7 | **13** | 4 |
| automated PR review (Codex bot) | 7 | **9** | 2 |
| external-AI review (identified in text) | 8 | **4** | 1 |
| human, explicit (Rob, or a collaborator via Rob) | 3 | **4** | 0 |
| another agent (`other_agent`; the one case is same-system) | 0 | **1** | 0 |

The coders' codebook offered only `other_hpc_agent` (another agent on a
*different* system). Following Rob's decision (#61 `7696719760`), the
adjudicated category is the broader `other_agent`, with same- or cross-system
recorded separately as `agent_system`. The mapping is applied in
`adjudicate.py`; the locked coder records and `adjudication.tsv` keep the
original category. **Sensitivity:** the 12 flagged items could move the
header-match C count within 58–63 and the sample C count within 13–16
(`coding-kit/ADJUDICATION.md` § Flagged).


**Blinded review coding and adjudication.** Rob assigned blind coding to two review
agents (#61 `7688608845`, `7689491704`). Codex (`2948a98`) and Antigravity
(`d269c52`) each coded all 139 kit items (79 matches + 60 non-match sample,
shuffled, unlabelled) and committed their codes before opening the
originals. Pairwise agreement (`agreement.py`; run by Codex in `bfeab3b`,
reproduced byte-identically by Claude):

| pair | label, all 139: raw, κ | header matches (79): raw, κ | non-match sample (60): raw, κ | trigger, both C: raw, κ |
|---|---|---|---|---|
| Claude–Codex | 118/139, 0.736 | 74/79, 0.829 | 44/60, 0.234 | 52/59, 0.807 |
| Claude–Antigravity | 121/139, 0.772 | 71/79, 0.743 | 50/60, 0.422 | 46/56, 0.713 |
| Codex–Antigravity | 118/139, 0.733 | 70/79, 0.705 | 48/60, 0.518 | 55/64, 0.788 |

**Common binary endpoint (additional editorial review).** The first coder's
non-match labels were binary, unlike the reviewers' C/F/N labels. The
original table above is retained for auditability, but its three-category
comparisons involving the first coder map binary negatives to N and are
not strictly comparable across strata. Collapsing F and N to not-C for all
coders gives:

| Pair | All 139: raw, κ | Header matches (79): raw, κ | Non-matches (60): raw, κ |
|---|---|---|---|
| Claude–Codex | 121/139, 0.742 | 74/79, 0.817 | 47/60, 0.207 |
| Claude–Antigravity | 122/139, 0.756 | 71/79, 0.723 | 51/60, 0.451 |
| Codex–Antigravity | 120/139, 0.726 | 70/79, 0.683 | 50/60, 0.509 |

These values were independently recalculated from the three locked label
records, joining by comment ID. See `coding-kit/binary_agreement.py` for
a reproducible calculation. This harmonisation does not alter any labels,
adjudication, trigger counts or sampling estimates; it provides a fairer
comparison of correction-announcement detection across both strata. The
pooled comparison describes the deliberately stratified kit, not the
population of repository comments.

Claude adjudicated the 44 disputed items (`coding-kit/ADJUDICATION.md`,
`results/adjudication.tsv`). The adjudicator is also the first coder, and
12 items are returned to Rob as genuinely ambiguous. Resolving those the
other way moves the header C count within 58–63 and the sample count
within 13–16. All three coders are AI agents, so **agreement among them is
not independent human validation**. The originals are unchanged.

**Automated review replies.** These are separate outcomes, reported
separately (`verify_review_fixes.py`, `derived/review_fix_verification.tsv`):

| outcome | n/47 | how established |
|---|---|---|
| reply accepts the finding | 46 | `FIX_REPLY_RE` on the first non-bot reply, plus a visual check of all 46; 1 finding has no reply, none declined |
| reply cites a hex token | 44 | regex `[0-9a-f]{7,40}` on the first reply (extractor) |
| cited commit exists in the repository and modifies the file the finding is anchored to | 43 | `git cat-file` and `git show --name-only` per cited hash; 1 cited token is not a commit in this repository |
| fix shown correct | not assessed | findings and fixes were not re-adjudicated; acceptance may include over-acceptance |

**`[Ask …]` issues.** Of 9 issues titled `[Ask ChatGPT]`, 7 contain a
recorded external-AI response or review (judged by reading; #3, #7, #22, #36,
#47, #50, #53). Two (#5, #9) have no comments: any answer went through a
paste-back prompt only and is **missing from the record**.

## Attribution limits (important)

* **Actor identity is not machine-readable.** 754/779 comments and 611/614
  commits (git author names `linsalrob`, `Rob Edwards`, `Robert Edwards`,
  `Robert A. Edwards`) are recorded under one human identity, whether
  written by Rob, a CLI agent (Claude Code or Codex on Setonix or Gadi), or
  pasted from ChatGPT. The only separately authenticated actor is the Codex
  review bot (25 comments, 47 inline findings).
* Actors self-identify in headers only partly: 97/754 non-bot comments carry
  an explicit route header, 171 name an agent, 161 name an HPC system, and 465
  name neither. Per-actor counts are therefore **lower bounds**, and per-agent
  productivity or error rates **cannot** be computed from this record.
* Human interventions cannot be counted reliably. 57 headers reference Rob,
  but directives written by Rob and relayed by ChatGPT (e.g. "Rob approves …")
  are indistinguishable from the account alone. Case-level evidence is
  preferable.

## Other limitations

* Git and issue timestamps measure **when records were made**, not active
  agent, compute or human time. Sessions are not logged centrally, so the
  number of distinct agent sessions is unknown.
* No scheduler accounting was extracted. Job IDs and SU figures appear in
  comment narratives (121 comments mention scheduler terms), but per the
  writing brief, HPC usage must come from `sacct`/PBS logs, which are not in
  this repository. Any resource figure in the paper must be labelled as
  agent-reported.
* Local agent logs (`.agent/CONTINUITY.md` files, CLI transcripts) are
  outside this repository and were not examined. One case shows a continuity
  file holding an answer an agent missed (#12), so these files matter, but
  they are not part of this audit.
* Retrospective, single-group, purposive record: **no baseline**. Nothing here
  supports a causal claim about productivity, speed or error reduction.
* Selection: case studies were chosen for illustrative contrast (see
  `CASES.md`), not sampled.
* Policy adherence is mixed and should be reported, not hidden: 4/20 projects
  lack `PROJECT.md`; the repository is 371.3 MB with 11 files above the README's
  5 MB guidance, a guideline rather than an enforced limit (including third-party PDFs and a 45 MB git bundle), against
  the README's "the repository should stay small"; 8/20 projects have no
  `handoffs/` directory and record evidence elsewhere (`results/`, `shared/`).
