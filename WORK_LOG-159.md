# Work Log — Issue #159: RF-56, RF-40, RF-54, RF-55 and RF-53's thinking pilot against the human targets

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/159
**Branch:** feat/159-rf56-human-targets-recent (cut from `feat/157-rf55-short-moved`, since RF-55's PR #158 is
not merged yet and its runs are only on that branch; the PR targets it)
**Started:** 2026-11-29 03:20 UTC

## Understanding the issue
The user asked (2026-11-29) which method to use for experiments and rule extraction; I recommended
`resolve_v12` (RF-55) and listed checks to make first. The first one, chosen by the user: measure the
recent runs against RF-37's human targets, since resolving more is not resolving like people.

RF-37 (`negsim/human_targets/`) measured Step 1's agents on the `plan_only` replays of the sessions the
plans alone resolved (RF-10, RF-30). Here the subjects are the silent design sessions (every repeat, no
counterfactual pair, as RF-54 and RF-55 compared them) of RF-40, RF-54, RF-55, and RF-53's stage 2 pilot
(repeat 1 only, thinking on).

No model call, USD 0.

## Plan
1. A new module `negsim/human_targets/recent.py` that builds RF-37's `Subject`s from these runs and
   reuses `evaluate` and the judge unchanged; RF-37's and RF-38's code paths are not touched.
2. A paired table: sessions resolved in RF-40 and in RF-55 (and RF-54), per-pair measures compared by
   the Wilcoxon signed-rank test (pass distance, lateral deviation, start of turning, speed change).
3. Report in `llm_negotiation/runs/rf56_human_targets_recent/`, tests, README rows.

## Progress log

### 2026-11-29 03:20 UTC — start
- What I did: issue #159 created, branch cut, this log.
- Next step: the module.

## Open questions / risks
- The subjects are *resolved* sessions only, so a run that resolves more contributes different (perhaps
  harder) sessions; the paired table is there for that.
- RF-37's targets carry `[setting differs]` notes (a 2.5 m corridor, simulated bodies); the verdicts are
  about the simulation against the studies' numbers, not proof about people.

## Summary (fill in at the end)
