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

### 2026-12-07 06:34 UTC — the analysis module, and a handoff to the next session
- `negsim/human_targets/stagger.py`: `thinking.py`'s analysis on RF-62 (before) and RF-65 (after); a test that it
  names the two runs and leaves RF-62's analysis alone (`tests/test_rf65_stagger.py`: 10 passed). Tried end to end
  on RF-62 and the mock rehearsal through a scratch folder of junctions: it writes its report (the mock's numbers
  mean nothing: the mock does not reason).
- The user is topping up USD 5 and asked that the next step can be done in another Claude session. The handoff
  is the section below.
- `tests/test_repo_hygiene.py` on this branch, with `stagger.py`: 7 passed (06:35 to 07:08 UTC). No need to rerun it.

### 2026-12-07 08:04 UTC — the top-up, the approval (handoff steps 1 to 3)
- `ListAgents` (06:37 UTC): two peer sessions open in this repo (`crowdsimulation-e3`, `crowdsimulation-85`), both
  idle. The user chose "This session runs it (Recommended)": RF-65's paid calls are made only here.
- Balance (DeepSeek's endpoint, 06:4x UTC): **USD 10.99** (10.99 topped up, 0.00 granted): the user topped up USD 10,
  not the USD 5 the handoff expected.
- The user approved "Approve, cap USD 3.50 (Recommended)". Recorded in `CLAUDE.md` (pending item 1, #178's entry,
  and the Budget line for the top-up); `budget.cap_usd: 3.50` and the header's "PAID RUN" lines in the config.
- `tests/test_rf65_stagger.py` and `tests/test_repo_hygiene.py`: 17 passed (the cap agrees with `CLAUDE.md`).
- It is Monday 08:04 UTC, peak hours; the off-peak test rerun and the pilot wait for 10:00 UTC.

### 2026-12-07 10:34 UTC — the off-peak test, the pilot (handoff steps 4 and 5)
- `ListAgents` again at 10:00 UTC: the same two peers, idle; no `runs/rf65*` folder and no `rf65` ledger line.
- `test_stop_at_cap_runs_until_the_guard_stops_it_and_the_spend_stays_under_the_cap`, off-peak (10:00 to 10:01 UTC):
  **1 passed**, as expected (the 06:00 UTC failure was the known peak-hours one).
- Pilot, `--limit 20` (10:00 to 10:33 UTC): 20 sessions, 142 calls, **USD 0.1719**, all `off_peak`; 18 passed, 2
  collisions. Checks (a scratch script over `sessions/*.json`): 100 decision points, **12 put off, each
  `deferred_s` 1.0**; **no step with two re-asks**; every reply and debrief `finish_reason: stop`; all 142 calls on
  fingerprint `bc19ba97cbe016479903222bb1578db6` (RF-62's); no API or session error; `reask_first` 11 to 9.
- Read: in `S_head_on_02dfbadb_5767d932_r1` (a collision) both were due at 3.4 s; person 0 (`reask_first`) was asked,
  person 1 put off to 4.4 s, whose triggers include `other_moved_left:0`, the first one's new move. After that the two
  are asked in turn, about 1 s apart, as designed.
- Projection: USD 0.1719 / 20 x 272 = **about USD 2.34** (cap 3.50); at 33 min per 20 sessions, about 7.5 h. The rest
  started 10:34 UTC (Monday, off-peak until 01:00 UTC).

### 2026-12-07 15:42 UTC — paused at the user's request, 265 of 272 done
- The user asked to pause and finish in another session the next day. The run's process was stopped (`taskkill`)
  at 15:42:08 UTC, 1 s after a session's record was written (the runner's stdout to a file is buffered, so the
  `sessions/` count, not the log, shows where it is). The session in flight, if any, wrote no record and runs again
  on resume; its calls (at most a few, the last ledger line is 15:42:02 UTC) stay in the ledger.
- State: **265 of 272 sessions** have records, all readable, none `.aborted`; **1,602 calls, USD 1.9632**, all
  `off_peak`, no error, all on fingerprint `bc19ba97...`; 1,054 decision points, 113 put off (each 1.0 s), never two
  re-asks at one step. About 7 sessions (about USD 0.06, 10 min) are left. Nothing is committed from the run folder
  yet (it is on disk only; check `du -sh` and `.gitignore` before `git add`).

### 2026-12-08 04:32 UTC — resumed and finished; the analysis
- A new session, started 02:17 UTC (Tuesday, peak). `git pull`: up to date. `ListAgents`: two peer sessions open
  in this repo (`crowdsimulation-6a`, `crowdsimulation-28`), both idle; the user chose "This session
  (Recommended)" to resume RF-65. `sessions/` held 265 records (the top-level files were still the pilot's 20,
  rewritten at the end of a run). Balance **USD 9.08** (expected about 9.0).
