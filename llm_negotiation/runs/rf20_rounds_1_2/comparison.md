# RF-20, task 5: rounds 1 and 2 together, against plain ORCA and round 1's rerun

Issue #76. Written by hand from the two machine reports: `report.md` here (1,200 runs,
`configs/rule_set_evaluation/rf20_rounds_1_2.yaml`) and `../rf20_rounds_1_2_keep_left_wins/report.md`
(160 runs, `configs/rule_set_evaluation/rf20_rounds_1_2_keep_left_wins.yaml`). Method: RF-18
(`docs/rule-set-evaluation.md`), verdict rule 2, sign test at p < 0.05, paired seeds. No model was called:
the cost was USD 0.

## The set-up (the user's decisions of 2026-12-10)

- **Two kinds of scenario.** RF-67's five scenarios are kept exactly, so the result can be compared with round 1's
  rerun. Beside them is a crowd at round 2's narrow passage, run once with realistic people and once with the
  stress crowd. ("make it half of them so we can also compare".)
- **The passage crowd** (`configs/scenarios/passage_crowd_v1.yaml`, new scenario `passage_crowd`): the
  passage is 0.8 m wide and 4 m long. 10 people come from each end, 5 m apart in each column. Its width and
  length are placeholders, as in RF-19's two-person passage. The 5 m spacing was chosen after a trial: with
  people 1 m apart every arm gridlocked, plain ORCA included.
- **The rules:**
  - round 1: keep left (`ext_head_on_4fbf705e5f`, RF-64) and sidestep right (`ext_head_on_47a47cc01b`,
    RF-59), the two RF-67 kept;
  - round 2: extra room for someone slower, older or aided (`ext_single_file_segment_645ea73d35`, priority
    520) and keep right (`ext_single_file_segment_00c3ff905c`).
- **The clash, tested both ways.** In the 0.8 m passage, round 1's keep left and round 2's keep right say
  opposite things.
  - Main run: keep right wins (510 against keep left's 500), arm `rounds_1_2`.
  - Second run: keep left wins (515 against 510), arm `rounds_1_2_keep_left_wins`. It covers the four
    passage scenarios only, because keep right never applies in the wider flows.
- **Left out:**
  - round 2's "no stopping at first" (translation lost its sidestep);
  - round 2's "no signal" (it can't be written as a rule);
  - RF-67's hand-made keep left without its speed change;
  - the three rules RF-67 left out.

## 1. Round 1's rerun reproduces exactly

In RF-67's five scenarios, every mean and every gridlock count matches `runs/rf67_realistic/summary.json`. That
holds for plain, `keep_left`, `sidestep_right` and `reference_default`, so so do the verdicts. The machine-time
column (ms per step) is the only one that differs. RF-67's verdicts of record still stand:
- keep left harms (`narrow_flow_10`);
- sidestep right is a trade-off.

## 2. Round 2's rules in round 1's scenarios

| Scenario | `r2_clearance` | `r2_keep_right` | `round_2` | `rounds_1_2` | Round 1's `keep_left` (RF-67) |
|---|---|---|---|---|---|
| narrow_flow_10 | not used | not used | not used | harms | harms |
| narrow_flow_20 | not used | not used | not used | trade-off | trade-off |
| bottleneck_realistic | trade-off | no change | trade-off | trade-off | trade-off |
| narrow_flow_20_stress (stress) | not used | not used | not used | trade-off | trade-off |
| bottleneck_stress (stress) | no change | no change | no change | no change | trade-off |

- **The two-way flows are 1.75 m wide, so round 2's rules never apply there.** In those flows `rounds_1_2` is
  exactly round 1's keep left: the same numbers, the same verdicts.
- **In the two-person bottleneck, keep left never fires once round 2's rules are in the set.** A pair heading
  into the segment is classed as a passage encounter first (`rule-matching.md`). So round 2's rules take the
  pair:
  - keep right on 20 seeds and extra room on 10.
  - Both orders give the same result there; the keep-left-wins run shows the same matches.
  - The verdict, a trade-off, comes from extra room: on its 10 seeds there are fewer severe conflicts
    (10 better, 20 tied), and people are slower.

