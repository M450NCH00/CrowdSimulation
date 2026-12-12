# Work Log — Issue #190: RF-70: ask again when both people stand still waiting for each other (a stand-off re-ask)

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/190
**Branch:** feat/190-rf70-standoff-reask (cut from `feat/189-rf69-passage-thinking`, PR #191, itself stacked on #188;
this branch's PR targets #191's branch until those merge)
**Started:** 2026-12-12 04:41 UTC

## Understanding the issue
- **The gap (RF-69, #189).** In 12 of RF-69's 48 run-level deadlocks, nobody was asked again after the first plans.
  Both stood still `until: other_passes`; D5 asks again only if the conflict still matters (a conflict predicted,
  or the plan ended) and something new happened. At zero speed no conflict is predicted, so neither is asked, and
  the 3 s deadlock window ends the encounter.
- **The user's choice (2026-12-12):** fix the stand-off first ("Yes please do that", after my recommendation), as an
  issue built on the mock client, no paid call.
- **Design (mine, in the issue; the user's to confirm):** `protocol.standoff_reask_s`, off by default. When every
  encounter member who has not arrived has moved slower than the scenario's `deadlock.speed_eps` for that long, each
  is asked again even with no conflict predicted (guards: decision points left, `min_gap_s`, and that long since its
  own last prompt). Reason `standoff`. Must be shorter than the deadlock window. No prompt change (reasons are logged,
  not shown). Proposed 1.0 s.

## Plan
1. The option in `negsim/resolution/protocol.py` (settings, validation, stillness tracking, `_d5`, and the same in the
   one-at-a-time re-ask check).
2. Tests (`tests/test_rf70_standoff_reask.py`).
3. Config `configs/resolution/rf70_round2_passage_standoff.yaml` (RF-68's plus the option) and a mock rehearsal.
4. Docs (`docs/resolution.md`, README), PR.

## Progress log
### 2026-12-12 05:01 UTC - built and tested on the mock client
- **Option** `protocol.standoff_reask_s` in `negsim/resolution/protocol.py`: settings field, validation (more than 0,
  or null), left out of the record when off; the session refuses a value not shorter than the scenario's deadlock
  window; `_after_step` tracks since when every member who has not arrived has been still (speed at most
  `deadlock.speed_eps`); `_d5` treats a due stand-off as "the conflict still matters" and logs `standoff`; the
  one-at-a-time re-ask check (issue #178) counts it too. Point 3a in the module's description.
- **Tests** `tests/test_rf70_standoff_reask.py` (10). First try with made-up plans did not reproduce RF-69's gap (the
  scripted agents re-planned a fresh sidestep each time and were re-asked for other reasons), so the tests use RF-69's
  own first replies from `S_bottleneck_717becf7_69e0f9de_r1`: with the option off, a deadlock at 4.1 s after the two
  first decision points, as in RF-69's record; on, both are asked at 2.1 s (`standoff`), and when one then sets off
  they pass. Also: off by default and in every earlier config; one still while the other walks is not a stand-off;
  first prompts unchanged; RF-70's config is RF-68's but for the name, description, cap and the option.
  `test_encounter_protocol`, `test_rf65_stagger`, `test_reexecute`, `test_rf68_passage_from_ends`,
  `test_rf69_resume_cap`: 82 passed.
- **Config** `configs/resolution/rf70_round2_passage_standoff.yaml` (RF-68's, thinking off, cap 0.0). **Mock rehearsal**
  (04:48 to 05:01 UTC, `runs_mock/rf70`): 128 sessions completed, USD 0, 8.47 calls a session (RF-68's mock: the
  same); `standoff` at 16 decision points in 8 sessions, 8 of them its only reason. The mock rarely stands still on
  both sides, so the rehearsal checks the run end to end, not how often a real stand-off happens.
- **Docs:** D5's amendment in `docs/resolution.md`; README row.


### 2026-12-12 05:07 UTC - approval; checks before paying
- **The user approved** ("Yes I approve") the 1.0 s design and a paid run, choosing "Thinking off, cap USD 0.50": RF-68's
  128 silent sessions with the option on, for #190 only. Recorded in `CLAUDE.md` (pending item 1) and the config
  (cap 0.50); `test_the_cap_matches_claude_md` now checks the cap too. A thinking-on rerun is not approved.
- **Checks:** Saturday, off-peak all day. ListAgents: no other session. Pricing page unchanged (a new row in
  `docs/pricing-check.md`). Balance **USD 4.66**.
- Next: the 10-session pilot with RF-68's stop rule (more than 0.10 of first replies unreadable: stop and ask).

### 2026-12-12 05:16 UTC - pilot; stop rule not met; the rest started
- **Pilot** (`--limit 10`, 05:08 to 05:15 UTC): 10 sessions, 115 calls, **USD 0.021514**, projecting about USD 0.28 for
  128 (cap 0.50). Run outcome: 5 passed, 5 collisions, no deadlock.
- **Stop rule:** 0 of 20 first replies unreadable (8 of 94 decision points over the sessions), so no stop.
- **`standoff` fired** in 2 of 10 sessions (both agents at once, at 3.0 to 4.0 s), and both passed. One is
  `S_bottleneck_717becf7_69e0f9de_r1`, the session whose RF-69 replies the tests replay.
- The other 118 sessions started in the background (same command without `--limit`).

### 2026-12-12 06:45 UTC - run finished; analysis and report
- **Finished at 06:37 UTC:** 128 of 128 sessions, **USD 0.2761** over 1,631 calls (the ledger agrees), all off-peak,
  `stop`, fingerprint `bc19ba97...`. Balance **USD 4.39** (endpoint, 06:37 UTC), recorded in `CLAUDE.md`'s Budget.
- Repo checks (05:02 to 05:46 UTC; `test_rf70_standoff_reask`, `test_resolution`, `test_encounter_protocol`,
  `test_rf65_stagger`, `test_ethnicity`, `test_llm`, `test_repo_hygiene`): **249 passed, 33 skipped**. They started
  before the approval was recorded; the two cap tests were run again after it: 2 passed.
- `python -m analysis`, `analysis.gate`, `analysis.compare` (against RF-68): **gate 7 of 32 (0.22)**, as RF-68; 4 lost,
  4 gained. Holm: `load[p1]` (OR 0.12, p 0.028) as in RF-68; `assertiveness[p1]` fewer decision points.
- `analysis/rf70_standoff.py`: `standoff` at 92 decision points in 28 sessions (90 alone); 0 of 13 run-level deadlocks
  unasked; at the 46 stand-offs both agents asked at once, both walk on in 28, one walks on and the other is unreadable
  in 16. Deadlocks fall (run 21 to 13), collisions rise (37 to 45); resolved 34 against 33.
- I first described the example session wrongly in the report (both set off, met, one went); the record shows them
  still again at 4.0 s, one reply unreadable and the other going. Corrected before committing.
- `comparison_report.md`, README row.

## Open questions / risks
- The mock client's plans may rarely produce a mutual stand-off, so the rehearsal may show few `standoff` re-asks; the
  unit test builds one on purpose.

## Summary
- **Done:** `protocol.standoff_reask_s` (off by default), tests built on RF-69's own replies, and a paid run of RF-68's
  128 sessions with it on, thinking off (USD 0.2761 of a USD 0.50 cap).
- **Result:** the gap RF-69 found is closed (no stand-off ends unasked), but the gate is unchanged (7 of 32): asked at
  the same moment, both agents go, so deadlocks become collisions.
- **Next, the user's choice:** the stand-off re-ask with RF-65's re-asks one at a time, thinking off (about USD 0.3)
  or on (about USD 4); each needs its own approval.
