# rules_rounds_1_2_small_crowds: the rule set against plain ORCA

Machine-written by `negsim.ruleset_eval` (issue #74, RF-18). Method: `docs/rule-set-evaluation.md`. paired seeds per scenario: corridor_3_3 30, passage_3_3 30, baseline `orca_perturbed_v1`, sign test at p < 0.05, verdict rule 2 (`docs/rule-set-evaluation.md`, section 3).

## Rules

| Rule | From | Version |
| --- | --- | --- |
| `ext_head_on_4fbf705e5f` | `runs/rf64_round1_head_on_thinking/rule_db_staging/extracted` | 2 |
| `ext_head_on_47a47cc01b` | `runs/rf59_round1_head_on/rule_db_staging/extracted` | 2 |
| `ext_single_file_segment_645ea73d35` | `runs/rf20_round2_passage_translation/rule_db_staging/extracted` | 2 |
| `ext_single_file_segment_00c3ff905c` | `runs/rf20_round2_passage_translation/rule_db_staging/extracted` | 2 |

**Left out (4):**

- `ext_single_file_segment_9bbc4b7bd9 (RF-20, no stop on the first plan)`: its sidestep was lost in translation (speed only); it resolved none of its own sessions in the identity check
- `ext_single_file_segment_a47cdbdbf9 (RF-20, no signal in the silent condition)`: not expressible in rule format 4 (communication); only restates the silent condition
- `hand_head_on_keep_left_no_speed (RF-67, keep left without its speed)`: hand-made in RF-67 to test the speed; not an extracted rule of either round
- `ext_head_on_ae7801a1cf, ext_head_on_b0351cd81f (RF-64), ext_head_on_01d05eb8ef (RF-59)`: left out of round 1's rerun (RF-67) for the reasons given there

## Verdicts

| Scenario | `keep_left` | `sidestep_right` | `r2_clearance` | `r2_keep_right` | `round_2` | `rounds_1_2` |
| --- | --- | --- | --- | --- | --- | --- |
| corridor_3_3 (realistic) | trade-off | trade-off | not used | not used | not used | trade-off |
| passage_3_3 (realistic) | harms | harms | harms | helps | harms | harms |

| Rule | Arm | corridor_3_3 | passage_3_3 | Realistic | Of record (realistic) | Flag |
| --- | --- | --- | --- | --- | --- | --- |
| `ext_head_on_4fbf705e5f` | `keep_left` | trade-off | harms | harms | **harms** | – |
| `ext_head_on_47a47cc01b` | `sidestep_right` | trade-off | harms | harms | **harms** | – |
| `ext_single_file_segment_645ea73d35` | `r2_clearance` | not used | harms | harms | **harms** | – |
| `ext_single_file_segment_00c3ff905c` | `r2_keep_right` | not used | helps | helps | **helps** | – |

A rule's verdict of record comes from its realistic scenarios; a stress scenario shows whether it works where it applies, and is never a verdict of record on its own (the user's decision of 2026-10-27, issue #112). `harms_where_common`: the rule harms in a stress scenario but not by its verdict of record, flagged for RF-14 (the user's decision of 2026-10-27).

## corridor_3_3

`configs/scenarios/bidirectional_flow.yaml`. Round 1's corridor (1.75 m wide, Moussaid et al. 2009's) met by 3 people from each end, people at sourced shares.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 6, age_65_and_over 0, mobility_aid_cane 0, load_large_suitcase 0, distraction_phone 1, assertiveness_holds_ground 3.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 9 | 0 | 9.354 | -0.014 | 0 of 30 | 0 | 1.001 | 0.511 / 0.489 |
| `keep_left` | 2.533 | 0 | 9.33 | 0.085 | 0 of 30 | 9 | 1.277 | 1 / 0 |
| `sidestep_right` | 1.133 | 0 | 9.345 | 0.029 | 0 of 30 | 9 | 1.25 | 0 / 1 |
| `r2_clearance` | 9 | 0 | 9.354 | -0.014 | 0 of 30 | 0 | 1.203 | 0.511 / 0.489 |
| `r2_keep_right` | 9 | 0 | 9.354 | -0.014 | 0 of 30 | 0 | 1.179 | 0.511 / 0.489 |
| `round_2` | 9 | 0 | 9.354 | -0.014 | 0 of 30 | 0 | 1.192 | 0.511 / 0.489 |
| `rounds_1_2` | 2.533 | 0 | 9.33 | 0.085 | 0 of 30 | 9 | 1.222 | 1 / 0 |
| `reference_default` | 9.1 | 0 | 9.361 | -0.025 | 0 of 30 | 9.867 | 1.651 | 0.878 / 0.122 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 1/29/0, p = 0; mean_delay_s 1/29/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `sidestep_right`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 1/26/3, p = 0; mean_delay_s 1/29/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `r2_clearance`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `r2_keep_right`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `round_2`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `rounds_1_2`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 1/29/0, p = 0; mean_delay_s 1/29/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- Uncovered conflicts under `r2_clearance` (pairs, all seeds; most frequent first): head_on T3: 270, overtaking T1: 2.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `r2_keep_right` (pairs, all seeds; most frequent first): head_on T3: 270, overtaking T1: 2.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `round_2` (pairs, all seeds; most frequent first): head_on T3: 270, overtaking T1: 2.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

