# rf60_flow_density: the rule set against plain ORCA

Machine-written by `negsim.ruleset_eval` (issue #74, RF-18). Method: `docs/rule-set-evaluation.md`. paired seeds per scenario: flow_15 10, flow_75 10, baseline `orca_perturbed_v1`, sign test at p < 0.05, verdict rule 2 (`docs/rule-set-evaluation.md`, section 3).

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
| flow_15 (realistic) | helps | trade-off | helps |
| flow_75 (realistic) | helps | harms | helps |

| Rule | Arm | flow_15 | flow_75 | Realistic | Of record (realistic) | Flag |
| --- | --- | --- | --- | --- | --- | --- |
| `ext_head_on_47a47cc01b` | `sidestep_right` | helps | helps | helps | **helps** | – |
| `ext_head_on_01d05eb8ef` | `fragile_alone` | trade-off | harms | harms | **harms** | – |

A rule's verdict of record comes from its realistic scenarios; a stress scenario shows whether it works where it applies, and is never a verdict of record on its own (the user's decision of 2026-10-27, issue #112). `harms_where_common`: the rule harms in a stress scenario but not by its verdict of record, flagged for RF-14 (the user's decision of 2026-10-27).

## flow_15

`configs/scenarios/bidirectional_flow.yaml`. The two-way flow, 15 + 15, people at sourced shares.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 30, age_65_and_over 7, mobility_aid_cane 1, load_large_suitcase 0, distraction_phone 3, assertiveness_holds_ground 15.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 81.7 | 9.8 | 41.742 | 0.544 | 0 of 10 | 0 | 7.083 | 0.5 / 0.5 |
| `sidestep_right` | 42.9 | 2.6 | 45.387 | 0.547 | 0 of 10 | 225.2 | 10.837 | 0.433 / 0.567 |
| `fragile_alone` | 70.4 | 11.8 | 38.625 | 2.015 | 0 of 10 | 61.4 | 13.098 | 0.483 / 0.517 |
| `both_runnable` | 43 | 2.3 | 44.555 | 1.159 | 0 of 10 | 225.7 | 11.292 | 0.45 / 0.55 |
| `reference_default` | 53.5 | 9.2 | 35.427 | 2.38 | 0 of 10 | 595.3 | 15.07 | 0.523 / 0.477 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 6/4/0, p = 0.754; mean_delay_s 4/6/0, p = 0.754; collided_pairs 10/0/0, p = 0.00195; collision_episodes 10/0/0, p = 0.00195.
- `fragile_alone`: **trade-off** (fewer severe conflicts, but worse mean_delay_s). severe_conflicts 9/1/0, p = 0.0215; throughput_agents_per_min 2/8/0, p = 0.109; mean_delay_s 0/10/0, p = 0.00195; collided_pairs 4/4/2, p = 1; collision_episodes 4/5/1, p = 1.
- `both_runnable`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 6/4/0, p = 0.754; mean_delay_s 2/8/0, p = 0.109; collided_pairs 10/0/0, p = 0.00195; collision_episodes 10/0/0, p = 0.00195.
- Uncovered conflicts under `sidestep_right` (pairs, all seeds; most frequent first): overtaking T1: 207, overtaking T3: 184, overtaking T2: 55, overtaking T4: 17.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 304, not started because one was in force 4200.
- Uncovered conflicts under `fragile_alone` (pairs, all seeds; most frequent first): overtaking T2: 811, head_on T2: 507, head_on T3: 360, overtaking T1: 190, overtaking T3: 127, head_on T4: 53.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 318, not started because one was in force 910.
- Uncovered conflicts under `both_runnable` (pairs, all seeds; most frequent first): overtaking T1: 270, overtaking T3: 192, overtaking T2: 14, overtaking T4: 8.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 313, not started because one was in force 4201.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): overtaking T2: 71.
  Rule conflicts: 112 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

## flow_75

`configs/scenarios/bidirectional_flow.yaml`. The two-way flow, 75 + 75, people at sourced shares.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 150, age_65_and_over 32, mobility_aid_cane 5, load_large_suitcase 2, distraction_phone 13, assertiveness_holds_ground 75.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1634.2 | 612.1 | 103.644 | 8.111 | 2 of 10 | 0 | 54.853 | 0.518 / 0.482 |
| `sidestep_right` | 424.1 | 190.9 | 218.091 | 1.252 | 0 of 10 | 5531.9 | 142.31 | 0.201 / 0.799 |
| `fragile_alone` | 1310.4 | 1421.2 | 88.19 | 20.218 | 3 of 10 | 1546 | 105.995 | 0.347 / 0.653 |
| `both_runnable` | 444.3 | 203.8 | 213.673 | 2.087 | 0 of 10 | 5451.7 | 143.917 | 0.205 / 0.795 |
| `reference_default` | 1122.6 | 1343 | 85.686 | 21.121 | 3 of 10 | 33579.4 | 145.371 | 0.792 / 0.208 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 10/0/0, p = 0.00195; mean_delay_s 5/5/0, p = 1; collided_pairs 6/3/1, p = 0.508; collision_episodes 4/6/0, p = 0.754.
- `fragile_alone`: **harms** (gridlocked on seed(s) [30904, 30906], where plain ORCA did not). severe_conflicts 9/1/0, p = 0.0215; throughput_agents_per_min 1/9/0, p = 0.0215; mean_delay_s 2/8/0, p = 0.109; collided_pairs 2/8/0, p = 0.109; collision_episodes 2/8/0, p = 0.109.
- `both_runnable`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 10/0/0, p = 0.00195; mean_delay_s 4/6/0, p = 0.754; collided_pairs 6/4/0, p = 0.754; collision_episodes 4/6/0, p = 0.754.
- Uncovered conflicts under `sidestep_right` (pairs, all seeds; most frequent first): overtaking T1: 2283, overtaking T3: 1748, overtaking T4: 1164.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 10517, not started because one was in force 100121.
- Uncovered conflicts under `fragile_alone` (pairs, all seeds; most frequent first): overtaking T2: 38512, head_on T2: 19745, overtaking T4: 5107, overtaking T3: 2771, crossing T2: 2728, head_on T3: 2426.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 6158, not started because one was in force 24762.
- Uncovered conflicts under `both_runnable` (pairs, all seeds; most frequent first): overtaking T1: 2833, overtaking T3: 1733, overtaking T4: 1222, overtaking T2: 90.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 10384, not started because one was in force 98650.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): none T2: 409, overtaking T2: 321, crossing T2: 128, crossing T3: 4.
  Rule conflicts: 32264 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

Copied into the run's own staging database: 5 rule file(s), byte for byte (`rule_db_staging/MANIFEST.json`).
