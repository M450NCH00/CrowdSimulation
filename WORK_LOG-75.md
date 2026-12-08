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

## Open questions / risks

## Summary (fill in at the end)