## passage_3_3

`configs/scenarios/passage_crowd_v1.yaml`. Round 2's passage (0.8 m wide, 4 m long, placeholders) met by 3 people from each end, people at sourced shares.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 6, age_65_and_over 0, mobility_aid_cane 0, load_large_suitcase 0, distraction_phone 1, assertiveness_holds_ground 3.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 9.533 | 0 | 9.552 | 11.983 | 0 of 30 | 0 | 1.116 | – |
| `keep_left` | 6.8 | 0 | 9.092 | 11.569 | 2 of 30 | 8.433 | 1.39 | – |
| `sidestep_right` | 4.667 | 0.067 | 9.664 | 10.347 | 1 of 30 | 11.5 | 1.315 | – |
| `r2_clearance` | 7.5 | 0.533 | 8.335 | 14.429 | 1 of 30 | 5.733 | 2.362 | – |
| `r2_keep_right` | 5.2 | 0 | 11.193 | 7.159 | 0 of 30 | 15 | 1.811 | – |
| `round_2` | 5.167 | 0.367 | 7.587 | 9.139 | 7 of 30 | 17.933 | 1.7 | – |
| `rounds_1_2` | 5.633 | 0.167 | 7.837 | 8.396 | 8 of 30 | 18.5 | 1.709 | – |
| `reference_default` | 9.2 | 0 | 11.733 | 6.432 | 0 of 30 | 15.067 | 1.448 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **harms** (gridlocked on seed(s) [30919, 30924], where plain ORCA did not). severe_conflicts 27/2/1, p = 2e-06; throughput_agents_per_min 13/17/0, p = 0.585; mean_delay_s 10/20/0, p = 0.0987; collided_pairs 0/2/28, p = 0.5; collision_episodes 0/0/30, p = 1.
- `sidestep_right`: **harms** (gridlocked on seed(s) [30901], where plain ORCA did not). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 17/12/1, p = 0.458; mean_delay_s 18/12/0, p = 0.362; collided_pairs 0/3/27, p = 0.25; collision_episodes 0/2/28, p = 0.5.
- `r2_clearance`: **harms** (gridlocked on seed(s) [30909], where plain ORCA did not; more collided pairs and collision episodes than plain ORCA). severe_conflicts 29/1/0, p = 0; throughput_agents_per_min 11/19/0, p = 0.2; mean_delay_s 11/19/0, p = 0.2; collided_pairs 0/11/19, p = 0.000977; collision_episodes 0/10/20, p = 0.00195.
- `r2_keep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 19/11/0, p = 0.2; mean_delay_s 19/11/0, p = 0.2; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `round_2`: **harms** (gridlocked on seed(s) [30901, 30902, 30905, 30907, 30911, 30917, 30927], where plain ORCA did not; more collided pairs and collision episodes than plain ORCA). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 9/21/0, p = 0.0428; mean_delay_s 18/12/0, p = 0.362; collided_pairs 0/14/16, p = 0.000122; collision_episodes 0/9/21, p = 0.00391.
- `rounds_1_2`: **harms** (gridlocked on seed(s) [30901, 30904, 30905, 30907, 30915, 30916, 30917, 30927], where plain ORCA did not; more collided pairs than plain ORCA). severe_conflicts 29/0/1, p = 0; throughput_agents_per_min 10/20/0, p = 0.0987; mean_delay_s 19/11/0, p = 0.2; collided_pairs 0/13/17, p = 0.000244; collision_episodes 0/5/25, p = 0.0625.
- Uncovered conflicts under `keep_left` (pairs, all seeds; most frequent first): single_file_segment T2: 142, single_file_segment T3: 49, single_file_segment T4: 7, overtaking T4: 4, crossing T4: 3, crossing T3: 1.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 355, not started because one was in force 151.
- Uncovered conflicts under `sidestep_right` (pairs, all seeds; most frequent first): single_file_segment T2: 99, single_file_segment T3: 39.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 419, not started because one was in force 271.
- Uncovered conflicts under `r2_clearance` (pairs, all seeds; most frequent first): single_file_segment T3: 175, single_file_segment T2: 95, single_file_segment T4: 22, head_on T3: 11.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 149, not started because one was in force 23.
- Uncovered conflicts under `round_2` (pairs, all seeds; most frequent first): single_file_segment T4: 17, crossing T4: 1.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 332, not started because one was in force 574.
- Uncovered conflicts under `rounds_1_2` (pairs, all seeds; most frequent first): single_file_segment T4: 5, crossing T4: 2.
  Rule conflicts: 24 pairs matched by several rules, 0 ambiguous matches, 182 cross-pair conflicts; plans started 334, not started because one was in force 602.

Copied into the run's own staging database: 10 rule file(s), byte for byte (`rule_db_staging/MANIFEST.json`).
