# RF-66: RF-64's keep left under the promotion table (issue #180)

Runs of 2026-12-08, no model call, USD 0. The machine-written tables are `report.md` (human targets),
`../rf66_cane_human_targets/report.md` (pairs with one cane user) and the three rule-set evaluations' own
`report.md` (RF-18's measure): `../rf66_round1_realistic/`, `../rf66_head_on/`, `../rf66_flow_density/`. The
evidence grade is RF-63's (`../../../literature/rule-verification/evidence/rf63_keep_left.md`), with no new search.

## What was run

- **The rule** (RF-64, rule format 4, version 2): `ext_head_on_4fbf705e5f`, **keep left**. When the headings
  differ by more than 120° and the passage is at most 1.8 m wide (`pair.min_corridor_width_m <= 1.8`), both prefer
  the left and, from 9.8 m apart, sidestep 0.4 m left at 1.15 m/s until the other passes. No expiry.
- **The arms**, against plain ORCA: keep left alone, RF-59's right-hand sidestep alone (`ext_head_on_47a47cc01b`,
  for a side-by-side comparison on the same seeds), and the reference default set.
- **Harm** (`rf66_round1_realistic`, RF-33's design): 480 runs. Flow, bottleneck and narrow passage, each with a
  realistic crowd (30 seeds) and a stress crowd (10 seeds).
- **Human targets** (`rf66_head_on`, `rf66_flow_density`, RF-37's and RF-38's designs): 600 head-on runs (pairs at
  1.3 m/s, at Huber et al.'s three speeds, and pairs with one cane user), and 80 flow runs at 15 + 15 and
  75 + 75. The 50 + 50 flow comes from the harm runs.
- **Step 1's agents**: the silent sessions resolved by their plans alone, RF-62's (thinking on, keep left's
  source, 204 of 272) and RF-65's (re-asks one at a time, 239 of 272).
- The chain of runs stopped when VS Code closed (07:09 UTC) at 39 of the 480 harm runs and was resumed at
  07:13 UTC (`WORK_LOG-180.md`). The runs are deterministic per seed, so the pause changes nothing.
- RF-59's sidestep gives the same numbers as in RF-60 where the scenario and seeds are the same (realistic
  flow: 257 severe conflicts, 80 collisions; head-on pass distance 0.91 m; H3 6.31, 6.11, 6.26 m).

## Where keep left can fire (task 1)

Read from each run's rule matches, not worked out from the widths alone.

| Scenario | Width where the two meet | Keep left matched | Reading |
| --- | --- | --- | --- |
| Head-on pairs, all speeds and the cane pairs (RF-37, RF-38) | 1.75 m | every seed (30 of 30 in each) | **tested** |
| Bottleneck, realistic and stress (RF-33) | 1.75 m approach, 0.8 m segment | every seed (1 match a seed) | **tested** |
| Narrow passage, realistic and stress (RF-33) | 0.8 m passage | never | **not tested**: no rule of any arm matched, the sidestep's included. `[inferred]` the meeting is typed `single_file_segment`, not head-on, so no head-on rule reads it (every arm gridlocks 30 of 30, as plain ORCA) |
| Two-way flow at 15 + 15, 50 + 50, 75 + 75 (RF-33, RF-38) | 4.0 m | never | **not tested**: wider than the rule's 1.8 m |

So keep left is tested only in the 1.75 m corridor and the bottleneck's approach. In the flows its arm is plain
ORCA, run for run. Its rows for C1 and C3 below are plain ORCA's, and are read as not tested (the issue's task 1),
not as a pass or a fail. Whether to add a narrower flow, or to widen the rule's condition, is the user's decision;
the rule was run as translated.

## Results

