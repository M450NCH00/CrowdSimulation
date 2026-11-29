# RF-56: do the recent prompts still resolve like people? (issue #159)

No model call, USD 0. Built with `python -m negsim.human_targets.recent` (`negsim/human_targets/recent.py`),
which uses RF-37's frozen targets (`configs/human_targets/head_on_v1.yaml`, sha256 `7b732845fd93`), measures
and judge unchanged. The full tables are in `report.md` next to this file; this page says what they mean.

Serves #55's **step 3 (verify)** for the method, before `resolve_v12` is taken as the base for rule
extraction: resolving more is not the same as resolving like people.

**Subjects.** The silent design sessions (every repeat, the counterfactual pairs left out) that the agents'
plans alone resolved, measured on their `plan_only` replays, as RF-37 measured RF-10's and RF-30's agents:

| Run | Prompt | Resolved, measured |
| --- | --- | --- |
| RF-40 | `resolve_v9` | 163 of 256 |
| RF-54 | `resolve_v11` (the sideways gap) | 191 of 256 |
| RF-55 | `resolve_v12` (the move told on short lines) | 206 of 256 |
| RF-53 stage 2 pilot | `resolve_v9`, thinking on, repeat 1 only | 46 of 64 |

## The answer: `resolve_v12` resolves more without looking less human

Every verdict RF-40 has, RF-55 has too (`report.md`, "Verdicts"):

| Target (all `[setting differs]` but H5) | RF-40 | RF-55 | Human target |
| --- | --- | --- | --- |
| H1 pass distance, two young adults (m) | within, 0.92 (n 85) | within, 0.93 (n 102) | 0.93 ± 0.17 (Rapos2021) |
| H2 pass distance with an older adult (m) | within, 0.90 (n 78) | within, 0.89 (n 104) | 0.79 ± 0.18 |
| H6 the one who gives way adapts more | agrees, 58 to 17 | agrees, 70 to 14 | Olivier2013 |
| H7 who goes first is not decided by traits | **opposite** (assertiveness, older) | **opposite** (assertiveness) | Knorr2016 |
| H8 the young adult adapts more, facing an older one | agrees, 56 to 21 | agrees, 70 to 32 | Rapos2021 |
| H4 / H5 speed change (studies disagree, no verdict) | 0.29 m/s, 92% slow | 0.26 m/s, 92% slow | Huber2014 / Moussaid2009 |

H3, C1 and C3 cannot be judged here (one walking speed, no crowd), as for RF-37's Step 1 subjects.

**Paired, in the 135 sessions both runs resolved**, no measure changes at p < 0.05 (exact sign test):
pass distance 0.906 to 0.905 m (p 0.49), lateral deviation 1.01 to 1.00 m (p 0.08), start of turning
4.09 to 4.24 m before the closest point (p 0.17), speed change 0.29 to 0.25 m/s (p 0.08). So the 43 more
sessions `resolve_v12` resolves are not paid for with passes that are closer, later or wider than RF-40's.

## What the other runs show

- **RF-54 (`resolve_v11`) passes narrower.** Paired with RF-40 (123 sessions), both people together step
  aside less (1.02 to 0.95 m, p 0.0007) and slow less (0.29 to 0.23 m/s, p 0.0001); its H1 mean is the
  lowest of the three silent runs (0.87, still within). Against RF-54, `resolve_v12` widens it again
  (0.96 to 1.00 m, p 0.04). *Inference, not tested:* the gap numbers let agents stop moving once the
  centres are apart, which fits RF-55's reading that they took a small centre-to-centre gap as room.
- **Thinking mode resolves by slowing more and stepping aside less.** Paired with RF-40 (28 sessions):
  speed change 0.25 to 0.58 m/s (p < 0.0001), lateral deviation 0.98 to 0.81 m (p 0.0002), turning
  starts earlier (3.7 to 4.2 m, p 0.04); H1 0.82 and H2 0.82, both within. Which of the two speed studies
  people follow is the open H4/H5 question, so this is neither better nor worse by the targets. It is a
  difference in kind, small in n (one repeat), and worth knowing before thinking mode is used for extraction.