- Waited for the off-peak window. At 04:00 UTC: peers still idle, no new `rf65` ledger line; resumed with the
  same command (04:00 UTC). It printed `completed: 7 session(s) run, 265 already done; actual cost USD 1.996247`;
  calls ended 04:07:44 UTC, replays at 04:27 UTC. 37 calls for the last 7 sessions (USD 0.0330).
- Whole run: **272 of 272**, 1,639 calls (1,095 decision sends, 544 debriefs), **USD 1.9962** (cap 3.50), all
  `off_peak`, every attempt `finish_reason: stop`, all on fingerprint `bc19ba97...`, no error. 117 re-asks put
  off, each 1.0 s; the only decision points sharing a session and a time are the 272 first asks. Balance after:
  **USD 9.05** (DeepSeek billed about 1.94); recorded in `CLAUDE.md`'s Budget.
- `python -m negsim.human_targets.stagger` -> `analysis/rf65_stagger.md`; `python -m analysis.start_walls` on
  RF-62 and RF-65; RF-63's dance check copied as `analysis/rf65_dance_check.py` (RUNS RF-62 and RF-65).
  **Choice, mine:** it also reports a 1.5 s window, because RF-65 defers by exactly 1.0 s and RF-63's
  window (`< 1.0 s`) cannot see a mirror one step late. A paired McNemar of RF-61 against RF-65 (a scratch
  script on `analysis.start_walls.sessions`): 232 against 223, 30 lost, 21 gained, p 0.26.
- `comparison_report.md` written; README row added. The run folder is 80 MB, no file over 5 MB; RF-62's whole
  folder (95 MB, replays included) is committed, so RF-65's is too, with no `.gitignore` change.
- `tests/test_rf65_stagger.py` and `tests/test_rf62_thinking.py`: 16 passed. `tests/test_repo_hygiene.py`: 7 passed
  (04:32 to 05:05 UTC).
- Committed and pushed; PR #179 out of draft (not merged); a comment on #55.

## Handoff to resume (written 2026-12-07 15:45 UTC; supersedes steps 1 to 5 below)

The approval (cap USD 3.50) is recorded in `CLAUDE.md` and covers the rest; the cap counts everything spent so far.
The user chose (2026-12-07) that only one session runs RF-65's paid calls.
1. On `feat/178-rf65-reask-one-at-a-time` (`git pull` first). `ListAgents`: if a peer session is open in this repo,
   ask the user which one resumes RF-65 (the runner has no lock).
2. Check it is **off-peak** with `date -u` (weekdays 04:00 to 06:00 and 10:00 to 01:00 UTC; Singapore time 12:00 to
   14:00 and 18:00 to 09:00; weekends all day). The runner has no peak-hours guard.
3. Check the balance (expected about USD 9.0; USD 10.99 before the run less about USD 1.96).
4. From `llm_negotiation/`: `python run_experiment.py configs/resolution/rf65_round1_head_on_stagger.yaml --client
   deepseek --confirm` (the same command; it resumes: the 265 recorded sessions are read back, not paid again). It
   ends with `completed: N session(s) run, 265 already done; actual cost USD ...`. If it prints `partial` or stops,
   rerun it.
5. Then the old handoff's step 6 (below): the balance into `CLAUDE.md`'s Budget, `python -m
   negsim.human_targets.stagger`, `analysis.start_walls`, RF-63's dance check, `comparison_report.md`, README row,
   `.gitignore`, the PR out of draft (not merged), a comment on #55.

## Handoff: what the next session does (written 2026-12-07 06:34 UTC)

**State.** Everything is committed and pushed. Stacked PRs, to be merged bottom-up and only when the user asks:
#175 (RF-63, `feat/174-rf63-keep-left` -> `main`), #177 (RF-64, `feat/176-...` -> `feat/174-...`), #179 (RF-65,
draft, `feat/178-rf65-reask-one-at-a-time` -> `feat/176-...`). Work on `feat/178-rf65-reask-one-at-a-time`.
Balance before the top-up: USD 0.99 (2026-12-07). No paid call has been made for #178.

