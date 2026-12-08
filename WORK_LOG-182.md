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

### 2026-12-08 09:54 UTC — VS Code closed again; the runs had finished; reports, findings
- The user closed VS Code by accident. Only my watcher stopped: the detached chain finished on its own,
  `rf67_realistic` at 09:45 UTC (550 runs) and `rf67_head_on` at 09:47 UTC (750 runs).
- The realistic log says 179 runs were already done when the chain started, but the pilot had printed 85.
  The pilot's Python process outlived its `timeout` and ran beside the chain for a while. The runs are
  deterministic per seed, so a run written twice has the same contents. All 1,300 `measures.json` parse, and
  neither log has an error.
- `--study rf67` and `--study rf67_cane` written. Severe pairs split by direction from the (ignored)
  `pair_interactions.jsonl`: keep left's extra ones in 10 + 10 are all opposite-direction near misses.
- `runs/rf67_human_targets/findings.md`, README row. Tests: 16 passed. Committed outputs 38 MB; per-run logs ignored.

### 2026-12-08 11:19 UTC — the user's decision on the 10 + 10 scenario
- After I described the scenario, the user decided: "We will treat it as if it counts for now". The harm stands;
  findings and README updated. Nothing promoted.

## Open questions / risks
- **Decided by the user, 2026-12-08:** keep left's harm rests on one scenario of my design (the 1.75 m flow, 10 + 10,
  single-file starts). It counts toward the verdict of record, for now, so keep left harms.
- Why 10 + 10 is worse than plain ORCA while 20 + 20 is far better is not established (needs trajectories).
- Grading the variant by RF-63's grade is my reading `[design]`.

## Summary (fill in at the end)
- **Done:** keep left in a 1.75 m two-way flow, and a hand-made variant without its speed, under the promotion table.
  No model call, USD 0.
- **Result:** both versions of keep left **harm** in the 10 + 10 narrow flow (more near misses on 26 or 25 of 30
  seeds, no collision). They are a trade-off in 20 + 20 (severe conflicts 246 → 25). So keep left leaves RF-66's
  Promote cell for "harms / supported, no target missed: a finding". Removing the speed makes keep left help in
  every head-on pair and halves its delay, but does not remove the harm. RF-59's sidestep does not harm in the
  narrow flow and stays labelled H3.
- **Not promoted:** `rule_db/` is unchanged.
- **Files:** the variant and its script, two configs, `report.py`'s studies `rf67` and `rf67_cane`,
  `tests/test_rf67_keep_left_narrow.py`, `.gitignore`, the run folders, findings, README.
