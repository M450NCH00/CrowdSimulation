# Work Log — Issue #168: RF-60, RF-59's rules against harm, the human targets and the evidence: the promotion table

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/168
**Branch:** feat/168-rf60-promotion-check (stacked on `feat/166-rf59-translate-rf58`, PR #167, itself on PR #165)
**Started:** 2026-11-29 12:59 UTC

## Understanding the issue
- The user asked to "work on" the next step after RF-59: check RF-59's candidates against the promotion
  table adopted on 2026-10-31 (`docs/human-targets.md`, section 6). A rule is promoted when three things
  hold: it does not harm (RF-18), it is supported or partly supported (RF-14), and no applicable target is
  outside or opposite (RF-37).
- The candidates:
  - `ext_head_on_47a47cc01b`: both step 0.45 m right in every head-on;
  - `ext_head_on_01d05eb8ef`: when either has a cane, a suitcase or a phone, both step right and slow
    to 0.9.
- RF-59's other three rules are left out, each with its reason in the configs.
- No model call. RF-37's trajectories were archived out of the repo, so plain ORCA is rerun in RF-60's
  own experiments (each has a plain arm).

## Plan
1. Three rule-set evaluation configs, copied from RF-33's, RF-37's and RF-38's with only the rules and
   arms changed: `rf60_round1_realistic`, `rf60_head_on` (RF-38's cane scenario appended) and
   `rf60_flow_density`.
2. `negsim/human_targets/report.py`: each study carries its own arms and Step 1 subjects; RF-37's are the
   defaults. New studies `rf60` and `rf60_cane`, with RF-57's agents as Step 1.
3. Run, report, grade from RF-14's evidence, apply the table.

## Progress log

### 2026-11-29 13:01 UTC — configs and report.py (no run yet)
- Three configs written and planned without errors. The both-rules arm needs a priority: both rules are
  500 and both match a fragile pair. I applied the user's choice for RF-38 again, so the narrower rule
  wins at 600 [design: the user's earlier rule, applied by me].
- `report.py`: `Study.arms` and `Study.step1` (defaults `ARMS`, `STEP1`); studies `rf60` and `rf60_cane`.

### 2026-11-29 13:03 UTC — runs started; a config bug caught by a test; the evidence grades
- The three evaluations were started in one background chain at 13:01:16 UTC: `rf60_head_on`, then
  `rf60_flow_density`, then `rf60_round1_realistic`.
- **Bug [mine], fixed before its run:** my config generator spliced the new rules in up to the first
  "scenarios:". `rf60_round1_realistic`'s new description contains that word, so RF-33's rules, left-out
  list and arms stayed below the new ones, and YAML keeps the later keys.
  - The new test that the three configs share RF-59's rules caught it.
  - The split is now on a line start. The regenerated head-on and flow configs are byte-identical, so
    the run already going is unaffected. The realistic config was fixed before the chain reached it.
- Evidence grades (`literature/rule-verification/evidence/rf60_rf59_rules.md`, RF-14's cached sources,
  no new search):
  - the sidestep rule is **Partly supported**: a shared side, by stepping aside, yes; the right in
    Singapore, no study, and the guidance says left.
  - the fragile-person rule is **Partly supported**: the behaviour as above; the cane, suitcase or phone
    condition has no evidence.

### 2026-11-29 14:58 UTC — paused at the user's request
- `rf60_head_on` (750 runs, 13:01 to 13:03) and `rf60_flow_density` (100 runs, 13:03 to 14:21) are done.
- `rf60_round1_realistic` was stopped with 54 of its 600 runs done (the flow, from 14:21). To continue, run
  the same command without `--overwrite`: a run counts as done once its `measures.json` is written, so it
  resumes, and the run cut off is redone.

### 2026-11-30 05:48 UTC — resumed
- `rf60_round1_realistic` restarted at 05:48:52 UTC with the same command, without `--overwrite`, from 54 of
  600 runs done.

### 2026-11-30 07:52 UTC — the run finished; reports, the table, the ignore rules
- `rf60_round1_realistic` finished at 07:52 UTC: 546 runs executed, 54 already done, 600 `measures.json`,
  USD 0.
- `python -m negsim.human_targets.report --study rf60` and `--study rf60_cane` wrote
  `runs/rf60_human_targets/` and `runs/rf60_cane_human_targets/`.
- **Results:**
  - the sidestep rule helps in the realistic flow and is within H1 and H2 (0.91 m), but is opposite on
    H3 (starts about 6.2 m out at every speed);
  - the fragile-person rule harms in the realistic flow (gridlock on seed 30919, collision episodes 9
    better, 21 worse seeds, p 0.043).
- **The table:** the sidestep rule stays staged, labelled H3; the fragile-person rule is "harms /
  supported, no target missed": a finding. Neither is promoted. `runs/rf60_human_targets/findings.md`.
- **Bug [mine], caught before committing:** `.gitignore` had no lines for RF-60's runs, so about 22 GB of
  per-run logs were not ignored. I added RF-38's four lines for `rf60_*`. 4,402 files (83 MB, none over
  1.5 MB) are left to commit: each run's config, outcome and measures, as RF-18, RF-37 and RF-38 keep.
- README row for RF-60.
- **Tests** (pytest 9.2.0): the full suite had 3 failures.
  - `test_human_target_recent.py::test_rf37s_study_is_unchanged_by_the_new_one` [mine]: it expected only
    rf37 and rf38. Now it counts rf60 and rf60_cane.
  - Two not from this branch, left as they are:
    - `test_reexecute.py::test_keep_line_changes_nothing_for_a_plan_without_a_move_aside`: pytest 9's
      `approx` refuses nested tuples, and the test is unchanged since 2026-10-25;
    - `test_encounter_protocol.py::test_stop_at_cap_...`: `cost.json` against the mock ledger, with no
      change to `negsim/resolution` or `negsim/llm` here. Possibly peak-hour pricing (run at 08:00 UTC),
      not checked.
  - The 22 tests of RF-60's files pass.

## Open questions / risks
- For the user: a new version of the sidestep rule whose step starts on time to the meeting, not as soon
  as a head-on is matched, could meet H3. That would be a new rule, not RF-59's translation.
- For the user: the fragile-person rule harms as round 1's cane rule did. In both, only some pairs in the
  crowd follow the rule. Whether a mixed crowd is the cause was not tested.

## Summary (fill in at the end)
- RF-59's two rules were run against harm (600 runs), the human targets (850 runs, and RF-57's agents) and
  RF-14's evidence, at no cost. Neither is promoted: the sidestep rule stays staged (H3 opposite), and
  the fragile-person rule harms (a finding). `runs/rf60_human_targets/findings.md`.
