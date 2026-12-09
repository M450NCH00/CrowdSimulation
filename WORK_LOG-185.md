# Work Log — Issue #185: RF-68: round 2 (narrow passage) with a fairer layout: meeting from the stretch's two ends

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/185
**Branch:** feat/185-rf68-passage-fair-layout (cut from `feat/75-rf19-round2-passage`, since RF-19's PR #186 is not merged yet; this branch's PR targets it)
**Started:** 2026-12-09 02:05 UTC

## Understanding the issue
RF-19 (#75) asked Step 1's question for the narrow passage on `rf5_passage_v1`'s at-rest layouts: the two stand
face to face inside the 0.8 m wide, 4.0 m long stretch, 0.3 m between bodies. 0 of 128 resolved, because any step
forward collides before a re-ask. That answers only the face-to-face case. RF-68 asks the same question where people
usually meet: each sees the other from its own end of the stretch, a few metres apart, while walking, so "who waits
or backs out" can be reached before anyone is inside.

The issue's tasks: new frozen cases, the reply-format question for the user, a mock rehearsal with a scripted check
that the layout can be resolved, a cost estimate and the user's cap, then RF-19's design on the new cases, with RF-8's
analysis, the 0.50 gate and Step 1's answer for the passage.

**Task 2 is answered (the user, 2026-12-09, before this branch):** "Keep refused, check pilot (Recommended)". The
parser and template stay RF-19's, so results compare with RF-19 and round 1. If the 10-session pilot's unreadable share
of first replies is above 0.10, I stop and ask the user again before the full run.

**Paid calls:** none until the user approves #185 and a cap is recorded in `CLAUDE.md` (pending item 1).

## Plan
1. **Layout.** `passage_meet_middle_v1` (`passage_meeting`) refuses any start outside the stretch, so it cannot give
   this layout. `corridor_to_bottleneck` (opposing flow) is the same corridor with each person in their own wide
   approach, but starts both the same distance from their ends. I add an optional per-person start
   (`start_setback: [west, east]`) and an optional `exit_setback`. A single number behaves exactly as before. Then a
   new scenario file with the passage's dimensions and backing speed.
2. **Source runs and cases** (plain ORCA, no model call): walking, centres 8 m apart (inside `llm_view_v2`'s 10 m),
   both 2 m from their ends (symmetric) and 1 m / 3 m (one nearer its end). Freeze them as a new case set.
3. **Config:** RF-19's design (8 core factors in 16 cells, 2 geometries, 4 repeats, silent, RF-61's set-up) on the new
   cases, the `passing` plug-in named.
4. **Mock rehearsal** and a scripted check that the layout can be resolved (RF-19's `passage_check.py`).
5. **Estimate** from RF-19's measured cost and the mock's call count; ask the user for the cap; record it.
6. **Pilot** (10 sessions, the stop rule above), **run**, RF-8's analysis, the gate, report and comparison.

## Progress log

### 2026-12-09 02:05 UTC — Branch and work log
- What I did: cut the branch from RF-19's branch and started this log.
- Why: RF-68 reuses RF-19's config, analysis and `passage_check.py`, which are only on `feat/75-...` until PR #186 merges.
- Result / what I found: preconditions pass (remote, `gh` auth, clean tree).
- Next step: read RF-19's work, the passage scenario and its cases.

### 2026-12-09 02:12 UTC — The layout and the cases (no model call)
- **Why not `passage_meet_middle_v1`:** `passage_meeting` refuses any `travelled` outside (0, passage length): it is
  built for a meeting already inside. The issue allowed a new scenario file; a new file alone cannot do it.
- **What I did [design]:** `corridor_to_bottleneck` (opposing flow) is the same corridor with each person in their own
  wide approach, but put both the same distance from their ends. I added an optional start per person,
  `start_setback: [west, east]`, which needs an `exit_setback` (as `passage_meeting`'s). **A single number lays the
  corridor out exactly as before** (tested: the shipped config's layout, and a number given again, are unchanged; the
  geometry dict gains no key). This is a change to an existing file, additive and backward compatible.
- New scenario file `configs/scenarios/passage_from_ends_v1.yaml`: `passage_meet_middle_v1`'s passage (0.8 m by 4.0 m),
  approaches, bodies, `exit_setback` 7.0 m and backing speed 0.92 m/s, the two starting outside it, walking. Tested
  equal to `passage_meet_middle_v1` in everything but the starts. Its two placeholders are added to
  `docs/parameters.md` and to `test_crowd_scenarios.py`'s exact list.
- **Layouts [design]:** both with the centres 8.04 m apart, inside the 10 m `llm_view_v2` describes in full (the
  existing bottleneck case `bottleneck_a35e31ca` forms at 12.3 m, beyond it). Symmetric: each 2.0 m before its own
  end (both 1.54 s from it). Asymmetric: agent 0 1.0 m (0.77 s), agent 1 3.0 m (2.31 s). This mirrors RF-19's pair of
  geometries (the same distance, equal or one further along), with "who reaches the end first" in place of "who has
  walked further in".
- Source runs `configs/cases/rf68_source_passage_from_ends.yaml` (plain ORCA, 4 runs, USD 0): all completed, both
  arrived, no collision. Case set `rf68_passage_v1` (`configs/cases/rf68_passage_cases_v1.yaml`, RF-19's rules word
  for word): `bottleneck_da3cecb4` (symmetric) and `bottleneck_8fc634fa` (asymmetric), both formed at step 0, walking
  1.3 m/s, tier T3, baseline resolved with a near miss (minimum separation 0.008 m and 0.002 m).
- Tests: `test_rf68_passage_from_ends.py` (new), `test_crowd_scenarios.py`, `test_passage.py`: 119 passed.
- Next step: the resolution config, with the `passing` plug-in named (its `CASE_TYPES` does not list
  `corridor_to_bottleneck`; a config can name the plug-in, so `passing.py` is not edited), then the mock rehearsal.

### 2026-12-09 02:24 UTC — Config, and a scripted check that the layout can be resolved
- `configs/resolution/rf68_round2_passage_from_ends.yaml`: RF-19's config with only the cases changed (the two
  `rf68_passage_v1` layouts, the `passing` plug-in named for them, design seed 185, `cap_usd` 0 and the mock until
  approval). `--plan`: 128 sessions, 16 cells x 2 geometries x 4 repeats.
- Mock rehearsal started 02:13 UTC (`runs_mock/rf68`), still running.
- **Scripted check** (`runs/rf68_round2_passage_from_ends_prep/passage_check.py` and `.txt`, RF-19's method: hand-
  written plans from 0 s, `plan_only`, `keep_line_replan`, no model call). On both layouts:
  - both walk on: collision; both stop (3 s, or until the other passes): deadlock;
  - **one stops where it is and the other walks on: not resolved** (collision, or a near miss with the nearer one
    walking on in the asymmetric layout). The waiter stands at its start, 0.4 m off the centre line, and the one
    coming out of the passage leaves it diagonally from the centre line at the mouth; in `plan_only` nothing steers
    it round the waiter;
  - **one steps 0.6 m to its right (slowly), or turns 90° right at 0.5 m/s for 1 s, then waits until the other
    passes, and the other walks on: resolved**, whichever of the two gives way, on both layouts; except that in the
    asymmetric layout the one 1.0 m from its end cannot step aside at 0.6 m/s for 2 s (it reaches the mouth first:
    collision), though turning aside works.
- **So the layout is resolvable, and the resolving move is the natural one (stand aside, let the other out), not
  RF-19's back out 4 m.** Risk for the paid run: an agent that stops on its line without moving aside does not count
  as resolved here, and a sidestep at speed 0 (one of the refused forms, `sidestep_standing_still`) is how a model
  might say "stand aside". The pilot's stop rule (unreadable share above 0.10) covers the refusals; the report should
  count "stopped without moving aside" separately.

### 2026-12-09 02:30 UTC — First mock: the description of v1's starts is wrong; version 2 starts on the centre line
- **First mock rehearsal** (`runs_mock/rf68`, v1 cases) finished: 128 of 128 sessions, 11.84 calls and 8.03 decision
  points a session, every session a collision (120) or passed with a near miss (8): the mock's scripted replies never
  stand aside. Plain ORCA: no collision, no deadlock, a near miss in all 128, so it resolves none (a strict baseline,
  as in RF-19).
- **Found reading the first prompt** (`S_bottleneck_8fc634fa_0a569b90_r1.md`, the asymmetric case): in v1 each starts
  0.4 m to its right and walks diagonally to the centre line 0.6 m before the mouth. From 1.0 m out that is a 45°
  heading, so the agent was told "a passage 2.47 m wide, the wall on your left 1.80 m, on your right 0.67 m" (the
  1.75 m approach measured across its heading), "1.2 m ahead of you, the passage narrows" (1.0 m), and the other
  "39° to your right ... drifting to your left by 36°". Round 1's head-on cases start on a straight line; this would
  have confounded the passage with an odd description.
- **Fix [design]:** start each on the centre line, walking straight at the opening, still ending on its own right. A
  new optional key, `start_lateral_offset` (only with a list of starts; default `lateral_offset`, so v1 rebuilds as
  frozen). **The case store only adds** (a changed case is refused under a frozen name), so v1 stays as a recorded,
  unused dead end: `passage_from_ends_v1.yaml`, `rf68_source_passage_from_ends`, case set `rf68_passage_v1`. New:
  `configs/scenarios/passage_from_ends_v2.yaml`, `configs/cases/rf68_source_passage_from_ends_v2.yaml` (4 runs, all
  arrived, no collision, USD 0), case set `rf68_passage_v2` (`configs/cases/rf68_passage_cases_v2.yaml`):
  `bottleneck_717becf7` (each 2 m before its end) and `bottleneck_8a3b1bd7` (1 m / 3 m), both at step 0, exactly
  head-on (heading difference π), 8.0 m apart, closing at 2.6 m/s, tier T3, plain ORCA through with a near miss
  (0.006 m and 0.0004 m). The config now runs on these.
- **Scripted check on v2** (`passage_check.txt` rewritten): stepping 0.6 m to one's right, then waiting until the other
  passes, **resolves in all four** (either person giving way, both layouts); turning 90° for 1 s at 0.5 m/s (0.5 m
  aside) mostly leaves a near miss; stopping on the line collides; both stopping deadlocks. v1's results are in the
  previous entry; the file now holds v2's.
- Tests: `test_rf68_passage_from_ends.py` (v1 and v2), `test_crowd_scenarios.py`, `test_passage.py`: 126 passed.
- Mock rehearsal on v2 started 02:29 UTC (`runs_mock/rf68_v2`).

### 2026-12-09 02:43 UTC — Exact counts in the tests
- `tests/test_resolution.py`, `test_ethnicity.py`, `test_avoidance_runs.py`, `test_execute.py`: 3 failed, 250 passed,
  29 skipped (8 min). All three were exact lists or counts, as the memory of earlier issues said to expect:
  - `test_resolution.py`: two-person cases 38 → 42 (the 4 new cases, 2 of them unused v1). Updated with a note.
  - `test_avoidance_runs.py`: run folders of log schema 5, +8 (the v1 and v2 source runs). Updated with a note.
  - `test_ethnicity.py::test_configs_written_before_have_no_ethnicity_anywhere`: failed for this config **and for
    RF-19's `round2_passage_screening.yaml`**. Both hold `ethnicity_pair: [same]`, so both belong on the list of configs
    written after #92. **RF-19's omission is already on PR #186's branch** (its checks ran `test_llm.py`,
    `test_repo_hygiene.py` and `test_avoidance_runs.py`, not this module). Added both here, with a note.
- Rerun of the failed ones: 64 passed, 31 skipped.

### 2026-12-09 02:46 UTC — Mock rehearsal on v2; cost estimate
- `runs_mock/rf68_v2` (02:29 to about 02:44 UTC): 128 of 128 sessions, **9.78 calls and 6.47 decision points a
  session**; 108 collisions, 20 passed, 8 of them resolved in `plan_only` (the mock's scripted plans). Plain ORCA: no
  collision, no deadlock, a near miss in all 128 (resolves none). The first prompts read right: "a passage 1.75 m wide,
  the wall on your left 0.88 m, on your right 0.88 m", "1.0 m ahead of you" (or 3.0 m), "Person 1, 8.0 m away,
  straight ahead of you", "you would meet Person 1 in about 3.1 s".
- **Estimate:** RF-19's measured cost a call, USD 0.085927 / 563 = USD 0.000153 (same set-up, off-peak). At the mock's
  9.78 calls a session, 128 sessions cost **about USD 0.19**; at 6 to 14 calls, USD 0.12 to 0.27. RF-19's real call
  count was close to its mock's (4.4 against 4.09); RF-36's mock undercounted by about 20%. The preview's worst case
  (every send at the reply cap, every retry) is USD 19.67. Double at peak. **Recommended cap: USD 0.50**, as RF-19's,
  with `stop_at_cap`.
- Next: ask the user for approval and the cap (pending item 1); no paid call before it is recorded in `CLAUDE.md`.

### 2026-12-09 02:52 UTC — Approval recorded; run waits for 10:00 UTC
- The user chose "Approve, cap USD 0.50 (Recommended)" for #185 only and "From 10:00 UTC (Recommended)". Recorded in
  `CLAUDE.md` (pending item 1, with the stop rule); the config's `cap_usd` is 0.50 and its header says PAID RUN.
- Wednesday 02:52 UTC is peak (01:00 to 04:00 and 06:00 to 10:00 UTC). A one-shot reminder in this session resumes
  the work at 10:04 UTC (18:04 local): peer-session check, pricing check, balance, then the 10-session pilot.

### 2026-12-09 10:04 UTC — Pre-run checks; pilot; stop rule not met; rest of the run started
- `ListAgents`: one peer session in this repo (`crowdsimulation-9b`, idle 8 h). It was told by message that this
  session runs RF-68's paid run and to make no paid call until it ends.
- Pricing check (`docs/pricing-check.md`): the page read at 10:05 UTC matches the table (every price of
  `deepseek-flash` and `deepseek-v4-pro`, the versions, the peak hours). `date_checked` 2026-12-09 alone; pinned date in
  `tests/test_llm.py` (45 passed); `--plan` unchanged. Commit 62c3694f9.
- Balance (`GET /user/balance`, key not printed): **USD 8.97**, as after RF-19.
- Pilot, `--limit 10` (10:05:31 to 10:11:36 UTC): 10 sessions, 105 calls, **USD 0.018811**; 4 passed, 3 collisions,
  3 deadlocks (the run's outcome; the gate reads `plan_only`, analysed after the run). Projected over 128 sessions:
  about USD 0.24, inside the cap.
- **Stop rule** (the user, "Keep refused, check pilot"): **0 of 20 first replies unreadable** (RF-19: 79 of 256), so
  no stop. Every first plan was readable; most step aside 0.3 to 0.5 m before or at the narrow stretch, several slow
  down to let the other through ("Give the elderly man ... plenty of room").
- 10:12 UTC: the remaining 118 sessions started (resume, same command without `--limit`), in the background.

### 2026-12-09 11:36 UTC — Run finished; analysis and report
- The rest finished at 11:31:26 UTC: 128 of 128 sessions, **USD 0.266632** in 1,496 calls (the ledger agrees), every
  call fingerprint `bc19ba97…` (RF-19's and RF-40's). 11.7 calls a session: the mock's 9.78 undercounted by 16%.
  Balance (endpoint, 11:31 UTC): **USD 8.70**; recorded in `CLAUDE.md`'s Budget.
- **Gate fails: 7 of 32 first runs (0.22, CI 0.11 to 0.39)**; all 128: 33 resolved, 42 deadlocks, 37 collisions,
  16 near misses. `plan_orca` 41, plain ORCA 0 (a near miss in every session).
- RF-8's report: **`load[p1]` survives Holm** (OR 0.07, Holm p 0.001): with a suitcase 4 of 64 resolve, without 29 of
  64; the one with the suitcase gives way too and both waiting deadlocks (both stopped in 14 of 26 such deadlocks).
- `analysis/rf68_first_plans.py` (adapted from RF-19's; classes the whole first plan, since both start walking): 236 of
  256 first plans move aside (median 0.35 m) and keep moving, 8 move aside and wait, 3 walk on, **0 stop without moving
  aside**, 0 back up, 9 unreadable after the retry. I first counted only speed 0 as stopping and widened it to 0.3 m/s
  or slower (RF-19's creep line) after one resolving plan held 0.05 m/s "until the other passes"; the first-plan
  counts moved by 5 (3 → 8 move aside and wait). Every resolved session had a stop in the replay; person 1 (nearer
  in the 1 m / 3 m layout) passed first in 16 of 17 resolved sessions there.
- `comparison_report.md` (against RF-19 and RF-61) and the README row.

### 2026-12-09 12:18 UTC — Repo checks; PR
- `test_llm.py`, `test_avoidance_runs.py`, `test_ethnicity.py`, `test_resolution.py`, `test_rf68_passage_from_ends.py`:
  278 passed, 31 skipped. `test_repo_hygiene.py`: 7 passed (41 min). Posted on PR #187.
- PR #187 opened against `feat/75-rf19-round2-passage`; results commented on #185, the test fix noted on #186.

## Open questions / risks
- **The gate fails (0.22).** What follows is the user's choice. Extraction (RF-20, #76) has 33 resolved sessions to
  work from, though the gate failed. The talk or non-verbal condition may break the courtesy deadlocks. Thinking mode
  changed round 1's rule (RF-62).
- **Position and role are confounded:** person 1 is always the west walker, and the nearer one in the 1 m / 3 m
  layout, so "nearer passes first" and "person 1 passes first" are not separated (11 of 16 in the symmetric layout,
  p 0.21).
- The case design (starts, distances, v2 on the centre line) and the first-plan classes are mine, recorded above.
- **PR #187 is stacked on #186.** It carries the `test_ethnicity` allowlist fix that #186 lacks.

## Summary (fill in at the end)
- **Done:** a start per person for `corridor_to_bottleneck` (backward compatible), the cases `rf68_passage_v2` (v1
  frozen, unused), a scripted check, a mock rehearsal, the user's approval (cap USD 0.50), a pricing check, a 10-session
  pilot (stop rule not met), the 128-session run (USD 0.2666), RF-8's analysis, the gate, a first-plan analysis, and
  the report against RF-19 and RF-61.
- **Result:** 7 of 32 first runs resolved (0.22); the gate fails, but RF-19's 0 becomes 33 of 128. The agents step
  aside and walk on as in a corridor, and reach waiting only after replanning. A suitcase makes both give way and
  deadlock (OR 0.07, survives Holm). Only 4% of first replies were unreadable.
- **PR:** #187, base `feat/75-rf19-round2-passage`.
