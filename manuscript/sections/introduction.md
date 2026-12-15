<!-- Integration (Claude Code). Citations: only keys present in references.bib. -->

# Introduction

Language-model agents can now plan, call tools and act on software and
laboratory systems [@yao2023react; @boiko2023coscientist; @yang2024sweagent],
and several systems aim to automate parts of the scientific process end to end
[@lu2024aiscientist; @huang2025biomni]. Much real investigation, however, is
long-horizon in a different sense. It is not one long unattended run but many
short sessions over weeks, in which hypotheses are revised, controls fail and
are repaired, computations move between machines, and a human decides what is
worth the compute, what may be shared and what is true enough to report.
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
needs to recover (Figure {{fig:horizon}}).

::: figure fig-horizon

This paper examines that record. We do not report the scientific results
the system supported. Instead, we treat its repository, 779 issue and
pull-request comments and Git history as operational evidence, and ask three
questions:

- **RQ1, continuity:** does the shared record let later sessions, other
  agents and other machines pick up a question where it was left?
- **RQ2, correction:** what correction-announcing comments are observable, what
  prompts the corrections, and what does the record fail to capture?
- **RQ3, authority:** where do humans direct or gate the work, and can the
  record show who acted?

The aggregate analysis is retrospective, over a frozen 15.5-week record. A
separate prospective case covers a later, bounded interval: the preparation
of this paper, recorded by participating agents as it happened.

Our contributions are:

1. **An architecture and handoff protocol** built from Git and GitHub
   primitives. It separates durable project context, consultation-specific
   evidence, issue dialogue and local authority over data and execution
   (Section "Architecture and Handoff Protocol").
2. **A descriptive evaluation from the operational record.** It uses frozen
   denominators, two blinded coding passes with adjudication, and
   explicit missingness, plus three longitudinal cases and an audit of
   automated review. One case is a prospective study of how this paper was
   prepared (Sections "Deployment and Evaluation Methods" to "Case
   Studies").
3. **Lessons and limitations for HPC agent systems**: identity and
   permissions, scheduler integration, provenance of derived artifacts,
   concurrent agents and evaluation. We separate what the record demonstrates
   from extensions we propose (Section "Discussion: Lessons for HPC").

We make no claim of autonomy or of productivity gains. The evaluation is
observational. Its authors built and use the system, and the AI agents that
worked in it also drafted, coded and reviewed this evaluation.
