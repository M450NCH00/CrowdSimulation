# Work log: issue #77 (RF-21), round 3: someone behind says "excuse me"

Branch `feat/77-rf21-round3-overtaking`, from `main` after round 2's PRs were merged (2026-12-13). Track #55.

## Decisions

The user closed round 2 on 2026-12-13 and asked to start round 3 ("Yes do that", to: merge round 2's PRs, write round 2
up, close RF-13, and start building round 3 on the mock client). Accepted in that answer, as I proposed them:
- **Conditions:** silent, non-verbal and talk (RF-40's), so how much talk helps is the finding.
- **Set-up:** round 2's (`resolve_v12` family, `llm_view_v2`, `keep_line_replan`, up to 6 decision points, the
  turn-taking exchange, `deepseek-flash`), thinking off.
- **Headphones unseen** by the person behind: a hearing change only, so no per-person line is needed in the prompt.
- **Measure how far people step aside**, not only whether they do (round 2's lesson).

Chosen by the user on 2026-12-13 (AskUserQuestion, all four recommended options):
- **Corridor width 1.2 m only** [design]: passing needs the person in front to move almost to one wall (two bodies of
  0.5 m and the 0.1 m margin need 1.1 m). One geometry, as the lean screen asks.
- **Footsteps heard from behind within 2.0 m** [placeholder]: no published distance found; to look for a source
  before the paid run. Off by default, so earlier configs do not change.
- **Headphones cut hearing to 1.0 m** [placeholder], for speech and footsteps: `heard_close_m`, the distance people
  choose to talk at (Pearsons et al. 1977).
- **A new step condition "until they have moved aside"** for the person behind, in a new template version.
  "I have passed them" and "they have passed me" are covered by the existing `other_passes`.

`reason_given` (the person behind has an urgent errand or none) is the existing core factor `urgency` on person 0.

## Plan

1. New avoidance scenario `corridor_overtaking` (a new file; one line in the registry and in `rulegen/cases.py`).
2. Scenario config, source runs (plain ORCA) and the case set.
3. A resolution plug-in `overtaking` (new module, one line in the plug-in registry) with its own frozen template and
   the event `they_have_moved_aside`.
4. Footsteps and headphones: hearing footsteps from behind (a new `llm_view_v3`, off unless set) and a per-person
   hearing range for the person in front.
5. A core template version that offers the new step condition.
6. The screening config (8 factors in 16 cells, 1 geometry, the exact-repeat set, the gate fixed before the run), tests
   that earlier configs behave as before, and a mock rehearsal of every trigger path, headphones on and off, every event.
7. Pilot and screening are paid: each needs the user's approval and cap in `CLAUDE.md` first.

## Log

### 2026-12-13 02:43 UTC - decisions recorded; plan

### 2026-12-13 02:53 UTC - stage 1: the corridor, the cases and the plug-in

- New avoidance scenario `corridor_overtaking` (`negsim/scenarios/corridor_overtaking.py`): issue #26's overtaking with
  two walls; one line each in `scenarios/registry.py` and `rulegen/cases.py` (short name `overtake`).
- `configs/scenarios/corridor_overtaking_v1.yaml`: 1.2 m wide, headway 4.0 m, 40 m, speeds 1.48 and 1.10 m/s
  (overtaking.yaml's). Plain ORCA source runs (`configs/cases/rf21_source_corridor_overtaking.yaml`, 2 repeats): both
  completed, the faster past at 13.2 s, with a near miss (min separation about 0). Case set `rf21_overtaking_v1`: one
  case, `overtake_30b75d35`.
- New scenario template `scenario_overtaking_v1` (frozen in the manifest): passing's place lines; events `other_passes`
  (reworded: "until one of you has passed the other"), `other_stops`, and the new `they_have_moved_aside`. The core
  template does not change: the reply format lists the scenario's events.
- New plug-in `overtaking` (`negsim/resolution/scenarios/overtaking.py`, one line in the plug-in registry), a
  `PassingScenario` with `they_have_moved_aside` (room beside the partner for this agent's body and the 0.1 m margin,
  measured square to the partner's direction to the nearest wall) and outcome columns `max_aside_m_<agent>`.
- **Design choice:** round 3 needs `protocol.always_heard: false`. Round 1 and 2 (from RF-40) let everyone in the
  encounter hear a message whatever the distance; here hearing range is the point (headphones), so it is off.
- Mock smoke test (48 sessions, the three conditions, `runs_mock/rf21_smoke`): every session completed. As expected
  before footsteps exist, the person in front is never asked in silent or non-verbal.

### 2026-12-13 02:55 UTC - stage 2 planned: footsteps and headphones

What the code has and lacks (read before building):
- The person in front is already asked only once D4 holds for them (sees the other, or hears them speak to them);
  hearing speech already has a range (`llm_view.hearing_range_m`, 3.2 m), and `surroundings` already sets it for a
  whole session (`factors.hearing_range_m`). Footsteps do not exist, and hearing is the same for everyone.
- **Headphones cannot be a core factor** without a new version of every factor template (they must list exactly the
  core attributes) and of the persona schema. Scenario factors exist in scenario templates (`factor_lines`) but no
  design passes their levels to a session. So headphones need their own small wiring.

Plan for stage 2 (each off by default, so earlier configs behave as before):
1. `LLMViewSettings`: optional `footsteps_range_m` and `headphones_hearing_m`, left out of `as_dict` when unset (so
   earlier runs' recorded settings are unchanged). New `configs/resolution/llm_view_v3.yaml`: `llm_view_v2` plus
   `footsteps_range_m: 2.0` [placeholder] and `headphones_hearing_m: 1.0` [placeholder].
2. Per-listener hearing: the exchange takes a hearing range per person (the headphones wearer's
   `headphones_hearing_m`), for speech and footsteps.
3. Footsteps in D4: the other is within the listener's footsteps range (the smaller of `footsteps_range_m` and their
   hearing) and walking; first prompts only.
4. Footsteps in the description: a new core template version `resolve_v13` (resolve_v12 word for word plus one line,
   "You hear footsteps {direction}, {band}."); a config with footsteps on and an older core template is refused.
5. A design factor `headphones` (levels `neither`, `p1`: the one in front wears them), unseen, read by the session to
   set that person's hearing; recorded in the session's factors.
6. Tests: earlier configs plan and run as before; footsteps trigger the person in front at 2.0 m, at 1.0 m with
   headphones, never beyond; speech is not heard beyond 1.0 m with headphones; `they_have_moved_aside` and
   `max_aside_m` on hand-made states. Then the screening config and the mock rehearsal.

### 2026-12-13 03:32 UTC - stage 2 built: footsteps, headphones, the screening config

Built as planned, each off by default:
- `perceive.py`: `LLMViewSettings.footsteps_range_m` and `headphones_hearing_m` (optional, left out of the record when
  unset); `footsteps_heard` (a walker, at least 0.3 m/s [design], within the smaller of the footsteps range and the
  listener's hearing); `Exchange.headphones` and `hearing_m` (speech is heard within the listener's own range); the
  view's `footsteps` (the nearest unseen walker heard).
- `protocol.py`: D4 counts footsteps as perceiving the other (first prompts and re-asks alike).
- `resolve_v13` (frozen): resolve_v12 plus `footsteps_heard`, "- You hear footsteps {direction}, {band}.", under WHAT
  YOU CAN HEAR. `llm_view_v3.yaml`: v2 plus the two placeholders (2.0 m, 1.0 m).
- `design.py`: factor `headphones`, levels `neither` and `ahead` (the one who starts ahead; worked out from positions,
  `experiment.ahead_of`), last in `ALL_FACTORS`, so earlier cells keep their ids. Unseen and not told to the wearer
  (an assumption: a person knows they wear headphones, but resolve_v13 has no line for it). The session records
  `headphones: {wearer, hearing_m}` only when someone wears them.
- `experiment.check_hearing`: refuses footsteps with a core template that has no wording for them, and the factor
  without `headphones_hearing_m`. The cost bound counts the footsteps line (RF-72's preview unchanged, USD 26.794).
- **Two fixes to the overtaking plug-in found by the tests:**
  1. The one behind slowing to the other's pace read as "separating", so the passing plug-in's prediction ended the
     encounter as passed after 0.1 s, before anyone overtook. The plug-in now keeps the conflict while the two's own
     paces, from where they are, would bring them within touching distance.
  2. `resolved` is now issue #77's: the one behind got past within the time limit with no collision, near miss or
     deadlock (round 2's "cleared" said nothing about getting past). New columns: `behind`, `got_past`, `got_past_s`
     (centre ahead of the other's by the two radii, before the other arrives), `aside_side_<agent>` (left or right
     facing +x, none within 0.05 m [design]); delays and passing sides were already there.
- **Found while testing: the 1.2 m corridor leaves at most 0.2 m between two bodies, both against a wall** (0.7 m
  between centres less 0.5 m of radii), against the 0.1 m near-miss line. A scripted pass (follow until they move
  aside, then step right and walk on) got past at 12.6 s with a 0.03 m near miss: not resolved. To raise with the
  user before the paid run.
- `configs/resolution/rf21_round3_overtaking_screening.yaml`: RF-68's 16-cell fraction with `headphones` in place of
  `residence`, 4 repeats, the three conditions: 192 sessions; `resolve_v13`, `llm_view_v3`, `always_heard: false`,
  otherwise RF-72's set-up; gate 0.50 fixed before the run; cap 0.0 (not approved).
- Tests: `tests/test_rf21_overtaking.py`, 20 passed.
- Existing tests: 390 of 394 passed in the related modules; the 4 failures were 3 lists and counts that needed the new
  case, plug-in and config (updated) and one slip of mine, caught by `test_factors`: the line recording widened
  bodies had moved inside the headphones block, which would have dropped `bodies` from every record of a design with
  `load` (fixed before any rehearsal was kept). After the fixes the four modules pass (156).
- 04:00 UTC: **mock rehearsal on the fixed code** (`runs_mock/rf21_rehearsal3`): 192 sessions completed, 2.65 calls a
  session; 96 records with headphones and 96 with widened bodies (the `load` cells), as designed. The person in front
  was first asked on footsteps ("further away"; "close by" with headphones) or, in 4 talk sessions, on speech first.
  New columns in every mode. **Plain ORCA never resolves this corridor:** it gets the one behind past in 96 of 192
  (never when the one behind carries the large suitcase), every time with a near miss (median clearance 0.000 m).
  plan_orca: 84 got past, 72 of them with a near miss. So with the near-miss line at 0.1 m and at most 0.2 m of room,
  the gate may be close to unreachable for reasons of geometry, not of the agents: a decision for the user before
  the paid run (keep, widen the corridor, or report "got past without collision" beside the gate).
- Mock rehearsal (before the two plug-in fixes): 192 sessions completed, 2.35 calls a session; the person in front was
  first asked on footsteps in every condition ("further away"; "close by" with headphones), and on speech first in 4
  talk sessions. To be run again with the fixes.

### 2026-12-13 04:22 UTC - the corridor widened to 1.4 m; two more fixes to the overtaking plug-in

The user's choice (asked after the rehearsal above): "Widen to 1.4 m (Recommended)". New files, version 1 kept as a
record: `configs/scenarios/corridor_overtaking_v2.yaml` (width 1.4 m, otherwise v1), source
`configs/cases/rf21_source_corridor_overtaking_v2.yaml` (plain ORCA, 2 repeats, no collision), case set
`rf21_overtaking_v2` with case `overtake_4d03a367`. The screening config now uses it.

Re-testing a scripted pass at 1.4 m found two more faults, both in what "until one of you has passed the other"
(`other_passes`) meant in an overtake; the plug-in now overrides it:
1. Inherited from the passing plug-in (head-on): "the other is behind me and moving away". For the one in front the
   other is behind from the start, so the front's step ended as soon as the two drifted apart sideways, with the one
   behind still behind (the front stopped at 0.275 m of a 0.4 m sidestep).
2. With the centres just level counted as passed, both stepped back to the centre line side by side: a 0.08 m near
   miss. Now the one who started behind must be clear ahead, by the two radii and the 0.1 m margin [design], and the
   two moving apart. `got_past` (outcomes) still uses the two radii.
- Also learnt (not a fault): a sidestep step ends once that far aside, whatever its until says (RF-29's lesson); a
  scripted plan needs a plain step after it to keep the new line.
- After the fixes, the scripted pass (the front 0.4 m left; the follower waits for them to move aside, steps 0.4 m
  right at their pace, then walks on) gets past at 13.0 s with 0.30 m between them: resolved.
- Tests: `test_rf21_overtaking.py` 21 and `test_resolution.py` pass (92).
- 04:43 UTC: **mock rehearsal at 1.4 m** (`runs_mock/rf21_rehearsal_1_4m`): 192 sessions completed, 2.92 calls a
  session. The person in front was first asked on footsteps ("further away"; "close by" with headphones), on speech
  first in 4 talk sessions, or not at all where the mock's follower never closed in. Plain ORCA now gets the one
  behind past in all 192 (the large suitcase included) but still with zero clearance, a near miss every time: ORCA
  never moves the one in front over, it squeezes past. plan_orca: 144 got past, 12 resolved. So the gate is now
  reachable by geometry (the scripted pass cleared by 0.30 m), but only if the agents make room; plain ORCA's 0 of
  192 is the baseline the agents are compared with.

### 2026-12-13 04:49 UTC - paid run approved; checks before paying

- The user approved paid runs for #77 only, choosing "Approve, cap USD 0.50 (Recommended)": recorded in `CLAUDE.md`
  (pending item 1) and the config (`cap_usd: 0.50`); a test checks the two match.
- No published distance for hearing footsteps, or for hearing with headphones, was found before paying (a search
  found ultrasonic and seismic footstep detection only, and news and vendor pages on headphones): both stay
  placeholders, to be reported as such.
- Checks: Sunday, off-peak all day; no other Claude session running (ListAgents); DeepSeek's prices unchanged (new
  row in `docs/pricing-check.md`); balance USD 3.82.
- 04:49 to 04:55 UTC: **paid pilot**, 10 sessions, USD 0.0103 (projects about USD 0.20 for 192). 6 passed, 4 collided
  (the session's own end). **Stop rule: 2 of 18 first replies unreadable (0.111), over 0.10**, both in session
  `S_overtake_4d03a367_b8ed9870_r2`, each the same after its retry: the one behind planned "once past, step back
  right" with a step starting at `other_passes` (`unknown_start`, round 2's familiar failure); the one in front,
  hearing footsteps close behind and seeing no one, planned "until they are 1.0 m away" (`until_at_distance_with_nobody_in_view`,
  new with footsteps). The person in front was not seen in 2 of the 10 sessions' first replies (18 agents asked).
- 05:14 UTC: asked the user; answer "Run the rest as is (Recommended)": the other 182 sessions unchanged; the report gives
  the full run's unreadable share and both kinds of failure.


### 2026-12-13 06:32 UTC - run finished; analysis and report

- The other 182 sessions (05:14 to 06:25 UTC): all 192 completed, USD 0.1976 for 1,282 calls (cap 0.50), no failed
  call. Balance **USD 3.62** (the key not printed), recorded in `CLAUDE.md`, Budget.
- Unreadable first replies over the full run: **15 of 348 (0.043)**; all decision points 52 of 870 (0.060). Both of the
  pilot's kinds recur (a distance to someone heard but not seen: 4 first replies; a step starting at "the other
  passes": 3), plus "after N seconds" (3) and field errors (5).
- `python -m analysis` (RF-8) and `python -m analysis.gate`: **the gate fails, 10 of 48** (0.21); silent 3, non-verbal 1,
  talk 6 of 16. 32 of 192 overall; `plan_orca` 32; plain ORCA 0 (it always gets past with a near miss). Holm: no effect
  on resolution; urgency raises speaking up (OR 12.5) and planning left; assertiveness lowers slowing.
- `analysis/rf21_overtaking.py` (no model call): 98 collisions, 49 never got past, 13 near misses, 32 resolved. The one in
  front never moved 0.05 m in 105; their first plan had no sidestep in 94 of 149 readable ("keep walking and let them
  pass"). Front moved at least 0.3 m: 29 of 57 resolved; less: 3 of 135. Talk 21 of 64, by warning the one in front at
  0.1 s; with headphones the warning waits to 8.5 s and talk resolves 3 of 32 against 18 of 32. RF-8 does not know
  `headphones`, so that comparison is the script's (Fisher, all 192 p < 0.01; design only p 0.29).
- In the 49 never-got-past sessions the one behind fell in behind, by choice from the start or after trying; the one in
  front was never asked in 32 of them.
- Report: `runs/rf21_round3_overtaking_screening/comparison_report.md`. README row updated. Committed 730a4ddaf.

### 2026-12-13 07:20 UTC - repo checks; PR

- RF-21's tests with RF-72's, RF-70's, `test_resolution`, `test_encounter_protocol`, `test_perceive`, `test_factors`,
  `test_ethnicity`, `test_llm` and `test_repo_hygiene` (06:33 to 07:17 UTC): 409 passed, 35 skipped, **2 failed**, both in
  `test_ethnicity`'s list of configs written after #92: `llm_view_v3.yaml` and RF-21's screening config were not on it
  (as round 2's runs were added in turn). Added; `test_ethnicity` again: 63 passed, 37 skipped.
- PR opened into `main`.
