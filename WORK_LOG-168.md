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

### 2026-11-29 13:05 UTC — configs and report.py (no run yet)
- Three configs written and planned without errors. The both-rules arm needs a priority: both rules are
  500 and both match a fragile pair. I applied the user's choice for RF-38 again, so the narrower rule
  wins at 600 [design: the user's earlier rule, applied by me].
- `report.py`: `Study.arms` and `Study.step1` (defaults `ARMS`, `STEP1`); studies `rf60` and `rf60_cane`.

## Open questions / risks

## Summary (fill in at the end)
