# rf67_head_on: the rule set against plain ORCA

Machine-written by `negsim.ruleset_eval` (issue #74, RF-18). Method: `docs/rule-set-evaluation.md`. paired seeds per scenario: head_on 30, head_on_slow 30, head_on_normal 30, head_on_fast 30, head_on_cane 30, baseline `orca_perturbed_v1`, sign test at p < 0.05, verdict rule 2 (`docs/rule-set-evaluation.md`, section 3).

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
| head_on (realistic) | trade-off | helps | helps |
| head_on_slow (realistic) | helps | helps | helps |
| head_on_normal (realistic) | trade-off | helps | helps |
| head_on_fast (realistic) | trade-off | helps | helps |
| head_on_cane (realistic) | trade-off | helps | helps |

| Rule | Arm | head_on | head_on_slow | head_on_normal | head_on_fast | head_on_cane | Realistic | Of record (realistic) | Flag |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `ext_head_on_4fbf705e5f` | `keep_left` | trade-off | helps | trade-off | trade-off | trade-off | helps | **helps** | – |
| `ext_head_on_47a47cc01b` | `sidestep_right` | helps | helps | helps | helps | helps | helps | **helps** | – |
| `hand_head_on_keep_left_no_speed` | `keep_left_no_speed` | helps | helps | helps | helps | helps | helps | **helps** | – |

A rule's verdict of record comes from its realistic scenarios; a stress scenario shows whether it works where it applies, and is never a verdict of record on its own (the user's decision of 2026-10-27, issue #112). `harms_where_common`: the rule harms in a stress scenario but not by its verdict of record, flagged for RF-14 (the user's decision of 2026-10-27).

## head_on

`configs/scenarios/wide_corridor_head_on.yaml`. Two people head-on in a 1.75 m corridor, at 1.3 m/s, drawn from a realistic crowd.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, the first of a crowd of 100 at exact shares). Per seed, mean: n 2, age_65_and_over 0.367, mobility_aid_cane 0.133, load_large_suitcase 0.033, distraction_phone 0.167, assertiveness_holds_ground 1.033.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 9.748 | 0.002 | 0 of 30 | 0 | 0.897 | – |
| `keep_left` | 0 | 0 | 9.677 | 0.092 | 0 of 30 | 1 | 0.903 | – |
| `keep_left_no_speed` | 0 | 0 | 9.756 | -0.008 | 0 of 30 | 1 | 0.9 | – |
| `sidestep_right` | 0 | 0 | 9.756 | -0.008 | 0 of 30 | 1 | 0.917 | – |
| `reference_default` | 1 | 0 | 9.702 | -0.023 | 0 of 30 | 1 | 0.964 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/27/3, p = 0; mean_delay_s 0/27/3, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `keep_left_no_speed`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 3/0/27, p = 0.25; mean_delay_s 3/0/27, p = 0.25; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 3/0/27, p = 0.25; mean_delay_s 3/0/27, p = 0.25; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.

## head_on_slow

`configs/scenarios/wide_corridor_head_on.yaml`. As head_on, both at Huber2014's slow speed, 1.15 m/s.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, the first of a crowd of 100 at exact shares). Per seed, mean: n 2, age_65_and_over 0.367, mobility_aid_cane 0.133, load_large_suitcase 0.033, distraction_phone 0.167, assertiveness_holds_ground 1.033.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 8.617 | 0.014 | 0 of 30 | 0 | 0.878 | – |
| `keep_left` | 0 | 0 | 8.633 | -0.013 | 0 of 30 | 1 | 0.909 | – |
| `keep_left_no_speed` | 0 | 0 | 8.633 | -0.013 | 0 of 30 | 1 | 0.827 | – |
| `sidestep_right` | 0 | 0 | 8.633 | -0.013 | 0 of 30 | 1 | 0.907 | – |
| `reference_default` | 1 | 0 | 8.583 | -0.021 | 0 of 30 | 1 | 0.922 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 8/0/22, p = 0.00781; mean_delay_s 8/0/22, p = 0.00781; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `keep_left_no_speed`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 8/0/22, p = 0.00781; mean_delay_s 8/0/22, p = 0.00781; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 8/0/22, p = 0.00781; mean_delay_s 8/0/22, p = 0.00781; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.