1. **Before anything paid:** `ListAgents`. If another Claude session is open in this repo, ask the user which one
   runs RF-65 (on 2026-12-07 two sessions ran RF-63's paid extraction at once; the runner has no lock).
2. **Check the balance** (`GET https://api.deepseek.com/user/balance` with the key from `.env`, never printed). The
   user said they would top up USD 5, so expect about USD 5.99.
3. **The approval.** On 2026-12-07 the user chose "All 272, top up first (Recommended)", whose option named a cap
   of USD 3.50. Confirm it with the user (AskUserQuestion: "Approve, cap USD 3.50 (Recommended)") and record it in
   `CLAUDE.md`: add `#178` to the pending-sign-offs list (item 1: "... #174, #176 and #178 only") and an
   "**Approved for issue #178 only, <date>:**" entry after #176's, written as #171's is (sessions, cap,
   `experiment_name: rf65_round1_head_on_stagger`, the config, the estimate, off-peak, a pilot first, the
   balance). Then set `budget.cap_usd: 3.50` in `configs/resolution/rf65_round1_head_on_stagger.yaml` and its
   header's "PAID RUN" lines. `tests/test_rf65_stagger.py::test_the_cap_matches_claude_md` checks the two agree.
4. **Rerun off-peak** `tests/test_encounter_protocol.py::test_stop_at_cap_runs_until_the_guard_stops_it_and_the_spend_stays_under_the_cap`
   (it failed at about 06:00 UTC, in peak; a known peak-hours failure). Expect it to pass.
5. **Off-peak only** (weekdays: 04:00 to 06:00 and 10:00 to 01:00 UTC; weekends all day; the runner has no
   peak-hours guard). From `llm_negotiation/`:
   - pilot: `python run_experiment.py configs/resolution/rf65_round1_head_on_stagger.yaml --client deepseek --confirm --limit 20`
     (about USD 0.2 and 25 minutes). Read some pilot sessions: re-asks put off should carry `deferred_s` 1.0, no
     step should have two re-asks, `finish_reason: stop`, no API error, fingerprint `bc19ba97...` (RF-62's).
   - the rest: the same command without `--limit` (it resumes). RF-62 took about 7 h 45 min with its pilot, so
     start by about 16:00 UTC on a weekday to end before 01:00 UTC. If it must stop, rerun the same command: it
     resumes.
6. **After the run:** the balance again (record it in `CLAUDE.md`'s Budget, as #171's line); then
   - `python -m negsim.human_targets.stagger` (writes `runs/rf65_round1_head_on_stagger/analysis/`);
   - `python -m analysis.start_walls llm_negotiation/runs/rf62_round1_head_on_thinking llm_negotiation/runs/rf65_round1_head_on_stagger`
     (from the repo root);
   - RF-63's dance check (`runs/rf62_round1_head_on_thinking/analysis/rf63_dance_check.py`, on PR #175's branch,
     already in this one): set its `RUNS` to RF-62 and RF-65 in a copy for RF-65;
   - the questions: does the mirror rate (RF-62: 0.68) and the dance (58 of 68 failures) fall; do resolved
     sessions rise from RF-62's 188/256 (RF-61, thinking off: 232); do same-wall starts recover more (RF-62:
     0.24); is keep left kept (RF-62: both on their own left in 149 of 188).
   - a `comparison_report.md` in the run folder (as RF-62's), the README row, `.gitignore` if the replay logs are
     large (check `du -sh`), the PR out of draft, and a comment on #55.

## Open questions / risks
- ~~The top-up~~: done (USD 10, 2026-12-07).
- The runner has no peak-hours guard; RF-62 took about 7 h 45 min. Off-peak windows on weekdays: 04:00 to
  06:00 and 10:00 to 01:00 UTC (the pricing table), so a full run fits 10:00 to about 18:00 UTC.
- Whether staggering re-asks is realistic is a design question for the user (a 1.0 s delay is one choice;
  first asks stay simultaneous).

## Summary
RF-65 ran RF-62's 272 silent sessions (thinking on) with re-asks one at a time, 1.0 s apart, for USD 1.9962 of a
USD 3.50 cap (balance USD 9.05). **The pavement dance was mostly an artefact of asking both at once:** resolved
223/256 against RF-62's 188 (p < 0.0001), not clearly different from RF-61's 232 with thinking off (p 0.26);
same-wall starts recover 0.67 against 0.24; failed sessions with a dance 18 against 58; on a 1.5 s window the
mirror rate is 0.39 against 0.89. Keep left is kept (172 of 223 on own left). H7 still fails. Details:
`llm_negotiation/runs/rf65_round1_head_on_stagger/comparison_report.md`.