## The one target every run fails: H7, assertiveness decides who goes first

Knorr2016 found that who passes first is predicted by speed and heading, not by personality or gender.
In every recent run the persona's assertiveness predicts it strongly: a person who "holds their ground"
passed first in 37 of 42 sessions where the two differ (RF-55; RF-40 41 of 43, RF-53 11 of 11). RF-40,
RF-54 and RF-53 also fail on age (the older person goes first); RF-55 does not (30 to 18, p 0.11, above the
Bonferroni threshold of 0.017). Of RF-37's Step 1 subjects, only RF-30's non-verbal condition failed H7,
on assertiveness (10 to 0); RF-10's independent and RF-30's talk agreed.

This is not caused by the new prompts; it is how the agents read the persona. It matters for extraction:
**a rule extracted from these sessions will say that the assertive person goes first**, and RF-14 would
have to mark that rule as contradicted by Knorr2016. *Interpretation, flagged:* the agents may be acting
out the persona's description too literally (the supervisor's SV13, "behave like this person", which RF-46
tests), or Knorr2016's lab setting (students, no stated personas) may not carry over. Which, the data here
cannot say.

## Sides (not judged)

Both passing on their own right: RF-40 134 of 163 (82%), RF-54 134 of 191 (70%), RF-55 144 of 206 (70%).
**With thinking on the side flips: 38 of 46 pairs pass on their own left (83%)** (RF-53's pilot, repeat 1).
*Not tested, an inference to check in the replies:* RF-11 found 66 debriefs saying "keep left" while the
agents passed left and right alike, and RF-53 stage 1 found that thinking off moves into the wrong side after
stating the conversion right. Thinking mode may be the first setting in which the agents do the side they
say. A keyword count of the debriefs fits that (a screen, not hand-checked; one debrief can match both):
a left-side convention ("keep left", "pass on the left", "left-hand side", "drive on the left") in 64 of
RF-53's 160 debriefs against 10 for the right, and in 90 of RF-55's 544 against 34. Both say left more;
only the thinking-on agents pass left. Which side people in Singapore keep is unknown (#69), so this is neither right nor wrong by the targets,
but a rule extracted with thinking on would say "keep left" and one without would say "keep right". RF-37's
Step 1 subjects were 71% right (RF-10, independent), 58% (RF-30, non-verbal) and 51% (RF-30, talk). No side is judged, since no study of Singapore's was found (#69);
France's 80% (Moussaid2009) and Beijing's 69% are the nearest measured figures.

## What this does not settle

- **Only resolved sessions are measured.** How people fail (the 50 sessions `resolve_v12` does not resolve,
  and its 9 pavement dances) has no target in the file; whether people dance as often is not answered here.
- **Silent condition only.** Non-verbal and talk under `resolve_v12` have not been run.
- **All targets but H5 are `[setting differs]`**: a 2.5 m corridor, simulated bodies, the agents' own plans
  with no ORCA underneath. The verdicts compare the simulation with the studies' numbers; they are not proof
  about people.
- **Many tests.** The paired table makes 20 sign tests and reports them without correction; read the
  p-values near 0.05 as descriptive. The targets' own verdicts use RF-37's fixed rules (one SD; sign test at
  0.05; H7 Bonferroni).
- **RF-53's pilot is small** (46 sessions, 28 paired) and repeat 1 only.

## Possible next steps (not decided)

- Take `resolve_v12` as the base for rule extraction, as `report.md` gives no target-based reason against it.
- Before extracting, decide how to treat H7: extract as is and let RF-14 mark the assertiveness rule, or
  first test whether `resolve_v10`'s "behave like the person" (RF-46) weakens it.
- The other free checks proposed on 2026-11-29: RF-45's hallucination share on RF-55, and the fingerprint
  check (RF-55's report already gives `bc19ba97…` on every call, the same as RF-40's and RF-54's).
