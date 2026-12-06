# RF-61: everyone in view described in full, out to 10 m (issue #169)

**Track #55, step 1 (resolve), with a check on step 4's H7.**

**Question.** Until now, someone 5 to 10 m away was described in one short line. That choice has no
source (D2, 2026-10-22; Rio et al. 2018's 5 m measures a neighbour's *influence*, not what is seen).
In round 1's head-on case every decision point is 5.0 to 9.8 m away, so no agent was ever given the
full line. Does describing everyone in view in full change how often the agents resolve the encounter?

**What changed.** Only the perception file: `llm_view_v2.yaml` is `llm_view_v1.yaml` word for word
except `detail_range_m: 10.0`, so the full line now replaces the short one from 5 to 10 m. The full
line adds the other's speed, "the distance between you is shrinking", their body width and every change
since the last look ("slowed down, moved over to your right and changed direction", where the short line
gave only "moved over to your right"). No template and no code changed.

Everything else is RF-57 run 1's: the same 272 silent head-on sessions (the same people, seeds and order
of asking), `resolve_v12`, `resolve_factors_v3`, the turn-taking exchange, `keep_line_replan`, thinking
off, `deepseek-flash`. The results use the 256 design sessions (completed, no counterfactual pair),
paired with RF-57 run 1's by session id. Tables: `analysis/rf61_full_detail.md`
(`python -m negsim.human_targets.full_detail`); starts: `python -m analysis.start_walls` on the two
run folders.

**Run.** 2026-12-05 (a Saturday, off-peak). Pilot of 20 sessions 04:33 to 04:44 UTC, the rest 04:45 to
06:35 UTC. 1,925 calls (1,381 decision sends, 544 debriefs), **USD 0.3219** (cap 0.60), all off-peak,
no API errors, fingerprint `bc19ba97cbe016479903222bb1578db6` on every call (RF-57 run 1's). Every
person in view got the full line (1,332 of 1,332). Balance after: **USD 3.92** (4.24 before).

## Findings

1. **Resolution does not change.** Resolved by the plans, paired over the 256 design sessions:

   | Sessions | n | RF-57 run 1 | RF-61 | Lost | Gained | McNemar p |
   | --- | --- | --- | --- | --- | --- | --- |
   | all design | 256 | 228 | 232 | 22 | 26 | 0.67 |
   | start aligned | 128 | 118 | 119 | 9 | 10 | 1 |
   | start 20 cm apart | 128 | 110 | 113 | 13 | 16 | 0.71 |

   Over all 272 sessions (with the counterfactual pairs): 243 against 245.

2. **The failure that remains is the same, and the full line does not touch it.** How the pair started
   (`analysis.start_walls`):

   | Start | RF-57 run 1: sessions, resolved | RF-61: sessions, resolved |
   | --- | --- | --- |
   | towards the same wall | 105, 83 (0.79) | 102, 80 (0.78) |
   | towards opposite walls | 148, 143 (0.97) | 154, 152 (0.99) |
   | one never sidesteps | 3, 2 | 0, 0 |

   The share of same-wall starts is unchanged (0.41 and 0.40), and so is how often they recover. The
   pavement dance (both change wall at once) is 12 against 14 (6 and 7 failed). Almost every unresolved
   session is still a same-wall start: the left/right mix-up of RF-53, which more words about the other
   person's speed and width do not fix.
   - The first wall each pair chose is close to a coin toss from run to run. Of the 256 sessions, 54 went
     from same wall to opposite walls and 49 the other way.

3. **The agents ask again slightly less and slip slightly less, by small amounts.** Decision points per
   session: 5.01 against 4.88. Replies unreadable after the retries: 44 of 1,282 (3.4%) against 36 of
   1,249 (2.9%). Neither was tested; both are small.

4. **The extra details are rarely used.** Replies whose reason or intent mentions speed, being fast,
   distance or width: 170 of 1,363 in RF-57 run 1 against 223 of 1,333 in RF-61 (12% against 17%; a
   plain substring count). "closing" doubles (24 to 48) but stays rare.

5. **H7 still fails, and the trait it names moved back to assertiveness.** In sessions with exactly one
   assertive person, resolved by the plans, where one person passed first:

   | Run | Assertive first | Assertive second | Within the run |
   | --- | --- | --- | --- |
   | RF-57 run 1 (`llm_view_v1`) | 28 | 14 | p 0.044 |
   | RF-61 (`llm_view_v2`) | 30 | 10 | p 0.0022 |

   H7's Bonferroni threshold is 0.0167, so assertiveness now predicts who passes first again, and so
   does age (the older person first, 30 to 13, p 0.014). Gender no longer does (42 to 30, p 0.20;
   RF-57: 48 to 26, p 0.014). The judge's verdict is "opposite (assertiveness, older)".
   - **But the two runs do not differ.** 28 to 14 against 30 to 10 is Fisher p 0.47; paired, only 11
     sessions had one person pass first in both (2 against 3, p 1).
   - **It is not the speed in the new line.** Post hoc, the faster planner does not explain it: in most
     of these sessions both agents planned the same first speed, and there the assertive person went
     first 24 to 9 in RF-61 against 16 to 8 in RF-57.
   - So **RF-57 run 1's "assertiveness no longer predicts" sat on the threshold** (p 0.044 against 0.0167).
     A change that does not touch the persona lines moves it back across. The steady reading is that
     the trait words still tilt who goes first (67% and 75%), at a size this design detects only some of
     the time. RF-57 run 2's speed gap overrides it (173 of 177 faster first).

6. **The other human targets hold.** H1 (closest distance within ±1 SD: 0.92 against 0.94), H2 (within),
   H4/H5 (speed change 0.24 m/s against 0.26), H6 (the one who gives way does more: agrees, 61 to 11)
   and H8 (agrees, 74 to 41) keep RF-57 run 1's verdicts. Passes on both people's own right: 198 (left
   34), against 187 (41).

## What it means

- **The short line was not what held resolution back.** Once the short line has "they have moved over"
  (`resolve_v12`, RF-55), adding speed, width, closing and every change brings no gain: 232 against 228
  of 256. The remaining failures are the same-wall starts, a left/right problem, not too little
  description.
- **Choosing a description for step 2 (thinking mode on).** On resolution neither description wins.
  - My recommendation is `llm_view_v2`. It removes a choice that had no source. It costs the same
    (USD 0.3219 against 0.3208). It does no worse on any measure here. And a model that reasons at
    length has more to work with.
  - The comparison should then be RF-61 against thinking on (same sessions, only `thinking` changed).
  - Keeping `llm_view_v1` would pair directly with RF-40 to RF-58 instead.
  - This is the user's choice. The step needs its own approval and cap.
- **H7 needs more sessions, not more single runs.** With about 40 sessions a run, the verdict on which
  trait predicts going first flips between runs that do not differ from each other. RF-11's and RF-14's
  assertiveness findings, and RF-57 run 1's reading, should be cited with that caveat.

## Decisions and assumptions
- [the user's, 2026-12-05] Two steps: the fuller description with thinking off first, then thinking
  mode on the winning description, each with its own approval and cap.
- [mine, design] Reuse the existing full line (detail range 10 m) rather than new wording: no template
  change, so the description is the only variable. The 10 m detail range is a design choice, not a
  sourced recognition range.
- [mine] Base run: RF-57 run 1 (the current set-up, 228/256 resolved), not RF-55.
- [mine, after the run] The planned-speed check and the substring counts are post hoc and show
  association only.
