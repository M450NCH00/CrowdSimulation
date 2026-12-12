# Work Log — Issue #193: RF-71: the stand-off re-ask with re-asks one at a time (round 2's passage, thinking off)

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/193
**Branch:** feat/193-rf71-standoff-one-at-a-time (cut from `feat/190-rf70-standoff-reask`, PR #192, stacked on #191 and
#188; this branch's PR targets #192's branch until those merge)
**Started:** 2026-12-12 07:02 UTC

## Understanding the issue
- RF-70 (#190): the stand-off re-ask closed RF-69's gap, but the gate stayed at 7 of 32. Asked at the same moment on
  the same state, both agents went in 28 of 46 stand-offs, so deadlocks became collisions (37 to 45).
- RF-65 (#178) fixed round 1's version of the mirroring (both changing side at once) by asking one at a time.
- The user's choice (2026-12-12): "Yes set that up, with thinking off": combine the two on RF-70's sessions.

## Plan
1. Config `configs/resolution/rf71_round2_passage_standoff_one_at_a_time.yaml` (RF-70's plus `reask_one_at_a_time`,
   `reask_delay_s` 1.0), tests, mock rehearsal, estimate.
2. The user's approval and cap; checks; a 10-session pilot with RF-68's stop rule; the rest.
3. Analysis against RF-70 and RF-68; report; PR.

## Progress log
### 2026-12-12 07:02 UTC - config and tests
- Issue #193; config as planned (cap 0.0 until approved). No new code: the one-at-a-time check already counts a
  stand-off (#190).
- `tests/test_rf71_standoff_one_at_a_time.py` (3): RF-71 is RF-70 but for the two re-ask options, name and cap (same
  sessions; the run order is shuffled per experiment, so compared as sets); at RF-69's recorded stand-off, RF-70 asks
  both at 2.1 s, RF-71 asks the drawn one and the other 1 s later. RF-65's and RF-70's "every earlier config leaves it
  off" tests now skip RF-71's config too; `test_ethnicity` lists it. With `test_rf70_standoff_reask` and
  `test_rf65_stagger`: 23 passed.
- Mock rehearsal started.

## Open questions / risks

## Summary (fill in at the end)
