# Work Log — Issue #178: RF-65, the pavement dance asked one at a time: RF-62's silent sessions with re-asks staggered by 1.0 s

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/178
**Branch:** feat/178-rf65-reask-one-at-a-time (stacked on `feat/176-rf64-translate-keep-left`, PR #177, itself
on PR #175: the CLAUDE.md approval list changes on each, so stacking avoids conflicts)
**Started:** 2026-12-07 05:59 UTC (the code was first written on RF-64's branch before this one was cut;
nothing was committed there)

## Understanding the issue
- The user asked (2026-12-07) for the dance test after RF-64, and to be told how much a top-up is, and why,
  if one is needed.
- RF-63's dance check: both people are asked within 1 s at 97% of decision points with thinking off and on;
  with thinking on the other mirrors a change of side 0.68 of the time, against 0.16. Under the turn-taking
  exchange, both due at a step are asked in one pause on one state; in silent, nothing passes between them,
  so the second never sees the first's new move.
- The user's choices (2026-12-07): all 272 of RF-62's sessions after a top-up; re-asks only; 1.0 s delay;
  who goes first random per session.

## Plan
1. Protocol option `reask_one_at_a_time` (+ `reask_delay_s`), off by default, left out of records when off.
2. `experiment.reask_first`: drawn per session from its id (SHA-256), passed like `first_asked`.
3. Config `rf65_round1_head_on_stagger.yaml`: RF-62's with only the option, the name and the cap (0 until
   approval) changed. Tests; enumeration tests extended.
4. Mock rehearsal; cost estimate; the top-up and the approval; pilot; run; analysis paired with RF-62.

## Progress log

### 2026-12-07 05:59 UTC — the option, the config, tests, docs; mock rehearsal running
- Cost basis (RF-62's ledger): USD 3.0514 for 272 sessions = 1,496 decision sends (USD 2.8117, about USD
  0.0019 each, reasoning about 2,700 tokens) and 545 debriefs (USD 0.2397). Thinking has to stay on: the
  dance is a thinking-on effect. **Estimate: USD 2.6 to 3.3 off-peak** (fewer dances may mean fewer re-asks;
  longer waits may mean more). Balance USD 0.99, so **a top-up of at least USD 2.60** is needed for a USD
  3.50 cap; USD 5 would leave about USD 2 after the run.
- `negsim/resolution/protocol.py`: point 5b, `_one_reask_at_a_time`; `_Member` gains the deferral;
  `EncounterSession(reask_first=...)`; a decision point put off records `deferred_s`, the encounter its
  `reask_first`. `experiment.reask_first`. `docs/encounter-protocol.md`, section 4 and the key table.
- **Design detail, mine:** who goes first is drawn from the session's id: a session has no seed of its own
  (the seed is its case's run's, shared by all of a cell's repeats); it is independent of `first_asked` (RF-62's pause order), so in about half the
  sessions the person asked first at a re-ask differs from RF-62's.
- **Assumption, mine:** one put off is asked when its time comes even if nothing new is seen (its old
  reasons stand), if the conflict still matters for it; and it goes before anyone due later.
- `tests/test_rf65_stagger.py` (9 passed): off by default and left out of records; no earlier config turns it
  on; scripted same-wall start: without it both are re-asked at one step, with it never two re-asks at one
  step, the second 1.0 s later with `deferred_s` 1.0; first prompts unchanged; RF-65 is RF-62 but for the
  option, name and cap; the 272 sessions are RF-62's; `reask_first` reproducible, in the pair, 0.4 to 0.6
  balanced; the cap is 0 until approval.
- Enumeration tests extended for the new config: `test_rf53_pilot_config` (timeout), `test_ethnicity`,
  `test_rf57_trait_words`, `test_rf61_full_detail`.
- Mock rehearsal (`--out runs_mock/rf65`) started 05:57:22 UTC.
- Mock rehearsal finished: 272 of 272 completed, 1,754 decision points (RF-62's mock: 1,782), never two
  re-asks at one step; only 8 re-asks were put off, as the mock rarely makes both due at once (RF-62's agents
  were both asked within 1 s at 97% of decision points). The estimate stands: about USD 2.6 to 3.3.
- Regression tests (`test_encounter_protocol`, `test_rf40_turn_taking`, the enumeration tests, `test_rf62_thinking`,
  `test_resolution`): 225 passed, 29 skipped, 1 failed: `test_stop_at_cap_runs_until_the_guard_stops_it_...`, a
  known failure in DeepSeek's peak hours (`cost.json` against the mock ledger, WORK_LOG-66 and WORK_LOG-168); it
  ran about 06:00 UTC, in peak. To be rerun off-peak.

## Open questions / risks
- The top-up: no paid call until the user tops up and the balance is checked.
- The runner has no peak-hours guard; RF-62 took about 7 h 45 min. Off-peak windows on weekdays: 04:00 to
  06:00 and 10:00 to 01:00 UTC (the pricing table), so a full run fits 10:00 to about 18:00 UTC.

## Summary (fill in at the end)
