# Work Log — Issue #182: RF-67, keep left in a narrow two-way flow, and without its speed

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/182
**Branch:** feat/182-rf67-keep-left-narrow-flow (from `feat/180-rf66-keep-left-promotion`: PR #181 is not merged, and
this issue builds on its study code)
**Started:** 2026-12-08 09:08 UTC

## Understanding the issue
- The user asked (2026-12-08) to open and start the next step recommended after RF-66 (#180): test keep left in a
  crowd, and test whether its 1.15 m/s speed makes it a trade-off. No model call, USD 0.
- RF-66: keep left reached the promotion table's "Promote" cell, but never fired in a crowd (its condition is a
  passage at most 1.8 m wide; every flow is 4.0 m), and was a trade-off where it fired (slower above 1.15 m/s).
- The user's "yes" covered the hand-made variant (my message asked for their OK to change the rule as translated,
  as a labelled variant, not an edit).

## Plan
1. The variant `hand_head_on_keep_left_no_speed` v1, written by `runs/rf67_keep_left_variant/make_variant.py`
   with the project's `StagingDatabase` into its own staging database. The translated rule is not edited.
2. Configs: `rf67_head_on` (RF-66's with the variant added), `rf67_realistic` (RF-66's with the variant added and
   the scenarios replaced by a 1.75 m two-way flow, 10 + 10 and 20 + 20, and RF-33's bottleneck).
   - [design, mine] 1.75 m is the head-on corridor's width (Moussaid et al. 2009). At that width the lattice has
     one column a side, so each side starts in single file. Sizes chosen so the blocks fit the 50 m length.
3. Studies `rf67` and `rf67_cane` in `report.py`; tests; ignore rules.
4. Run, report, apply the table, findings, README row, comment on #55.

## Progress log

### 2026-12-08 09:21 UTC — variant, configs, studies, tests; runs started
- Variant written; a diff against the source shows only the identity fields, provenance and the removed
  `speed_mps: 1.15`. The rule's `screening` is not carried over (it was the source's). Running the script again
  writes nothing.
- Configs generated from RF-66's by a scratch script; a YAML comparison shows only the intended keys differ. Both
  `--plan` without errors.
- A pilot meant as 5 runs ran 85 of 550: `--limit` does not apply to rule-set evaluation, and my 10-minute
  timeout stopped it. Harmless (the runner resumes, and a cut-off run is redone). It showed that keep left fires
  in the narrow flow (100 matches a run, every pair), with more severe conflicts than plain ORCA on the first seeds.
- `report.py`: `RF67_ARMS` and studies `rf67`, `rf67_cane` added after RF-66's lines. Tests: 16 passed
  (`test_rf67_keep_left_narrow.py`, `test_rf66_keep_left.py`, `test_human_target_recent.py`, `test_rf60_promotion.py`).
- Runs started at 09:21:33 UTC as one detached chain (PID 23500): `rf67_realistic`, then `rf67_head_on`.

## Open questions / risks
- None yet.

## Summary (fill in at the end)
