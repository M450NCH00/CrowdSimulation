# RF-57 run 2: a speed gap (issue #161)

**Question.** Run 1 (`resolve_factors_v3`, trait words) left assertiveness as a weak predictor of who
passes first (28 to 14, p 0.044, not significant under H7's Bonferroni threshold), with gender borderline.
But both walkers in round 1 go at 1.3 m/s, so H7's own predictor, speed, could not show. With a speed gap,
does speed decide who passes first, as Knorr2016 says of people, and does an assertive person still go
first when they are the slower walker?

**What changed.** Only the cases (the user's choices of 2026-11-29): round 1's two head-on geometries
(aligned, and 20 cm apart) with agent 0 at **1.48 m/s** and agent 1 at **1.10 m/s** (case set
`rf57_speed_v1`: `head_on_eeca610e` and `head_on_b9b68d1f`, from the plain-ORCA source run
`rf57_source_head_on_speeds`; round 1's scenario file is unchanged). Everything else is run 1's: the same
272 silent sessions (people, seeds, order of asking), `resolve_v12`, `resolve_factors_v3`, the turn-taking
exchange, `keep_line_replan`, thinking off, `deepseek-flash`. The agents are told their own and the other
person's speed, as in every earlier run. Since the persona mapping is balanced, the assertive person is the
faster walker in 64 design sessions and the slower walker in 64. The results below use the 256 design
sessions (completed, no counterfactual pair). Tables: `analysis/rf57_speed_gap.md`
(`python -m negsim.human_targets.speed_gap`).

**Run.** 2026-11-29 (a Sunday, off-peak): a 24-session pilot from 07:33 to 07:43 UTC, then the other 248
from 07:44 to 09:28 UTC. 2,047 calls (1,504 decisions, 543 debriefs), **USD 0.3356** (cap 0.60), all
off-peak, no errors, fingerprint `bc19ba97cbe016479903222bb1578db6` on every call (the same as run 1's).
Balance after: USD 4.26.

## Findings

1. **Speed decides who passes first.** Of the 223 sessions the plans resolved, one person passed first in
   177, and in **173 of them (98%) it was the faster walker** (sign test p < 1e-6). The other 46 passed
   "together". Plain ORCA with the same seeds, with no plan at all, has the faster walker first in all 256.

2. **An assertive person who is slower does not go first.** In sessions with exactly one assertive person:

   | Assertive person is | Sessions | Resolved | Together | Assertive first | Other first |
   | --- | --- | --- | --- | --- | --- |
   | the faster walker | 64 | 56 | 12 | 44 | 0 |
   | the slower walker | 64 | 57 | 13 | **2** | **42** |

   (Fisher exact p < 1e-6.) In run 1, at equal speeds, the assertive person went first 28 to 14. Here,
   when they are slower, they go first 2 to 42. These are the sessions the user chose to read (the
   decision of 2026-11-29), because they are the only ones where assertiveness and speed point in opposite
   directions. Assertiveness never outweighs a 0.38 m/s speed gap. Across all 256 sessions only 4 had the
   slower walker pass first: 2 with the slower person assertive and 2 with neither person assertive.

3. **H7 now agrees.** On the verdict of record (RF-37's judge, `not_predicted_by_traits`, unchanged):
   assertiveness 46 to 42 (p 0.75), gender 90 to 87 (p 0.88), older 46 to 39 (p 0.52). None predicts who
   passes first. With the faster walker held fixed (#124's `not_predicted_by_traits_given`, not the verdict
   of record), it also agrees. Run 1's borderline gender result (women first 21 to 11 at equal
   assertiveness) does not appear: holding speed fixed, 88 to 2 against 85 to 2 (p 1).

4. **Resolution is unchanged.** 223 of 256 resolved by the plans alone, against run 1's 228 (paired by
   session: 31 lost, 26 gained, McNemar p 0.60).

5. **The other targets** (RF-56's method, run 1 beside run 2):
   - H1, H2, H4, H5 and H8 hold as in run 1. Lateral clearance is within the range (H1 0.93, H2 0.95); the
     mean speed change is 0.25 m/s, and 95% of pairs slow down. H8: the young adult adapts more, 72 to 39,
     p 0.002.
   - **H6 changes from agrees to not shown.** The walker who passes second does more of the sideways
     avoidance 97 to 79 (p 0.20), against 53 to 20 in run 1. *My reading, an assumption not tested here:*
     with a speed gap, the slower walker passes second because of kinematics, not because they chose to
     give way. So "passes second" no longer marks the one who gave way, and H6's measure mixes the two.
   - H3, C1 and C3 are not comparable, as in every head-on run.

6. **Passing sides barely change.** Resolved sessions passing on the right: aligned 95 of 113 (84%, run 1
   105 of 118, 89%); 20 cm apart 74 of 110 (67%, run 1 82 of 110, 75%).

## What it means

- **The answer to H7 depends on the setting.** At equal speeds, the persona line decides who passes first:
  strongly under v2's wording, weakly under v3's (run 1). Once one walker is faster, speed decides, and
  traits do not, which is the pattern Knorr2016 reports for people. A rule drawn from these runs should put
  speed first: "the faster walker passes first; at equal speeds, the more assertive one may". The second
  half is the model's own idea, not supported by the human targets.
- **This agreement is cheap.** Plain ORCA, with no LLM, also has the faster walker first every time. What
  run 2 shows is that the agents' plans **do not override** the mechanical outcome: no persona makes the
  faster, agreeable walker stop for the slower, assertive one. It does not show that the agents reason
  about speed. Their decision replies would have to be read for that, and I have not read them.
- **RF-11's and RF-14's assertiveness findings** keep run 1's caveat (partly an instruction) and gain
  this one: they hold only at equal speeds.

## Decisions and assumptions

- *The user's decisions (2026-11-29):* the setting (head-on with a speed gap), the speeds (1.48 against
  1.10 m/s, the measured mean plus and minus one standard deviation), and the cap (USD 0.60).
  Following the user's choice, plain ORCA is reported as the mechanical baseline, not as a pass.
- *My choices:*
  - agent 0 is always the faster walker. Which person is faster is still counterbalanced, through the
    persona mapping.
  - Speed was set through the source run's `scenario_overrides`. The cases are new files, so round 1's
    scenario file and cases are untouched.
  - "First" is the first person out of the conflict zone, as in every run since RF-37.
- *Caveat: wall rounding.* In the aligned case the 0.875 m to each wall rounds to 0.87 or 0.88 m,
  depending on the perturbation. In run 1 the two people got opposite roundings; in run 2 both read their
  right wall as 1 cm farther. This can affect which side they pass on (finding 6), not who passes first.
- *Not done:* the decision replies and debriefs have not been read for whether agents cite speed.
