---
name: performance-optimization
description: Use when planning, reviewing, or executing an algorithm, ML, CV, video, batch, or benchmark experiment before a potentially expensive run, or when repeated computation, candidate-by-replay loops, missing caches, hotspot loops, N+1-style operations, CPU, memory, or I/O bottlenecks may affect runtime.
---

# Algorithm Experiment Performance Optimization

Treat performance as an evidence problem: measure the real cost, find the
load-bearing computation, make the smallest output-preserving change, and
measure again. A faster result that changes the algorithm's output is a new
experiment, not a performance win.

## Preflight before execution

Write a compact preflight before every algorithm experiment. State:

| Field | Required decision |
| --- | --- |
| Question | What decision will this run answer? |
| Scale | Videos/items, frames/steps, candidates, seeds, and repetitions |
| Cost path | Loop nesting and an order-of-growth estimate |
| Reuse | Inputs or intermediate states independent of the inner loop |
| Baseline | Representative small run and its wall time, memory, or I/O measurement |
| Decision | Run, redesign, or `NOT_APPLICABLE` with a reason |

For example, flag `for candidate: replay(video)` when replay does not depend on
the candidate. Prefer one causal replay per video, retaining the required
snapshots or trajectories, then evaluate candidates from those immutable
intermediates. Do not cache state whose validity depends on the candidate,
configuration, input hash, or temporal prefix without recording that key.

## Measure, identify, fix, verify, guard

1. **Measure** — use a representative input and record the command, inputs,
   machine constraints, repetitions, wall time, peak memory, and relevant I/O.
2. **Identify** — account for dominant loop products such as
   `videos × candidates × frames × seeds`; inspect repeated decode, inference,
   replay, allocation, serialization, and reload work before micro-optimizing.
3. **Fix** — choose the smallest change that removes measured repeated work:
   one-pass collection, immutable snapshot reuse, batching, streaming, or an
   explicit cache with an invalidation key.
4. **Verify** — compare before and after on the same inputs and conditions.
   Require the experiment's correctness gate first (exact operator/output
   equality when required; otherwise its declared semantic comparison), then
   require an improvement beyond run-to-run noise. Keep one change at a time.
5. **Guard** — retain the benchmark command and result ledger. Record kept and
   rejected attempts so an unproductive change is not retried as a new idea.

## Stop conditions

- Do not start a full-scale run when an independent inner-loop computation
  causes repeated full input traversal and a reuse plan is available.
- Do not claim a speedup from a single noisy measurement or a different input,
  cache state, seed set, or correctness contract.
- Revert an output-preserving optimization that is slower, inside noise, or
  invalidates the comparison; retain its negative evidence in the ledger.
- A tiny smoke test may be `NOT_APPLICABLE`, but record why rather than silently
  skipping the preflight.
