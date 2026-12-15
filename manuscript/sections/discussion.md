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
say who acted. Table {{tbl:capabilities}} separates what the record demonstrates from what we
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
