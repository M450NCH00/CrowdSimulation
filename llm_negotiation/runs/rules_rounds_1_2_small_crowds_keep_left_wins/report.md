# rules_rounds_1_2_small_crowds_keep_left_wins: the rule set against plain ORCA

Machine-written by `negsim.ruleset_eval` (issue #74, RF-18). Method: `docs/rule-set-evaluation.md`. paired seeds per scenario: corridor_3_3 30, passage_3_3 30, baseline `orca_perturbed_v1`, sign test at p < 0.05, verdict rule 2 (`docs/rule-set-evaluation.md`, section 3).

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
| corridor_3_3 (realistic) | trade-off |
| passage_3_3 (realistic) | harms |

## corridor_3_3

`configs/scenarios/bidirectional_flow.yaml`. Round 1's corridor (1.75 m wide, Moussaid et al. 2009's) met by 3 people from each end, people at sourced shares.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 6, age_65_and_over 0, mobility_aid_cane 0, load_large_suitcase 0, distraction_phone 1, assertiveness_holds_ground 3.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 9 | 0 | 9.354 | -0.014 | 0 of 30 | 0 | 0.837 | 0.511 / 0.489 |
| `rounds_1_2_keep_left_wins` | 2.533 | 0 | 9.33 | 0.085 | 0 of 30 | 9 | 1.079 | 1 / 0 |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `rounds_1_2_keep_left_wins`: **trade-off** (fewer severe conflicts, but worse throughput_agents_per_min and mean_delay_s). severe_conflicts 30/0/0, p = 0; throughput_agents_per_min 1/29/0, p = 0; mean_delay_s 1/29/0, p = 0; collided_pairs 0/0/30, p = 1; collision_episodes 0/0/30, p = 1.

## passage_3_3

`configs/scenarios/passage_crowd_v1.yaml`. Round 2's passage (0.8 m wide, 4 m long, placeholders) met by 3 people from each end, people at sourced shares.

People: `configs/populations/singapore_street_v1.yaml` (realistic, quotas). Per seed, mean: n 6, age_65_and_over 0, mobility_aid_cane 0, load_large_suitcase 0, distraction_phone 1, assertiveness_holds_ground 3.

| Arm | Severe conflicts | Collisions | Throughput /min | Delay s | Gridlocked | Rule matches | ms/step | Left / right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| `plain` | 9.533 | 0 | 9.552 | 11.983 | 0 of 30 | 0 | 1.062 | – |
| `rounds_1_2_keep_left_wins` | 5.567 | 0.167 | 8.122 | 8.867 | 7 of 30 | 21.2 | 1.627 | – |

Means over the seeds. Tests (better / worse / tied seeds, p):

- `rounds_1_2_keep_left_wins`: **harms** (gridlocked on seed(s) [30901, 30904, 30905, 30907, 30915, 30916, 30927], where plain ORCA did not; more collided pairs than plain ORCA). severe_conflicts 29/0/1, p = 0; throughput_agents_per_min 11/19/0, p = 0.2; mean_delay_s 20/10/0, p = 0.0987; collided_pairs 0/12/18, p = 0.000488; collision_episodes 0/5/25, p = 0.0625.
- Uncovered conflicts under `rounds_1_2_keep_left_wins` (pairs, all seeds; most frequent first): single_file_segment T4: 3, crossing T4: 1.
  Rule conflicts: 95 pairs matched by several rules, 0 ambiguous matches, 360 cross-pair conflicts; plans started 360, not started because one was in force 739.

Copied into the run's own staging database: 9 rule file(s), byte for byte (`rule_db_staging/MANIFEST.json`).
