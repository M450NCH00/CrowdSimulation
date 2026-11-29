# Work Log — Issue #166: RF-59, translate RF-58's kept rules into rule format 4, identity check and crowd screening

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/166
**Branch:** feat/166-rf59-translate-rf58 (stacked on `feat/164-rf58-extract-rf57`: RF-58's data is not on `main` until PR #165 is merged; this PR targets that branch)
**Started:** 2026-11-29 11:43 UTC

## Understanding the issue
- The user asked for "the next step" after RF-58: translate its kept rules into rule format 4, the
  first of the two next steps named in RF-58's report. Checking against the human targets comes next,
  in its own issue.
- RF-31's pipeline (`negsim/translation`, `translate_v2`) runs on any extraction folder. What it lacks
  for RF-58:
  - The mechanical losses table has no entry for the speed columns, which it would mark `unknown`.
  - Format 4 can read `agent.speed_mps` and give roles by ordering a number field
    (`by: {field: ..., order: ...}`), so `speed_vs_other` is readable as roles.
- RF-58's 5 candidates:
  - slow for someone with a cane, suitcase or phone (`01d05eb8ef`), the one that beats its baseline;
  - the slower person slows first (`19da31c867`);
  - extra room for someone with a cane, suitcase or phone (`3b2cdb1393`);
  - move further right when the other has drifted left (`47a47cc01b`);
  - nobody stops first (`ad20449a9c`).

## Plan
1. `losses.py`: the speed columns (new keys only; earlier rules never name them).
2. Config `configs/translation/rf59_round1_head_on.yaml`: RF-31's paid config with only the
   extraction (`runs/rf58_round1_head_on`) and the experiment name changed. Then tests, a mock
   rehearsal and a cost estimate.
3. Ask for approval and a cap; record them; run off-peak; report.

## Progress log

### 2026-11-29 11:55 UTC — losses table, config, tests, mock rehearsal (no paid call)
- `losses.py`: `own_speed_mps` and `other_speed_mps` map to `agent.speed_mps`, and `speed_vs_other` to
  roles by ordering `agent.speed_mps`. All three are `readable` in formats 3 and 4. These are new keys
  only: a test re-derives RF-12's and RF-31's recorded `factor_losses` and finds them unchanged.
- Config `configs/translation/rf59_round1_head_on.yaml`: RF-31's with only the extraction, the
  experiment name, the description and the cap changed (a test).
- Mock rehearsals:
  - A probe with RF-31's config pointed at RF-58, then the real config (`--out runs_mock/rf59`).
  - Both completed: 5 translations, the identity check on the 82 RF-57 sessions each rule came from,
    and crowd screening. About 4 minutes.
  - Plain ORCA reproduces 0.24 of those sessions (RF-31's, on RF-11's: 0.36).
- **Cost estimate:** the worst case is USD 0.054 for 5 rules (peak, no cache, every reply at 2,500
  tokens, every retry). RF-31 spent USD 0.0025 on 4 rules, so expect about **USD 0.003 to 0.006**.
  The recommended cap is **USD 0.05**, RF-31's: the largest single call's bound fits many times over.
- Next step: ask the user for approval and a cap.

## Open questions / risks

## Summary (fill in at the end)
