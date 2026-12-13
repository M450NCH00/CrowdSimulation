# Work Log — Issue #193: RF-71: the stand-off re-ask with re-asks one at a time (round 2's passage, thinking off)

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/193
**Branch:** feat/193-rf71-standoff-one-at-a-time (cut from `feat/190-rf70-standoff-reask`, PR #192, stacked on #191 and
#188; this branch's PR targets #192's branch until those merge)
**Started:** 2026-12-12 07:02 UTC

## Understanding the issue
- RF-70 (#190): the stand-off re-ask closed RF-69's gap, but the gate stayed at 7 of 32. Asked at the same moment on
  the same state, both agents went in 28 of 46 stand-offs, so deadlocks became collisions (37 to 45).
- RF-65 (#178) fixed round 1's version of the mirroring (both changing side at once) by asking one at a time.
- The user's choice (2026-12-12): "Yes set that up, with thinking off": combine the two on RF-70's sessions.

## Plan
1. Config `configs/resolution/rf71_round2_passage_standoff_one_at_a_time.yaml` (RF-70's plus `reask_one_at_a_time`,
   `reask_delay_s` 1.0), tests, mock rehearsal, estimate.
2. The user's approval and cap; checks; a 10-session pilot with RF-68's stop rule; the rest.
3. Analysis against RF-70 and RF-68; report; PR.

## Progress log
### 2026-12-12 07:02 UTC - config and tests
- Issue #193; config as planned (cap 0.0 until approved). No new code: the one-at-a-time check already counts a
  stand-off (#190).
- `tests/test_rf71_standoff_one_at_a_time.py` (3): RF-71 is RF-70 but for the two re-ask options, name and cap (same
  sessions; the run order is shuffled per experiment, so compared as sets); at RF-69's recorded stand-off, RF-70 asks
  both at 2.1 s, RF-71 asks the drawn one and the other 1 s later. RF-65's and RF-70's "every earlier config leaves it
  off" tests now skip RF-71's config too; `test_ethnicity` lists it. With `test_rf70_standoff_reask` and
  `test_rf65_stagger`: 23 passed.
- Mock rehearsal started.

### 2026-12-12 07:18 UTC - mock rehearsal

- `python run_experiment.py configs/resolution/rf71_round2_passage_standoff_one_at_a_time.yaml --out runs_mock/rf71` (07:01 to 07:17 UTC): all 128 sessions completed, USD 0.
- 777 decisions and 256 debriefs: 8.07 calls a session, against 8.47 in RF-70's rehearsal. The stand-off re-ask fired 8 times (the mock rarely stands still on both sides).
- Estimate: RF-70's real run made 11.38 calls a session at USD 0.000169 a call (ledger, retries included), USD 0.276 in all. At RF-71's rehearsal ratio, about USD 0.26; allowing for more re-asks with the stagger, USD 0.25 to 0.35. A cap of USD 0.50 would match RF-70's.
- No paid call: approval and cap not yet given.

### 2026-12-12 08:09 UTC - approval; checks before paying

- The user approved paid runs for #193 only, choosing "Approve, cap USD 0.50 (Recommended)". Recorded in `CLAUDE.md` (pending item 1, and the list of approved issues) and in the config (`cap_usd: 0.50`). RF-71's tests pass (3), with RF-70's and the ethnicity list (75 passed, 34 skipped; one failure before a line in `CLAUDE.md` was rewrapped so the experiment name sits on one line).
- Saturday: off-peak all day. ListAgents: no other Claude session running.
- Pricing check: no change (a new row in `llm_negotiation/docs/pricing-check.md`).
- Balance: USD 4.39 (DeepSeek's balance endpoint; the key not printed).

### 2026-12-12 08:20 UTC - pilot; the rest started

- Pilot (`--client deepseek --confirm --limit 10`, 08:09 to 08:19 UTC): 10 sessions, USD 0.018981, projecting about USD 0.24 for all 128 (cap 0.50). Outcomes: 4 passed, 6 collisions.
- Stop rule: 2 of 20 first replies unreadable, a share of **0.100**: not more than 0.10, so the run goes on, as the rule was approved. Both are `unknown_start: steps[2].start: got 'other_passes'`: a third step that starts when the other has passed, which the reply format (RF-19's, kept by the user's choice "Keep refused, check pilot") does not offer. 7 of 82 decision points unreadable overall; the other 4 are `until_at_distance_with_nobody_in_view`, as in RF-70. Flagged for the report: the share sits on the line.
- The other 118 sessions started in the background, no `--limit`.

### 2026-12-12 10:04 UTC - run finished; analysis and report

- The other 118 sessions ran 08:20 to 10:00 UTC (runner: USD 0.223839; pilot 0.018981; measured USD 0.2428). The ledger holds USD 0.2534 over 1,385 calls: 9 calls failed with `LLMTransientError: network error: URLError` (Errno 11001, name lookup) in two sessions and are booked at an upper-bound peak price (USD 0.0296); they were retried, and 2 decision points were lost (`api_error`). Every returned call: fingerprint `bc19ba97cbe016479903222bb1578db6`. Balance **USD 4.16** (4.39 before), recorded in `CLAUDE.md`, Budget.
- From the repository root: `python -m analysis` (RF-8; no term survives Holm), `python -m analysis.gate` (**gate fails, 5 of 32, 0.16**), `python -m analysis.compare` against RF-70 (5 lost, 3 gained, p 0.73) and against RF-68. (A first try from `llm_negotiation/` failed: `analysis/requirements.txt` is at the repository root.)
- `analysis/rf71_one_at_a_time.py` (all 128 sessions, three runs): 23 resolved against RF-70's 34 (26 lost, 15 gained, p 0.12); run-level deadlocks 13 to 6, collisions 45 to 54; the stand-off re-ask in 7 sessions (RF-70: 28), 12 stand-offs, 2 with both going. Collisions with one person's last plan waiting rose from 8 to 18 (a hand check of the classes; the reading that the decision to wait comes too late is not checked against positions).
- Unreadable: 21 of 256 first replies (0.08; 15 `other_passes`), 103 of 968 decision points.
- Report: `llm_negotiation/runs/rf71_round2_passage_standoff_one_at_a_time/comparison_report.md`. README row added.

### 2026-12-12 10:55 UTC - repo checks

- 10:05 to 10:54 UTC (`test_rf71_standoff_one_at_a_time`, `test_rf70_standoff_reask`, `test_resolution`, `test_encounter_protocol`, `test_rf65_stagger`, `test_ethnicity`, `test_llm`, `test_repo_hygiene`): **1 failed, 251 passed, 34 skipped**. The failure: `test_only_pinned_third_party_packages_are_imported` took `test_rf70_standoff_reask` (imported by RF-71's test) for a third-party package. Added it to the test's list of local modules, as the other test modules imported by tests are; the hygiene test's five fast checks rerun: 5 passed.
- Results posted on #193.

### 2026-12-12 10:56 UTC - PR

- PR #194 opened into `feat/190-rf70-standoff-reask` (stacked: #188, #191, #192, then #194); linked on #193.

## Open questions / risks

## Summary (fill in at the end)
