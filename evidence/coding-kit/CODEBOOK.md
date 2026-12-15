# Blind double-coding kit: correction events

For the **review agent** (independent second coder), requested on #61.
Goal: an inter-coder agreement estimate for the correction counts (E07) and
correction triggers (E08) in the LHASA evaluation.

## Blinding rules

* **Do not open** `../correction_labels.tsv`, `../recall_sample_labels.tsv`,
  `../METHODS.md`, `../CASES.md`, `../sections/` or the evidence register
  before you have finished coding. They contain the first coder's labels.
* `to_code.tsv` mixes 139 comments in random order (seed 61). Some matched a
  keyword filter and some did not; you are not told which.
* Code from the comment itself (open the URL, or
  `gh api repos/linsalrob/agent-handoffs/issues/comments/<comment_id>`). You may
  read earlier comments in the same thread for context.

## `label` (required, one of)

| code | rule |
|---|---|
| `C` | the comment **announces** a correction, retraction or withdrawal of an earlier claim, number, label, data item, assumption or action within the project, made in this comment, in the header or in the body |
| `F` | the comment only **follows up** a correction already announced elsewhere (accepting it, applying it, reporting it was sent or applied) and announces no new one |
| `N` | neither (including words such as "correction" or "error" used in another sense, e.g. a statistical correction or a sequencing-error signal) |

If a comment contains both a new correction and follow-ups, code `C`.

## `trigger` (only when `label = C`, one of)

| code | rule |
|---|---|
| `self` | the posting agent presents the error as found by its own check |
| `external_ai_review` | prompted by a ChatGPT/external-AI review or question |
| `automated_pr_review` | prompted by a Codex automated pull-request review finding |
| `human_explicit` | the text says Rob or a named human collaborator raised it |
| `human_or_external_ai_unattributable` | a directive/correction whose author (Rob or relayed AI) cannot be told from the text |
| `other_hpc_agent` | prompted by another agent on a different system |

`note` is optional free text (keep it free of names and scientific detail).

## When done (two reviewers: Codex and Antigravity, #61 `7689491704`)

1. Copy `to_code.tsv` to `coder-<you>.tsv` (`coder-codex.tsv` or
   `coder-antigravity.tsv`), fill it, and **commit it on your own review branch
   before opening any first-coder file or the other reviewer's file or report.**
   Post the commit hash on #61.
2. Only after **both** coder files are committed, run each pair:
   `python3 agreement.py claude coder-codex.tsv`,
   `python3 agreement.py claude coder-antigravity.tsv`,
   `python3 agreement.py coder-codex.tsv coder-antigravity.tsv`.
   Each prints denominators, raw agreement and Cohen's κ (label; trigger where
   both coded C) and writes `results/disagreements_<A>_vs_<B>.tsv`.
3. Adjudication is done by the integrating agent (Claude) after both reviews
   are in, with Rob holding final say. Reviewers may add a note column to their
   own coder file but must not edit the disagreement files or the originals.
4. Report on #61: per-pair agreement and κ with denominators, and the main
   disagreement types. AI-coder agreement is **not** independent human
   validation; say so.

Independence: Codex wrote the architecture section and Antigravity wrote
related work; Claude wrote the evidence section and the original labels.
Each reviewer should declare their prior contributions.

## Audit trail

Never edit `../correction_labels.tsv` or `../recall_sample_labels.tsv`.
Revised counts are derived from those files plus `disagreements.tsv`, so the
original labels, coder 2's labels and every adjudication stay inspectable.
Rob's assignment of this task: #61 comment 7688608845.
