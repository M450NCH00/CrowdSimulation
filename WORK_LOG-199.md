# Work Log — Issue #199: RF-73: a fixed "make way" step at the narrow passage: back out, stand aside, wait

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/199
**Branch:** feat/199-rf73-make-way (cut from `origin/main`)
**Started:** 2026-12-14 05:51 UTC

## Understanding the issue
- Round 2 (the 0.8 m by 4 m passage) failed its gate in every set-up: 0 to 7 of 32 first runs resolved. The backing-out
  analysis (`llm_negotiation/runs/rf72_round2_passage_talk/analysis/backing_up.md`): with thinking off almost nobody
  backs out; with thinking on 67 sessions had someone walk back, 5 resolved, mostly because they stood on the centre
  line afterwards. Of the 5 who backed out and stood at least 0.6 m aside, 3 resolved.
- The user asked (2026-12-14) whether a fixed "back out and stand aside" choice had been tried (it had not), and
  then: "Yes do that for me": open an issue and build it on the mock client. No paid run until approved.

## Plan
1. `resolve_v14`: `resolve_v12` plus a step key `make_way`; the parser expands it; the protocol supplies where the
   agent is. Off for every earlier template.
2. A mock policy that uses it; tests; two configs (RF-70's layout, RF-19's layout), cap 0.0; mock rehearsals.
3. Then ask for approval and a cap.

## Progress log
### 2026-12-14 05:51 UTC - issue, design, build
- Issue #199 opened; branch renamed to `feat/199-rf73-make-way`.
- **Design choices (mine, in the issue for the user to change):**
  - A step key beside the free steps, not a menu: RF-49's menu replaced the free steps altogether, so this keeps
    everything else as in RF-68 to RF-72 and isolates the new choice.
  - The parser expands the step into three existing step types (back-up, sidestep with a turn, wait until
    `other_passes`), as the menu turns options into steps. The executor, replay and analyses need no change, and the
    recorded `plan_given` holds the expanded steps (they read back with `steps_from_dicts`).
  - Amounts **[design, placeholders]** in `negsim/resolution/make_way.py`: back out until the centre is the body radius
    plus 0.30 m before the entrance; sidestep at 75 degrees, as far as the wall allows less the menu's 0.05 m margin;
    with no wall in range, 0.8 m. 75 rather than 90 degrees because `perceive.body_of` calls any velocity against the
    path "backing", and a 90 degree move slowed by a wall can have a small backward part: the other person would be
    told "they are walking backwards" while the agent steps aside. The 0.30 m leaves room for the 75 degree move's
    forward drift (about 0.15 m).
  - The entrance is measured on the stretch's own rectangle, not the path's `single_file_stretches`: in RF-19's layout
    the paths start inside the stretch, so the path's entry is where it starts (1.6 m in), and the first version
    backed the agent out only partway. Caught in the probe below, before any test.
  - Protocol: RF-70's (the stand-off re-ask at 1.0 s, both asked together), not RF-71's one at a time (5 of 32, worse).
    The RF-19-layout config therefore changes two things against RF-19 (the template and the stand-off re-ask); its
    header says so.
- `resolve_v14` (first frozen as `resolve_v13`, sha256 6eac47f7...; renamed at 08:10, see below). Its wording is my draft: one step-format line, and the until sentence's
  exception now ends "walks backwards, sidesteps or makes way". It is the first core template to name a narrow stretch.
- Checked the system message the agent is sent carries the new line (the recorded prompt stores it JSON-escaped, so a
  plain search of the record missed it at first).

