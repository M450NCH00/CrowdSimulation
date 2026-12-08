# rf66_flow_density: the rule set against plain ORCA

Machine-written by `negsim.ruleset_eval` (issue #74, RF-18). Method: `docs/rule-set-evaluation.md`. paired seeds per scenario: flow_15 10, flow_75 10, baseline `orca_perturbed_v1`, sign test at p < 0.05, verdict rule 2 (`docs/rule-set-evaluation.md`, section 3).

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
| flow_15 (realistic) | not used | helps |
| flow_75 (realistic) | not used | helps |

| Rule | Arm | flow_15 | flow_75 | Realistic | Of record (realistic) | Flag |
| --- | --- | --- | --- | --- | --- | --- |
| `ext_head_on_4fbf705e5f` | `keep_left` | not used | not used | not used | **not used** | – |
| `ext_head_on_47a47cc01b` | `sidestep_right` | helps | helps | helps | **helps** | – |

A rule's verdict of record comes from its realistic scenarios; a stress scenario shows whether it works where it applies, and is never a verdict of record on its own (the user's decision of 2026-10-27, issue #112). `harms_where_common`: the rule harms in a stress scenario but not by its verdict of record, flagged for RF-14 (the user's decision of 2026-10-27).

## flow_15

`configs/scenarios/bidirectional_flow.yaml`. The two-way flow, 15 + 15, people at sourced shares.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 30, age_65_and_over 7, mobility_aid_cane 1, load_large_suitcase 0, distraction_phone 3, assertiveness_holds_ground 15.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 81.7 | 9.8 | 41.742 | 0.544 | 0 of 10 | 0 | 8.043 | 0.5 / 0.5 |
| `keep_left` | 81.7 | 9.8 | 41.742 | 0.544 | 0 of 10 | 0 | 17.441 | 0.5 / 0.5 |
| `sidestep_right` | 42.9 | 2.6 | 45.387 | 0.547 | 0 of 10 | 225.2 | 13.194 | 0.433 / 0.567 |
| `reference_default` | 53.5 | 9.2 | 35.427 | 2.38 | 0 of 10 | 595.3 | 18.15 | 0.523 / 0.477 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/0/10, p = 1; mean_delay_s 0/0/10, p = 1; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 6/4/0, p = 0.754; mean_delay_s 4/6/0, p = 0.754; collided_pairs 10/0/0, p = 0.00195; collision_episodes 10/0/0, p = 0.00195.
- Uncovered conflicts under `keep_left` (pairs, all seeds; most frequent first): head_on T3: 644, overtaking T2: 330, head_on T2: 197, head_on T4: 89, overtaking T3: 77, overtaking T1: 19.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `sidestep_right` (pairs, all seeds; most frequent first): overtaking T1: 207, overtaking T3: 184, overtaking T2: 55, overtaking T4: 17.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 304, not started because one was in force 4200.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): overtaking T2: 71.
  Rule conflicts: 112 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

## flow_75

`configs/scenarios/bidirectional_flow.yaml`. The two-way flow, 75 + 75, people at sourced shares.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 150, age_65_and_over 32, mobility_aid_cane 5, load_large_suitcase 2, distraction_phone 13, assertiveness_holds_ground 75.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 1634.2 | 612.1 | 103.644 | 8.111 | 2 of 10 | 0 | 58.453 | 0.518 / 0.482 |
| `keep_left` | 1634.2 | 612.1 | 103.644 | 8.111 | 2 of 10 | 0 | 103.432 | 0.518 / 0.482 |
| `sidestep_right` | 424.1 | 190.9 | 218.091 | 1.252 | 0 of 10 | 5531.9 | 158.375 | 0.201 / 0.799 |
| `reference_default` | 1122.6 | 1343 | 85.686 | 21.121 | 3 of 10 | 33579.4 | 159.091 | 0.792 / 0.208 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `keep_left`: **not used** (no rule of the set matched on any seed). severe_conflicts 0/0/10, p = 1; throughput_agents_per_min 0/0/10, p = 1; mean_delay_s 0/0/10, p = 1; collided_pairs 0/0/10, p = 1; collision_episodes 0/0/10, p = 1.
- `sidestep_right`: **helps** (fewer severe conflicts, and neither throughput nor delay worse, nor collisions). severe_conflicts 10/0/0, p = 0.00195; throughput_agents_per_min 10/0/0, p = 0.00195; mean_delay_s 5/5/0, p = 1; collided_pairs 6/3/1, p = 0.508; collision_episodes 4/6/0, p = 0.754.
- Uncovered conflicts under `keep_left` (pairs, all seeds; most frequent first): overtaking T2: 15598, head_on T3: 11395, head_on T2: 7574, overtaking T4: 2093, overtaking T3: 1482, head_on T4: 1289.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.
- Uncovered conflicts under `sidestep_right` (pairs, all seeds; most frequent first): overtaking T1: 2283, overtaking T3: 1748, overtaking T4: 1164.
  Rule conflicts: 0 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 10517, not started because one was in force 100121.
- Uncovered conflicts under `reference_default` (pairs, all seeds; most frequent first): none T2: 409, overtaking T2: 321, crossing T2: 128, crossing T3: 4.
  Rule conflicts: 32264 pairs matched by several rules, 0 ambiguous matches, 0 cross-pair conflicts; plans started 0, not started because one was in force 0.

Copied into the run's own staging database: 4 rule file(s), byte for byte (`rule_db_staging/MANIFEST.json`).
