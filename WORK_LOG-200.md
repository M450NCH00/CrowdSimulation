# Work Log — Issue #200: RF-74: ask one person first, at the start and at every re-ask (make-way passage)

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/200
**Branch:** feat/200-rf74-ask-one-first (from feat/199-rf73-make-way, which holds resolve_v14)
**Started:** 2026-12-15 03:12 UTC

## Understanding the issue
In RF-73's make-way run both people were asked their first question at the same moment in all 128 meetings, from
mirror-image scenes, and both first plans gave way in 60 of them. The stand-off re-ask then asked both again together
(131 times in the 72 deadlocks); in 65 of the 72 deadlocks both used all 6 questions. `reask_one_at_a_time` (#178)
staggers re-asks only. The user asked for "asking 1 person first" and made it the default for every future experiment
(2026-12-15): "in future sessions, we should always go with the method of asking 1 person first, unless I state
otherwise (Please always ask me first before deciding prior to each experiment run)".

## Plan
1. Record the decision in CLAUDE.md (constraints) and in memory.
2. Protocol option `first_ask_one_at_a_time` (point 5c), off by default, needing `reask_one_at_a_time`.
3. Tests on the mock client; earlier configs unchanged.
4. Config `rf74_round2_passage_make_way_one_first.yaml`: RF-73's with both options. Mock rehearsal.
5. Ask the user (asking method, approval and cap) before any paid run.

## Progress log

### 2026-12-15 03:12 UTC — decision recorded, option built
- CLAUDE.md: a new constraint, "*Added 2026-12-15 (issue #200, RF-74), the user's decision:* ask one person first",
  with the user's words. Memory: `ask-one-person-first.md`.
- `negsim/resolution/protocol.py`: point 5c and `first_ask_one_at_a_time`. Of the members due their first decision
  point at one step, one is asked (`reask_first`, random per session, as #178), the others held for
  `reask_delay_s` (1.0 s) and asked when the hold ends if D4 still holds, with `deferred_s`. A re-ask due at the
  step a first question is asked is put off as in 5b (found by the test that no two questions share a step).
  Left out of the record when off, so earlier records read as before. Needs `reask_one_at_a_time` (ConfigError).
- [design] who is asked first: `reask_first`, already drawn per session from the session id (#178).
- [design] the delay: `reask_delay_s`, 1.0 s, as RF-65 and RF-71.
- Tests: `tests/test_rf74_ask_one_first.py` (new); RF-65's and RF-73's config lists now name RF-74.
  43 passed with RF-65's, RF-71's and RF-73's tests.
- A first mock rehearsal started before the step-sharing fix; stopped and restarted on the fixed code
  (`runs_mock/rf74b`).

### 2026-12-15 03:27 to 03:41 UTC — mock rehearsal on the fixed code
- `runs_mock/rf74b`: 128 sessions, USD 0, 841 decision points.
- No two questions at the same moment: first questions 0 of 128 sessions, any question 0 of 452 decision points
  (RF-73: 858 of 1,442 shared a moment). Gap between the two first questions: 1.0 s in 115 sessions, 1.4 to 5.0 s in
  the rest (the held person was asked once D4 held again for them).
- The mock's outcomes (11 of 128 resolved) mean nothing: its policy is a fixed script.
- Next: ask the user to confirm the asking method, and for approval and a cap, before any paid call. RF-73 and RF-74
  both run on deepseek-flash 1214, so they compare on the same model.

### 2026-12-15 03:49 UTC — the user's answers before a paid run
- Asking method: "Yes, one person first (Recommended)", as built.
- Paid run: "Not now". No approval or cap recorded; the config's cap stays 0.0.
- RF-73's same-model baseline (paused after its pilot): "Decide later".

## Open questions / risks
- If the first person backs away at once, the distance stops shrinking, D4 no longer holds for the held person, and
  they are not asked until it does: they keep walking their path meanwhile. That is the point (they see the move), but
  it means the second's first question can come later than 1 s.
- The model behind deepseek-flash changed on 2026-12-14 (1214); RF-73's same-model baseline is still unrun.

## Summary (fill in at the end)