## 3. The passage crowd: every rule makes it worse

Realistic people, 30 seeds (the verdict of record):

| Arm | Verdict | Runs completed | Completed where plain gridlocked | People arrived (of 20) | Severe conflicts | Collision episodes |
|---|---|---|---|---|---|---|
| plain ORCA | – | **16 of 30** | – | **14.0** | 117.9 | **64.3** |
| keep left (round 1) | harms | 0 | 0 | 7.5 | 113.9 | 134.6 |
| sidestep right (round 1) | harms | 0 | 0 | 8.9 | 96.5 | 164.3 |
| extra room (round 2) | harms | **7** | **4** | 9.1 | 125.0 | 122.3 |
| keep right (round 2) | harms | 0 | 0 | 8.2 | 100.5 | 101.7 |
| round 2 together | harms | 0 | 0 | 6.8 | 113.1 | 116.5 |
| rounds 1 and 2, keep right wins | harms | 0 | 0 | 6.7 | 117.9 | 204.6 |
| rounds 1 and 2, keep left wins | harms | 0 | 0 | 6.1 | 126.6 | 200.3 |
| reference default (not judged) | – | 1 | 0 | 8.2 | 116.4 | 74.4 |

Stress crowd, 10 seeds (reported beside the verdict, never a verdict of record):

| Arm | Verdict | Runs completed | Completed where plain gridlocked | People arrived (of 20) | Severe conflicts |
|---|---|---|---|---|---|
| plain ORCA | – | **8 of 10** | – | **16.5** | 120.2 |
| keep left | harms | 0 | 0 | 7.2 | 115.5 |
| sidestep right | harms | 0 | 0 | 8.6 | 98.8 |
| extra room | harms | **6** | **2** | 16.3 | 98.3 (9 better, 1 worse, p = 0.02) |
| keep right | harms | 0 | 0 | 8.4 | 100.3 |
| round 2 together | harms | 0 | 0 | 9.8 | 88.7 |
| rounds 1 and 2, keep right wins | harms | 0 | 0 | 10.3 | 100.5 |
| rounds 1 and 2, keep left wins | harms | 0 | 0 | 7.3 | 114.1 |

- **Every rule arm harms in both crowds.** Each one gridlocks on seeds where plain ORCA got everyone through.
  - Plain completes 16 of 30 runs; every arm with a keep rule or the sidestep completes none.
  - Mean arrivals fall from 14 people to 6 to 9.
- **Extra room is the only rule that ever gets a crowd through.** It completes 7 of 30 runs and 6 of 10 in the
  stress crowd.
  - It is also the only rule that gets the crowd through on seeds where plain ORCA gridlocked: 4 realistic
    and 2 stress.
  - It still gridlocks on more seeds than it clears, so its verdict is harms, like the rest.
  - In the stress crowd, where many people are older or carry a cane or suitcase, it also has fewer severe
    conflicts than plain (9 seeds better, 1 worse, p = 0.02). Its arrivals are close to plain's: 16.3 against
    16.5.
- **Read arrivals, not delay.** Delay is averaged over the people who arrived. A gridlocked run loses its
  slowest people, so the rule arms show less delay than plain (for example 27.8 s against 53.3 s). That doesn't
  mean they are faster.
- **Plain ORCA itself gridlocks on 14 of 30 seeds.** The trial suggested 1 of 3. This crowd is near the limit
  of what an 0.8 m passage carries in both directions at once.

## 4. Do the passage rules clash with the head-on rules?

**Yes, in the passage crowd, and in either order.**
- **Without keep left:** round 2's two rules together log 0 cross-pair conflicts.
- **With keep left:** the combined set logs 41,371 in the realistic crowd and 10,598 in the stress crowd.
  A cross-pair conflict means one person is under keep left toward one neighbour and keep right toward
  another (`rule-matching.md`, section 7).
- **Why:** in a crowd, a person is in a passage encounter with the people ahead in the passage, and still in
  a head-on encounter with people further back. So both rules hold at once, for different neighbours.
