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

## Open questions / risks
- If keep left fires only in the 1.75 m head-on corridor, its harm verdict in the crowd scenarios is
  "not tested". Widening the condition, or a narrower scenario, is the user's decision.

## Summary (fill in at the end)
