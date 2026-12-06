# rf60_round1_realistic: the rule set against plain ORCA

Machine-written by `negsim.ruleset_eval` (issue #74, RF-18). Method: `docs/rule-set-evaluation.md`. paired seeds per scenario: flow_realistic 30, bottleneck_realistic 30, passage_realistic 30, flow_stress 10, bottleneck_stress 10, passage_stress 10, baseline `orca_perturbed_v1`, sign test at p < 0.05, verdict rule 2 (`docs/rule-set-evaluation.md`, section 3).

## Rules

| Rule | From | Version |
| --- | --- | --- |
| `ext_head_on_47a47cc01b` | `runs/rf59_round1_head_on/rule_db_staging/extracted` | 2 |
| `ext_head_on_01d05eb8ef` | `runs/rf59_round1_head_on/rule_db_staging/extracted` | 2 |

**Left out (3):**

- `ext_head_on_19da31c867 (RF-59, the slower person slows)`: not a candidate; resolved no Step 1 session and made 4 to 9 times the baseline's collisions in crowd screening
- `ext_head_on_3b2cdb1393 (RF-59, the other gives room and follows)`: not a candidate; resolved no Step 1 session and made 6 to 8 times the baseline's collisions in crowd screening
- `ext_head_on_ad20449a9c (RF-59, both turn 30 degrees left)`: not a candidate; its action was added by the translator (the extracted rule says only that nobody stops)

## Verdicts

| Scenario | `sidestep_right` | `fragile_alone` | `both_runnable` |
| --- | --- | --- | --- |
| flow_realistic (realistic) | helps | harms | helps |
| bottleneck_realistic (realistic) | no change | no change | no change |
| passage_realistic (realistic) | not used | not used | not used |
| flow_stress (stress) | helps | helps | helps |
| bottleneck_stress (stress) | no change | no change | no change |
| passage_stress (stress) | not used | not used | not used |

| Rule | Arm | flow_realistic | bottleneck_realistic | passage_realistic | flow_stress | bottleneck_stress | passage_stress | Realistic | Stress | Of record (realistic) | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ext_head_on_47a47cc01b` | `sidestep_right` | helps | no change | not used | helps | no change | not used | helps | helps | **helps** | – |
| `ext_head_on_01d05eb8ef` | `fragile_alone` | harms | no change | not used | helps | no change | not used | harms | helps | **harms** | – |

A rule's verdict of record comes from its realistic scenarios; a stress scenario shows whether it works where it applies, and is never a verdict of record on its own (the user's decision of 2026-10-27, issue #112). `harms_where_common`: the rule harms in a stress scenario but not by its verdict of record, flagged for RF-14 (the user's decision of 2026-10-27).

## flow_realistic

`configs/scenarios/bidirectional_flow.yaml`. The two-way flow, 50 + 50, people at sourced shares, new people on every seed.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 100, age_65_and_over 20, mobility_aid_cane 3, load_large_suitcase 1, distraction_phone 9, assertiveness_holds_ground 50.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 808.433 | 267.967 | 75.836 | 6.036 | 0 of 30 | 0 | 32.512 | 0.483 / 0.517 |
| `sidestep_right` | 257 | 80.167 | 148.786 | 0.931 | 0 of 30 | 2482.2 | 93.793 | 0.3 / 0.7 |
| `fragile_alone` | 616.7 | 375.867 | 77.923 | 8.334 | 1 of 30 | 636.367 | 61.837 | 0.392 / 0.608 |
| `both_runnable` | 264.9 | 84.767 | 144.507 | 1.507 | 0 of 30 | 2469.2 | 88.58 | 0.297 / 0.703 |
| `reference_default` | 471.767 | 272.267 | 81.496 | 7.946 | 0 of 30 | 10108.8 | 109.775 | 0.695 / 0.305 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 30/0/0, p = 0; mean_delay_s 23/7/0, p = 0.00522; collided_pairs 24/6/0, p = 0.00143; collision_episodes 23/7/0, p = 0.00522.
- `fragile_alone`: **harms** (gridlocked on seed(s) [30919], where plain ORCA did not; more collision episodes than plain ORCA). severe_conflicts 29/1/0, p = 0; throughput_agents_per_min 16/14/0, p = 0.856; mean_delay_s 10/20/0, p = 0.0987; collided_pairs 10/20/0, p = 0.0987; collision_episodes 9/21/0, p = 0.0428.
- `both_runnable`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 30/0/0, p = 0; mean_delay_s 18/12/0, p = 0.362; collided_pairs 23/6/1, p = 0.00232; collision_episodes 22/8/0, p = 0.0161.
- Uncovered conflicts under `sidestep_right` (pairs, all seeds; most frequent first): overtaking T1: 4450, overtaking T3: 2829, overtaking T4: 1628, overtaking T2: 43.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 12794, not started because one was in force 136138.
- Uncovered conflicts under `fragile_alone` (pairs, all seeds; most frequent first): overtaking T2: 43447, head_on T2: 18573, head_on T3: 5112, head_on T1: 4978, overtaking T4: 4801, overtaking T3: 4613.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 8470, not started because one was in force 29712.
- Uncovered conflicts under `both_runnable` (pairs, all seeds; most frequent first): overtaking T1: 5272, overtaking T3: 2752, overtaking T4: 1744, overtaking T2: 301.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 12804, not started because one was in force 135348.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): overtaking T2: 763, none T2: 173, crossing T2: 132, crossing T3: 7, crossing T4: 2, crossing T1: 1.
  Rule conflicts: 17587 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

## bottleneck_realistic

`configs/scenarios/corridor_to_bottleneck.yaml`. Two people from opposite ends of a single-file segment, drawn from a realistic crowd.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, the first of a crowd of 100 at exact shares). Per seed, mean: n 2, age_65_and_over 0.367, mobility_aid_cane 0.133, load_large_suitcase 0.033, distraction_phone 0.167, assertiveness_holds_ground 1.033.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 6.667 | 2.035 | 0 of 30 | 0 | 0.777 | – |
| `sidestep_right` | 1 | 0 | 6.612 | 2.165 | 0 of 30 | 1 | 0.848 | – |
| `fragile_alone` | 1 | 0 | 6.645 | 2.085 | 0 of 30 | 0.267 | 0.712 | – |
| `both_runnable` | 1 | 0 | 6.601 | 2.186 | 0 of 30 | 1 | 0.672 | – |
| `reference_default` | 1 | 0 | 6.667 | 2.035 | 0 of 30 | 1.367 | 0.777 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `sidestep_right`: **no change** (no significant difference in severe conflicts; worse throughput_agents_per_min and mean_delay_s). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/12/18, p = 0.000488; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `fragile_alone`: **no change** (no significant difference in severe conflicts; worse throughput_agents_per_min and mean_delay_s). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/8/22, p = 0.00781; mean_delay_s 0/8/22, p = 0.00781; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `both_runnable`: **no change** (no significant difference in severe conflicts; worse throughput_agents_per_min and mean_delay_s). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/16/14, p = 3.1e-05; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- Uncovered conflicts under `fragile_alone` (pairs, all seeds; most frequent first): single_file_segment T3: 22.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 16, not started because one was in force 0.

## passage_realistic

`configs/scenarios/passage_meet_middle_v1.yaml`. Round 2's narrow passage (two people meet inside it), drawn from a realistic crowd.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, the first of a crowd of 100 at exact shares). Per seed, mean: n 2, age_65_and_over 0.367, mobility_aid_cane 0.133, load_large_suitcase 0.033, distraction_phone 0.167, assertiveness_holds_ground 1.033.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 0 | – | 30 of 30 | 0 | 2.116 | – |
| `sidestep_right` | 1 | 0 | 0 | – | 30 of 30 | 0 | 1.63 | – |
| `fragile_alone` | 1 | 0 | 0 | – | 30 of 30 | 0 | 1.447 | – |
| `both_runnable` | 1 | 0 | 0 | – | 30 of 30 | 0 | 1.446 | – |
| `reference_default` | 1 | 0 | 0 | – | 30 of 30 | 0 | 1.657 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `sidestep_right`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/0, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `fragile_alone`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/0, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `both_runnable`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/0, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- Uncovered conflicts under `sidestep_right` (pairs, all seeds; most frequent first): single_file_segment T4: 21, single_file_segment T3: 9.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `fragile_alone` (pairs, all seeds; most frequent first): single_file_segment T4: 21, single_file_segment T3: 9.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `both_runnable` (pairs, all seeds; most frequent first): single_file_segment T4: 21, single_file_segment T3: 9.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): single_file_segment T4: 21, single_file_segment T3: 9.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

## flow_stress

`configs/scenarios/bidirectional_flow.yaml`. RF-18's flow, its people (48 of 100 with a cane, a suitcase, a phone).

People: `configs/populations/stress_all_factors_v1.yaml` (stress, cycle). Per seed, mean: n 100, age_65_and_over 50, mobility_aid_cane 48, load_large_suitcase 48, distraction_phone 48, assertiveness_holds_ground 36.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 804.4 | 203.7 | 77.411 | 4.143 | 0 of 10 | 0 | 34.079 | 0.492 / 0.508 |
| `sidestep_right` | 257 | 85.1 | 148.341 | 0.95 | 0 of 10 | 2479.4 | 97.018 | 0.299 / 0.701 |
| `fragile_alone` | 279.6 | 111.6 | 106.996 | 2.307 | 0 of 10 | 2410.5 | 71.371 | 0.302 / 0.698 |
| `both_runnable` | 267.9 | 84.1 | 145.673 | 1.688 | 0 of 10 | 2461 | 98.589 | 0.302 / 0.698 |
| `reference_default` | 439.3 | 191.2 | 78.295 | 5.18 | 0 of 10 | 8827.5 | 107.625 | 0.694 / 0.306 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 10/0/0, p = 0.00195; mean_delay_s 8/2/0, p = 0.109; collided_pairs 7/3/0, p = 0.344; collision_episodes 7/3/0, p = 0.344.
- `fragile_alone`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 9/1/0, p = 0.0215; mean_delay_s 4/6/0, p = 0.754; collided_pairs 7/3/0, p = 0.344; collision_episodes 5/5/0, p = 1.
- `both_runnable`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 10/0/0, p = 0.00195; mean_delay_s 4/6/0, p = 0.754; collided_pairs 8/2/0, p = 0.109; collision_episodes 8/2/0, p = 0.109.
- Uncovered conflicts under `sidestep_right` (pairs, all seeds; most frequent first): overtaking T1: 1469, overtaking T3: 947, overtaking T4: 602.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 4276, not started because one was in force 45312.
- Uncovered conflicts under `fragile_alone` (pairs, all seeds; most frequent first): overtaking T1: 1870, overtaking T3: 1067, overtaking T2: 842, overtaking T4: 668, head_on T1: 109, head_on T3: 33.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 4378, not started because one was in force 43832.
- Uncovered conflicts under `both_runnable` (pairs, all seeds; most frequent first): overtaking T1: 1852, overtaking T3: 875, overtaking T4: 559, overtaking T2: 79.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 4216, not started because one was in force 45004.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): overtaking T2: 344, crossing T2: 41, none T2: 29, crossing T3: 1.
  Rule conflicts: 3804 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

## bottleneck_stress

`configs/scenarios/corridor_to_bottleneck.yaml`. RF-18's bottleneck, its people.

People: `configs/populations/stress_all_factors_v1.yaml` (stress, cycle). Per seed, mean: n 2, age_65_and_over 1, mobility_aid_cane 0.8, load_large_suitcase 0.5, distraction_phone 0, assertiveness_holds_ground 0.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 6.667 | 2.035 | 0 of 10 | 0 | 0.664 | – |
| `sidestep_right` | 1 | 0 | 6.586 | 2.21 | 0 of 10 | 1 | 0.757 | – |
| `fragile_alone` | 1 | 0 | 6.592 | 2.195 | 0 of 10 | 0.7 | 0.73 | – |
| `both_runnable` | 1 | 0 | 6.573 | 2.235 | 0 of 10 | 1 | 0.654 | – |
| `reference_default` | 1 | 0 | 6.667 | 2.035 | 0 of 10 | 1.5 | 0.697 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `sidestep_right`: **no change** (no significant difference in severe conflicts; worse mean_delay_s). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/5/5, p = 0.0625; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `fragile_alone`: **no change** (no significant difference in severe conflicts; worse throughput_agents_per_min and mean_delay_s). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/7/3, p = 0.0156; mean_delay_s 0/7/3, p = 0.0156; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `both_runnable`: **no change** (no significant difference in severe conflicts; worse throughput_agents_per_min and mean_delay_s). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/9/1, p = 0.00391; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- Uncovered conflicts under `fragile_alone` (pairs, all seeds; most frequent first): single_file_segment T3: 3.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 14, not started because one was in force 0.

## passage_stress

`configs/scenarios/passage_meet_middle_v1.yaml`. RF-18's passage, its people.

People: `configs/populations/stress_all_factors_v1.yaml` (stress, cycle). Per seed, mean: n 2, age_65_and_over 1, mobility_aid_cane 0.8, load_large_suitcase 0.5, distraction_phone 0, assertiveness_holds_ground 0.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 0 | – | 10 of 10 | 0 | 1.933 | – |
| `sidestep_right` | 1 | 0 | 0 | – | 10 of 10 | 0 | 1.706 | – |
| `fragile_alone` | 1 | 0 | 0 | – | 10 of 10 | 0 | 1.681 | – |
| `both_runnable` | 1 | 0 | 0 | – | 10 of 10 | 0 | 1.685 | – |
| `reference_default` | 1 | 0 | 0 | – | 10 of 10 | 0 | 1.897 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `sidestep_right`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/0/10, p = 1; mean_delay_s 0/0/0, p = 1; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `fragile_alone`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/0/10, p = 1; mean_delay_s 0/0/0, p = 1; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `both_runnable`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/0/10, p = 1; mean_delay_s 0/0/0, p = 1; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- Uncovered conflicts under `sidestep_right` (pairs, all seeds; most frequent first): single_file_segment T4: 9, single_file_segment T3: 1.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `fragile_alone` (pairs, all seeds; most frequent first): single_file_segment T4: 9, single_file_segment T3: 1.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `both_runnable` (pairs, all seeds; most frequent first): single_file_segment T4: 9, single_file_segment T3: 1.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): single_file_segment T4: 9, single_file_segment T3: 1.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

Copied into the run's own staging database: 5 rule file(s), byte for byte (`rule_db_staging/MANIFEST.json`).
