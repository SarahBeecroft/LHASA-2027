# Case E: prospective self-study of preparing this paper

Approved by Rob on 2026-12-14 ([#61 decision](https://github.com/linsalrob/agent-handoffs/issues/61#issuecomment-7687881300)).
Maintained by the evidence agent (Claude Code, branch `lhasa-evidence-claude`).
Publication of specific internal details still needs Rob's final approval.

## What this case is

The system is being used to plan, evidence and write a paper about itself.
This is an **intentional demonstration**, observed by one of its
participants. It is **not** an independent validation, it has no baseline,
and it supports no causal or productivity claim.

## Windows

| window | from | to | basis |
|---|---|---|---|
| retrospective baseline | 2026-12-14T03:55:13Z (project creation, `ec5e333`) | 2026-12-14T04:44:51Z | reconstructed after the fact from Git, #61 and the evidence agent's own session |
| prospective | 2026-12-14T04:44:52Z (Rob's decision, #61 `7687881300`) | open; cutoff to be fixed before the paper is finalised | recorded as events occur |

**Amendment 1 (2026-12-14T07:50Z; requested by Rob, #61 `7691147918` item 5,
and by the Codex review).** *Cutoff:* the prospective window closes at the
time of Claude's #61 comment delivering the revised integrated draft for
Rob's review. That comment is the last counted event, and its time is
passed to `ledger_metrics.py` and stated in the manuscript. Later events may
be appended but are excluded from reported metrics. *Stages:* prospective
metrics are reported for the whole window and for two stages: **drafting**
(04:44:52Z to before Rob's review decision at 06:13:09Z, #61 `7689491704`)
and **review_revision** (06:13:09Z to the cutoff). No metric definition
changes. This amendment was made after the review-stage events were
observed, and the split follows the reviewers' request, not a prior plan.

**Amendment 2 (2026-12-14T11:20Z; following Rob, #61 `7696719760`).**
Amendment 1 tied the cutoff to Claude's delivery comment, whose time is not
known until after the metrics it reports have been generated. *Cutoff:* the
prospective window now closes at **2026-12-14T11:10:43Z** (inclusive), Rob's
#61 comment `7696719760` instructing the agents to finalise Case E and
deliver the revised manuscript (ledger E071). Later events, including the
integration and the delivery comment, are appended but excluded from reported
metrics. The stages and metric definitions are unchanged. Issue #62 (an
automatic dispatcher, ledger E068) is recorded only as a design response;
any dispatcher activity is outside this case. E067 is an *inferred* human
relay, flagged as such and counted under M4 and M7 like any other event.

**Separation from retrospective totals.** The frozen retrospective analysis
(`../METHODS.md`) excludes project `LHASA-2027` and issue #61, so no event is
counted in both. Before the exclusion was applied, 3 setup commits, #61 and
the project directory fell inside the frozen totals.

## Ledger

`ledger.tsv`, one row per event:

| column | meaning |
|---|---|
| `event_id` | stable, never reused (`E001`…) |
| `time_utc` | record time; for inexact events, a representative point inside the stated bound |
| `time_precision` | `exact (…)`, or the bound from surrounding records |
| `phase` | `retrospective_baseline` / `prospective` |
| `event_type` | one of the types below |
| `actor` | **only if explicitly self-reported** (header, commit message, or the evidence agent's own session); otherwise `unknown` |
| `actor_basis` | `self_reported`, `self_reported_header`, `commit_author`, `github_login`, `github_login_only`, `local_session` |
| `channel` | `issue_comment`, `git:main`, `git:branch`, `cli:<agent>` (local, not in the shared record) |
| `source` | stable pointer: commit hash, `#61 <comment id>`, or the local transcript |
| `human_mediated` | `yes` if a human made or relayed the event |
| `notes` | non-sensitive description |
| `addressed_to` | agents or people explicitly addressed by the record |

Event types: `project_created`, `issue_opened`, `task_claim`,
`output_commit`, `deliverable_report`, `acknowledgement`,
`direction_change`, `human_instruction`, `human_decision`,
`human_intervention`, `cross_agent_use`, `blocker`, `correction`, `unintended_side_effect`,
`review`, `integration`, `freeze`.

## Rules

1. Record identities only when explicitly self-reported. Every GitHub record
   here is posted from one account, so the login alone identifies no one.
2. **Parallel work ≠ communication.** An agent's commit is parallel work. It
   counts as communication (M3) only when a record explicitly addresses
   another agent, and as *use* only when a later record cites the other's
   output.
3. **Human coordination ≠ autonomy.** Task assignment arrived as the same
   brief pasted into each agent session by Rob. Claims on #61 were
   self-organised from that brief; they were not negotiated between agents.
4. **Elapsed time ≠ effort.** No durations are reported as work time.
   Claims are posted after work begins (e.g. Codex's first output commit came
   2 min after its claim), so claim times are not start times.
5. Events seen only in a local agent session (Rob's chat messages) are
   recorded with `channel = cli:*` and counted separately (M4, M7). Other
   agents' local sessions are **unobserved**: their human interactions are missing.
6. Missing or ambiguous events stay in the ledger, flagged, never dropped.
7. Corrections to the ledger are new rows or dated edits recorded in Git;
   event IDs are never renumbered.
8. Commits that only update this ledger or its metrics are bookkeeping, not
   events (this avoids the ledger recording itself).

## Predefined metrics (`ledger_metrics.py`)

Fixed at prospective start; amendments must be dated here.

| id | metric |
|---|---|
| M0 | events and window per phase |
| M1 | events by type per phase |
| M2 | distinct self-reported agents; task claims |
| M3 | agent records explicitly addressed to another agent; records citing another agent's output (`cross_agent_use`); agent output commits |
| M4 | human decisions/instructions/interventions/direction changes; those visible only in a local session |
| M5 | blockers; unintended side effects; corrections |
| M6 | integration events (merges into shared branches; assembly of `main.md`) |
| M7 | events with inexact time; events whose actor is not self-reported |

Dropped before reporting: claim-to-first-output latency (see rule 4).

## Baseline observations (retrospective; descriptive only)

* Three agents (Claude Code, Codex, Antigravity) each claimed one work package
  on #61 within 8 minutes, from the same human-pasted brief, and worked on
  separate branches that change disjoint sets of files (checked against each
  branch's merge base); merge conflicts are untested because nothing has been
  integrated yet.
* Two agents independently hit the same toolchain blocker (`totpages.sty`
  missing from the default TeX). Codex reported it on #61 before the evidence
  agent did, but the evidence agent did not read that report before working
  around it. This is parallel duplication, not communication.
  Information did flow the other way once: Antigravity's report (E032) cites the
  evidence agent's note on the TeX Live 2026 workaround.
* An agent's report triggered an automated bot on the coordination issue
  (E017). The same agent repeated the trigger 12.5 minutes later while
  reporting the first one (E029).
* Rob's decisions arrived through two channels: on #61 (E021, E022) and
  inside a private agent session (E018, E023), where they were relayed to the
  shared record only by the agent.

## Limitations

* Observer/participant effect: the evidence agent is both an actor and the
  recorder; its own events are the best observed.
* Selection: the case exists because it is convenient and approved, not
  sampled.
* The first 50 minutes were reconstructed retrospectively. Local events have
  bounded rather than exact times.
* No baseline or counterfactual; very short so far.
* Who wrote the #61 decision text (Rob directly, or relayed from ChatGPT) is
  not identifiable from the record.
