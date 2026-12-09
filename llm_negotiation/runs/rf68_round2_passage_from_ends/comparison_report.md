# RF-68: round 2 (narrow passage), met from its two ends

Issue #185, track #55. Paid run of 2026-12-09 (Wednesday, 10:05 to 11:31 UTC, off-peak), approved by the user for
this issue only with a cap of USD 0.50 (`CLAUDE.md`, pending item 1). Spent **USD 0.2666** in 1,496 calls
(`cost.json`; the ledger agrees); balance USD 8.97 before, **USD 8.70** after. Every call returned the model
fingerprint `bc19ba97cbe016479903222bb1578db6`, RF-19's and RF-40's. The process is in `WORK_LOG-185.md`. Tables:
`analysis/gate.md`, the factor report `analysis/report.md` (`python -m analysis`, RF-10's settings) and
`analysis/rf68_first_plans.md` (`analysis/rf68_first_plans.py`).

## In short

- **Round 2 still fails its gate, but no longer at zero: 7 of 32 first runs resolved (0.22, 95% CI 0.11 to 0.39)**;
  33 of all 128 sessions (0.26). RF-19's layout, face to face inside the stretch: 0 of 128. Round 1's head-on
  corridor on the same set-up (RF-61): 232 of 256 (0.91).
- **The model reads the passage as one two people can share.** 236 of 256 first plans step aside (median 0.35 m)
  and keep walking; 8 step aside and wait; 3 walk on; none stops without moving aside and none backs up. The prompt
  gives the widths ("the passage narrows to 0.80 m for 4.0 m"; bodies 0.50 and 0.70 m wide), and many replies say it
  is too narrow for both, then plan to "give room" while walking into it.
- **What resolves comes later, from stopping.** Every resolved session had someone stop in the replay; agents were
  asked 8.6 times a session on average (RF-19: 2.2). Over every decision point, 108 of 1,103 plans stop or creep (at
  most 0.3 m/s), against 8 of 256 first plans. The rest of the sessions end in a deadlock (42), often with both
  stopped, or a collision (37), or a near miss (16).
- **Who goes first follows who is nearer the stretch.** Where one starts 1 m from its end and the other 3 m, the
  nearer one passed first in 16 of 17 resolved sessions.
- **One factor survives Holm's correction: the suitcase.** When person 1 pulls a large suitcase, 4 of 64 sessions
  resolve against 29 of 64 (OR 0.07, 95% CI 0.02 to 0.23, Holm p 0.001). Both people then give way: the one with the
  suitcase "giving way since I'm slower and encumbered", the other giving "the man with the cane and suitcase plenty
  of room". Both stopped in 14 of the 26 deadlocks with a suitcase.
- **The reply format refused little here: 9 of 256 first replies (0.04)** unreadable after the retry, under the
  user's stop line of 0.10 (RF-19: 79 of 256). Over every decision point, 88 of 1,103 (0.08).

## 1. What was run

`configs/resolution/rf68_round2_passage_from_ends.yaml`: RF-19's design and set-up unchanged (silent,
`keep_line_replan`, up to 6 decision points, the turn-taking exchange, `resolve_v12`, `resolve_factors_v3`,
`resolve_debrief_v2`, `llm_view_v2`, `deepseek-flash` with thinking off, the passage scenario's template; D15's 8
core factors in 16 cells of a 2^(8-4) resolution IV fraction; every cell 4 times: 128 sessions). Only the cases
changed: the case set `rf68_passage_v2`, from plain ORCA runs of `passage_from_ends_v2` (the corridor-to-bottleneck
scenario with a start per person, added in this issue; a single setback behaves as before). Both walk at 1.3 m/s on
the centre line of a 1.75 m corridor towards a 0.80 m by 4.0 m stretch, 8.0 m apart:

| Case | Layout | Starts |
| --- | --- | --- |
| `bottleneck_717becf7` | `setback=symmetric_2m` | each 2.0 m before its end of the stretch |
| `bottleneck_8a3b1bd7` | `setback=asymmetric_1m_3m` | person 1 (west) 1.0 m, person 2 (east) 3.0 m before its end |

Both start inside `llm_view_v2`'s 10 m, so each sees the other in full at the first decision point. A first version
(`rf68_passage_v1`) started each 0.4 m right of the centre line, walking diagonally; its description of the heading was
wrong, so it is kept frozen and unused. A scripted check without the model
(`../rf68_round2_passage_from_ends_prep/passage_check.txt`) found the move that resolves both cases: step 0.6 m aside,
then wait until the other passes. Stopping on the line fails in `plan_only`.

A 10-session pilot came first (USD 0.0188); its first replies were all readable, so the user's stop rule (more than
0.10 unreadable) was not met and the rest ran.

## 2. The gate and the outcomes

| | Resolved (`plan_only`) |
| --- | --- |
| First runs (the gate), 95% CI | 7 / 32 (0.11 to 0.39): **fails** (gate 0.50) |
| Symmetric / asymmetric layout (first runs) | 3 / 16, 4 / 16 |
| All 128 sessions | 33 (0.26); symmetric 16 / 64, asymmetric 17 / 64 |
| Baseline: `plan_orca` (all 128) | 41 (the rest: 56 deadlocks, 31 near misses; no collision) |
| Baseline: plain ORCA (all 128) | 0 (a near miss in every session) |