- **The priority order only settles a single pair's hand-over**, from head-on to passage. It can't stop two
  pairs of the same person getting opposite sides. (`reference_default` shows the same kind of clash between
  its own hand-made rules: 9,768.)

**Neither order works.** Keep right winning and keep left winning both complete 0 of 30 realistic runs and 0 of
10 stress runs. The differences between them are small:

| | Keep right wins | Keep left wins |
|---|---|---|
| Arrivals, realistic | 6.7 | 6.1 |
| Arrivals, stress | 10.3 | 7.3 |
| Severe conflicts, realistic | 117.9 | 126.6 |
| Cross-pair conflicts, realistic | 41,371 | 46,026 |

Keep right winning is a little less bad on each of these. The two orders weren't compared statistically with
each other, only each with plain ORCA.

**In the two-person passage, the order doesn't matter:** keep left never fires there (section 2).

## 5. Did uncovered conflicts drop?

**Yes, in the passage crowd. Pairs in conflict with no rule to match them, summed over seeds:**

| | Keep left alone | Sidestep right alone | Round 2 alone | Rounds 1 and 2 (keep right wins) | Rounds 1 and 2 (keep left wins) |
|---|---|---|---|---|---|
| Passage crowd, realistic | 1,475 | 1,111 | 1,027 | **128** | 180 |
| Passage crowd, stress | 518 | 341 | 292 | **18** | 57 |

Round 1's rules alone leave passage encounters uncovered, and round 2's leave head-on encounters uncovered.
Together they cover all but 128 pairs, about 9% of keep left's count.

**In RF-67's five scenarios, nothing changes.** Round 2's rules don't apply there, so `rounds_1_2` leaves the
same overtaking pairs uncovered as keep left: 93 in `narrow_flow_20` and 27 in its stress version.

**Two cautions:**
- Gridlocked runs stop early, so arms that gridlock count pairs over a shorter time.
- **More coverage did not mean better outcomes.** The set with the fewest uncovered conflicts is also the one
  with the most collision episodes and the lowest throughput of the main run's arms.

## 6. Reading (mine, not a finding of the run)

- **None of the extracted rules says "wait at the mouth until the passage is clear".**
  - Keep left, keep right and sidestep right all move people aside and keep them walking. So both columns
    enter the 0.8 m passage and meet inside it.
  - Extra room is the only rule with a giving role: the follower slows to 0.6 m/s. That fits it being the only
    rule that ever gets a crowd through.
  - The rules came from two people meeting once. A stream from both ends needs turn-taking between groups, and
    the agents never showed it.
- **The simulator limits what any rule could do here.** `rule-matching.md` (section 7) and `architecture.md`
  (section 4) put ordering three or more people at one segment out of scope. In this crowd that happens all the
  time. So part of the gridlock may be the arbiter's as well as the rules'.
  - It's a reason to read this crowd's result as "the round 2 rules do not scale to a stream", not as "the
    rules are wrong for two people".
  - In the two-person passage, extra room got past on 22 of its 24 matched sessions (the translation's identity
    check).
- **Task 4 (published studies) should check how people take turns at a single-file passage** (whole groups
  passing in alternation), since that is the behaviour missing here.

## 7. Against the task's questions

| Task 5 asks | Answer |
|---|---|
| Rerun RF-18 with rounds 1 and 2 together, against plain ORCA | Done: 1,360 runs over 7 scenarios and 7 judged arms; see sections 2 and 3 |
| Against round 1's rerun report | RF-67 reproduces exactly; in its five scenarios adding round 2 changes only the two-person bottleneck (section 2) |
| Do the passage rules clash with the head-on rules? | Yes, in a crowd: tens of thousands of cross-pair conflicts. No order of the two rules fixes it (section 4) |
| Did uncovered conflicts drop? | In the passage crowd, from 1,475 (keep left alone) to 128. No change in RF-67's scenarios (section 5) |

Verdicts of record (realistic):
- keep left: harms (as in RF-67);
- sidestep right: harms, newly so in the passage crowd (it was a trade-off in RF-67);
- extra room: harms;
- keep right: harms.
