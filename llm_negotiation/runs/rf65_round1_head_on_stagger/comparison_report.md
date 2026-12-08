# RF-65: re-asks one at a time, RF-62's silent sessions (issue #178)

**Track #55, step 1 (resolve): is RF-62's pavement dance caused by both people being asked at the same moment?**

**Question.** With thinking mode on (RF-62), the agents keep left but fail far more often than with thinking
off: 188 of 256 resolved against RF-61's 232. Most failures were a pavement dance: both people change wall at
the same moment, again and again. RF-63's free check found both people asked within 1 s at 97% of decision
points, and the other mirroring a change of side 0.68 of the time (0.16 with thinking off). In the silent
condition nothing passes between two people asked in the same pause, so neither sees the other's new move.
If one is asked first and the other a moment later, after the first one's move can be seen, does the dance
stop?

**What changed.** Only `protocol.reask_one_at_a_time: true` with `reask_delay_s: 1.0` (protocol point 5b):
when both people are due to be asked again at the same step, one (`reask_first`, drawn per session from its
id) is asked now and the other 1.0 s later, with whatever it then sees. First prompts are unchanged.
Everything else is RF-62's: the same 272 silent sessions (people, seeds, order of the first ask), thinking
on, `max_tokens` 16000, `timeout_s` 240, `llm_view_v2`, the turn-taking exchange, `keep_line_replan`,
`deepseek-flash`. The results use the 256 design sessions, paired with RF-62's by session id. Tables:
`analysis/rf65_stagger.md` (`python -m negsim.human_targets.stagger`); starts: `python -m
analysis.start_walls` on the two run folders; dance and mirror rate: `analysis/rf65_dance_check.py` (RF-63's
check with `RUNS` set to RF-62 and RF-65).

**Run.** Pilot of 20 sessions 2026-12-07 10:00 to 10:33 UTC; the rest 10:34 to 15:42 UTC (Monday, off-peak),
paused at the user's request at 265 of 272; resumed 2026-12-08 04:00 UTC (Tuesday, off-peak), calls ended
04:07 UTC, replays 04:27 UTC.
- 1,639 calls (1,095 decision sends, 544 debriefs). **USD 1.9962** by the ledger (cap 3.50).
- The balance went from USD 10.99 to **USD 9.05**, so DeepSeek billed about USD 1.94; the ledger's estimate
  errs high by about 3%.
