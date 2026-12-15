# The extracted rules in smaller crowds: 3 people from each end, rounds 1 and 2

Asked for by the user on 2026-12-15: test every extracted rule on round 1's scenario as well as round 2's, with
fewer people ("round 2 we only include 3 people at both ends, as that is more realistic"). Written by hand from the
two machine reports: `report.md` here (480 runs, `configs/rule_set_evaluation/rules_rounds_1_2_small_crowds.yaml`)
and `../rules_rounds_1_2_small_crowds_keep_left_wins/report.md` (120 runs). Method as RF-20's combined test
(`../rf20_rounds_1_2/comparison.md`): RF-18's verdict rule 2, sign test at p < 0.05, 30 paired seeds per scenario,
realistic people (`singapore_street_v1`). No model was called: the cost was USD 0.

## The set-up

- **Round 1's corridor, 3 + 3** (`corridor_3_3`): the two-way flow at round 1's width, 1.75 m, 3 people from each
  end, one behind the other 1 m apart.
- **Round 2's passage, 3 + 3** (`passage_3_3`): the 0.8 m wide, 4 m long passage (placeholders), 3 people from each
  end, 5 m apart, as RF-20's 10 + 10 crowd.
- **The rules and arms are RF-20's combined test's, unchanged.** Round 1: keep left and sidestep right. Round 2:
  extra room for someone older or aided (outranks the rest), and keep right in the passage. All rules together, in
  both clash orders.
- In these realistic crowds of six, older or aided people are rare: per seed, on average, none is 65 or over, none
  has a cane or a suitcase, and one is on their phone. So round 2's extra room mostly fires for the phone.

## Results

| Scenario | Plain | Keep left (R1) | Sidestep right (R1) | Extra room (R2) | Keep right (R2) | Both round 2 | All rules |
|---|---|---|---|---|---|---|---|
| Corridor 3 + 3: near misses a run | 9.0 | 2.5 | 1.1 | 9.0 (not used) | 9.0 (not used) | 9.0 (not used) | 2.5 |
| Corridor: verdict | – | trade-off | trade-off | not used | not used | not used | trade-off |
| Passage 3 + 3: near misses a run | 9.5 | 6.8 | 4.7 | 7.5 | 5.2 | 5.2 | 5.6 |
| Passage: gridlocked runs (of 30) | 0 | 2 | 1 | 1 | **0** | 7 | 8 (7 with keep left first) |
| Passage: delay a person, s | 12.0 | 11.6 | 10.3 | 14.4 | **7.2** | 9.1 | 8.4 |
| Passage: verdict | – | harms | harms | harms | **helps** | harms | harms (both orders) |

- **Corridor:** round 1's rules cut near misses by about three quarters (9 to 2.5 for keep left, 9 to 1.1 for
  sidestep right). The verdict is a trade-off only because people take slightly longer: about 0.1 s each, a
  difference the sign test picks up because it goes the same way on 29 of 30 seeds. Round 2's rules never apply,
  as the corridor is wider than 1.0 m. "All rules" is therefore exactly keep left here.
- **Passage:** round 2's **keep right helps**, the first extracted rule to pass in a crowd at the passage. It has
  about half the near misses (9.5 to 5.2), a shorter delay (12.0 to 7.2 s) and more people through a minute (9.6 to
  11.2), with no gridlock and no collision.
- **Every other rule harms at the passage,** mostly by gridlock on a few seeds where plain ORCA got everyone
  through. Extra room also brings collisions (11 of 30 seeds).
- **Putting rules together makes it worse.** Keep right alone never gridlocks, but with extra room it gridlocks on 7
  seeds, and with keep left as well on 8. The rules' plans block each other (182 cross-pair conflicts in "all
  rules"), and the order of keep left and keep right makes almost no difference (7 against 8).
- **Against the 10 + 10 crowd** (RF-20, slide 13): there every rule harmed, keep right included. With 3 + 3, keep
  right helps. The rule was extracted from two people meeting, and it holds in small groups but not in a stream of
  ten from each end.

## Watch it live (seed 30901 in both)

```
start C:\Users\chooz\Documents\GitHub\CrowdSimulation\llm_negotiation\views\2026-12_meeting\rules_small_round1_corridor.html
start C:\Users\chooz\Documents\GitHub\CrowdSimulation\llm_negotiation\views\2026-12_meeting\rules_small_round2_passage.html
```

- Corridor: no rule (9 near misses), keep left (3), sidestep right (1), round 2's rules (never apply, 9), all rules
  (3).
- Passage: no rule (everyone through in 47 s), keep right (32 s), extra room (39 s), keep left (41 s), sidestep right
  (stuck after 4 of 6), both round 2 rules (stuck after 2), all rules (stuck after 3).

The viewer files are built from copies of these runs with readable names, in
`views/2026-12_meeting/rule_runs_small/` (git ignores `views/`). To rebuild one:
`python -m negsim.viz.viewer views/2026-12_meeting/rule_runs_small/round2_passage/* --out views/2026-12_meeting/rules_small_round2_passage.html`.

## Limits

- The passage's width and length, and the 5 m spacing, are placeholders, as in round 2's other tests.
- Six realistic people rarely include anyone older or aided, so extra room is tested mostly on phone users.
- One seed is shown in the animations; the verdicts come from all 30.
