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

### 2026-11-29 03:25 UTC — module, run, findings
- What I did: `negsim/human_targets/recent.py` builds RF-37's `Subject`s from the four runs' silent design
  sessions (via `report.step1_pairs`, filtered by `analysis.start_walls.design_sessions`'s rule: completed,
  no `_x`) and calls `report.evaluate` and `report.report_markdown` unchanged, with a paired table spliced in
  before "The targets". `report.py`, `judge.py`, `measures.py` and the targets file are not touched.
  Tests: `tests/test_human_target_recent.py`. Ran it (about 20 s): `runs/rf56_human_targets_recent/`.
- Result: the resolved counts match RF-54's and RF-55's reports (163, 191, 206 of 256), and RF-53's pilot
  46 of 64. `resolve_v12` keeps every RF-40 verdict; paired (135 sessions), nothing at p < 0.05. H7 fails in
  every run (assertiveness). RF-54 passes narrower. Thinking on slows more and passes left in 38 of 46,
  which I did not expect; a debrief keyword count fits "does the side it says" (a screen only).
  Interpretation in `findings.md`, with inferences marked.
- Next step: the tests, README row, PR.

## Open questions / risks
- The subjects are *resolved* sessions only, so a run that resolves more contributes different (perhaps
  harder) sessions; the paired table is there for that.
- RF-37's targets carry `[setting differs]` notes (a 2.5 m corridor, simulated bodies); the verdicts are
  about the simulation against the studies' numbers, not proof about people.

### 2026-11-29 03:47 UTC — tests
- `tests/test_human_target_recent.py` plus RF-37's and RF-38's human-target tests and `test_repo_hygiene.py`:
  55 passed (25 min, mostly the hygiene scan). The full suite was not run: no existing module changed.

## Summary
- **What changed:** a new module `negsim/human_targets/recent.py` and its tests; a new run folder
  `runs/rf56_human_targets_recent/` (`report.md` and `summary.json` generated, `findings.md` written);
  a README roadmap row. RF-37's targets, measures, judge and report code are unchanged.
- **Why:** before taking `resolve_v12` as the base for extraction, check that its extra resolutions are
  human-like (the user's choice, 2026-11-29).
- **Result:** `resolve_v12` keeps every RF-40 verdict, and no paired measure changes at p < 0.05; H7 fails
  in every run (the assertive persona goes first); thinking on slows more and passes left.
- **Verified:** resolved counts match RF-54's and RF-55's reports; every number in `findings.md` was
  checked against `summary.json`; the tests above.
- No model call, USD 0.
