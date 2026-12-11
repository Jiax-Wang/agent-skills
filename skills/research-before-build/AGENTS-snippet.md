# Research-before-build integration

Merge the following additions into the matching sections of AGENTS.md; preserve its existing rules. This file is a partial integration template, not a replacement for AGENTS.md.

## 1. Validate Before Acting

For algorithm research and technical selection:

* Load and follow `research-before-build` at `~/.agents/skills/research-before-build/SKILL.md` before starting a new algorithm, model, or detection method, choosing an algorithmic approach, redesigning a major component, or introducing a core mechanism. This includes mechanisms proposed by the assistant.
* Start from the current problem and constraints; do not require a final architecture. When a new failure hypothesis emerges, research only the affected mechanism. Use the skill's verification workflow as needed for existing methods, product claims, or originality claims.
* Reuse existing research and failed-experiment records first. If the question, mechanism, and constraints have not changed, continue the agreed implementation without repeating searches or requiring the skill to be reloaded.
* Skip this workflow for parameter tuning, ordinary bug fixes, logging, visualization, or explanations of existing formulas. If the work introduces a new core mechanism, apply incremental research.

## 2. Simplicity First

* For factual verification, report what the evidence supports and what remains unknown. Propose an experiment only when a development decision depends on uncertainty that the experiment can resolve.

## 3. Surgical Changes

When using external research:

* Finding a similar approach does not authorize an architectural rewrite or reopening a stopped line of work. Preserve the scope of existing authorization.
* Use anonymized, general technical concepts in external queries. Keep complete unpublished designs and sensitive project material in the authorized local context.

## 4. Goal-Driven, Evidence-Checked Execution

When research is part of the task:

* Follow the skill's search budget and stop when the evidence is sufficient for the current decision. Record coverage gaps and continue authorized work; exhaustive research is not an experiment approval gate.
* If the user prohibits network access, use local sources and do not repeatedly request permission to go online. Loading a skill does not itself require a new external search.
* If the skill or external search is unavailable, state the actual limitation and continue work that remains possible. Do not claim research was completed or imply that follow-up searches will happen in the background.
