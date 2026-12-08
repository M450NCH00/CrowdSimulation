# rf67_realistic: the rule set against plain ORCA

Machine-written by `negsim.ruleset_eval` (issue #74, RF-18). Method: `docs/rule-set-evaluation.md`. paired seeds per scenario: narrow_flow_10 30, narrow_flow_20 30, bottleneck_realistic 30, narrow_flow_20_stress 10, bottleneck_stress 10, baseline `orca_perturbed_v1`, sign test at p < 0.05, verdict rule 2 (`docs/rule-set-evaluation.md`, section 3).

## Rules

| Rule | From | Version |
| --- | --- | --- |
| `ext_head_on_4fbf705e5f` | `runs/rf64_round1_head_on_thinking/rule_db_staging/extracted` | 2 |
| `ext_head_on_47a47cc01b` | `runs/rf59_round1_head_on/rule_db_staging/extracted` | 2 |
| `hand_head_on_keep_left_no_speed` | `runs/rf67_keep_left_variant/rule_db_staging` | 1 |

**Left out (3):**

- `ext_head_on_ae7801a1cf (RF-64, slow for someone with a cane, a suitcase or a phone)`: not a candidate; its cue was lost in translation (everyone slows) and it gridlocked the crowd in RF-64's screen
- `ext_head_on_b0351cd81f (RF-64, nobody stops)`: not a candidate; the translator added a left sidestep when either has a suitcase or cane (5 to 7 times the baseline's crowd collisions)
- `ext_head_on_01d05eb8ef (RF-59, the fragile-person rule)`: tested in RF-60 (it harms in the realistic flow); not this issue's

## Verdicts

| Scenario | `keep_left` | `keep_left_no_speed` | `sidestep_right` |
| --- | --- | --- | --- |
| narrow_flow_10 (realistic) | harms | harms | no change |
| narrow_flow_20 (realistic) | trade-off | trade-off | trade-off |
| bottleneck_realistic (realistic) | trade-off | trade-off | no change |
| narrow_flow_20_stress (stress) | trade-off | trade-off | trade-off |
| bottleneck_stress (stress) | trade-off | trade-off | no change |

| Rule | Arm | narrow_flow_10 | narrow_flow_20 | bottleneck_realistic | narrow_flow_20_stress | bottleneck_stress | Realistic | Stress | Of record (realistic) | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ext_head_on_4fbf705e5f` | `keep_left` | harms | trade-off | trade-off | trade-off | trade-off | harms | trade-off | **harms** | – |
| `ext_head_on_47a47cc01b` | `sidestep_right` | no change | trade-off | no change | trade-off | no change | trade-off | trade-off | **trade-off** | – |
| `hand_head_on_keep_left_no_speed` | `keep_left_no_speed` | harms | trade-off | trade-off | trade-off | trade-off | harms | trade-off | **harms** | – |

A rule's verdict of record comes from its realistic scenarios; a stress scenario shows whether it works where it applies, and is never a verdict of record on its own (the user's decision of 2026-10-27, issue #112). `harms_where_common`: the rule harms in a stress scenario but not by its verdict of record, flagged for RF-14 (the user's decision of 2026-10-27).

## narrow_flow_10

`configs/scenarios/bidirectional_flow.yaml`. The two-way flow at 1.75 m wide (Moussaid et al. 2009's corridor), 10 + 10, people at sourced shares.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 20, age_65_and_over 4, mobility_aid_cane 0, load_large_suitcase 0, distraction_phone 2, assertiveness_holds_ground 10.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 61.067 | 0.133 | 30.973 | 0.042 | 0 of 30 | 0 | 3.657 | 0.492 / 0.508 |
| `keep_left` | 72.933 | 0 | 31.056 | 0.105 | 0 of 30 | 100 | 5.328 | 1 / 0 |
| `keep_left_no_speed` | 71.567 | 0 | 31.126 | 0.023 | 0 of 30 | 100 | 5.353 | 1 / 0 |
| `sidestep_right` | 61.4 | 0 | 31.126 | 0.037 | 0 of 30 | 100 | 5.432 | 0 / 1 |
| `reference_default` | 69.633 | 1.3 | 30.06 | 0.454 | 0 of 30 | 153.967 | 10.693 | 0.907 / 0.093 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **harms** (more severe conflicts than plain ORCA). severe_conflicts 4/26/0, p = 5.9e-05; throughput_agents_per_min 1/29/0, p = 0; mean_delay_s 1/29/0, p = 0; collided_pairs 1/0/29, p = 1; collision_episodes 1/0/29, p = 1.
- `keep_left_no_speed`: **harms** (more severe conflicts than plain ORCA). severe_conflicts 4/25/1, p = 0.000104; throughput_agents_per_min 1/29/0, p = 0; mean_delay_s 2/25/3, p = 6e-06; collided_pairs 1/0/29, p = 1; collision_episodes 1/0/29, p = 1.
- `sidestep_right`: **no change** (no significant difference in severe conflicts; worse throughput_agents_per_min and mean_delay_s). severe_conflicts 15/14/1, p = 1; throughput_agents_per_min 1/28/1, p = 0; mean_delay_s 1/29/0, p = 0; collided_pairs 1/0/29, p = 1; collision_episodes 1/0/29, p = 1.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): overtaking T2: 4.
  Rule conflicts: 97 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

## narrow_flow_20

`configs/scenarios/bidirectional_flow.yaml`. The two-way flow at 1.75 m wide, 20 + 20, people at sourced shares.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 40, age_65_and_over 6, mobility_aid_cane 1, load_large_suitcase 0, distraction_phone 4, assertiveness_holds_ground 20.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 246.133 | 0 | 62.473 | 0.072 | 0 of 30 | 0 | 11.248 | 0.434 / 0.566 |
| `keep_left` | 24.567 | 0 | 60.469 | 1.044 | 0 of 30 | 400 | 17.191 | 1 / 0 |
| `keep_left_no_speed` | 23.6 | 0 | 61.423 | 0.488 | 0 of 30 | 400 | 16.793 | 1 / 0 |
| `sidestep_right` | 7.467 | 0 | 61.136 | 0.752 | 0 of 30 | 400 | 17.311 | 0 / 1 |
| `reference_default` | 265.433 | 0.667 | 60.218 | 0.264 | 0 of 30 | 561.533 | 37.361 | 0.947 / 0.053 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `keep_left_no_speed`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `sidestep_right`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- Uncovered conflicts under `keep_left` (pairs, all seeds; most frequent first): overtaking T3: 64, overtaking T1: 29.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 2400, not started because one was in force 21600.
- Uncovered conflicts under `keep_left_no_speed` (pairs, all seeds; most frequent first): overtaking T1: 26, overtaking T3: 2.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 2400, not started because one was in force 21600.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): overtaking T2: 10.
  Rule conflicts: 30 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

## bottleneck_realistic

`configs/scenarios/corridor_to_bottleneck.yaml`. Two people from opposite ends of a single-file segment, drawn from a realistic crowd (as RF-66's).

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, the first of a crowd of 100 at exact shares). Per seed, mean: n 2, age_65_and_over 0.367, mobility_aid_cane 0.133, load_large_suitcase 0.033, distraction_phone 0.167, assertiveness_holds_ground 1.033.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 6.667 | 2.035 | 0 of 30 | 0 | 0.823 | – |
| `keep_left` | 0 | 0 | 6.593 | 2.235 | 0 of 30 | 1 | 0.889 | – |
| `keep_left_no_speed` | 0 | 0 | 6.63 | 2.135 | 0 of 30 | 1 | 0.832 | – |
| `sidestep_right` | 1 | 0 | 6.612 | 2.165 | 0 of 30 | 1 | 0.887 | – |
| `reference_default` | 1 | 0 | 6.667 | 2.035 | 0 of 30 | 1.367 | 0.791 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `keep_left_no_speed`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `sidestep_right`: **no change** (no significant difference in severe conflicts; worse throughput_agents_per_min and mean_delay_s). severe_conflicts 0/0/30, p = 1; throughput_agents_per_min 0/12/18, p = 0.000488; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.

## narrow_flow_20_stress

`configs/scenarios/bidirectional_flow.yaml`. The narrow flow, 20 + 20, RF-18's stress people (many with a cane, a suitcase, a phone).

People: `configs/populations/stress_all_factors_v1.yaml` (stress, cycle). Per seed, mean: n 40, age_65_and_over 20, mobility_aid_cane 20, load_large_suitcase 16, distraction_phone 16, assertiveness_holds_ground 8.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 251.2 | 0 | 62.435 | 0.075 | 0 of 10 | 0 | 11.399 | 0.3 / 0.7 |
| `keep_left` | 23.8 | 0 | 60.453 | 1.033 | 0 of 10 | 400 | 16.14 | 1 / 0 |
| `keep_left_no_speed` | 22.8 | 0 | 61.428 | 0.484 | 0 of 10 | 400 | 16.181 | 1 / 0 |
| `sidestep_right` | 7.7 | 0 | 61.1 | 0.751 | 0 of 10 | 400 | 16.329 | 0 / 1 |
| `reference_default` | 250.3 | 0 | 62.451 | 0.067 | 0 of 10 | 518.6 | 38.039 | 0.993 / 0.008 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 0/10/0, p = 0.00195; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `keep_left_no_speed`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 0/10/0, p = 0.00195; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `sidestep_right`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 0/10/0, p = 0.00195; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- Uncovered conflicts under `keep_left` (pairs, all seeds; most frequent first): overtaking T3: 18, overtaking T1: 9.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 800, not started because one was in force 7200.
- Uncovered conflicts under `keep_left_no_speed` (pairs, all seeds; most frequent first): overtaking T1: 9, overtaking T3: 2.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 800, not started because one was in force 7200.

## bottleneck_stress

`configs/scenarios/corridor_to_bottleneck.yaml`. RF-18's bottleneck, its people (as RF-66's).

People: `configs/populations/stress_all_factors_v1.yaml` (stress, cycle). Per seed, mean: n 2, age_65_and_over 1, mobility_aid_cane 0.8, load_large_suitcase 0.5, distraction_phone 0, assertiveness_holds_ground 0.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 6.667 | 2.035 | 0 of 10 | 0 | 0.6 | – |
| `keep_left` | 0 | 0 | 6.593 | 2.235 | 0 of 10 | 1 | 0.65 | – |
| `keep_left_no_speed` | 0 | 0 | 6.63 | 2.135 | 0 of 10 | 1 | 0.635 | – |
| `sidestep_right` | 1 | 0 | 6.586 | 2.21 | 0 of 10 | 1 | 0.627 | – |
| `reference_default` | 1 | 0 | 6.667 | 2.035 | 0 of 10 | 1.5 | 0.609 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 0/10/0, p = 0.00195; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `keep_left_no_speed`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 0/10/0, p = 0.00195; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `sidestep_right`: **no change** (no significant difference in severe conflicts; worse mean_delay_s). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/5/5, p = 0.0625; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.

Copied into the run's own staging database: 5 rule file(s), byte for byte (`rule_db_staging/MANIFEST.json`).
