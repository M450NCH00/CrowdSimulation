# Work Log — Issue #176: RF-64, translate RF-63's kept rules (keep left) into rule format 4, identity check and crowd screening

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/176
**Branch:** feat/176-rf64-translate-keep-left (stacked on `feat/174-rf63-keep-left`, PR #175: RF-63's
rules are not on `main` until it is merged; this PR targets that branch)
**Started:** 2026-12-07 05:17 UTC

## Understanding the issue
- The user asked (2026-12-07) to do the translation first, then the test of the dance, and to say how
  much a top-up would be, and why, if one is needed.
- The translation is RF-59's method (RF-31's `translate_v2`) on RF-63's three kept rules: keep left
  (`x_head_on_4fbf705e5f`), slow for a cane, suitcase or phone (`x_head_on_ae7801a1cf`), and a suitcase
  or cane does not stop (`x_head_on_b0351cd81f`). RF-63 used RF-58's column set (with speeds), which
  RF-59 already taught the losses table, so no code change is expected.

## Plan
1. Config `configs/translation/rf64_round1_head_on_thinking.yaml`: RF-59's with only the extraction, the
   name, the description and the cap changed (a test). Mock rehearsal, cost estimate.
2. Ask for approval and a cap; record them; check no other session is running it (`ListAgents`); pilot
   one rule, then the rest.
3. Report, compared with RF-59's right-hand sidestep; README row; #55.

## Progress log

### 2026-12-07 05:17 UTC — issue, branch, config, tests, mock rehearsal started
- Issue #176, branch from `feat/174-rf63-keep-left`.
- Config and `tests/test_rf64_translation.py` (3 tests: the config is RF-59's but for the source, name and
  cap; the source has RF-63's three candidates; the cap matches `CLAUDE.md`, and is 0 before approval).
- `--plan`: 3 rules, 14,000 to 15,000 characters each; worst case **USD 0.032** (peak, no cache, every
  retry).
- Mock rehearsal started (`--out runs_mock/rf64`).

### 2026-12-07 05:40 UTC — mock probe, approval, pilot and run (paid, off-peak), report
- Mock rehearsal: 3 of 3 completed, but the mock's hash-chosen paths gave no valid rule (2 not
  expressible, 1 protected attribute), so the identity check and the screen did not run. A scratch probe
  forcing the mock's valid path (`--out runs_mock/rf64_probe`, not committed) ran both on RF-62's 34
  sessions: plain ORCA reproduces 0.18.
- The user chose "Approve, cap USD 0.05 (Recommended)" and "Now, if before 06:00 UTC (Recommended)".
  Recorded in `CLAUDE.md` and the config; `tests/test_rf64_translation.py`: 3 passed. `ListAgents`: the
  other session in this repo was idle and not on this issue.
- Pilot (keep left, `--limit 1`), 05:29:32 to 05:32:35 UTC; the other two to 05:39:24 UTC. 3 calls, no
  retry, **USD 0.0011** (cap 0.05), all off-peak. Balance after: **USD 0.99** (1.00 before). Recorded in
  `CLAUDE.md`.
- Results (`runs/rf64_round1_head_on_thinking/translation_report.md`):
  - **keep left:** both step 0.4 m left from 9.8 m in a passage up to 1.8 m wide; resolves 34 of 34
    (plain ORCA 0), reproduces 0.56. It never fired in the crowd screen (the flow is wider than 1.8 m).
  - the fragile-person rule lost its cue (everyone slows): gridlock on both crowd seeds;
  - the no-stop rule became a 0.5 m left sidestep when either has a suitcase or cane: 5 to 7 times the
    baseline's crowd collisions, passes because screening checks gridlock only.
- `.gitignore`: RF-64's screening logs, as RF-59's (435 MB with them, 3.5 MB without).

## Open questions / risks
- The crowd screen did not exercise keep left (width condition). RF-60's realistic scenarios would.
- The translator dropped a cue format 4 can read (`ae7801a1cf`); one call at temperature 0, not retried.

## Summary (fill in at the end)
- **Done:** RF-63's three kept rules translated into rule format 4 and checked (USD 0.0011 of 0.05;
  balance USD 0.99). All valid and runnable.
- **Result:** keep left is faithful, resolves every session it was extracted from and reproduces 0.56,
  mirroring RF-59's right-hand sidestep. The other two rules were changed by the translation (a lost cue,
  an added sidestep).
- **Verified:** `tests/test_rf64_translation.py` (3 tests); a mock rehearsal and a forced-valid mock
  probe before the paid run.
- **Next:** keep left through RF-60's checks (harm, human targets, promotion table), its own issue; the
  dance test, which needs a top-up.
