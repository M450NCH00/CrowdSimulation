# rf66_round1_realistic: the rule set against plain ORCA

Machine-written by `negsim.ruleset_eval` (issue #74, RF-18). Method: `docs/rule-set-evaluation.md`. paired seeds per scenario: flow_realistic 30, bottleneck_realistic 30, passage_realistic 30, flow_stress 10, bottleneck_stress 10, passage_stress 10, baseline `orca_perturbed_v1`, sign test at p < 0.05, verdict rule 2 (`docs/rule-set-evaluation.md`, section 3).

## Rules

| Rule | From | Version |
| --- | --- | --- |
| `ext_head_on_4fbf705e5f` | `runs/rf64_round1_head_on_thinking/rule_db_staging/extracted` | 2 |
| `ext_head_on_47a47cc01b` | `runs/rf59_round1_head_on/rule_db_staging/extracted` | 2 |

**Left out (3):**

- `ext_head_on_ae7801a1cf (RF-64, slow for someone with a cane, a suitcase or a phone)`: not a candidate; its cue was lost in translation (everyone slows) and it gridlocked the crowd in RF-64's screen
- `ext_head_on_b0351cd81f (RF-64, nobody stops)`: not a candidate; the translator added a left sidestep when either has a suitcase or cane (5 to 7 times the baseline's crowd collisions)
- `ext_head_on_01d05eb8ef (RF-59, the fragile-person rule)`: tested in RF-60 (it harms in the realistic flow); not this issue's

## Verdicts

| Scenario | `keep_left` | `sidestep_right` |
| --- | --- | --- |
| flow_realistic (realistic) | not used | helps |
| bottleneck_realistic (realistic) | trade-off | no change |
| passage_realistic (realistic) | not used | not used |
| flow_stress (stress) | not used | helps |
| bottleneck_stress (stress) | trade-off | no change |
| passage_stress (stress) | not used | not used |

| Rule | Arm | flow_realistic | bottleneck_realistic | passage_realistic | flow_stress | bottleneck_stress | passage_stress | Realistic | Stress | Of record (realistic) | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ext_head_on_4fbf705e5f` | `keep_left` | not used | trade-off | not used | not used | trade-off | not used | trade-off | trade-off | **trade-off** | – |
| `ext_head_on_47a47cc01b` | `sidestep_right` | helps | no change | not used | helps | no change | not used | helps | helps | **helps** | – |

A rule's verdict of record comes from its realistic scenarios; a stress scenario shows whether it works where it applies, and is never a verdict of record on its own (the user's decision of 2026-10-27, issue #112). `harms_where_common`: the rule harms in a stress scenario but not by its verdict of record, flagged for RF-14 (the user's decision of 2026-10-27).

## flow_realistic

`configs/scenarios/bidirectional_flow.yaml`. The two-way flow, 50 + 50, people at sourced shares, new people on every seed.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 100, age_65_and_over 20, mobility_aid_cane 3, load_large_suitcase 1, distraction_phone 9, assertiveness_holds_ground 50.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 808.433 | 267.967 | 75.836 | 6.036 | 0 of 30 | 0 | 31.521 | 0.483 / 0.517 |
| `keep_left` | 808.433 | 267.967 | 75.836 | 6.036 | 0 of 30 | 0 | 58.206 | 0.483 / 0.517 |
| `sidestep_right` | 257 | 80.167 | 148.786 | 0.931 | 0 of 30 | 2482.2 | 91.742 | 0.3 / 0.7 |
| `reference_default` | 471.767 | 272.267 | 81.496 | 7.946 | 0 of 30 | 10108.8 | 112.29 | 0.695 / 0.305 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 30/0/0, p = 0; mean_delay_s 23/7/0, p = 0.00522; collided_pairs 24/6/0, p = 0.00143; collision_episodes 23/7/0, p = 0.00522.
- Uncovered conflicts under `keep_left` (pairs, all seeds; most frequent first): overtaking T2: 31044, head_on T3: 15289, head_on T2: 13177, overtaking T3: 3205, head_on T4: 2789, overtaking T4: 2764.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `sidestep_right` (pairs, all seeds; most frequent first): overtaking T1: 4450, overtaking T3: 2829, overtaking T4: 1628, overtaking T2: 43.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 12794, not started because one was in force 136138.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): overtaking T2: 763, none T2: 173, crossing T2: 132, crossing T3: 7, crossing T4: 2, crossing T1: 1.
  Rule conflicts: 17587 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

## bottleneck_realistic

`configs/scenarios/corridor_to_bottleneck.yaml`. Two people from opposite ends of a single-file segment, drawn from a realistic crowd.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, the first of a crowd of 100 at exact shares). Per seed, mean: n 2, age_65_and_over 0.367, mobility_aid_cane 0.133, load_large_suitcase 0.033, distraction_phone 0.167, assertiveness_holds_ground 1.033.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 6.667 | 2.035 | 0 of 30 | 0 | 0.75 | – |
| `keep_left` | 0 | 0 | 6.593 | 2.235 | 0 of 30 | 1 | 0.804 | – |
| `sidestep_right` | 1 | 0 | 6.612 | 2.165 | 0 of 30 | 1 | 0.815 | – |
| `reference_default` | 1 | 0 | 6.667 | 2.035 | 0 of 30 | 1.367 | 0.724 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `sidestep_right`: **no change** (no significant difference in severe conflicts; worse throughput_agents_per_min and mean_delay_s). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/12/18, p = 0.000488; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.

## passage_realistic

`configs/scenarios/passage_meet_middle_v1.yaml`. Round 2's narrow passage (two people meet inside it), drawn from a realistic crowd.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, the first of a crowd of 100 at exact shares). Per seed, mean: n 2, age_65_and_over 0.367, mobility_aid_cane 0.133, load_large_suitcase 0.033, distraction_phone 0.167, assertiveness_holds_ground 1.033.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 0 | – | 30 of 30 | 0 | 2.029 | – |
| `keep_left` | 1 | 0 | 0 | – | 30 of 30 | 0 | 1.591 | – |
| `sidestep_right` | 1 | 0 | 0 | – | 30 of 30 | 0 | 1.373 | – |
| `reference_default` | 1 | 0 | 0 | – | 30 of 30 | 0 | 1.63 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/0, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `sidestep_right`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/0, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- Uncovered conflicts under `keep_left` (pairs, all seeds; most frequent first): single_file_segment T4: 21, single_file_segment T3: 9.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `sidestep_right` (pairs, all seeds; most frequent first): single_file_segment T4: 21, single_file_segment T3: 9.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): single_file_segment T4: 21, single_file_segment T3: 9.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

## flow_stress

`configs/scenarios/bidirectional_flow.yaml`. RF-18's flow, its people (48 of 100 with a cane, a suitcase, a phone).

People: `configs/populations/stress_all_factors_v1.yaml` (stress, cycle). Per seed, mean: n 100, age_65_and_over 50, mobility_aid_cane 48, load_large_suitcase 48, distraction_phone 48, assertiveness_holds_ground 36.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 804.4 | 203.7 | 77.411 | 4.143 | 0 of 10 | 0 | 31.429 | 0.492 / 0.508 |
| `keep_left` | 804.4 | 203.7 | 77.411 | 4.143 | 0 of 10 | 0 | 56.008 | 0.492 / 0.508 |
| `sidestep_right` | 257 | 85.1 | 148.341 | 0.95 | 0 of 10 | 2479.4 | 93.837 | 0.299 / 0.701 |
| `reference_default` | 439.3 | 191.2 | 78.295 | 5.18 | 0 of 10 | 8827.5 | 104.424 | 0.694 / 0.306 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/0/10, p = 1; mean_delay_s 0/0/10, p = 1; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 10/0/0, p = 0.00195; mean_delay_s 8/2/0, p = 0.109; collided_pairs 7/3/0, p = 0.344; collision_episodes 7/3/0, p = 0.344.
- Uncovered conflicts under `keep_left` (pairs, all seeds; most frequent first): overtaking T2: 9804, head_on T3: 5309, head_on T2: 4426, overtaking T3: 1033, head_on T4: 878, overtaking T4: 742.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `sidestep_right` (pairs, all seeds; most frequent first): overtaking T1: 1469, overtaking T3: 947, overtaking T4: 602.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 4276, not started because one was in force 45312.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): overtaking T2: 344, crossing T2: 41, none T2: 29, crossing T3: 1.
  Rule conflicts: 3804 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

## bottleneck_stress

`configs/scenarios/corridor_to_bottleneck.yaml`. RF-18's bottleneck, its people.

People: `configs/populations/stress_all_factors_v1.yaml` (stress, cycle). Per seed, mean: n 2, age_65_and_over 1, mobility_aid_cane 0.8, load_large_suitcase 0.5, distraction_phone 0, assertiveness_holds_ground 0.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 6.667 | 2.035 | 0 of 10 | 0 | 0.612 | – |
| `keep_left` | 0 | 0 | 6.593 | 2.235 | 0 of 10 | 1 | 0.744 | – |
| `sidestep_right` | 1 | 0 | 6.586 | 2.21 | 0 of 10 | 1 | 0.783 | – |
| `reference_default` | 1 | 0 | 6.667 | 2.035 | 0 of 10 | 1.5 | 0.711 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 0/10/0, p = 0.00195; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `sidestep_right`: **no change** (no significant difference in severe conflicts; worse mean_delay_s). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/5/5, p = 0.0625; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.

## passage_stress

`configs/scenarios/passage_meet_middle_v1.yaml`. RF-18's passage, its people.

People: `configs/populations/stress_all_factors_v1.yaml` (stress, cycle). Per seed, mean: n 2, age_65_and_over 1, mobility_aid_cane 0.8, load_large_suitcase 0.5, distraction_phone 0, assertiveness_holds_ground 0.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 0 | – | 10 of 10 | 0 | 1.804 | – |
| `keep_left` | 1 | 0 | 0 | – | 10 of 10 | 0 | 1.636 | – |
| `sidestep_right` | 1 | 0 | 0 | – | 10 of 10 | 0 | 1.662 | – |
| `reference_default` | 1 | 0 | 0 | – | 10 of 10 | 0 | 1.883 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/0/10, p = 1; mean_delay_s 0/0/0, p = 1; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `sidestep_right`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/0/10, p = 1; mean_delay_s 0/0/0, p = 1; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- Uncovered conflicts under `keep_left` (pairs, all seeds; most frequent first): single_file_segment T4: 9, single_file_segment T3: 1.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `sidestep_right` (pairs, all seeds; most frequent first): single_file_segment T4: 9, single_file_segment T3: 1.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): single_file_segment T4: 9, single_file_segment T3: 1.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

Copied into the run's own staging database: 4 rule file(s), byte for byte (`rule_db_staging/MANIFEST.json`).
