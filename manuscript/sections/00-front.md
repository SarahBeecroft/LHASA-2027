---
title: "Coordinating Long-Horizon Agentic Science with GitHub"
subtitle: "Working draft. Markdown-first (#61). Not for submission."
author:
  - "AUTHOR LIST TO BE CONFIRMED BY ROB (see SUBMISSION.md)"
keywords: [agentic AI, long-horizon scientific discovery, HPC, human-in-the-loop, provenance, Git]
bibliography: references.bib
link-citations: true
---

<!-- Integration (Claude Code, lhasa-manuscript-claude). Title agreed by Rob 2026-12-14 (#61 7689472323); use it verbatim in LaTeX and the submission form.
Abstract: plain text, <=250 words; tools/assemble.py checks the count.
Every number here appears in evidence/sections/evaluation.md and evidence-register.tsv (E01-E10). -->

# Abstract

Scientific investigations rarely follow a fixed pipeline. They span many
sessions, revise hypotheses as evidence accumulates, cross computing systems,
and depend on human judgement about scope, compute and disclosure. We describe
Agent Handoffs, a lightweight system that uses ordinary Git and GitHub
primitives to carry durable project context, compact evidence snapshots and
issue-based dialogue between command-line AI agents on HPC systems, an
external conversational AI, and a human investigator. Local workspaces remain
authoritative for data and execution.

We evaluate it descriptively from its own operational record: 15.5 weeks
across 20 projects and two national supercomputers, with 614 commits, 44 issues and 779 comments. Corrections are visible in the shared record. Of 79 comments with correction headers, 62 announce a correction.
A random sample of the remaining comments suggests that most correction-announcing
comments carry no such header. A separate automated reviewer's 47 findings drew 46
accepting replies; 43 cite a commit that modifies the flagged file. Cases trace a
cross-system handoff that led to a new GPU rendering backend under
human-gated release, and a naming error that persisted across sessions
before becoming shared agent policy. A prospective case follows three agents
preparing and cross-reviewing this paper. The record also exposes limits:
most actor identities are not machine-readable, some decisions and prompts travel
through unrecorded channels, conventions drift, and no baseline supports
causal claims. We distil lessons for agentic science on HPC: identity,
provenance, scheduler-aware state, authority for external actions, and
evaluation built into the record.
