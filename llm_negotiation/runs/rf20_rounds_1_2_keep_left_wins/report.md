# rf20_rounds_1_2_keep_left_wins: the rule set against plain ORCA

Machine-written by `negsim.ruleset_eval` (issue #74, RF-18). Method: `docs/rule-set-evaluation.md`. paired seeds per scenario: bottleneck_realistic 30, bottleneck_stress 10, passage_crowd_realistic 30, passage_crowd_stress 10, baseline `orca_perturbed_v1`, sign test at p < 0.05, verdict rule 2 (`docs/rule-set-evaluation.md`, section 3).

## Rules

| Rule | From | Version |
| --- | --- | --- |
| `ext_head_on_4fbf705e5f` | `runs/rf64_round1_head_on_thinking/rule_db_staging/extracted` | 2 |
| `ext_single_file_segment_645ea73d35` | `runs/rf20_round2_passage_translation/rule_db_staging/extracted` | 2 |
| `ext_single_file_segment_00c3ff905c` | `runs/rf20_round2_passage_translation/rule_db_staging/extracted` | 2 |

**Left out (5):**

- `ext_single_file_segment_9bbc4b7bd9 (RF-20, no stop on the first plan)`: its sidestep was lost in translation (speed only); it resolved none of its own sessions in the identity check
- `ext_single_file_segment_a47cdbdbf9 (RF-20, no signal in the silent condition)`: not expressible in rule format 4 (communication); only restates the silent condition
- `hand_head_on_keep_left_no_speed (RF-67, keep left without its speed)`: hand-made in RF-67 to test the speed; not an extracted rule of either round
- `ext_head_on_ae7801a1cf, ext_head_on_b0351cd81f (RF-64), ext_head_on_01d05eb8ef (RF-59)`: left out of round 1's rerun (RF-67) for the reasons given there
- `ext_head_on_47a47cc01b (RF-59, the right-hand sidestep)`: run alone in rf20_rounds_1_2.yaml; this config holds only the combined arm in the other order

## Verdicts

| Scenario | `rounds_1_2_keep_left_wins` |
| --- | --- |
| bottleneck_realistic (realistic) | trade-off |
| bottleneck_stress (stress) | no change |
| passage_crowd_realistic (realistic) | harms |
| passage_crowd_stress (stress) | harms |

## bottleneck_realistic

`configs/scenarios/corridor_to_bottleneck.yaml`. Two people from opposite ends of a single-file segment, drawn from a realistic crowd (as RF-66's).

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, the first of a crowd of 100 at exact shares). Per seed, mean: n 2, age_65_and_over 0.367, mobility_aid_cane 0.133, load_large_suitcase 0.033, distraction_phone 0.167, assertiveness_holds_ground 1.033.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 6.667 | 2.035 | 0 of 30 | 0 | 0.439 | – |
| `rounds_1_2_keep_left_wins` | 0.667 | 0 | 6.004 | 3.318 | 0 of 30 | 1 | 0.547 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `rounds_1_2_keep_left_wins`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 10/0/20, p = 0.00195; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.

## bottleneck_stress

`configs/scenarios/corridor_to_bottleneck.yaml`. RF-18's bottleneck, its people (as RF-66's).

People: `configs/populations/stress_all_factors_v1.yaml` (stress, cycle). Per seed, mean: n 2, age_65_and_over 1, mobility_aid_cane 0.8, load_large_suitcase 0.5, distraction_phone 0, assertiveness_holds_ground 0.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 6.667 | 2.035 | 0 of 10 | 0 | 0.407 | – |
| `rounds_1_2_keep_left_wins` | 0.7 | 0 | 6.06 | 3.22 | 0 of 10 | 1 | 0.522 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `rounds_1_2_keep_left_wins`: **no change** (no significant difference in severe conflicts; worse throughput_agents_per_min and mean_delay_s). severe_conflicts 3/0/7, p = 0.25; throughput_agents_per_min 0/10/0, p = 0.00195; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.

## passage_crowd_realistic

`configs/scenarios/passage_crowd_v1.yaml`. [issue #76] Round 2's passage (0.8 m wide, 4 m long) met by 10 people from each end, people at sourced shares.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 20, age_65_and_over 4, mobility_aid_cane 0, load_large_suitcase 0, distraction_phone 2, assertiveness_holds_ground 10.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 117.867 | 64.333 | 5.341 | 53.254 | 14 of 30 | 0 | 4.203 | – |
| `rounds_1_2_keep_left_wins` | 126.633 | 200.267 | 2.127 | 45.785 | 30 of 30 | 968.567 | 10.784 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `rounds_1_2_keep_left_wins`: **harms** (gridlocked on seed(s) [30902, 30903, 30905, 30906, 30907, 30908, 30909, 30910, 30912, 30915, 30917, 30920, 30922, 30925, 30929, 30930], where plain ORCA did not; more collided pairs and collision episodes than plain ORCA). severe_conflicts 10/18/2, p = 0.185; throughput_agents_per_min 4/26/0, p = 5.9e-05; mean_delay_s 17/12/0, p = 0.458; collided_pairs 5/25/0, p = 0.000325; collision_episodes 2/28/0, p = 1e-06.
- Uncovered conflicts under `rounds_1_2_keep_left_wins` (pairs, all seeds; most frequent first): single_file_segment T4: 156, overtaking T2: 14, single_file_segment T3: 3, crossing T4: 2, single_file_segment T2: 2, crossing T2: 1.
  Rule conflicts: 2139 pairs matched by several rules, 0 ambiguous matches, 46026 cross-pair conflicts; plans started 2176, not started because one was in force 48508.

## passage_crowd_stress

`configs/scenarios/passage_crowd_v1.yaml`. [issue #76] The passage crowd with RF-18's stress people (many with a cane, a suitcase, a phone).

People: `configs/populations/stress_all_factors_v1.yaml` (stress, cycle). Per seed, mean: n 20, age_65_and_over 10, mobility_aid_cane 8, load_large_suitcase 8, distraction_phone 4, assertiveness_holds_ground 0.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 120.2 | 80.1 | 5.886 | 70.661 | 2 of 10 | 0 | 4.079 | – |
| `rounds_1_2_keep_left_wins` | 114.1 | 226 | 2.75 | 43.562 | 10 of 10 | 777.4 | 9.735 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `rounds_1_2_keep_left_wins`: **harms** (gridlocked on seed(s) [30902, 30903, 30905, 30906, 30907, 30908, 30909, 30910], where plain ORCA did not; more collision episodes than plain ORCA). severe_conflicts 4/6/0, p = 0.754; throughput_agents_per_min 2/8/0, p = 0.109; mean_delay_s 7/3/0, p = 0.344; collided_pairs 2/8/0, p = 0.109; collision_episodes 1/9/0, p = 0.0215.
- Uncovered conflicts under `rounds_1_2_keep_left_wins` (pairs, all seeds; most frequent first): single_file_segment T4: 42, overtaking T2: 11, single_file_segment T2: 3, head_on T4: 1.
  Rule conflicts: 624 pairs matched by several rules, 0 ambiguous matches, 11502 cross-pair conflicts; plans started 786, not started because one was in force 13561.

Copied into the run's own staging database: 9 rule file(s), byte for byte (`rule_db_staging/MANIFEST.json`).
