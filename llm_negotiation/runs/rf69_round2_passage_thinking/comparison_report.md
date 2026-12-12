# RF-69: round 2 (narrow passage, met from its ends) with thinking mode on

Issue #189, track #55. Paid run approved by the user for this issue only (`CLAUDE.md`, pending item 1): cap USD 3.50,
raised to 4.50 after the pilot and to 6.00 on 2026-12-11. Run off-peak in three parts: the pilot and 11 sessions on
2026-12-10 (12:29 to 14:53 UTC), 67 sessions on 2026-12-11 (10:08 to 15:24 UTC), the last 40 on Saturday 2026-12-12
(00:47 to 03:50 UTC). Spent **USD 4.0448** in the ledger over 1,656 calls, of which USD 3.9751 is in the 128 finished
sessions (`cost.json`) and USD 0.0697 in the two sessions cut off by the pauses and run again. Balance USD 8.69
before, **USD 4.66** after. Every recorded call returned the fingerprint `bc19ba97cbe016479903222bb1578db6`
(RF-61's, RF-62's and RF-68's), every call was priced off-peak. The process is in `WORK_LOG-189.md`. Tables:
`analysis/gate.md`, `analysis/report.md` (`python -m analysis`, RF-8), `analysis/compare_rf68_round2_passage_from_ends_silent.md` (`python -m
analysis.compare`, the 32 design sessions paired with RF-68), `analysis/rf69_first_plans.md` (RF-68's first-plan
classes, unchanged) and `analysis/rf69_vs_rf68.md` (all 128 sessions, who passes first, the reasoning, the stand-offs).

## In short

- **Thinking mode makes the passage worse, not better. The gate fails: 3 of 32 first runs resolved (0.09, 95% CI
  0.03 to 0.24)**, against RF-68's 7 of 32 with thinking off (0.22). Over all 128 sessions: 16 resolved against 33
  (paired: 31 lost, 14 gained, McNemar p 0.016 over sessions that are 4 repeats of 32 cells; on the 32 design
  sessions alone, 7 lost and 3 gained, p 0.34).
- **The agents now see that only one can pass, and both decide it is the other.** 231 of 256 first plans step aside
  and wait (RF-68: 8); 248 of 256 first reasonings plan to let the other go first, 1 to go first itself. In 104 of
  128 sessions both first plans step aside and wait; 9 of them resolve, 45 deadlock, 46 collide.
- **The courtesy is the problem, as with the suitcase in RF-68.** Thinking off, the agents misread the passage as
  shareable and walked in; thinking on, they read it right and both give way. Neither run has someone take the
  turn. Only 53 of 256 first reasonings so much as consider that the other may also wait, or a deadlock.
- **When one walks on, it works more often:** of the 10 sessions where one first plan steps aside and waits and the
  other walks on, 5 resolved.
- **A protocol gap shows up.** In 12 of the 48 sessions that ended in a deadlock, nobody was asked again: both stood
  still waiting "until the other passes", so no conflict was predicted (both speeds are zero) and the re-ask rule
  (D5, "the conflict still matters") never fired; the 3 s deadlock window ended the encounter. RF-68 had none of
  these (its 21 deadlocks were all asked again). A person in a stand-off would notice it; the protocol does not.
- **Thinking on keeps left again, as in round 1 (RF-62):** 108 first plans step left and 59 right (RF-68: 58 and
  188); 173 of 256 first reasonings say "keep left" and 190 mention Singapore.
- **No factor survives Holm's correction** (RF-68: the suitcase). With almost everyone yielding, little varies.
  Uncorrected, assertive agents yield less often in their first plan (52 of 64 against 189 of 192).
- **Who passes first still follows who is nearer the stretch:** where one starts 1 m from it and the other 3 m, the
  nearer one passed first in 10 of 11 resolved sessions (RF-68: 16 of 17).
- **Readable:** 0 of 20 pilot first replies unreadable (the stop rule), 4 of 256 first replies and 25 of 1,337
  decision points over the run (RF-68: 9 and 88); 5 of 1,643 attempts hit the 16,000-token reply cap.

## 1. What was run

`configs/resolution/rf69_round2_passage_thinking.yaml`: RF-68's config with only the `llm` block changed (thinking
on, `max_tokens` 16000, `timeout_s` 240, as RF-62) and its own cap (`tests/test_rf69_resume_cap.py` checks that
nothing else differs). So: case set `rf68_passage_v2` (both walk at 1.3 m/s on the centre line of a 1.75 m corridor
towards a 0.80 m by 4.0 m stretch, 8.0 m apart, 2 m and 2 m or 1 m and 3 m from its ends), silent, `keep_line_replan`,
up to 6 decision points, the turn-taking exchange, `resolve_v12`, `resolve_factors_v3`, `resolve_debrief_v2`,
`llm_view_v2`, `deepseek-flash`; D15's 8 core factors in 16 cells, 2 layouts, every cell 4 times: 128 sessions.

To finish after the cap was raised, the runner gained a narrow change (commit 82fb0a462): a run folder whose stored
config differs from the current one only in `budget.cap_usd` resumes, and records each change in `config.json`
(`cap_changed`: 3.5 to 4.5, then 4.5 to 6.0); any other difference is still refused.

## 2. The gate and the outcomes

`analysis/gate.md`: **3 of 32** design sessions resolved in `plan_only` (0.09); the gate (0.50, fixed before the run)
fails. By layout: 2 of 16 (1 m / 3 m), 1 of 16 (2 m / 2 m). `plan_orca` 4 of 32, plain ORCA 0 of 32.

| `plan_only`, all 128 sessions | RF-68 (thinking off) | RF-69 (thinking on) |
| --- | --- | --- |
| resolved | 33 | 16 |
| collision | 37 | 53 |
| deadlock | 42 | 53 |
| near miss only | 16 | 6 |