### 2026-12-14 05:51 UTC - probe in the simulator (scratchpad `probe_make_way.py`, no model calls)
- **RF-68's layout (from the ends):** someone 2 m before the stretch does not back up; they step 0.57 m aside and wait.
  Making way to their **right** lets the other through (2 cases of 2); to their **left** it collides (2 of 2). The
  scenario's paths bear towards each walker's own right after the stretch (from (2.6, 0) to a goal 0.4 m off-centre),
  which is the left of the person facing them; in plan_only the walker is not steered away, so it walks into whoever
  stands there. With the corridor 1.75 m wide, standing flat to the wall leaves 0.57 m from the centre line, so the
  walker must not drift towards that side. **This makes the outcome depend on the side, through the scenario's paths**:
  an agent keeping left (as round 1's thinking-on agents did) makes way into the walker's line. To flag in the report.
- **RF-19's layout (face to face, 1.6 m in):** the step backs out 2.15 m at 0.92 m/s (about 2.3 s). If the other walks
  on at 1.3 m/s it catches the one backing out (collision at 0.9 s). If the other waits for "the other stops", it
  passes in 2 of 4 probes; in the other 2 that wait ended at once, because in this layout both start at rest. Whether
  the other waits is the agents' own plan.

### 2026-12-14 06:03 UTC - tests
- `tests/test_rf73_make_way.py` (21): the template is `resolve_v12` plus the two lines; no earlier core template has the
  flag; under `resolve_v12` a make-way step is unreadable as before; the expansion inside the stretch, before it, with
  other keys (ignored, flagged), after another step, with no room, with no wall; a bad side is unreadable; the expanded
  steps read back; the entrance measured on the rectangle (inside, from the other end, before it, through it, beside
  it); the place at the start of both layouts; in the simulator, right passes and left collides from the ends, and
  backing out of the stretch passes when the other waits; `resolve_v12`'s prompts and plans are unchanged; the mock
  policy keeps every old path; each config is its baseline but for the template, the mock policy and (RF-19's) the
  stand-off re-ask; no other config names `resolve_v14`; the caps are 0.0 until `CLAUDE.md` records an approval.
- Both configs added to `test_ethnicity`'s list of configs written after issue #92 and to RF-70's list of configs
  that use the stand-off re-ask.
- `test_rf73_make_way.py`, `test_ethnicity.py`, `test_rf70_standoff_reask.py`: 94 passed, 37 skipped.

### 2026-12-14 06:25 UTC - mock rehearsals (no model calls)
- `runs_mock/rf73` (RF-70's layout): 128 of 128 sessions completed, 12.6 calls a session (the new policy has more
  paths than RF-70's, 8.5); 1,116 decision points, the make-way step used 192 times (88 right, 104 left), 48 with an
  extra key ignored and flagged; 172 unreadable (the policy's deliberately bad replies, a bad side among them).
- `runs_mock/rf73_inside` (RF-19's layout): 128 of 128 completed, 4.5 calls a session; 300 decision points, the step
  used 36 times.
- 36 replies were flagged `no_room:left` in the first: read three. The agent had already stepped flat to its left wall
  earlier in the session (the view says the wall on its left is 0.30 m from its centre), so there was no room further
  left and the plan is only the wait. Genuine, not a fault.
- **A limit found there:** the amounts are worked out when the agent decides, not when the step begins. In a plan
  like "walk 1 s, then make way" the back-up is sized from where it was before walking. Real agents mostly put the
  step first; to count in the paid run's analysis.
- Estimate (thinking off, from measured costs): RF-70's layout about USD 0.25 to 0.40 (RF-70 cost USD 0.28 for 128);
  RF-19's layout about USD 0.10 to 0.20 (RF-19 cost USD 0.09). A cap of USD 0.60 for both would cover it.

### 2026-12-14 08:10 UTC - template renamed to resolve_v14; full suite
- **Name clash found.** Round 3's branch (issue #77, PR #198) already froze a different `resolve_v13` (the footsteps line,
  sha256 dc84cde8...), and its paid run records that name. Two frozen templates cannot share a key, so this issue's
  template is renamed `resolve_v14`: the file, its `version` line (13 to 14), the manifest key, both configs, the
  code's docstrings and the tests. Only the `version` line changed in the file, so it is re-frozen with a new sha256
  (6e28f51a..., was 6eac47f7...); no paid call ever used the old one. The wording sent to the model is unchanged, so the
  mock rehearsals above (run under the old name) stand.
- **Full suite** (before the rename, 06:39 to 08:03 UTC): 5 failed, 2708 passed, 37 skipped.
  - `test_resolution.py::test_the_debrief_mock_paths`: caused by this issue (its list of mock policies lacked the two
    new ones). Fixed.
  - `test_encounter_protocol.py::test_stop_at_cap_...`: also fails on `main`; the test compares spend priced at two
    moments, and the run crossed into DeepSeek's weekday peak (06:00 UTC). Not this issue's.
  - `test_rf53_pilot_config.py`, `test_rf57_trait_words.py`, `test_rf61_full_detail.py`: each keeps a list of configs
    allowed a newer setting, and RF-68's and RF-69's configs (already on `main`) are not on them. Checked on a clean
    copy of `main`.

### 2026-12-14 13:27 UTC - approval; checks before paying
- **Approved for #199 only** (the user, 13:16 UTC): "Approve, USD 0.60 for both (Recommended)": one cap over the two
  make-way runs, from the ends first (its config's cap 0.60), then face to face inside (its cap set to what remains).
  Recorded in `CLAUDE.md`.
- **Model changed.** The pricing page now names `DeepSeek-V4.1-Flash-1214` (every round 2 run was on 1017); prices
  unchanged. The user chose "Also rerun RF-70 on the new model (Recommended)": `rf73_round2_passage_standoff_baseline`,
  RF-70's config unchanged but its name, description and cap (USD 0.40, beside the 0.60; USD 1.00 for #199 in all).
  Added to the allow-lists of `test_rf70_standoff_reask.py` and `test_ethnicity.py` (73 passed, 38 skipped).
- Balance USD 3.62 (balance endpoint). No other Claude session running (ListAgents). Off-peak (Monday after 10:00 UTC).
- Order: make-way from the ends (pilot 10, then the rest), the baseline (pilot 10, then the rest), make-way inside
  (pilot 10, then the rest); RF-68's stop rule on each pilot.

### 2026-12-14 13:28 to 13:46 UTC - pilot (20 sessions) and the user's choice to run the rest
- Pilot 1 (13:28 to 13:36, `--limit 10`): USD 0.0259; first replies unreadable 3 of 20 (0.15), over RF-68's stop rule
  (0.10), all `sidestep_standing_still`. The make-way step was used in 8 of 20 first plans and 38 of 113 replies (29 to
  the right, 9 to the left); in most sessions both made way at some point. Asked the user: "Pilot 10 more first".
- Pilot 2 (13:37 to 13:45): 20 sessions, USD 0.0501 in all; first replies unreadable 5 of 40 (0.125), none about the
  new step (3 `sidestep_standing_still`, 1 `missing_until`, 1 `unknown_start`). Resolved 2 of 20 (RF-70, same sessions,
  old model: 1 of 20). Asked the user: "Run the rest (Recommended)".
- The model's fingerprint changed too: `73542ed2...` (RF-70: `bc19ba97...`).

## Open questions / risks
- The place is measured when deciding (see above).
- The side effect above (making way to one's left collides from the ends) comes from the scenario's paths, not the step.
  Changing the paths would change every round 2 baseline; left as is and reported.
- The amounts (0.30 m, 75 degrees, 0.05 m) are placeholders with no source.
- Paid runs not approved: each needs the user's approval and a cap recorded in `CLAUDE.md`.

## 2026-12-14 13:47 to 15:23 UTC - make-way run from the ends done; baseline pilot over the stop rule; paused by the user

- **Make-way from the ends (`rf73_round2_passage_make_way`)**: the other 108 sessions ran 13:47 to 15:11 UTC. All 128 sessions: USD 0.3153 in the ledger (cap 0.60 over both make-way runs).
  - First replies unreadable over all 128: 15 of 256 (0.059); 104 of 1,442 decision points overall.
  - Gate: 3 of 32 first runs resolved (RF-70 on the old model: 7 of 32). All sessions: 10 of 128 resolved (RF-70: 34). Fails: 72 deadlocks, 34 collisions, 12 near misses (RF-70: 34, 45, 15).
  - Paired with RF-70 on the same sessions: 9 resolved only with make-way, 33 only in RF-70, 1 in both, 85 in neither.
  - Make-way was used in 139 of 256 first plans. In 94 of 128 sessions both people made way at some point (6 resolved, 50 deadlocks); in 32 only one did (3 resolved, 21 deadlocks: the other person usually also planned to wait, a stop until the other passes, so both waited).
  - Read as: the option moved the agents from "both go" to "both wait"; it is used, but both choose it. Not yet separated from the model change (the baseline is not run).
- **Same-model baseline (`rf73_round2_passage_standoff_baseline`)** pilot, 15:11 to 15:20 UTC: 10 sessions, USD 0.0244. First replies unreadable 4 of 20 (0.20), over the stop rule; RF-70 on the same 10 sessions had 1 of 20. The four: `sidestep_standing_still`, `missing_until`, `unknown_start` (other_passes), `unknown_until` (after_seconds). Resolved 1 of 10 (RF-70 on the same 10: 2).
- **Make-way face to face inside (`rf73_round2_passage_inside_make_way`)**: cap set to USD 0.28 (what remains of the 0.60 after 0.3153). Its pilot started at 15:21 UTC while the baseline question was open; stopped by me at 15:22 after 2 sessions (USD 0.0024) when the user answered.
- **The user's answer** to the baseline's stop rule: "Let's run tomorrow, but tell me results of the run just now". No more paid calls today. Tomorrow: the baseline's decision (rest, 10 more, or stop), then the inside pilot from session 3.
- Balance: **USD 3.28**, checked 15:23 UTC (3.62 before the first pilot).