| | Keep left | RF-59's sidestep (right) | Plain ORCA | Step 1 (RF-62 / RF-65) |
| --- | --- | --- | --- | --- |
| **Harm, verdict of record** (realistic flow, bottleneck, passage) | not used, **trade-off**, not used | helps, no change, not used | – | – |
| Bottleneck (realistic): severe / throughput a min / delay s | 0 / 6.59 / 2.24 | 1 / 6.61 / 2.17 | 1 / 6.67 / 2.04 | – |
| Head-on pairs (RF-18's measure): 1.15, 1.3, 1.42, 1.78 m/s, cane | helps, trade-off, trade-off, trade-off, trade-off | helps everywhere | – | – |
| Extra delay against plain ORCA, head-on at 1.15 / 1.3 / 1.42 / 1.78 m/s | −0.03 / 0.09 / 0.10 / 0.30 s | −0.03 / −0.01 / 0.00 / 0.00 s | – | – |
| H1 pass distance, two young adults (0.93 ± 0.17 m) | within, 0.80 | within, 0.91 | outside, 0.51 | within 0.89 / 0.89 |
| H2 with an older adult (0.79 ± 0.18 m) | within, 0.80 | within, 0.91 | outside, 0.51 | within 0.91 / 0.86 |
| H3 starts turning earlier the faster it walks | **agrees**, 30 to 0 (4.95, 4.82, 5.49 m) | **opposite**, 0 to 30 (6.31, 6.11, 6.26 m) | agrees, 30 to 0 (2.98, 3.72, 4.85 m) | not comparable |
| H4, H5 slowing (no verdict): mean change, share slowing > 0.1 m/s | 0.16 m/s, 1.00 | 0.02 m/s, 0.00 | 0.25 m/s, 1.00 | 0.50 / 0.46 m/s, 0.93 / 0.91 |
| H6, H7 | not comparable | not comparable | not comparable | H6 agrees / agrees; H7 opposite / opposite |
| H8 | not shown (2 to 0) | not shown (2 to 1) | not shown (3 to 0) | agrees / agrees |
| C1 the flow separates by side | **not tested** (plain ORCA's: opposite, 3 of 50) | agrees, 40 of 50 | opposite, 3 of 50 | not comparable |
| C3 speed falls with density | **not tested** (plain ORCA's: agrees) | agrees | agrees | not comparable |
| Side, head-on pairs: both on own left | 30 of 30 | 0 of 30 | 15 of 30 | 164 of 204 / 186 of 239 |
| Cane pairs, H2 | within, 0.80 | within, 0.91 | outside, 0.51 | within 0.89 / 0.87 |
| RF-14 grade | **Partly supported** (RF-63) | Partly supported (RF-60) | – | – |

Every comparison but H5's is in a setting unlike the study's (`report.md`).

## Findings

1. **Keep left does not harm where it fires.** In the bottleneck (realistic) it removes the one severe conflict on
   all 30 seeds, at about 0.2 s more delay and 0.07 fewer people a minute: a **trade-off**, which the promotion
   table counts as "does not harm" (only gridlock, more severe conflicts or more collisions harm). In the head-on
   pairs it removes the severe conflict on every seed; it is a trade-off at 1.3, 1.42 and 1.78 m/s and helps at
   1.15 m/s. No collision and no gridlock in any arm.
2. **Its cost is its speed.** The rule as translated sets 1.15 m/s while it is in force. Pairs walking faster slow
   down: 0.09 s more delay at 1.3 m/s, 0.30 s at 1.78 m/s, none at 1.15 m/s, where it helps. `[inferred]` The
   delay rises with how far the walkers' own speed is above 1.15 m/s, so the speed, not the sidestep, makes it a
   trade-off; RF-59's sidestep, which sets no speed, helps at every speed. Every walker under keep left slows by
   more than 0.1 m/s (H4, H5: the studies disagree, so this is reported, not judged).
3. **It passes at a human distance.** 0.80 m between centres, within H1 (0.76 to 1.1 m) and H2, in every pair and
   in the cane pairs. It is near H1's lower end; RF-59's sidestep passes at 0.91 m and Step 1's agents at about
   0.89 m.
4. **H3 agrees, but the start is about twice as far as people's.** Keep left starts turning 4.95, 4.82 and 5.49 m
   before the closest point at 1.15, 1.42 and 1.78 m/s; people start at 2.1, 2.4 and 2.7 m (Huber et al. 2014).
   H3 is judged fast against slow on each seed, and the fast start is further on all 30, so it agrees, unlike
   RF-59's sidestep (opposite, about 6.2 m at every speed). But it does not rise at every step (the 1.42 m/s
   start is nearer than the 1.15 m/s one). `[inferred]` The rule starts at 9.8 m between the two, about 4.9 m each
   from the closest point, whatever the speed; the further start at 1.78 m/s looks like plain ORCA's own earlier
   turning at speed (plain ORCA alone: 2.98 to 4.85 m), not the rule. So the agreement is in direction only; the
   report's caution, "a significant direction can be a small effect", applies.
5. **It always takes the left**, 30 of 30 pairs, as RF-62's agents mostly did (164 of 204). For Singapore no study
   gives the side, so the side is not judged (RF-63's grade rests on ACME 2026 for Singapore, a preprint, and on
   Japan by analogy).
6. **In pairs with one cane user it does nothing special.** It matched all 30 and passes at 0.80 m, but both step
   aside alike (the other's lateral share 0.50, 11 to 18, p 0.27), while Step 1's agents give the cane user more
   room (0.54, p < 0.01). The rule has no condition on a cane, so this is as expected.
7. **It never fires in a crowd.** Every flow in RF-33 and RF-38 is 4.0 m wide, above its 1.8 m limit, and the
   narrow passage's meeting is not read as a head-on by any rule. So whether keep left harms in a crowd, and
   whether it makes the two directions separate (C1), is **not tested**. RF-59's sidestep does both in the
   realistic flow (helps; C1 agrees, 40 of 50 runs).

## Under the promotion table adopted on 2026-10-31

(`docs/human-targets.md`, section 6: promote a rule that does not harm in a realistic scenario (RF-18), is
supported or partly supported (RF-14), and has no applicable target outside or opposite (RF-37).)

| Rule | Harm (RF-18) | Evidence (RF-14) | Targets outside or opposite (RF-37) | Cell |
| --- | --- | --- | --- | --- |
| `ext_head_on_4fbf705e5f` (keep left) | does not harm (trade-off in the bottleneck; not used in the flow and the passage) | Partly supported | none (H1, H2 within; H3 agrees; H6, H7 not comparable; H8 not shown; C1, C3 not tested) | **Promote**, with the limits below |
| `ext_head_on_47a47cc01b` (RF-59's sidestep, from RF-60, unchanged) | does not harm (helps) | Partly supported | **H3 opposite** | does not harm / otherwise: stays staged, labelled H3 |

- **Keep left is the first extracted rule to reach the table's "Promote" cell.** It has not been promoted: nothing
  has been added to or removed from `rule_db/`. Promoting is the user's decision, as in RF-14 and RF-60.
- **Reading C1 and C3 as not tested is my reading of the issue's task 1** `[design]`, not a rule of the table. The
  report prints plain ORCA's C1 (opposite) in keep left's column, because the arm equals plain ORCA in the flows.
  Read strictly as "opposite", keep left would fall in "stays staged, labelled C1", for a target its condition
  excludes. Which reading holds is the user's decision.
- **What "Promote" rests on is narrow.** Harm is tested in the bottleneck's 1.75 m approach only (the head-on pairs
  are a human-target design, not a realistic scenario). It has not met a crowd.

## Limits

- The rule was run as RF-64 translated it, with its 1.15 m/s speed. Without the speed it might help at every speed
  (finding 2; not tested).
- No scenario of RF-33's or RF-38's has a crowd in a passage at most 1.8 m wide, so keep left's harm in a crowd and
  C1 are untested (finding 7).
- H3 comes from a study in which only one walker avoided. Here both do. The start of turning is a property of the
  rule's 9.8 m trigger as much as of the walkers (finding 4).
- In rule-set evaluation a cane, a suitcase or a phone changes only what a rule reads. Everyone walks at the
  scenario's speed with a 0.25 m body.
- The side is a parameter by place, not a target, while Singapore's is unknown (`report.md`, "Sides").