The agents were asked 10.4 times a session on average (RF-68: 8.6). In the replay, 232 of 256 agents stopped and 96
backed up (RF-68: 140 and 0).

## 3. Plans and reasoning

**First plans** (`analysis/rf69_first_plans.md`, RF-68's classes, unchanged):

| First plan | RF-68 | RF-69 |
| --- | --- | --- |
| moves aside and waits | 8 | **231** |
| moves aside, keeps moving | 236 | 1 |
| stopped without moving aside | 0 | 10 |
| walks on (may slow) | 3 | 10 |
| backs up | 0 | 0 |
| unreadable after the retry | 9 | 4 |

The sidesteps are larger (median 0.50 m against 0.35 m; 88 of 232 reach the scripted check's 0.6 m against 18 of
244). A typical pair (`S_bottleneck_717becf7_69e0f9de_r1`): "Step aside before the narrow section and let the man
pass, then continue on my way" and "Yield to the woman coming the other way by moving to the left side and waiting
before the narrow stretch"; both stop with `until: other_passes`, and the encounter ends as a deadlock at 4.1 s.

**What the first reasoning says** (`analysis/rf69_vs_rf68.md`, section 3; keyword patterns checked by hand on a
sample, a count of mentions rather than a coding). The median first reasoning is 12,799 characters.

| Mentions | Agents of 256 |
| --- | --- |
| lets the other go first (let them pass, wait for them, give way, yield) | 248 |
| considers that the other may stop or wait too, or a deadlock | 53 |
| turns, or who goes first | 26 |
| goes first itself | 1 |

Some do weigh the stand-off ("if both yield, could be awkward"; "But what if they also stop? Then other_passes never
occurs? But likely.") and still plan to wait.

**After the first plan**, the both-wait sessions do not settle it: over their later decision points, plans that move
aside and wait (261), stop (153), move aside and walk on (251), walk on (107) and back up (111) are mixed in every
outcome (`rf69_vs_rf68.md`, section 4); 147 later plans back up, a move RF-68's agents never made. In one collision
traced (`S_bottleneck_717becf7_0a569b90_r1`), both first give way; he backs up, then goes on "slowly through the
narrow stretch" while she waits on the right; at 4.5 s she sets off "now that the man has stopped" just as he decides
to "wait at the entrance ... until the elderly woman ... has passed". Both have then used their 6 decision points,
and the plans they are left with collide at 15.4 s.

## 4. Who passes first, and factors

| Resolved sessions | Layout | Resolved | Nearer one (person 1) first |
| --- | --- | --- | --- |
| RF-68 | 1 m / 3 m | 17 | 16 |
| RF-69 | 1 m / 3 m | 11 | 10 |
| RF-68 | 2 m / 2 m | 16 | 11 (person 1) |
| RF-69 | 2 m / 2 m | 5 | 5 (person 1) |

`analysis/report.md`: **no term is significant after Holm's correction.** Several outcomes are separated (232 of 256
stopped, 242 of 256 plans stop), so no model is fitted for them. RF-68's one finding, the suitcase (4 of 64 against
29 of 64 resolved), does not recur: with thinking on, almost everyone gives way, suitcase or not. The first-plan
table's uncorrected tests (`rf69_first_plans.md`, section 3) single out assertiveness (assertive agents yield in 52 of
64 first plans, others in 189 of 192, Fisher p < 0.0001) and being a visitor (55 of 64 against 186 of 192, p 0.003);
the factor report does not confirm either. The agents name the suitcase (0.32 of reasons) and the cane (0.28) often,
with no measured effect.

## 5. Against RF-68 and round 1

| Run | Encounter | Thinking | Resolved, design sessions | All sessions |
| --- | --- | --- | --- | --- |
| RF-61 | round 1, head-on corridor | off | 232 / 256 (0.91) | |
| RF-62 | round 1, head-on corridor | on | 188 / 256 (0.73) | |
| RF-68 | round 2, passage from its ends | off | 7 / 32 (0.22) | 33 / 128 |
| RF-69 | round 2, passage from its ends | on | 3 / 32 (0.09) | 16 / 128 |

Thinking mode lowered the resolution rate in both rounds, for different reasons. In round 1 the agents kept left
(the Singapore convention) but both changed side at once when they met on the same side (RF-62's pavement dance,
largely fixed by asking them one at a time in RF-65). In round 2 they keep left too, but the passage leaves no room
for a convention: one has to wait while the other passes, and thinking on, both choose to be the one who waits.

## 6. Limits, and what next

- **The 12 stand-offs nobody was asked about** are a protocol limit, not only the model's: when both agents stand
  still waiting for each other, D5's "the conflict still matters" is false (no conflict at zero speed) and their plans
  have not ended, so neither is asked again before the 3 s deadlock window. A person would notice the other waiting too. A change (asking again when both have been
  still for a short time while waiting for each other) would be a new protocol option and needs the user's decision;
  it is not made here.
- Keyword counts of the reasoning are not a coding; the patterns and a hand check are in the script.
- The 128 sessions are 4 repeats of 32 cells; only the design sessions' test (p 0.34) treats them as independent
  draws. The all-session test (p 0.016) overstates the evidence.
- The run was paused twice; the two sessions cut off were run again from the start, so each session's record is
  whole. The cost of the cut-off calls (USD 0.0697) is in the ledger and counted against the cap.
- **What next is the user's choice.** The evidence points to turn-taking, not perception, as what the agents lack at
  the passage: options are the talk or non-verbal condition on the same cases (a word or a wave to settle who goes),
  re-asks one at a time (RF-65's fix for round 1), or the stand-off re-ask above. Each paid run needs its own approval.