- All off-peak, all `finish_reason: stop`, no API errors, fingerprint `bc19ba97cbe016479903222bb1578db6` on
  every call (RF-62's). Reasoning a decision send: mean 2,406 tokens, max 11,408.
- The deferral worked: 117 re-asks were put off, each by 1.0 s, and no two re-asks fell at the same step (the
  only decision points sharing a session and a time are the 272 first asks, which are not deferred).

## Findings

1. **Asking one at a time resolves more sessions, close to thinking off.** Resolved by the plans, paired
   over the 256 design sessions:

   | Sessions | n | RF-62 (together) | RF-65 (one at a time) | Lost | Gained | McNemar p |
   | --- | --- | --- | --- | --- | --- | --- |
   | all design | 256 | 188 | 223 | 21 | 56 | 0.00008 |
   | start aligned | 128 | 107 | 119 | 7 | 19 | 0.029 |
   | start 20 cm apart | 128 | 81 | 104 | 14 | 37 | 0.0018 |

   Over all 272 sessions (with the counterfactual pairs): 239 against 204. Against RF-61 (thinking off,
   asked together), paired: 223 against 232, 30 lost and 21 gained, McNemar exact p 0.26: **no clear
   difference**.

2. **Same-wall starts now recover; the dance mostly goes.** How the pair started (`analysis.start_walls`):

   | Start | RF-62: sessions, resolved | RF-65: sessions, resolved |
   | --- | --- | --- |
   | towards the same wall | 70, 17 (0.24) | 73, 49 (0.67) |
   | towards opposite walls | 186, 171 (0.92) | 183, 174 (0.95) |

   - The share of same-wall starts barely moves (0.27 against 0.29): the first ask is not staggered, so the
     start is unchanged in kind. What changes is the recovery: 0.24 to 0.67 (RF-61, thinking off: 0.78).
   - The dance (`start_walls`' definition, both change wall less than 1.0 s apart): in same-wall starts 64
     (51 failed) against **20 (15 failed)**; in opposite-wall starts 12 (7 failed) against 5 (3 failed).

3. **The mirror rate falls once the delay is counted.** RF-63's dance check, at its own window and at a wider
   one:

   | Window | Run | Failed sessions | with a dance | Co-asked share | Moments with a change of wall | Both change (mirror) | Mirror rate |
   | --- | --- | --- | --- | --- | --- | --- | --- |
   | 1.0 s (RF-63's) | RF-62 | 68 | 58 | 0.966 | 305 | 206 | 0.675 |
   | 1.0 s (RF-63's) | RF-65 | 33 | 18 | 0.789 | 63 | 38 | 0.603 |
   | 1.5 s | RF-62 | 68 | 59 | 0.999 | 273 | 243 | 0.890 |
   | 1.5 s | RF-65 | 33 | 22 | 0.995 | 128 | 50 | 0.391 |

   - RF-63's 1.0 s window misses RF-65's own case: the deferred person is asked exactly 1.0 s after the
     first, so a mirror one step late falls outside it (81 changes of wall count as "lone"). The 1.5 s window
     counts those; on it, the other person copies a change of side 0.39 of the time against 0.89.
   - The dances left in RF-65 are mostly 0.1 s or about 0.9 s apart: two re-asks one step apart (not
     deferred, as they were not due at the same step), or a deferred person followed by the first one's next
     re-ask.

4. **Keep left is kept, and asked again less often.**
   - Passes with both on their own left: **172** against 149; on their own right: 51 against 39. As a share
     of resolved passes about the same (0.77 against 0.79).
   - The reasoning names the convention at least as often: "keep left" at 734 of 1,077 decision points
     against 814 of 1,461; "Singapore" at 657 against 733 (counted over every attempt's reasoning, so RF-62's
     figures differ slightly from its own report's 800 and 718). "Singapore" in 239 of 544 debriefs against
     259.
   - Decision points per session: 3.99 against 5.44 (RF-61: 4.88). Replies unreadable after the retries: 9 of
     1,021 (0.9%) against 19 of 1,393 (1.4%).
   - The fewer re-asks make it cheaper than RF-62: USD 1.9962 against 3.0514 for the same 272 sessions.

5. **The human targets.** H1 (closest distance within ±1 SD: 0.89) and H2 (within: 0.86) keep their verdicts.
   H6 (agrees, 63 to 14) and H8 (agrees, 77 to 34) agree more strongly. The speed change stays large: 0.48 m/s
   against 0.52 (91% slow down). **H7 still fails**, now more clearly: assertive first 42 to 10 (p 0.00001),
   older first 35 to 7 (p 0.00002); gender 38 to 39. The assertiveness split is no different from RF-62's
   (Fisher p 1).

## What it means

- **The dance was mostly an artefact of asking both at once.** With thinking on, both reason the same way;
  asked in the same pause, both switch together. Asked 1.0 s apart, the second sees the first one's move and
  usually stays put. Resolution rises from 188 to 223 of 256, and same-wall recovery from 0.24 to 0.67.
- **Thinking on plus one-at-a-time is now about as good as thinking off** (223 against 232, p 0.26), and it
  keeps left (172 of 223 resolved passes on own left), while thinking off passes on own right (198 of 232). It
  costs about 6 times as much as RF-61 (USD 2.00 against 0.32).
- **Whether "one at a time" is realistic is a design question, not settled here.** Real pedestrians do not
  decide in lock step; a 1.0 s delay is one choice. The stagger applies only to re-asks, so first moves are
  still simultaneous and same-wall starts still happen at RF-62's rate.
- **H7 remains the open problem:** the assertive and the older person pass first far more often, the opposite
  of the human target.
- **Possible next steps (not approved, the user's choice):**
  - the same option with thinking off on RF-61's sessions, to see whether thinking off also gains from it;
  - a shorter or random delay, or staggering the first ask too;
  - keep left (RF-63, RF-64) through RF-60's checks with this set-up.

## Decisions and assumptions
- [the user's, 2026-12-07] All 272 of RF-62's sessions; re-asks only; a 1.0 s delay; who goes first random
  per session; cap USD 3.50; only one session runs the paid calls; the run paused at 265 of 272 and resumed
  the next day off-peak.
- [mine, design] Who goes first is drawn from the session's id; a person put off is asked when its time
  comes even if it sees nothing new (WORK_LOG-178.md).
- [mine, after the run] The 1.5 s window in the dance check is mine, added because RF-63's 1.0 s window
  cannot see a mirror one step late. The keyword counts are post hoc and show association only.
