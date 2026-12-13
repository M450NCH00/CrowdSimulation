# rf20_rounds_1_2: the rule set against plain ORCA

Machine-written by `negsim.ruleset_eval` (issue #74, RF-18). Method: `docs/rule-set-evaluation.md`. paired seeds per scenario: narrow_flow_10 30, narrow_flow_20 30, bottleneck_realistic 30, narrow_flow_20_stress 10, bottleneck_stress 10, passage_crowd_realistic 30, passage_crowd_stress 10, baseline `orca_perturbed_v1`, sign test at p < 0.05, verdict rule 2 (`docs/rule-set-evaluation.md`, section 3).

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
| narrow_flow_10 (realistic) | harms | no change | not used | not used | not used | harms |
| narrow_flow_20 (realistic) | trade-off | trade-off | not used | not used | not used | trade-off |
| bottleneck_realistic (realistic) | trade-off | no change | trade-off | no change | trade-off | trade-off |
| narrow_flow_20_stress (stress) | trade-off | trade-off | not used | not used | not used | trade-off |
| bottleneck_stress (stress) | trade-off | no change | no change | no change | no change | no change |
| passage_crowd_realistic (realistic) | harms | harms | harms | harms | harms | harms |
| passage_crowd_stress (stress) | harms | harms | harms | harms | harms | harms |

| Rule | Arm | narrow_flow_10 | narrow_flow_20 | bottleneck_realistic | narrow_flow_20_stress | bottleneck_stress | passage_crowd_realistic | passage_crowd_stress | Realistic | Stress | Of record (realistic) | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ext_head_on_4fbf705e5f` | `keep_left` | harms | trade-off | trade-off | trade-off | trade-off | harms | harms | harms | harms | **harms** | – |
| `ext_head_on_47a47cc01b` | `sidestep_right` | no change | trade-off | no change | trade-off | no change | harms | harms | harms | harms | **harms** | – |
| `ext_single_file_segment_645ea73d35` | `r2_clearance` | not used | not used | trade-off | not used | no change | harms | harms | harms | harms | **harms** | – |
| `ext_single_file_segment_00c3ff905c` | `r2_keep_right` | not used | not used | no change | not used | no change | harms | harms | harms | harms | **harms** | – |

A rule's verdict of record comes from its realistic scenarios; a stress scenario shows whether it works where it applies, and is never a verdict of record on its own (the user's decision of 2026-10-27, issue #112). `harms_where_common`: the rule harms in a stress scenario but not by its verdict of record, flagged for RF-14 (the user's decision of 2026-10-27).

## narrow_flow_10

`configs/scenarios/bidirectional_flow.yaml`. The two-way flow at 1.75 m wide (Moussaid et al. 2009's corridor), 10 + 10, people at sourced shares.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 20, age_65_and_over 4, mobility_aid_cane 0, load_large_suitcase 0, distraction_phone 2, assertiveness_holds_ground 10.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 61.067 | 0.133 | 30.973 | 0.042 | 0 of 30 | 0 | 4.395 | 0.492 / 0.508 |
| `keep_left` | 72.933 | 0 | 31.056 | 0.105 | 0 of 30 | 100 | 6.48 | 1 / 0 |
| `sidestep_right` | 61.4 | 0 | 31.126 | 0.037 | 0 of 30 | 100 | 6.193 | 0 / 1 |
| `r2_clearance` | 61.067 | 0.133 | 30.973 | 0.042 | 0 of 30 | 0 | 6.163 | 0.492 / 0.508 |
| `r2_keep_right` | 61.067 | 0.133 | 30.973 | 0.042 | 0 of 30 | 0 | 6.227 | 0.492 / 0.508 |
| `round_2` | 61.067 | 0.133 | 30.973 | 0.042 | 0 of 30 | 0 | 6.118 | 0.492 / 0.508 |
| `rounds_1_2` | 72.933 | 0 | 31.056 | 0.105 | 0 of 30 | 100 | 6.278 | 1 / 0 |
| `reference_default` | 69.633 | 1.3 | 30.06 | 0.454 | 0 of 30 | 153.967 | 12.349 | 0.907 / 0.093 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **harms** (more severe conflicts than plain ORCA). severe_conflicts 4/26/0, p = 5.9e-05; throughput_agents_per_min 1/29/0, p = 0; mean_delay_s 1/29/0, p = 0; collided_pairs 1/0/29, p = 1; collision_episodes 1/0/29, p = 1.
- `sidestep_right`: **no change** (no significant difference in severe conflicts; worse throughput_agents_per_min and mean_delay_s). severe_conflicts 15/14/1, p = 1; throughput_agents_per_min 1/28/1, p = 0; mean_delay_s 1/29/0, p = 0; collided_pairs 1/0/29, p = 1; collision_episodes 1/0/29, p = 1.
- `r2_clearance`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `r2_keep_right`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `round_2`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `rounds_1_2`: **harms** (more severe conflicts than plain ORCA). severe_conflicts 4/26/0, p = 5.9e-05; throughput_agents_per_min 1/29/0, p = 0; mean_delay_s 1/29/0, p = 0; collided_pairs 1/0/29, p = 1; collision_episodes 1/0/29, p = 1.
- Uncovered conflicts under `r2_clearance` (pairs, all seeds; most frequent first): head_on T3: 1820, head_on T1: 1170, overtaking T1: 13, overtaking T3: 9, overtaking T4: 3.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `r2_keep_right` (pairs, all seeds; most frequent first): head_on T3: 1820, head_on T1: 1170, overtaking T1: 13, overtaking T3: 9, overtaking T4: 3.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `round_2` (pairs, all seeds; most frequent first): head_on T3: 1820, head_on T1: 1170, overtaking T1: 13, overtaking T3: 9, overtaking T4: 3.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): overtaking T2: 4.
  Rule conflicts: 97 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

## narrow_flow_20

`configs/scenarios/bidirectional_flow.yaml`. The two-way flow at 1.75 m wide, 20 + 20, people at sourced shares.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 40, age_65_and_over 6, mobility_aid_cane 1, load_large_suitcase 0, distraction_phone 4, assertiveness_holds_ground 20.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 246.133 | 0 | 62.473 | 0.072 | 0 of 30 | 0 | 11.55 | 0.434 / 0.566 |
| `keep_left` | 24.567 | 0 | 60.469 | 1.044 | 0 of 30 | 400 | 16.713 | 1 / 0 |
| `sidestep_right` | 7.467 | 0 | 61.136 | 0.752 | 0 of 30 | 400 | 17.116 | 0 / 1 |
| `r2_clearance` | 246.133 | 0 | 62.473 | 0.072 | 0 of 30 | 0 | 16.279 | 0.434 / 0.566 |
| `r2_keep_right` | 246.133 | 0 | 62.473 | 0.072 | 0 of 30 | 0 | 16.185 | 0.434 / 0.566 |
| `round_2` | 246.133 | 0 | 62.473 | 0.072 | 0 of 30 | 0 | 16.755 | 0.434 / 0.566 |
| `rounds_1_2` | 24.567 | 0 | 60.469 | 1.044 | 0 of 30 | 400 | 17.261 | 1 / 0 |
| `reference_default` | 265.433 | 0.667 | 60.218 | 0.264 | 0 of 30 | 561.533 | 37.797 | 0.947 / 0.053 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `sidestep_right`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `r2_clearance`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `r2_keep_right`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `round_2`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `rounds_1_2`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- Uncovered conflicts under `keep_left` (pairs, all seeds; most frequent first): overtaking T3: 64, overtaking T1: 29.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 2400, not started because one was in force 21600.
- Uncovered conflicts under `r2_clearance` (pairs, all seeds; most frequent first): head_on T3: 7384, head_on T1: 4616.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `r2_keep_right` (pairs, all seeds; most frequent first): head_on T3: 7384, head_on T1: 4616.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `round_2` (pairs, all seeds; most frequent first): head_on T3: 7384, head_on T1: 4616.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `rounds_1_2` (pairs, all seeds; most frequent first): overtaking T3: 64, overtaking T1: 29.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 2400, not started because one was in force 21600.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): overtaking T2: 10.
  Rule conflicts: 30 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

## bottleneck_realistic

`configs/scenarios/corridor_to_bottleneck.yaml`. Two people from opposite ends of a single-file segment, drawn from a realistic crowd (as RF-66's).

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, the first of a crowd of 100 at exact shares). Per seed, mean: n 2, age_65_and_over 0.367, mobility_aid_cane 0.133, load_large_suitcase 0.033, distraction_phone 0.167, assertiveness_holds_ground 1.033.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 6.667 | 2.035 | 0 of 30 | 0 | 0.662 | – |
| `keep_left` | 0 | 0 | 6.593 | 2.235 | 0 of 30 | 1 | 0.725 | – |
| `sidestep_right` | 1 | 0 | 6.612 | 2.165 | 0 of 30 | 1 | 0.748 | – |
| `r2_clearance` | 0.667 | 0 | 6.077 | 3.118 | 0 of 30 | 0.333 | 0.661 | – |
| `r2_keep_right` | 1 | 0 | 6.557 | 2.335 | 0 of 30 | 1 | 0.709 | – |
| `round_2` | 0.667 | 0 | 6.004 | 3.318 | 0 of 30 | 1 | 0.519 | – |
| `rounds_1_2` | 0.667 | 0 | 6.004 | 3.318 | 0 of 30 | 1 | 0.461 | – |
| `reference_default` | 1 | 0 | 6.667 | 2.035 | 0 of 30 | 1.367 | 0.652 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `sidestep_right`: **no change** (no significant difference in severe conflicts; worse throughput_agents_per_min and mean_delay_s). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/12/18, p = 0.000488; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `r2_clearance`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 10/0/20, p = 0.00195; throughput_agents_per_min 0/10/20, p = 0.00195; mean_delay_s 0/10/20, p = 0.00195; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `r2_keep_right`: **no change** (no significant difference in severe conflicts; worse throughput_agents_per_min and mean_delay_s). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `round_2`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 10/0/20, p = 0.00195; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `rounds_1_2`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 10/0/20, p = 0.00195; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- Uncovered conflicts under `r2_clearance` (pairs, all seeds; most frequent first): single_file_segment T3: 20.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 10, not started because one was in force 0.

## narrow_flow_20_stress

`configs/scenarios/bidirectional_flow.yaml`. The narrow flow, 20 + 20, RF-18's stress people (many with a cane, a suitcase, a phone).

People: `configs/populations/stress_all_factors_v1.yaml` (stress, cycle). Per seed, mean: n 40, age_65_and_over 20, mobility_aid_cane 20, load_large_suitcase 16, distraction_phone 16, assertiveness_holds_ground 8.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 251.2 | 0 | 62.435 | 0.075 | 0 of 10 | 0 | 10.216 | 0.3 / 0.7 |
| `keep_left` | 23.8 | 0 | 60.453 | 1.033 | 0 of 10 | 400 | 13.223 | 1 / 0 |
| `sidestep_right` | 7.7 | 0 | 61.1 | 0.751 | 0 of 10 | 400 | 14.82 | 0 / 1 |
| `r2_clearance` | 251.2 | 0 | 62.435 | 0.075 | 0 of 10 | 0 | 13.41 | 0.3 / 0.7 |
| `r2_keep_right` | 251.2 | 0 | 62.435 | 0.075 | 0 of 10 | 0 | 12.898 | 0.3 / 0.7 |
| `round_2` | 251.2 | 0 | 62.435 | 0.075 | 0 of 10 | 0 | 13.892 | 0.3 / 0.7 |
| `rounds_1_2` | 23.8 | 0 | 60.453 | 1.033 | 0 of 10 | 400 | 13.822 | 1 / 0 |
| `reference_default` | 250.3 | 0 | 62.451 | 0.067 | 0 of 10 | 518.6 | 32.094 | 0.993 / 0.008 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 0/10/0, p = 0.00195; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `sidestep_right`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 0/10/0, p = 0.00195; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `r2_clearance`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/0/10, p = 1; mean_delay_s 0/0/10, p = 1; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `r2_keep_right`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/0/10, p = 1; mean_delay_s 0/0/10, p = 1; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `round_2`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/0/10, p = 1; mean_delay_s 0/0/10, p = 1; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `rounds_1_2`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 0/10/0, p = 0.00195; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- Uncovered conflicts under `keep_left` (pairs, all seeds; most frequent first): overtaking T3: 18, overtaking T1: 9.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 800, not started because one was in force 7200.
- Uncovered conflicts under `r2_clearance` (pairs, all seeds; most frequent first): head_on T3: 2512, head_on T1: 1488.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `r2_keep_right` (pairs, all seeds; most frequent first): head_on T3: 2512, head_on T1: 1488.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `round_2` (pairs, all seeds; most frequent first): head_on T3: 2512, head_on T1: 1488.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `rounds_1_2` (pairs, all seeds; most frequent first): overtaking T3: 18, overtaking T1: 9.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 800, not started because one was in force 7200.

## bottleneck_stress

`configs/scenarios/corridor_to_bottleneck.yaml`. RF-18's bottleneck, its people (as RF-66's).

People: `configs/populations/stress_all_factors_v1.yaml` (stress, cycle). Per seed, mean: n 2, age_65_and_over 1, mobility_aid_cane 0.8, load_large_suitcase 0.5, distraction_phone 0, assertiveness_holds_ground 0.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 6.667 | 2.035 | 0 of 10 | 0 | 0.592 | – |
| `keep_left` | 0 | 0 | 6.593 | 2.235 | 0 of 10 | 1 | 0.699 | – |
| `sidestep_right` | 1 | 0 | 6.586 | 2.21 | 0 of 10 | 1 | 0.709 | – |
| `r2_clearance` | 0.7 | 0 | 6.136 | 3.01 | 0 of 10 | 0.3 | 0.721 | – |
| `r2_keep_right` | 1 | 0 | 6.557 | 2.335 | 0 of 10 | 1 | 0.795 | – |
| `round_2` | 0.7 | 0 | 6.06 | 3.22 | 0 of 10 | 1 | 0.585 | – |
| `rounds_1_2` | 0.7 | 0 | 6.06 | 3.22 | 0 of 10 | 1 | 0.5 | – |
| `reference_default` | 1 | 0 | 6.667 | 2.035 | 0 of 10 | 1.5 | 0.706 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 0/10/0, p = 0.00195; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `sidestep_right`: **no change** (no significant difference in severe conflicts; worse mean_delay_s). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/5/5, p = 0.0625; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `r2_clearance`: **no change** (no significant difference in severe conflicts). severe_conflicts 3/0/7, p = 0.25; throughput_agents_per_min 0/3/7, p = 0.25; mean_delay_s 0/3/7, p = 0.25; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `r2_keep_right`: **no change** (no significant difference in severe conflicts; worse throughput_agents_per_min and mean_delay_s). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/10/0, p = 0.00195; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `round_2`: **no change** (no significant difference in severe conflicts; worse throughput_agents_per_min and mean_delay_s). severe_conflicts 3/0/7, p = 0.25; throughput_agents_per_min 0/10/0, p = 0.00195; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `rounds_1_2`: **no change** (no significant difference in severe conflicts; worse throughput_agents_per_min and mean_delay_s). severe_conflicts 3/0/7, p = 0.25; throughput_agents_per_min 0/10/0, p = 0.00195; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- Uncovered conflicts under `r2_clearance` (pairs, all seeds; most frequent first): single_file_segment T3: 7.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 3, not started because one was in force 0.

## passage_crowd_realistic

`configs/scenarios/passage_crowd_v1.yaml`. [issue #76] Round 2's passage (0.8 m wide, 4 m long) met by 10 people from each end, people at sourced shares.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 20, age_65_and_over 4, mobility_aid_cane 0, load_large_suitcase 0, distraction_phone 2, assertiveness_holds_ground 10.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 117.867 | 64.333 | 5.341 | 53.254 | 14 of 30 | 0 | 4.07 | – |
| `keep_left` | 113.9 | 134.6 | 3.375 | 37.606 | 30 of 30 | 363.4 | 6.4 | – |
| `sidestep_right` | 96.533 | 164.333 | 3.732 | 31.102 | 30 of 30 | 431.3 | 5.508 | – |
| `r2_clearance` | 125.033 | 122.333 | 3.155 | 54.095 | 23 of 30 | 235 | 13.653 | – |
| `r2_keep_right` | 100.5 | 101.667 | 3.919 | 27.788 | 30 of 30 | 424.1 | 9.634 | – |
| `round_2` | 113.067 | 116.5 | 2.736 | 31.414 | 30 of 30 | 560.5 | 10.479 | – |
| `rounds_1_2` | 117.9 | 204.633 | 2.163 | 44.582 | 30 of 30 | 936.2 | 10.367 | – |
| `reference_default` | 116.4 | 74.367 | 3.856 | 12.993 | 29 of 30 | 190.6 | 5.353 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **harms** (gridlocked on seed(s) [30902, 30903, 30905, 30906, 30907, 30908, 30909, 30910, 30912, 30915, 30917, 30920, 30922, 30925, 30929, 30930], where plain ORCA did not; more collision episodes than plain ORCA). severe_conflicts 17/12/1, p = 0.458; throughput_agents_per_min 8/22/0, p = 0.0161; mean_delay_s 20/10/0, p = 0.0987; collided_pairs 10/20/0, p = 0.0987; collision_episodes 3/27/0, p = 8e-06.
- `sidestep_right`: **harms** (gridlocked on seed(s) [30902, 30903, 30905, 30906, 30907, 30908, 30909, 30910, 30912, 30915, 30917, 30920, 30922, 30925, 30929, 30930], where plain ORCA did not; more collided pairs and collision episodes than plain ORCA). severe_conflicts 24/5/1, p = 0.000546; throughput_agents_per_min 7/23/0, p = 0.00522; mean_delay_s 20/10/0, p = 0.0987; collided_pairs 7/23/0, p = 0.00522; collision_episodes 3/27/0, p = 8e-06.
- `r2_clearance`: **harms** (gridlocked on seed(s) [30902, 30905, 30906, 30907, 30908, 30909, 30910, 30915, 30917, 30920, 30922, 30929, 30930], where plain ORCA did not; more collided pairs and collision episodes than plain ORCA). severe_conflicts 13/17/0, p = 0.585; throughput_agents_per_min 7/23/0, p = 0.00522; mean_delay_s 15/15/0, p = 1; collided_pairs 8/20/2, p = 0.0357; collision_episodes 4/26/0, p = 5.9e-05.
- `r2_keep_right`: **harms** (gridlocked on seed(s) [30902, 30903, 30905, 30906, 30907, 30908, 30909, 30910, 30912, 30915, 30917, 30920, 30922, 30925, 30929, 30930], where plain ORCA did not; more collided pairs and collision episodes than plain ORCA). severe_conflicts 22/7/1, p = 0.00813; throughput_agents_per_min 10/20/0, p = 0.0987; mean_delay_s 20/10/0, p = 0.0987; collided_pairs 7/23/0, p = 0.00522; collision_episodes 5/25/0, p = 0.000325.
- `round_2`: **harms** (gridlocked on seed(s) [30902, 30903, 30905, 30906, 30907, 30908, 30909, 30910, 30912, 30915, 30917, 30920, 30922, 30925, 30929, 30930], where plain ORCA did not; more collided pairs and collision episodes than plain ORCA). severe_conflicts 14/16/0, p = 0.856; throughput_agents_per_min 8/22/0, p = 0.0161; mean_delay_s 21/9/0, p = 0.0428; collided_pairs 7/23/0, p = 0.00522; collision_episodes 4/26/0, p = 5.9e-05.
- `rounds_1_2`: **harms** (gridlocked on seed(s) [30902, 30903, 30905, 30906, 30907, 30908, 30909, 30910, 30912, 30915, 30917, 30920, 30922, 30925, 30929, 30930], where plain ORCA did not; more collided pairs and collision episodes than plain ORCA). severe_conflicts 15/14/1, p = 1; throughput_agents_per_min 3/27/0, p = 8e-06; mean_delay_s 15/15/0, p = 1; collided_pairs 7/23/0, p = 0.00522; collision_episodes 1/29/0, p = 0.
- Uncovered conflicts under `keep_left` (pairs, all seeds; most frequent first): single_file_segment T2: 554, single_file_segment T4: 460, single_file_segment T3: 259, overtaking T2: 154, overtaking T3: 16, overtaking T4: 14.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 1966, not started because one was in force 19838.
- Uncovered conflicts under `sidestep_right` (pairs, all seeds; most frequent first): single_file_segment T2: 533, single_file_segment T4: 305, single_file_segment T3: 209, overtaking T2: 43, overtaking T4: 9, overtaking T3: 7.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 2396, not started because one was in force 23482.
- Uncovered conflicts under `r2_clearance` (pairs, all seeds; most frequent first): single_file_segment T4: 1998, single_file_segment T2: 686, single_file_segment T3: 645, head_on T3: 129, overtaking T4: 114, overtaking T2: 104.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 828, not started because one was in force 6222.
- Uncovered conflicts under `r2_keep_right` (pairs, all seeds; most frequent first): single_file_segment T4: 697, head_on T1: 65, crossing T4: 54, head_on T3: 20, single_file_segment T3: 20, head_on T2: 17.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 1760, not started because one was in force 23686.
- Uncovered conflicts under `round_2` (pairs, all seeds; most frequent first): single_file_segment T4: 821, head_on T1: 52, head_on T3: 40, head_on T2: 36, single_file_segment T3: 28, single_file_segment T2: 15.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 1579, not started because one was in force 26431.
- Uncovered conflicts under `rounds_1_2` (pairs, all seeds; most frequent first): single_file_segment T4: 112, overtaking T2: 11, single_file_segment T2: 2, single_file_segment T3: 2, head_on T4: 1.
  Rule conflicts: 1726 pairs matched by several rules, 0 ambiguous matches, 41371 cross-pair conflicts; plans started 2216, not started because one was in force 47912.

## passage_crowd_stress

`configs/scenarios/passage_crowd_v1.yaml`. [issue #76] The passage crowd with RF-18's stress people (many with a cane, a suitcase, a phone).

People: `configs/populations/stress_all_factors_v1.yaml` (stress, cycle). Per seed, mean: n 20, age_65_and_over 10, mobility_aid_cane 8, load_large_suitcase 8, distraction_phone 4, assertiveness_holds_ground 0.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 120.2 | 80.1 | 5.886 | 70.661 | 2 of 10 | 0 | 4.162 | – |
| `keep_left` | 115.5 | 161.8 | 3.074 | 41.058 | 10 of 10 | 429.9 | 6.686 | – |
| `sidestep_right` | 98.8 | 136.2 | 4.115 | 28.745 | 10 of 10 | 376.9 | 5.739 | – |
| `r2_clearance` | 98.3 | 60.2 | 6.442 | 52.15 | 4 of 10 | 111.3 | 9.502 | – |
| `r2_keep_right` | 100.3 | 95.3 | 4.368 | 26.371 | 10 of 10 | 417.4 | 9.89 | – |
| `round_2` | 88.7 | 127.7 | 3.959 | 37.777 | 10 of 10 | 511.6 | 8.493 | – |
| `rounds_1_2` | 100.5 | 175.9 | 3.171 | 48.041 | 10 of 10 | 788.4 | 8.084 | – |
| `reference_default` | 119.8 | 61.2 | 4.382 | 13.349 | 10 of 10 | 195.4 | 5.432 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **harms** (gridlocked on seed(s) [30902, 30903, 30905, 30906, 30907, 30908, 30909, 30910], where plain ORCA did not). severe_conflicts 4/5/1, p = 1; throughput_agents_per_min 1/9/0, p = 0.0215; mean_delay_s 8/2/0, p = 0.109; collided_pairs 3/7/0, p = 0.344; collision_episodes 2/8/0, p = 0.109.
- `sidestep_right`: **harms** (gridlocked on seed(s) [30902, 30903, 30905, 30906, 30907, 30908, 30909, 30910], where plain ORCA did not). severe_conflicts 8/2/0, p = 0.109; throughput_agents_per_min 2/8/0, p = 0.109; mean_delay_s 8/2/0, p = 0.109; collided_pairs 2/8/0, p = 0.109; collision_episodes 2/8/0, p = 0.109.
- `r2_clearance`: **harms** (gridlocked on seed(s) [30902, 30905, 30907, 30908], where plain ORCA did not). severe_conflicts 9/1/0, p = 0.0215; throughput_agents_per_min 4/6/0, p = 0.754; mean_delay_s 7/3/0, p = 0.344; collided_pairs 6/4/0, p = 0.754; collision_episodes 6/4/0, p = 0.754.
- `r2_keep_right`: **harms** (gridlocked on seed(s) [30902, 30903, 30905, 30906, 30907, 30908, 30909, 30910], where plain ORCA did not). severe_conflicts 7/3/0, p = 0.344; throughput_agents_per_min 2/8/0, p = 0.109; mean_delay_s 8/2/0, p = 0.109; collided_pairs 2/8/0, p = 0.109; collision_episodes 4/6/0, p = 0.754.
- `round_2`: **harms** (gridlocked on seed(s) [30902, 30903, 30905, 30906, 30907, 30908, 30909, 30910], where plain ORCA did not; more collision episodes than plain ORCA). severe_conflicts 9/1/0, p = 0.0215; throughput_agents_per_min 1/9/0, p = 0.0215; mean_delay_s 8/2/0, p = 0.109; collided_pairs 3/7/0, p = 0.344; collision_episodes 1/9/0, p = 0.0215.
- `rounds_1_2`: **harms** (gridlocked on seed(s) [30902, 30903, 30905, 30906, 30907, 30908, 30909, 30910], where plain ORCA did not). severe_conflicts 7/3/0, p = 0.344; throughput_agents_per_min 2/8/0, p = 0.109; mean_delay_s 7/3/0, p = 0.344; collided_pairs 2/8/0, p = 0.109; collision_episodes 2/8/0, p = 0.109.
- Uncovered conflicts under `keep_left` (pairs, all seeds; most frequent first): single_file_segment T2: 176, single_file_segment T4: 157, single_file_segment T3: 102, overtaking T2: 62, overtaking T3: 10, overtaking T4: 5.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 630, not started because one was in force 7968.
- Uncovered conflicts under `sidestep_right` (pairs, all seeds; most frequent first): single_file_segment T2: 168, single_file_segment T4: 94, single_file_segment T3: 59, overtaking T2: 11, overtaking T3: 4, overtaking T4: 3.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 798, not started because one was in force 6740.
- Uncovered conflicts under `r2_clearance` (pairs, all seeds; most frequent first): single_file_segment T3: 438, single_file_segment T2: 354, single_file_segment T4: 258, head_on T3: 99, overtaking T2: 47, head_on T1: 42.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 85, not started because one was in force 1028.
- Uncovered conflicts under `r2_keep_right` (pairs, all seeds; most frequent first): single_file_segment T4: 229, head_on T1: 17, crossing T4: 10, head_on T2: 8, head_on T3: 8, single_file_segment T3: 7.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 577, not started because one was in force 7771.
- Uncovered conflicts under `round_2` (pairs, all seeds; most frequent first): single_file_segment T4: 191, head_on T2: 37, head_on T1: 26, head_on T3: 23, crossing T2: 3, overtaking T2: 3.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 620, not started because one was in force 8320.
- Uncovered conflicts under `rounds_1_2` (pairs, all seeds; most frequent first): single_file_segment T4: 14, overtaking T2: 3, single_file_segment T2: 1.
  Rule conflicts: 492 pairs matched by several rules, 0 ambiguous matches, 10598 cross-pair conflicts; plans started 943, not started because one was in force 13526.

Copied into the run's own staging database: 10 rule file(s), byte for byte (`rule_db_staging/MANIFEST.json`).
