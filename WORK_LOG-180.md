# Work Log — Issue #180: RF-66, keep left (RF-64) under the promotion table: harm, the human targets and the evidence

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/180
**Branch:** feat/180-rf66-keep-left-promotion (from `origin/main` after PRs #175, #177 and #179 were merged)
**Started:** 2026-12-08 05:25 UTC

## Understanding the issue
- The user asked (2026-12-08) to open and start the issue for "keep left through RF-60's checks", the next
  step RF-64's report names. No model call, USD 0.
- The rule: `ext_head_on_4fbf705e5f` v2 (`runs/rf64_round1_head_on_thinking/rule_db_staging/extracted`),
  rule format 4. When the headings differ by more than 120° and `pair.min_corridor_width_m <= 1.8`, both
  prefer the left and, from 9.8 m, sidestep 0.4 m left at 1.15 m/s until the other passes. Unlike RF-59's
  right-hand sidestep, it has no `expiry` and it sets a speed (1.15 m/s, below RF-37's 1.3 m/s).
- RF-60's method (#168): the promotion table (`docs/human-targets.md`, section 6). Harm by RF-18's method
  (RF-33's realistic evaluation), the human targets by RF-37's (head-on pairs at four speeds, the two-way
  flow at three sizes), support by RF-14's grades. Promoting into `rule_db/` is the user's decision.
- Support is already graded: RF-63's **Partly supported** (`literature/rule-verification/evidence/rf63_keep_left.md`).
- RF-64's crowd screen never fired the rule (the two-way flow is wider than 1.8 m). Where it fires is
  read from each run's `rule_fired`, not worked out by hand.

## Plan
1. Three rule-set evaluation configs, RF-60's with only the experiment name, description, rules, left-out
   list and arms changed: `rf66_round1_realistic`, `rf66_head_on` (with RF-38's cane pairs, as RF-60's),
   `rf66_flow_density`.
   - Arms [design, mine]: `keep_left` (the candidate), `sidestep_right` (RF-59's, for a side-by-side
     comparison on the same seeds), `reference_default` (rule_db's hand-written set, which includes a
     hand-written keep left), and plain ORCA. RF-60's fragile-person arms are left out: not this issue's.
2. `negsim/human_targets/report.py`: studies `rf66` and `rf66_cane`, with RF-62 (thinking on, keep
   left's source) and RF-65 (re-asks one at a time) as Step 1. Earlier studies unchanged.
3. Tests (`tests/test_rf66_keep_left.py`, after RF-60's): configs are RF-60's with only those keys
   changed; earlier studies unchanged.
4. Run (head-on, then flow density, then realistic), the reports, where the rule fired, the table, a
   findings report, the README row, a comment on #55.

## Progress log

### 2026-12-08 05:28 UTC — configs, studies, tests; runs started
- Closed at the user's request first: #144 (RF-53, its stage 2 done as RF-62) and #135 (RF-46, on RF-40's
  older set-up), each with a note.
- Three configs generated from RF-60's by a scratch script that splits on top-level keys at a line start
  (RF-60's bug with "scenarios:" inside a description cannot happen). A YAML comparison: only
  `experiment_name`, `description`, `rules`, `left_out` and `arms` differ from RF-60's. All three `--plan`
  without errors.
  - No priority is set: each rule is alone in its arm, so the loader has nothing to break, and the rules stay
    as translated.
- `report.py`: `RF66_ARMS`, `RF66_STEP1` (RF-62 and RF-65, silent) and studies `rf66`, `rf66_cane`, added
  after the `STUDIES` literal, so RF-37's, RF-38's and RF-60's lines are untouched.
- `tests/test_rf66_keep_left.py` (3 tests); `test_human_target_recent.py`'s study count now includes rf66 and
  rf66_cane, as RF-60 did. With `test_rf60_promotion.py`: 12 passed.
- `.gitignore`: RF-60's four lines for `rf66_*` (checked: a run's `trajectory.csv` is ignored).
- The runs started at about 05:27 UTC in one background chain: `rf66_head_on`, `rf66_flow_density`,
  `rf66_round1_realistic`.

### 2026-12-08 07:13 UTC — the chain stopped when VS Code closed; the realistic run resumed
- The user closed VS Code by accident; the background chain stopped with it (last `measures.json` 07:09 UTC).
  `rf66_head_on` (600 runs) and `rf66_flow_density` (80 runs) had finished, each with its `report.md`;
  `rf66_round1_realistic` had 39 of 480.
- Resumed at 07:13:15 UTC with the same command, without `--overwrite` (it resumes, and the run cut off is
  redone), as a detached Windows process (`Start-Process`, PID 30368), so it outlives VS Code.

### 2026-12-08 08:56 UTC — runs finished; reports, findings
- `rf66_round1_realistic` finished (441 run, 39 already done, USD 0). All three: 480, 600 and 80 `measures.json`.
- `python -m negsim.human_targets.report --study rf66` and `--study rf66_cane`: both written.
- Where keep left fired, from the rule matches: every head-on pair (30 of 30 in each), the bottleneck (1 a seed);
  never in the flows (4.0 m) nor the narrow passage (no rule of any arm matched there, the sidestep's included).
- RF-59's sidestep repeats RF-60's numbers on the same seeds (257 / 80 in the realistic flow; 0.91 m; H3 6.31,
  6.11, 6.26 m): RF-60's comparison carries over.
- `runs/rf66_human_targets/findings.md`, README row. Tests: 12 passed (`test_rf66_keep_left.py`,
  `test_human_target_recent.py`, `test_rf60_promotion.py`). Committed outputs 60 MB (RF-60's 78 MB); the per-run
  logs are ignored.

## Open questions / risks
- If keep left fires only in the 1.75 m head-on corridor, its harm verdict in the crowd scenarios is
  "not tested". Widening the condition, or a narrower scenario, is the user's decision. *Confirmed: it fires
  only in the 1.75 m corridor and the bottleneck's approach.*
- **For the user:** the report prints plain ORCA's C1 (opposite) in keep left's column, because the arm equals
  plain ORCA in the flows. I read it as not tested (task 1) `[design]`, which puts keep left in the "Promote"
  cell; read as opposite, it stays staged, labelled C1.
- **For the user:** whether to promote keep left into `rule_db/`.
- The trade-off comes from the 1.15 m/s speed the translation set `[inferred]`; a version without it is untested.

## Summary (fill in at the end)
- **Done:** keep left (RF-64, `ext_head_on_4fbf705e5f` v2) through RF-60's checks, beside RF-59's sidestep and
  the reference default set. No model call, USD 0.
- **Result:** keep left reaches the table's "Promote" cell, the first extracted rule to do so. It does not harm
  (a trade-off in the bottleneck: no severe conflict, slower from its 1.15 m/s); it passes at 0.80 m (H1, H2
  within); H3 agrees in direction (4.95, 4.82, 5.49 m, about twice people's 2.1 to 2.7 m); Partly supported
  (RF-63). It never fires in a crowd (limit 1.8 m, flows 4.0 m), so crowd harm and C1 are not tested.
- **Not promoted:** `rule_db/` is unchanged; the user decides, with the C1 reading above.
- **Files:** three configs, `report.py`'s studies `rf66` and `rf66_cane`, `tests/test_rf66_keep_left.py`,
  `.gitignore`, the five run folders, `runs/rf66_human_targets/findings.md`, README.