## head_on_normal

`configs/scenarios/wide_corridor_head_on.yaml`. As head_on, both at Huber2014's normal speed, 1.42 m/s.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, the first of a crowd of 100 at exact shares). Per seed, mean: n 2, age_65_and_over 0.367, mobility_aid_cane 0.133, load_large_suitcase 0.033, distraction_phone 0.167, assertiveness_holds_ground 1.033.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 10.62 | 0.032 | 0 of 30 | 0 | 1.144 | – |
| `keep_left` | 0 | 0 | 10.526 | 0.132 | 0 of 30 | 1 | 1.136 | – |
| `keep_left_no_speed` | 0 | 0 | 10.62 | 0.032 | 0 of 30 | 1 | 1.127 | – |
| `sidestep_right` | 0 | 0 | 10.62 | 0.032 | 0 of 30 | 1 | 1.102 | – |
| `reference_default` | 1 | 0 | 10.602 | -0.008 | 0 of 30 | 1 | 1.16 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `keep_left_no_speed`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.

## head_on_fast

`configs/scenarios/wide_corridor_head_on.yaml`. As head_on, both at Huber2014's fast speed, 1.78 m/s (below the scenario's max_speed of 2.0).

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, the first of a crowd of 100 at exact shares). Per seed, mean: n 2, age_65_and_over 0.367, mobility_aid_cane 0.133, load_large_suitcase 0.033, distraction_phone 0.167, assertiveness_holds_ground 1.033.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 13.333 | 0.011 | 0 of 30 | 0 | 1.194 | – |
| `keep_left` | 0 | 0 | 12.903 | 0.311 | 0 of 30 | 1 | 1.146 | – |
| `keep_left_no_speed` | 0 | 0 | 13.333 | 0.011 | 0 of 30 | 1 | 1.185 | – |
| `sidestep_right` | 0 | 0 | 13.333 | 0.011 | 0 of 30 | 1 | 1.246 | – |
| `reference_default` | 1 | 0 | 13.25 | 0.011 | 0 of 30 | 1 | 1.22 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/30/0, p = 0; mean_delay_s 0/30/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `keep_left_no_speed`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/0/30, p = 1; mean_delay_s 0/0/30, p = 1; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.

## head_on_cane

`configs/scenarios/wide_corridor_head_on.yaml`. Two people head-on in a 1.75 m corridor, at 1.3 m/s; exactly one walks with a cane (agent seed % 2), drawn from the cane holders of a realistic crowd of 1,000, the other from its people without a cane.


People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas, exactly one person with mobility_aid cane drawn from a crowd of 1000 at exact shares, the others from its people without). Per seed, mean: n 2, age_65_and_over 1.133, mobility_aid_cane 1, load_large_suitcase 0, distraction_phone 0.167, assertiveness_holds_ground 0.967.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1 | 0 | 9.748 | 0.002 | 0 of 30 | 0 | 0.935 | – |
| `keep_left` | 0 | 0 | 9.677 | 0.092 | 0 of 30 | 1 | 1.022 | – |
| `keep_left_no_speed` | 0 | 0 | 9.756 | -0.008 | 0 of 30 | 1 | 0.987 | – |
| `sidestep_right` | 0 | 0 | 9.756 | -0.008 | 0 of 30 | 1 | 1.053 | – |
| `reference_default` | 1 | 0 | 9.721 | -0.034 | 0 of 30 | 1 | 1.061 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 0/27/3, p = 0; mean_delay_s 0/27/3, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `keep_left_no_speed`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 3/0/27, p = 0.25; mean_delay_s 3/0/27, p = 0.25; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.
- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 3/0/27, p = 0.25; mean_delay_s 3/0/27, p = 0.25; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.

Copied into the run's own staging database: 5 rule file(s), byte for byte (`rule_db_staging/MANIFEST.json`).
