# RF-62: thinking mode on, RF-61's silent sessions (issue #171)

**Track #55, step 1 (resolve), with checks on step 4's H7 and the side people pass on.**

**Question.** RF-53's pilot (#144, 64 sessions on RF-40's set-up) found that thinking mode cut the starts
where both people step towards the same wall (0.24 to 0.05), with no clear gain in resolution. On the
current set-up (RF-61: `resolve_v12`, `resolve_factors_v3`, everyone described in full out to 10 m), does
thinking mode resolve more of round 1's head-on encounters, and does it fix the same-wall starts?

**What changed.** Only the llm block, as in RF-53's pilot: `thinking: enabled`, `max_tokens` 16000 (the
cap counts the reasoning) and `timeout_s` 240. Everything else is RF-61's: the same 272 silent sessions
(the same people, seeds and order of asking), `llm_view_v2`, the turn-taking exchange,
`keep_line_replan`, `deepseek-flash`. The debrief also ran with thinking on. The results use the 256
design sessions, paired with RF-61's by session id. Tables: `analysis/rf62_thinking.md`
(`python -m negsim.human_targets.thinking`); starts: `python -m analysis.start_walls` on the two run
folders.

**Run.** 2026-12-06 (a Sunday, off-peak). Pilot of 20 sessions 05:44 to 06:10 UTC; the rest 06:10 to
13:44 UTC (calls ended 13:28, then the replays).
- 2,041 calls (1,496 decision sends, 545 debriefs). **USD 3.0514** by the ledger (cap 3.50).
- The balance went from USD 3.92 to **USD 1.00**, so DeepSeek billed about USD 2.92; the ledger's
  estimate errs high by about 4%.
- All off-peak, all `finish_reason: stop` (none cut off), no API errors, fingerprint
  `bc19ba97cbe016479903222bb1578db6` on every call (RF-61's).
- Reasoning a decision send: mean 2,763 tokens, max 13,209. Latency: mean 15.1 s, max 270 s.

## Findings

1. **Thinking mode resolves fewer sessions.** Resolved by the plans, paired over the 256 design
   sessions:

   | Sessions | n | RF-61 (off) | RF-62 (on) | Lost | Gained | McNemar p |
   | --- | --- | --- | --- | --- | --- | --- |
   | all design | 256 | 232 | 188 | 63 | 19 | 0.000001 |
   | start aligned | 128 | 119 | 107 | 20 | 8 | 0.036 |
   | start 20 cm apart | 128 | 113 | 81 | 43 | 11 | 0.000014 |

   Over all 272 sessions (with the counterfactual pairs): 245 against 204.

2. **The agents now keep left, and say why: Singapore.**
   - Passes with both people on their own left: **149** against 34 with thinking off; on their own
     right: 39 against 198. RF-53's pilot leaned the same way (left in 38 of 46).
   - The reasoning names the convention: "keep left" appears in the reasoning at 800 of 1,461 decision
     points, and "Singapore" at 718. In the replies' reasons and intents: "keep left" or "keep to the
     left" 96 times, against 3 with thinking off.
   - In the debriefs, "Singapore" appears in 259 of 544 against 100.
   - In the aligned start this works: 106 of 128 pairs first step to their own left, and 100 of those
     resolve.

3. **Fewer same-wall starts, but they almost never recover.** How the pair started
   (`analysis.start_walls`):

   | Start | RF-61 (off): sessions, resolved | RF-62 (on): sessions, resolved |
   | --- | --- | --- |
   | towards the same wall | 102, 80 (0.78) | 70, 17 (0.24) |
   | towards opposite walls | 154, 152 (0.99) | 186, 171 (0.92) |

   - The pavement dance (both change wall at once): 14 with thinking off (7 failed), **64 with thinking
     on (51 failed)** in same-wall starts, and 12 (7 failed) even in opposite-wall starts.
   - In the start 20 cm apart, the offset pulls some pairs to the right. There, pairs whose first steps
     went to different own sides number about the same in both runs (55 and 50), but RF-61 resolved 42
     of them and RF-62 13.
   - One failed session, read by hand (`S_head_on_02dfbadb_8ea28db3_r2`): at each of five decision
     points, both people see that the other has moved over, and both move the other way at the same
     time. Each reasons correctly about its own last view ("they have moved over to my right, so I move
     left"), but both do it at once.

4. **Asking again: more often, and the replies are better formed.** Decision points per session: 5.44
   against 4.88. Replies unreadable after the retries: 19 of 1,393 (1.4%) against 36 of 1,249 (2.9%).
   The reasoning spends much of its length on the reply format: "json" appears in the reasoning at
   1,397 of 1,461 decision points.

5. **The human targets.** H1 (closest distance within ±1 SD: 0.89), H2 (within), H6 (agrees, 41 to 17)
   and H8 (agrees, 62 to 28) keep their verdicts.
   - **The speed change doubles:** 0.52 m/s against 0.24 (H4 and H5; 94% slow down in both). RF-56 saw
     the same in RF-53's pilot (0.58 against 0.25).
   - **H7 still fails on assertiveness and age:** assertive first 27 to 7 (p 0.0008); older first 21 to
     6 (p 0.006). It is no different from RF-61 (30 to 10; Fisher p 0.78).
   - Gender: women first 22 to 36 (p 0.087), the other way round from RF-57 run 1, and not significant.

## What it means

- **Thinking mode does not fix the left/right problem; it replaces it with a coordination problem.**
  With thinking on, the agents apply a convention (Singapore's keep left) and so start on opposite
  walls more often. When the start goes wrong, though, both reason the same way at the same moment and
  both switch: the pavement dance. Without thinking, the dance is rare (14 of 102 same-wall starts),
  and 78% of same-wall starts recover.
- **For step 1, thinking off remains the better set-up:** RF-61 (232/256) stays the best resolution
  rate so far. Thinking mode also costs about 9.5 times as much (USD 3.05 against 0.32) and takes about 4
  times as long (about 7 h 45 min of calls with the pilot, against about 2 h).
- **For steps 2 and 3, the keep-left reasoning is a candidate rule.** It is the supervisor's own example
  (2026-10-20: "The rule can be more specific (for example the keep left rule)"), the agents state where
  it comes from, and it is checkable against published studies.
  - Whether pedestrians in Singapore keep left on walkways, and how strongly, is **not yet checked**
    here. It would go to step 3 (RF-14's method, published studies only).
  - The thinking-off agents pass on their own right in 198 of 232 resolved passes. The two modes
    disagree on the side, so at most one of them matches local practice.
- **Possible next steps (not approved, the user's choice):**
  - extract the keep-left rule from RF-62 and check it against published Singapore or left-traffic
    pedestrian studies;
  - test whether the dance is the turn-taking exchange's simultaneity (both asked at the same time
    step), for example by giving one person a short delay.

## Decisions and assumptions
- [the user's, 2026-12-05 and 2026-12-06] Two steps: the fuller description first (RF-61), then thinking
  mode on the description that wins (`llm_view_v2`, compared with RF-61), cap USD 3.50.
- [mine, design] The llm block is RF-53's pilot's (16,000-token cap, 240 s timeout), so the reasoning is
  never cut off. None was.
- [mine, after the run] The keyword counts and the breakdown by start and first sides are post hoc and
  show association only. The session read by hand is one example, not a sample.
