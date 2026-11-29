# RF-57 run 1: assertiveness as trait words (issue #161)

**Question.** RF-56 (#159) found H7 failing in every recent run: the person who "tends to hold their
ground" passes first (RF-55: 37 of 42), against Knorr2016 (who passes first is predicted by speed and
heading, not by gender, height or personality). Is that the model's own link from a trait to going first,
or did round 1's persona line simply tell the agent what to do?

**What changed.** Only the two assertiveness lines (`resolve_factors_v3`, frozen 2026-11-29):

| | `resolve_factors_v2` (RF-55) | `resolve_factors_v3` (RF-57) |
| --- | --- | --- |
| holds_ground | "You are determined and tend to hold your ground." | "You are confident and assertive." |
| gives_way | "You are easy-going and tend to give way." | "You are mild-mannered and agreeable." |

Everything else is RF-55's: the same 272 silent head-on sessions (the same people, seeds and order of
asking), `resolve_v12`, the turn-taking exchange, `keep_line_replan`, thinking off, `deepseek-flash`. The
results below use the 256 design sessions (completed, no counterfactual pair), paired with RF-55's by
session id. Tables: `analysis/rf57_assertiveness.md` (`python -m negsim.human_targets.assertiveness`).

**Run.** 2026-11-29, 04:30 to 06:18 UTC (a Sunday, off-peak). 1,968 calls (1,424 decisions, 544
debriefs), **USD 0.3208** (cap 0.60), all off-peak, no errors, fingerprint
`bc19ba97cbe016479903222bb1578db6` on every call (RF-40's, RF-54's and RF-55's). Balance after:
USD 4.59.

## Findings

1. **The assertive person still goes first more often, but less so.** In sessions with exactly one
   assertive person, resolved by the plans, where one person passed first:

   | Run | Assertive first | Assertive second | Share first |
   | --- | --- | --- | --- |
   | RF-55 (v2) | 37 | 5 | 88% |
   | RF-57 (v3) | 28 | 14 | 67% |

   Within RF-57, 28 to 14 gives sign-test p 0.044. That is above H7's Bonferroni threshold (0.0167), so
   on this test assertiveness **no longer predicts** who passes first. The drop from RF-55 is p 0.035
   (Fisher exact, unpaired; I added this test after the run because the paired one had too little to work
   with). The paired McNemar test is uninformative: only 10 sessions had one person pass first in *both*
   runs (9 before, 8 after, p 1).

2. **The agents repeated v2's line but not v3's.** Across all decision replies, RF-55's agents wrote
   "easy-going" 248 times, "give way" 105 times and "hold my ground" 57 times. RF-57's agents wrote
   "mild-mannered" 20 times, "confident" 6, "assertive" 2 and "agreeable" 2. The same kind of
   person-description word ("woman") is about as common in both runs (396 and 409). So v2's line was
   being quoted back as a plan, which supports reading part of RF-55's effect as an instruction.

3. **H7 still fails, now on gender, and only just.** In RF-57, women pass first 48 to 26 (p 0.014,
   under the 0.0167 threshold), so the judge's verdict is "opposite (gender)". The same tendency was
   there in RF-55 (51 to 34, p 0.082) and simply fell below the threshold there.
   - The design is balanced: 64 assertive people of each gender.
   - In mixed-gender pairs with the *same* assertiveness, women pass first 21 to 11 in RF-57 (p 0.11)
     and 21 to 22 in RF-55.
   - So the gender result is borderline. It is not a clear new effect, and one rerun could move it
     either side of the line.

4. **The trait words resolve more sessions.** Resolved by the plans, paired over the 256 design
   sessions: 206 to 228. That is 21 lost and 43 gained (p 0.008).
   - Among the 128 sessions with one assertive person: 98 to 117 (p 0.002).
   - The extra resolved sessions are mostly passes made together, at the same time. In the sessions
     with one assertive person, resolved passes with one person first or together went from 42 / 56
     to 42 / 75.
   - In other words, "tend to hold your ground" was causing clashes: agents told to hold their ground
     sometimes both did.

5. **The other targets hold.** H1 (closest distance, within ±1 SD: 0.94 m against 0.93), H2 (within),
   H4/H5 (speed change 0.26 m/s, as RF-55), H6 (the one who gives way does more: agrees, 53 to 20) and
   H8 (agrees, 79 to 32) keep RF-55's verdicts. Passes on both people's own right rose from 144 to 187
   (left: 62 to 41).

## What it means

- Round 1's assertiveness effect was **partly the wording**. Once the line stops naming the behaviour,
  the share of assertive people going first falls from 88% to 67%, and the effect is no longer
  significant under H7's correction. Some link is left: 67% is still above half, at p 0.044 before the
  correction. That leftover is the model's own association of "confident and assertive" with going
  first.
- **Caveat for RF-11's and RF-14's assertiveness findings.** They were drawn from v2-worded runs. A rule
  of the form "the assertive person goes first" partly echoes the prompt and should not be extracted from
  those runs as the model's own behaviour.
- **H7's other half is still untested.** Both people walk at 1.3 m/s, heading straight at each other, so
  speed and heading cannot decide. That is run 2 (a speed difference, counterbalanced against
  assertiveness), which needs its own approval and cap.
- These are results about these words only. "Assertive" may be a stronger word than "determined"; a
  third wording would show how far the result depends on the choice.
- Knorr2016's full text, which would say which traits it measured, is still unread (it is blocked to
  automated download; browser link: http://mediatum.ub.tum.de/node?id=1358674).

## Decisions and assumptions
- [mine, after the run] The Fisher test and the together/one-first split were added after seeing that the
  paired test had only 10 sessions. They are reported as post hoc.
- [mine] The keyword counts are a plain substring count over the decision and debrief logs. They show
  quoting, not why an agent chose what it did.
