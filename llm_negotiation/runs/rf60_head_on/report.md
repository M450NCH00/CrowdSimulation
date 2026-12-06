# rf60_head_on: the rule set against plain ORCA

Machine-written by `negsim.ruleset_eval` (issue #74, RF-18). Method: `docs/rule-set-evaluation.md`. paired seeds per scenario: head_on 30, head_on_slow 30, head_on_normal 30, head_on_fast 30, head_on_cane 30, baseline `orca_perturbed_v1`, sign test at p < 0.05, verdict rule 2 (`docs/rule-set-evaluation.md`, section 3).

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
| head_on (realistic) | helps | trade-off | helps |
| head_on_slow (realistic) | helps | trade-off | helps |
| head_on_normal (realistic) | helps | trade-off | trade-off |
| head_on_fast (realistic) | helps | trade-off | trade-off |
| head_on_cane (realistic) | helps | trade-off | trade-off |

| Rule | Arm | head_on | head_on_slow | head_on_normal | head_on_fast | head_on_cane | Realistic | Of record (realistic) | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ext_head_on_47a47cc01b` | `sidestep_right` | helps | helps | helps | helps | helps | helps | **helps** | – |
| `ext_head_on_01d05eb8ef` | `fragile_alone` | trade-off | trade-off | trade-off | trade-off | trade-off | trade-off | **trade-off** | – |

A rule's verdict of record comes from its realistic scenarios; a stress scenario shows whether it works where it applies, and is never a verdict of record on its own (the user's decision of 2026-10-27, issue #112). `harms_where_common`: the rule harms in a stress scenario but not by its verdict of record, flagged for RF-14 (the user's decision of 2026-10-27).

## head_on

`configs/scenarios/wide_corridor_head_on.yaml`. Two people head-on in a 1.75 m corridor, at 1.3 m/s, drawn from a realistic crowd.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, the first of a crowd of 100 at exact shares). Per seed, mean: n 2, age_65_and_over 0.367, mobility_aid_cane 0.133, load_large_suitcase 0.033, distraction_phone 0.167, assertiveness_holds_ground 1.033.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 9.748 | 0.002 | 0 of 30 | 0 | 0.977 | – |
| `sidestep_right` | 0 | 0 | 9.756 | -0.008 | 0 of 30 | 1 | 1.011 | – |
| `fragile_alone` | 0.733 | 0 | 9.647 | 0.136 | 0 of 30 | 0.267 | 0.956 | – |
| `both_runnable` | 0 | 0 | 9.654 | 0.126 | 0 of 30 | 1 | 0.877 | – |
| `reference_default` | 1 | 0 | 9.702 | -0.023 | 0 of 30 | 1 | 1.026 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 3/0/27, p = 0.25; mean_delay_s 3/0/27, p = 0.25; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `fragile_alone`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 8/0/22, p = 0.00781; throughput_agents_per_min 0/8/22, p = 0.00781; mean_delay_s 0/8/22, p = 0.00781; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `both_runnable`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 3/8/19, p = 0.227; mean_delay_s 3/8/19, p = 0.227; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- Uncovered conflicts under `fragile_alone` (pairs, all seeds; most frequent first): head_on T3: 22.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 16, not started because one was in force 0.

## head_on_slow

`configs/scenarios/wide_corridor_head_on.yaml`. As head_on, both at Huber2014's slow speed, 1.15 m/s.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, the first of a crowd of 100 at exact shares). Per seed, mean: n 2, age_65_and_over 0.367, mobility_aid_cane 0.133, load_large_suitcase 0.033, distraction_phone 0.167, assertiveness_holds_ground 1.033.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 8.617 | 0.014 | 0 of 30 | 0 | 1.001 | – |
| `sidestep_right` | 0 | 0 | 8.633 | -0.013 | 0 of 30 | 1 | 1 | – |
| `fragile_alone` | 0.733 | 0 | 8.526 | 0.167 | 0 of 30 | 0.267 | 0.995 | – |
| `both_runnable` | 0 | 0 | 8.538 | 0.147 | 0 of 30 | 1 | 0.909 | – |
| `reference_default` | 1 | 0 | 8.583 | -0.021 | 0 of 30 | 1 | 1.018 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 8/0/22, p = 0.00781; mean_delay_s 8/0/22, p = 0.00781; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `fragile_alone`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 8/0/22, p = 0.00781; throughput_agents_per_min 0/8/22, p = 0.00781; mean_delay_s 0/8/22, p = 0.00781; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `both_runnable`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 6/8/16, p = 0.791; mean_delay_s 6/8/16, p = 0.791; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- Uncovered conflicts under `fragile_alone` (pairs, all seeds; most frequent first): head_on T3: 22.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 16, not started because one was in force 0.

## head_on_normal

`configs/scenarios/wide_corridor_head_on.yaml`. As head_on, both at Huber2014's normal speed, 1.42 m/s.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, the first of a crowd of 100 at exact shares). Per seed, mean: n 2, age_65_and_over 0.367, mobility_aid_cane 0.133, load_large_suitcase 0.033, distraction_phone 0.167, assertiveness_holds_ground 1.033.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 10.62 | 0.032 | 0 of 30 | 0 | 1.172 | – |
| `sidestep_right` | 0 | 0 | 10.62 | 0.032 | 0 of 30 | 1 | 1.192 | – |
| `fragile_alone` | 0.733 | 0 | 10.5 | 0.166 | 0 of 30 | 0.267 | 1.161 | – |
| `both_runnable` | 0 | 0 | 10.5 | 0.166 | 0 of 30 | 1 | 1.102 | – |
| `reference_default` | 1 | 0 | 10.602 | -0.008 | 0 of 30 | 1 | 1.254 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `fragile_alone`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 8/0/22, p = 0.00781; throughput_agents_per_min 0/8/22, p = 0.00781; mean_delay_s 0/8/22, p = 0.00781; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `both_runnable`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/8/22, p = 0.00781; mean_delay_s 0/8/22, p = 0.00781; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- Uncovered conflicts under `fragile_alone` (pairs, all seeds; most frequent first): head_on T3: 22.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 16, not started because one was in force 0.

## head_on_fast

`configs/scenarios/wide_corridor_head_on.yaml`. As head_on, both at Huber2014's fast speed, 1.78 m/s (below the scenario's max_speed of 2.0).

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, the first of a crowd of 100 at exact shares). Per seed, mean: n 2, age_65_and_over 0.367, mobility_aid_cane 0.133, load_large_suitcase 0.033, distraction_phone 0.167, assertiveness_holds_ground 1.033.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 13.333 | 0.011 | 0 of 30 | 0 | 1.47 | – |
| `sidestep_right` | 0 | 0 | 13.333 | 0.011 | 0 of 30 | 1 | 1.487 | – |
| `fragile_alone` | 0.733 | 0 | 13.182 | 0.118 | 0 of 30 | 0.267 | 1.496 | – |
| `both_runnable` | 0 | 0 | 13.182 | 0.118 | 0 of 30 | 1 | 1.281 | – |
| `reference_default` | 1 | 0 | 13.25 | 0.011 | 0 of 30 | 1 | 1.48 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `fragile_alone`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 8/0/22, p = 0.00781; throughput_agents_per_min 0/8/22, p = 0.00781; mean_delay_s 0/8/22, p = 0.00781; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `both_runnable`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/8/22, p = 0.00781; mean_delay_s 0/8/22, p = 0.00781; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- Uncovered conflicts under `fragile_alone` (pairs, all seeds; most frequent first): head_on T3: 22.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 16, not started because one was in force 0.

## head_on_cane

`configs/scenarios/wide_corridor_head_on.yaml`. Two people head-on in a 1.75 m corridor, at 1.3 m/s; exactly one walks with a cane (agent seed % 2), drawn from the cane holders of a realistic crowd of 1,000, the other from its people without a cane.


People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, exactly one person with mobility_aid cane drawn from a crowd of 1000 at exact shares, the others from its people without). Per seed, mean: n 2, age_65_and_over 1.133, mobility_aid_cane 1, load_large_suitcase 0, distraction_phone 0.167, assertiveness_holds_ground 0.967.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 9.748 | 0.002 | 0 of 30 | 0 | 1.174 | – |
| `sidestep_right` | 0 | 0 | 9.756 | -0.008 | 0 of 30 | 1 | 1.213 | – |
| `fragile_alone` | 0 | 0 | 9.375 | 0.492 | 0 of 30 | 1 | 1.12 | – |
| `both_runnable` | 0 | 0 | 9.375 | 0.492 | 0 of 30 | 1 | 1.006 | – |
| `reference_default` | 1 | 0 | 9.721 | -0.034 | 0 of 30 | 1 | 1.221 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 3/0/27, p = 0.25; mean_delay_s 3/0/27, p = 0.25; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `fragile_alone`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `both_runnable`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.

Copied into the run's own staging database: 5 rule file(s), byte for byte (`rule_db_staging/MANIFEST.json`).
