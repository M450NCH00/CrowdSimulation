# Work Log — Issue #164: RF-58, Step 2 on the current set-up: extract the rules from RF-57's two runs

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/164
**Branch:** feat/164-rf58-extract-rf57 (cut from `origin/main` after PR #163 merged)
**Started:** 2026-11-29 09:55 UTC

## Understanding the issue
- Step 2 of track #55: find the rules behind how the agents resolved head-on meetings, on the current
  set-up, with RF-11's method (#66, `docs/rule-extraction.md`).
- The user's choice (2026-11-29, from my recommendation): pool RF-57's two runs. Run 1 is equal speeds;
  run 2 puts one walker at 1.48 m/s and the other at 1.10 m/s. Both use the same people and
  `resolve_factors_v3`. RF-55 is left out because its persona line names the behaviour.
- What RF-11's code cannot do as it is:
  - `extract_v1`'s system text describes the old set-up: the independent condition, deciding once, up
    to three times when talking. The template is frozen, so a new version is needed.
  - The agent table has no speed. The agents are told their own speed and the other's (`resolve_v12`).
    A rule "the faster one goes first" compares two columns, but `predict` compares a column with a
    value only, so a derived column is needed (faster, slower or same).
  - For the silent condition, `signalled` would read "no" where it should be "n/a" (no signal is
    possible).
- Constraint: `extract_v1` and RF-11's configs must keep behaving exactly as before.

## Plan
1. `extract_v2` (new, frozen): RF-11's task and reply format, with the system text for the silent
   condition and deciding again, and three new column meanings: `own_speed_mps`, `other_speed_mps`,
   `speed_vs_other`. The template declares `column_set: 2`; `extract_v1` (no field) stays column set 1.
2. `negsim/extraction`: the column set follows the template (table, prompt, `predict`'s readable
   columns, the stored tables). `signalled` is `n/a` in the silent condition.
3. Config `configs/extraction/rf58_round1_head_on.yaml`, tests (v1 unchanged, v2's columns), a mock
   rehearsal, and a cost estimate.
4. Ask the user for approval and a cap; record them in `CLAUDE.md`; pilot off-peak; run; report.

## Progress log

## Open questions / risks

## Summary (fill in at the end)
