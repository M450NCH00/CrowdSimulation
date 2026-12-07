# Work Log — Issue #171: RF-62, thinking mode on, RF-61's silent sessions (llm_view_v2)

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/171
**Branch:** feat/171-rf62-thinking-full-detail (cut from `origin/main` at 775a06543, PR #170's merge)
**Started:** 2026-12-06 05:13 UTC

## Understanding the issue
The second of the two steps the user chose on 2026-12-05. RF-61 (#169) found that describing everyone in
view in full out to 10 m does not change resolution (232 against 228 of 256), and the same-wall starts
(the left/right mix-up) remain. RF-53's stage 2 pilot (#144) found thinking mode cut same-wall starts
from 0.24 to 0.05 on RF-40's set-up, with no clear gain in resolution over 64 sessions. This run is
RF-53's full stage 2, silent only, on the current set-up: RF-61's 272 sessions with thinking on.

## Plan
1. Config `rf62_round1_head_on_thinking.yaml`: RF-61's with only the name, the description, the llm
   block (RF-53's pilot's: thinking enabled, `max_tokens` 16000, `timeout_s` 240) and the cap changed.
2. Tests: RF-62 is RF-61 with only those changes; the llm block is RF-53's pilot's; the 272 sessions are
   RF-61's; the paid client gets the 240 s timeout; the cap matches `CLAUDE.md`.
3. Mock rehearsal, then a paid pilot (`--limit 20`), then the rest, off-peak (a Sunday: off-peak all day
   until Monday 01:00 UTC).
4. Analysis paired with RF-61, comparison report, README row, #55.

## Progress log

### 2026-12-06 05:17 UTC — approval, issue, config and tests
- PR #170 (RF-61) merged at the user's request (775a06543); #169 closed.
- The user approved the run: "Approve, cap USD 3.50 (Recommended)" and "llm_view_v2, vs RF-61
  (Recommended)". Recorded in `CLAUDE.md` (pending sign-offs, item 1) and the config. Balance: USD 3.92
  (checked 2026-12-05 after RF-61; no paid call since).
- Estimate `[inference]`: RF-53's pilot took 2 h 11 min and USD 0.7702 for 80 sessions (632 calls, about
  12.4 s a call), so 272 sessions take about 7 hours (6.5 to 8) and USD 2.3 to 3.0.
- Config and `tests/test_rf62_thinking.py` (5 tests). Enumerations updated: `test_ethnicity.py`,
  `test_rf57_trait_words.py`, `test_rf61_full_detail.py`, `test_rf53_pilot_config.py` (no other config
  may set `timeout_s`). RF-62's, RF-61's, RF-53's and RF-57's tests: 29 passed.
- Branch first cut from a stale `origin/main` (fetched before the merge); reset onto 775a06543 before any
  commit.

### 2026-12-06 06:10 UTC — merges, mock rehearsal and the pilot (20 sessions, paid, off-peak)
- At the user's request: RF-60's branch (#168) pushed and PR #172 opened; the two November supervisor
  decks committed (`presentations/`); PRs #172, #167 and #165 merged top-down (`main` at e41cc935a).
  #165's conflicts (`CLAUDE.md`, `README.md`, the ledger: entries added on both sides) were resolved
  in a sparse worktree, keeping both sides; no ledger line dropped. `main` merged into this branch
  (68359e07f): the pending list now names #164, #166, #169 and #171. Approval tests: 36 passed.
- Mock: 272 of 272, the same 1,782 decision points and 2,173 sends as RF-61's mock (the mock does not
  reason).
- Balance before the pilot: **USD 3.92**.
- Pilot: `--client deepseek --confirm --limit 20`, 05:44:24 to 06:09:57 UTC (a Sunday, off-peak).
  77 decision sends, **USD 0.1615** (projected for 272: about **USD 2.20**), all `off_peak`, all
  `finish_reason: stop`, no API error, fingerprint `bc19ba97…` on all 77 (RF-61's). Reasoning a send:
  mean 2,462 tokens, max 7,725 (cap 16,000). Latency: mean 13.7 s, max 39.5 s. Unreadable after the
  retries: 0 of 77.
- Outcomes against RF-61's same 20 (too few to read): resolved 17 against 18. The 3 are all 20 cm
  apart starts: two swaps (both changed side), one where both kept their own left.
- Decision [mine, within the approved plan]: nothing to fix; the remaining 252 started at 06:10 UTC,
  projected to end about 12:00 UTC, before Monday's peak (01:00 UTC).

### 2026-12-06 13:49 UTC — the run, the balance and the analysis
- Run: the remaining 252 sessions, 06:10:18 to 13:44:28 UTC (calls ended 13:27:45, then the replays),
  exit 0. All 272 completed. 2,041 calls (1,496 decision sends, 545 debriefs), **USD 3.0514** in
  `cost.json` and the ledger (cap 3.50). All `off_peak`, all `stop`, no API error, one fingerprint.
  Reasoning a send: mean 2,763 tokens, max 13,209. Latency max 270 s: above the 240 s timeout, yet no
  error, so it is probably the time over the retry, not one request (not checked).
- The pilot projected USD 2.20 from 20 sessions; the full run cost 3.05 (more asking again, longer
  reasoning). The 7 hours projected took about 7 h 45 min with the pilot.
- Balance (`GET /user/balance`, the key not printed): **USD 1.00**, the same twice (13:44 and 13:47 UTC).
  The drop is USD 2.92 against the ledger's 3.05: the estimate errs high. Recorded in `CLAUDE.md`.
- Analysis: `negsim/human_targets/thinking.py` reuses `full_detail.py`, now parameterized by the two
  runs; RF-61's own output is unchanged (regenerated, no diff), and a test pins its defaults.
  - Resolved 188/256 against 232 (63 lost, 19 gained, p 1e-6); aligned 107 against 119, 20 cm apart
    81 against 113.
  - Sides: both on their own left 149 against 34. The reasoning names "keep left" (800 of 1,461) and
    "Singapore" (718).
  - Starts: same wall 70 against 102, recovered 0.24 against 0.78; dances 64 (51 failed) against 14 (7).
  - Asking again 5.44 against 4.88 a session; unreadable 1.4% against 2.9%.
  - H4/H5 0.52 against 0.24 m/s; H7 still fails (assertiveness 27 to 7, older 21 to 6).
  - One failed session read by hand: both switch side at the same decision point, five times.
- Wrote `runs/rf62_round1_head_on_thinking/comparison_report.md` and the README row.

## Open questions / risks
- **Temperature has no effect with thinking on** (DeepSeek's guide), so RF-61's run-to-run noise is not
  this run's noise floor.
- **The debrief also runs with thinking on**, as in RF-53's pilot: its cost is in the estimate.
- **The runner has no peak-hours guard.** Peak starts Monday 01:00 UTC; the run should end by about
  13:00 UTC Sunday. If it is still running at 00:30 UTC Monday, stop it and resume off-peak.

## Summary (fill in at the end)
- **Built:** RF-62's config and tests, `negsim/human_targets/thinking.py` (reusing a parameterized
  `full_detail.py`). Also, at the user's request: PRs #172, #167 and #165 merged; the November decks
  committed.
- **Paid:** USD 3.0514 by the ledger (billed about 2.92) of the USD 3.50 cap; balance USD 1.00.
- **Result:** thinking mode resolves fewer sessions (188 against 232 of 256). The agents keep left,
  citing Singapore, and start on opposite walls more often, but when a start goes wrong both switch at
  once (the pavement dance), so same-wall starts recover 0.24 against 0.78.
- **Next (not approved):** extract and verify keep left (steps 2 and 3), or test whether the dance comes
  from both being asked at the same moment. Both are the user's choice.
