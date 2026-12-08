# Work Log — Issue #75: [Experiment] RF-19: round 2 (narrow passage), screening

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/75
**Branch:** feat/75-rf19-round2-passage (from `origin/main`, after PRs #181 and #183 merged; RF-15's PR #184 not merged)
**Started:** 2026-12-08 12:00 UTC

## Understanding the issue

Round 2 asks Step 1's question for a narrow passage: a stretch only one person can use at a time, so someone has
to wait or back out, where in round 1 the question was which side. The cases (`rf5_passage_v1`) and the passing
scenario's template (`scenario_passing_v1`) exist. The issue asks for a mock rehearsal, a lean design (D15), a
gate fixed before the run, the run, RF-8's analysis, and Step 1's answer with a comparison with round 1.

The user said "ok I approve" on 2026-12-08, after I said RF-19 needs their approval and a cap. **No cap was given**,
so no paid call: I prepare the design and the mock rehearsal, then ask for the cap with an estimate, and record
the approval and cap in `CLAUDE.md` before any paid call.

The issue's 2026-11-25 update says to decide the template, execution and reply format after RF-49 and RF-52.
Both are done: the menu did worse than free steps (RF-49) and the grid is a test bench (the user, 2026-11-27), so
round 2 keeps free steps in the continuous simulator.

## Plan

1. Design (mine, recorded as decisions): round 1's current set-up (RF-61's), the passage cases, a lean design.
2. Mock rehearsal: the `i_am_out_of_the_stretch` event, back-up plans, outcome columns (who backed out, how far,
   delay, deadlock); decision points per session against round 1's mock.
3. Cost estimate from RF-61's measured cost per call and the mock's call count; ask the user for the cap.
4. With the cap recorded: pilot, run, RF-8's analysis, Step 1's answer.

## Progress log

### 2026-12-08 12:20 UTC — Design, and the first mock rehearsal
- **Design (mine, [design]),** `configs/resolution/round2_passage_screening.yaml`:
  - **Set-up:** RF-61's, the latest thinking-off one (silent, `keep_line_replan`, up to 6 decision points, the
    turn-taking exchange, `resolve_v12`, `resolve_factors_v3`, `llm_view_v2`, thinking off), so effects compare
    with round 1 (D15). Free steps: RF-49's menu did worse, and the grid is a test bench (the user, 2026-11-27).
    Thinking off: RF-62 resolved less and cost about ten times as much a session.
  - **Factors:** D15's 8 core factors (age, gender, urgency, mobility aid, load, distraction, assertiveness,
    residence) in 16 cells, a 2^(8-4) resolution IV fraction (8 is the most 16 runs take at resolution IV). Held at
    base: the memory note (no measured effect in RF-61), familiarity, attractiveness, ethnicity (same pair),
    surroundings, time of day. A slow backer (`passage_meet_with_speeds`) is not in: it would be a third geometry,
    and the issue says 1 or 2.
  - **Geometries:** two layouts of `rf5_passage_v1` (the user's case set, 2026-10-23): both walked in equally, and
    one walked further in ("who has walked further in" as the geometry).
  - **Repeats 4**, as round 1 since RF-40; no counterfactual pairs (ethnicity and attractiveness are held).
  - **Silent only:** round 1 showed non-verbal and talk do not differ from silent (RF-40).
  - **Gate:** 0.50 of the 128 sessions in `plan_only`, as round 1.
- **First mock rehearsal (`runs_mock/rf19`, the walking layouts): every session collided at 0.1 s.** The walking
  cases start the pair 0.8 m apart (centres) closing at 2.6 m/s, 0.115 s to collision (`cases/passage_36a66c39.v1.json`,
  snapshot): no reply can act. So the outcome columns were all collisions and back-up plans could not be checked.
- **Changed to the two at-rest layouts** of the same case set (`passage_03a2a59a`, `passage_889517b0`): the pair
  stands 0.8 m apart inside the 4.0 m stretch, closing speed 0, so someone has to back out. Rerunning the mock
  (`runs_mock/rf19_rest`).

### 2026-12-08 12:37 UTC — Mock rehearsal at rest; the passage can be resolved, but only by backing well out
- **Mock rehearsal on the at-rest layouts** (`runs_mock/rf19_rest`): 128 of 128 sessions complete, 2 decision points
  and 4.09 calls a session; every session a collision. Back-up plans run and their distances are recorded
  (`backed_distance_*`, up to 0.74 m), deadlock and who-first columns are filled; plain ORCA resolves 0 and deadlocks
  in 64 (both walked in equally). The collisions are the mock's: its scripted replies never pair backing up with
  waiting (in the session read, one backed up while the other carried on into them).
- **So I checked by hand that the passage can be resolved** (`llm_negotiation/runs/rf19_round2_passage_screening_prep/`,
  the executor through the test suite's `run_plans`, no model call): backing just out of the stretch and waiting on
  the centre line still collides; backing 4 m, stepping 0.6 m aside and waiting, while the other waits 6 s and then
  walks, **resolves** (the other passes first, 4.0 m backed); both waiting deadlocks. The stretch event itself has unit
  tests (`tests/test_execute.py`).
- **Risk for the paid run:** resolving needs the one who backs out to clear the approach as well, not only the
  stretch. A low resolved share may be the passage's difficulty, not the model's; the report should say so.
- Gate reason corrected: plain ORCA resolves 0 of 128 in the mock (deadlock in 64), not "deadlocks on every seed".
- **Cost estimate** (RF-61's measured USD 0.000167 a call, 7.08 calls a session): the mock ends sessions early, so its
  call count (4.09) is no guide. If a passage session takes 6 to 14 calls (up to 6 decision points each, and the
  debriefs), 128 sessions cost about USD 0.13 to 0.30; the preview's worst case is USD 19.84 (every send at the
  reply cap, every retry). A 10-session pilot first will give the real count.

## Open questions / risks

## Summary (fill in at the end)