`plan_only`, all 128: 33 resolved, 42 deadlocks, 37 collisions, 16 near misses. Source: `analysis/gate.md` and
`outcomes.csv`. Calls 11.7 a session (the mock rehearsal's 9.8 undercounted by 16%), decision points 8.6.

**Against plain ORCA**, the agents do better (33 against 0): plain ORCA's discs slide past within 0.1 m of each other
in every session, which counts as a near miss, not a pass.

## 3. Plans

From `analysis/rf68_first_plans.md`. A plan is classed by all its steps; "waits" and "stops" mean a step at 0.3 m/s or
slower (RF-19's line for creeping).

| Plan | First plans (of 256) | Every decision point (of 1,103) |
| --- | --- | --- |
| Unreadable after the retry (the agent carries on) | 9 (0.04) | 88 (0.08) |
| Moves aside, keeps moving | 236 (0.92) | 764 (0.69) |
| Moves aside and waits | 8 (0.03) | 74 (0.07) |
| Stops without moving aside | **0** | 34 (0.03) |
| Walks on (may slow) | 3 (0.01) | 142 (0.13) |
| Backs up | 0 | 1 |

Of the 244 first plans that move aside, 18 move 0.6 m or more (the scripted check's step); the median is 0.35 m.
No session's first plans already contain a stop on both sides; the 8 with one "moves aside and waits" resolved none.

**How sessions resolve.** In all 33, someone stopped in the replay; in 24, only person 2 (east) did. Person 1 (west)
passed first in 27 of 33: 16 of 17 in the asymmetric layout, where person 1 is nearer the stretch, and 11 of 16 in the
symmetric one (binomial p 0.21 against an even split). A typical resolved session (`S_bottleneck_8a3b1bd7_82756f08_r2`):
both first step aside and slow; at the next decision points the man with a cane slows to 0.05 m/s "to let the young
woman pass", then she "keeps well to the right" and stops, he walks through.

**Refusals** over every decision point: "until N m apart" when the other is out of view
(`until_at_distance_with_nobody_in_view`, 41), "start when the other passes" (`unknown_start`, 25; the reply format
has "other_passes" as an end, not a start), a sidestep at speed 0 (`sidestep_standing_still`, 8), a reply that is not
JSON (4), and 10 others. Among first
replies: `unknown_start` 8, `unknown_until` 1. The user chose on 2026-12-09 to keep these forms refused.

## 4. Factors

RF-8's report (`analysis/report.md`), Holm's correction over every term: **one term survives, `load[p1]`** (person 1
pulls a large suitcase), on resolution (`resolved_plan_only` and `resolved_by_llm`), OR 0.07 [0.02, 0.23], Holm p 0.001.
In this design the load is either person 1's or nobody's.

| `load` | Resolved | Deadlock | Collision | Person 1 stopped | Both stopped, in deadlocks |
| --- | --- | --- | --- | --- | --- |
| person 1 pulls a suitcase | 4 / 64 | 26 | 18 | 27 | 14 of 26 |
| nobody does | 29 / 64 | 16 | 19 | 17 | 9 of 16 |

Without a suitcase, the usual resolution is that person 2 stops and person 1 walks through (23 of 29). With one, the
person with the suitcase also gives way, and both waiting deadlocks. The other factors move resolution by 5 sessions
of 64 or fewer (`age_pair` 18 / 15, `residence` 19 / 14, ...), none significant. First plans hardly differ by factor
(only 8 yield at all), so RF-19's pattern of who holds still (a cane, a suitcase, an older person facing them) cannot
be checked on first plans here; section 3 of `analysis/rf68_first_plans.md` has the uncorrected table.

## 5. Against RF-19 and round 1

| | Round 1, head-on corridor (RF-61) | Round 2, inside the stretch (RF-19) | Round 2, from the ends (RF-68) |
| --- | --- | --- | --- |
| Resolved in `plan_only` | 232 / 256 (0.91) | 0 / 128 | 33 / 128 (0.26) |
| Gate | passes | 0 / 32 first runs, fails | 7 / 32 first runs, fails |
| Replies unreadable after the retry | 36 / 1,333 decision points (0.03) | 79 / 256 first replies (0.31) | 9 / 256 first replies (0.04); 88 / 1,103 decision points (0.08) |
| Decision points a session | not compared here | 2.2 | 8.6 |
| Spend | USD 0.3219 (272 sessions) | USD 0.0859 | USD 0.2666 |

- **The layout was the main obstacle in RF-19, but not the only one.** From the ends, the agents have time and see
  the stretch, and resolve a quarter of sessions; the reply format no longer gets in the way. What remains is the
  model's picture: it treats an 0.8 m stretch like round 1's corridor, where stepping aside and walking on works.
- **Round 1's move is the wrong move here.** In round 1 both step aside and pass; in a one-person stretch someone has
  to wait outside it, and the agents reach that only after their first plan fails (the replans of
  `keep_line_replan`).
- **The same courtesy, a different effect.** In round 1 and RF-19 an agent slows or holds still for someone with a
  suitcase or a cane. Here that courtesy runs both ways, and when both give way the pair deadlocks.

## 6. Limits, and what next

- **Two layouts only,** both starting 8.0 m apart, walking, on the centre line, in the silent condition with thinking
  off. A signal or a word ("after you") may break the deadlocks, which RF-19's design leaves out.
- **The gate reads first runs only (32 sessions).** The 128-session rate (0.26) agrees.
- **Who passes first is measured in the replay.** Person 1 (west) is also person 1 in the design's factor mapping
  (`p1_lower` in every session), so position and the factor roles are not separated; the asymmetric layout always puts
  person 1 nearer.
- **The human comparison is not made here.** Waiting outside a one-person passage and letting the nearer person through
  is what one would expect of people, but no study has been checked for it in this issue (that is RF-14's kind of
  work, published studies only).
- **Possible next steps, for the user to choose:** extraction (RF-20, #76) now has 33 resolved sessions to work from,
  though the gate failed; the talk or non-verbal condition on the same cases, to see whether a word breaks the
  courtesy deadlocks; thinking mode on (in round 1, RF-62, it changed the rule the agents follow).
