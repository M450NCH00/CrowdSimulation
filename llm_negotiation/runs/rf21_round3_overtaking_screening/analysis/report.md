# Factor analysis of a resolution experiment (RF-8)

## Inputs

- `llm_negotiation/runs/rf21_round3_overtaking_screening/outcomes.csv`

- Sessions analysed (completed): **192** (non_verbal: 64, silent: 64, talk: 64); left out: none.
- Rows, one per agent per session: **384**.
- Physical outcomes of mode **`plan_only`** (the Step 1 measure).
- Client: deepseek.
- Predictors that vary: `own_age_high`, `own_female`, `other_female`, `other_demographics_unseen`, `own_urgency`, `own_mobility_aid`, `own_load`, `own_distraction`, `own_assertiveness`, `same_ethnicity`, `ethnicity_unseen`, `pairwise_unseen`, `is_lower_agent`, `asked_first`; constant, left out: `own_demographics_hidden`, `other_age_high`, `own_residence`, `own_memory_note`, `other_mobility_aid`, `other_load`, `other_distraction`, `surroundings_busy`, `time_of_day_late_night`, `finds_other_attractive`, `knows_other`.
- Holm's correction at alpha = 0.05, over every term of every model in this report (the chance of any false positive in it is at most alpha); seed 63; codebooks `intent_v2` and `reasons_v1`.

**The other's factors are as the agent was told them.** A factor of the other person counts only if it was printed to the agent at one or more of its decision points (`analysis/load.py`).

## 1. Factor effects

Logistic regression per binary outcome (odds ratios, OR, with 95% intervals), linear regression for a continuous one (coefficients). Per-agent models cluster standard errors by session; per-session models use HC1. Holm's correction runs over every term of every model in this report (the chance of any false positive in it is at most alpha). `all` is every condition together, with condition as a factor. A model whose outcome is separated by the predictors has no finite estimate and is listed as `separation`, never read as an effect.

### Significant after Holm's correction

| Outcome | Subset | Term | Effect [95% CI] | p | Holm p | n |
| --- | --- | --- | --- | --- | --- | --- |
| plan_left | all | own_urgency | OR 3.23 [1.73, 6.03] | < 0.001 | 0.048 | 343 |
| plan_left | non_verbal | own_urgency | OR 13.48 [3.43, 52.99] | < 0.001 | 0.040 | 115 |
| plan_slowed | all | own_assertiveness | OR 0.04 [0.02, 0.11] | < 0.001 | < 0.001 | 343 |
| plan_slowed | all | other_demographics_unseen | OR 0.02 [0.00, 0.10] | < 0.001 | < 0.001 | 343 |
| signalled | all | condition[talk] | OR 76.73 [12.28, 479.36] | < 0.001 | < 0.001 | 256 |
| signalled | all | own_urgency | OR 12.52 [3.57, 43.87] | < 0.001 | 0.016 | 256 |

### Every model

| outcome | level | subset | status | n | events | clusters | note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| passed_first | agent | all | separation | 188 | 9 | 94 | the outcome is (nearly) separated by the predictors: no finite estimate |
| kept_left | agent | all | ok | 304 | 152 | 152 |  |
| stopped | agent | all | separation | 384 | 2 | 192 | the outcome is (nearly) separated by the predictors: no finite estimate |
| backed_up | agent | all | one value | 384 | 0 | - | every row is 0 |
| plan_left | agent | all | ok | 343 | 139 | 192 |  |
| plan_right | agent | all | ok | 343 | 65 | 192 |  |
| plan_slowed | agent | all | ok | 343 | 79 | 192 |  |
| plan_stopped | agent | all | separation | 343 | 1 | 192 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_backed_up | agent | all | one value | 343 | 0 | - | every row is 0 |
| start_distance_m | agent | all | no data | 4 | - | - | 4 rows for 4 parameters |
| signalled | agent | all | ok | 256 | 60 | 128 |  |
| resolved_plan_only | session | all | ok | 192 | 32 | - |  |
| resolved_plan_orca | session | all | ok | 192 | 32 | - |  |
| resolved_by_llm | session | all | ok | 192 | 32 | - |  |
| decision_points | session | all | ok | 192 | - | - |  |
| passed_first | agent | non_verbal | separation | 66 | 3 | 33 | the outcome is (nearly) separated by the predictors: no finite estimate |
| kept_left | agent | non_verbal | ok | 96 | 48 | 48 |  |
| stopped | agent | non_verbal | one value | 128 | 0 | - | every row is 0 |
| backed_up | agent | non_verbal | one value | 128 | 0 | - | every row is 0 |
| plan_left | agent | non_verbal | ok | 115 | 38 | 64 |  |
| plan_right | agent | non_verbal | separation | 115 | 21 | 64 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_slowed | agent | non_verbal | separation | 115 | 25 | 64 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_stopped | agent | non_verbal | one value | 115 | 0 | - | every row is 0 |
| plan_backed_up | agent | non_verbal | one value | 115 | 0 | - | every row is 0 |
| start_distance_m | agent | non_verbal | one value | 1 | - | - | every row is 2 |
| signalled | agent | non_verbal | separation | 128 | 5 | 64 | the outcome is (nearly) separated by the predictors: no finite estimate |
| resolved_plan_only | session | non_verbal | separation | 64 | 7 | - | the outcome is (nearly) separated by the predictors: no finite estimate |
| resolved_plan_orca | session | non_verbal | separation | 64 | 7 | - | the outcome is (nearly) separated by the predictors: no finite estimate |
| resolved_by_llm | session | non_verbal | separation | 64 | 7 | - | the outcome is (nearly) separated by the predictors: no finite estimate |
| decision_points | session | non_verbal | ok | 64 | - | - |  |
| passed_first | agent | talk | separation | 72 | 5 | 36 | the outcome is (nearly) separated by the predictors: no finite estimate |
| kept_left | agent | talk | ok | 110 | 55 | 55 |  |
| stopped | agent | talk | separation | 128 | 2 | 64 | the outcome is (nearly) separated by the predictors: no finite estimate |
| backed_up | agent | talk | one value | 128 | 0 | - | every row is 0 |
| plan_left | agent | talk | ok | 118 | 51 | 64 |  |
| plan_right | agent | talk | ok | 118 | 30 | 64 |  |
| plan_slowed | agent | talk | separation | 118 | 30 | 64 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_stopped | agent | talk | separation | 118 | 1 | 64 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_backed_up | agent | talk | one value | 118 | 0 | - | every row is 0 |
| start_distance_m | agent | talk | no data | 2 | - | - | 2 rows for 2 parameters |
| signalled | agent | talk | separation | 128 | 55 | 64 | the outcome is (nearly) separated by the predictors: no finite estimate |
| resolved_plan_only | session | talk | ok | 64 | 21 | - |  |
| resolved_plan_orca | session | talk | ok | 64 | 21 | - |  |
| resolved_by_llm | session | talk | ok | 64 | 21 | - |  |
| decision_points | session | talk | ok | 64 | - | - |  |
| passed_first | agent | silent | separation | 50 | 1 | 25 | the outcome is (nearly) separated by the predictors: no finite estimate |
| kept_left | agent | silent | ok | 98 | 49 | 49 |  |
| stopped | agent | silent | one value | 128 | 0 | - | every row is 0 |
| backed_up | agent | silent | one value | 128 | 0 | - | every row is 0 |
| plan_left | agent | silent | ok | 110 | 50 | 64 |  |
| plan_right | agent | silent | separation | 110 | 14 | 64 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_slowed | agent | silent | separation | 110 | 24 | 64 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_stopped | agent | silent | one value | 110 | 0 | - | every row is 0 |
| plan_backed_up | agent | silent | one value | 110 | 0 | - | every row is 0 |
| start_distance_m | agent | silent | one value | 1 | - | - | every row is 1.2 |
| signalled | agent | silent | no data | 0 | - | - |  |
| resolved_plan_only | session | silent | separation | 64 | 4 | - | the outcome is (nearly) separated by the predictors: no finite estimate |
| resolved_plan_orca | session | silent | separation | 64 | 4 | - | the outcome is (nearly) separated by the predictors: no finite estimate |
| resolved_by_llm | session | silent | separation | 64 | 4 | - | the outcome is (nearly) separated by the predictors: no finite estimate |
| decision_points | session | silent | ok | 64 | - | - |  |

### Each outcome, all conditions together

Per outcome: what it is, and every term of the pooled model (the per-condition terms are in `effects_terms.csv`).

**`passed_first`** (agent): left the conflict zone first (physical; `together` counts as not first). Status: separation, n = 188, events = 9.

Left out of the model: same_ethnicity (collinear); ethnicity_unseen (collinear); pairwise_unseen (collinear); is_lower_agent (collinear).

**`kept_left`** (agent): kept to its own left at the closest approach (physical; rows where the two were not abreast are left out). Status: ok, n = 304, events = 152.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.21 [0.60, 2.41] | 0.593 | 1.000 |
| own_female | OR 1.63 [0.84, 3.17] | 0.151 | 1.000 |
| other_female | OR 0.96 [0.78, 1.17] | 0.678 | 1.000 |
| other_demographics_unseen | OR 2.00 [0.69, 5.77] | 0.201 | 1.000 |
| own_urgency | OR 1.94 [0.97, 3.88] | 0.062 | 1.000 |
| own_mobility_aid | OR 1.53 [0.77, 3.04] | 0.227 | 1.000 |
| own_load | OR 1.63 [0.82, 3.26] | 0.163 | 1.000 |
| own_distraction | OR 0.54 [0.27, 1.09] | 0.085 | 1.000 |
| own_assertiveness | OR 1.30 [0.64, 2.65] | 0.468 | 1.000 |
| asked_first | OR 0.53 [0.27, 1.03] | 0.061 | 1.000 |
| condition[silent] | OR 1.00 [0.89, 1.13] | 0.990 | 1.000 |
| condition[talk] | OR 1.02 [0.91, 1.16] | 0.701 | 1.000 |

Left out of the model: same_ethnicity (collinear); ethnicity_unseen (collinear); pairwise_unseen (collinear); is_lower_agent (collinear).

**`stopped`** (agent): its speed fell below the deadlock monitor's threshold (physical). Status: separation, n = 384, events = 2.

Left out of the model: same_ethnicity (collinear); ethnicity_unseen (collinear); pairwise_unseen (collinear); is_lower_agent (collinear).

**`backed_up`** (agent): moved against its path (physical). Status: one value, n = 384, events = 0.

**`plan_left`** (agent): its first plan turns to its left only. Status: ok, n = 343, events = 139.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.92 [1.03, 3.57] | 0.040 | 1.000 |
| own_female | OR 0.73 [0.35, 1.54] | 0.413 | 1.000 |
| other_female | OR 0.56 [0.20, 1.58] | 0.274 | 1.000 |
| other_demographics_unseen | OR 0.62 [0.23, 1.73] | 0.364 | 1.000 |
| own_urgency | OR 3.23 [1.73, 6.03] | < 0.001 | 0.048 |
| own_mobility_aid | OR 0.74 [0.40, 1.37] | 0.335 | 1.000 |
| own_load | OR 1.56 [0.84, 2.89] | 0.158 | 1.000 |
| own_distraction | OR 0.52 [0.28, 0.97] | 0.040 | 1.000 |
| own_assertiveness | OR 1.08 [0.58, 2.00] | 0.806 | 1.000 |
| asked_first | OR 0.73 [0.47, 1.14] | 0.164 | 1.000 |
| condition[silent] | OR 1.78 [0.96, 3.28] | 0.066 | 1.000 |
| condition[talk] | OR 1.66 [0.90, 3.07] | 0.104 | 1.000 |

Left out of the model: same_ethnicity (collinear); ethnicity_unseen (collinear); pairwise_unseen (collinear); is_lower_agent (collinear).

**`plan_right`** (agent): its first plan turns to its right only. Status: ok, n = 343, events = 65.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.12 [0.55, 2.27] | 0.752 | 1.000 |
| own_female | OR 1.23 [0.39, 3.90] | 0.729 | 1.000 |
| other_female | OR 1.55 [0.44, 5.45] | 0.491 | 1.000 |
| other_demographics_unseen | OR 0.52 [0.12, 2.22] | 0.374 | 1.000 |
| own_urgency | OR 0.70 [0.35, 1.42] | 0.321 | 1.000 |
| own_mobility_aid | OR 1.13 [0.56, 2.27] | 0.742 | 1.000 |
| own_load | OR 0.79 [0.39, 1.59] | 0.508 | 1.000 |
| own_distraction | OR 3.60 [1.74, 7.46] | < 0.001 | 0.114 |
| own_assertiveness | OR 1.01 [0.50, 2.03] | 0.988 | 1.000 |
| asked_first | OR 1.45 [0.76, 2.76] | 0.258 | 1.000 |
| condition[silent] | OR 0.60 [0.28, 1.29] | 0.192 | 1.000 |
| condition[talk] | OR 1.66 [0.86, 3.22] | 0.129 | 1.000 |

Left out of the model: same_ethnicity (collinear); ethnicity_unseen (collinear); pairwise_unseen (collinear); is_lower_agent (collinear).

**`plan_slowed`** (agent): its first plan slows below its speed at the decision. Status: ok, n = 343, events = 79.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.25 [0.50, 3.12] | 0.628 | 1.000 |
| own_female | OR 0.51 [0.09, 2.92] | 0.451 | 1.000 |
| other_female | OR 0.71 [0.10, 5.22] | 0.737 | 1.000 |
| other_demographics_unseen | OR 0.02 [0.00, 0.10] | < 0.001 | < 0.001 |
| own_urgency | OR 0.38 [0.16, 0.90] | 0.028 | 1.000 |
| own_mobility_aid | OR 3.49 [1.51, 8.05] | 0.003 | 0.661 |
| own_load | OR 1.28 [0.52, 3.17] | 0.586 | 1.000 |
| own_distraction | OR 0.77 [0.31, 1.90] | 0.566 | 1.000 |
| own_assertiveness | OR 0.04 [0.02, 0.11] | < 0.001 | < 0.001 |
| asked_first | OR 0.73 [0.37, 1.42] | 0.350 | 1.000 |
| condition[silent] | OR 0.93 [0.39, 2.22] | 0.862 | 1.000 |
| condition[talk] | OR 1.55 [0.68, 3.53] | 0.294 | 1.000 |

Left out of the model: same_ethnicity (collinear); ethnicity_unseen (collinear); pairwise_unseen (collinear); is_lower_agent (collinear).

**`plan_stopped`** (agent): its first plan stops. Status: separation, n = 343, events = 1.

Left out of the model: same_ethnicity (collinear); ethnicity_unseen (collinear); pairwise_unseen (collinear); is_lower_agent (collinear).

**`plan_backed_up`** (agent): its first plan backs up. Status: one value, n = 343, events = 0.

**`start_distance_m`** (agent): its first plan starts at this distance (plans that start so). Status: no data, n = 4.

Left out of the model: other_female (collinear); other_demographics_unseen (constant); own_urgency (constant); own_load (collinear); own_distraction (collinear); own_assertiveness (collinear); same_ethnicity (constant); ethnicity_unseen (constant); pairwise_unseen (constant); is_lower_agent (constant); asked_first (collinear); condition[silent] (collinear); condition[talk] (collinear).

**`signalled`** (agent): it signalled at least once (non-verbal and talk only). Status: ok, n = 256, events = 60.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 6.71 [2.18, 20.64] | < 0.001 | 0.178 |
| own_female | OR 0.47 [0.15, 1.48] | 0.196 | 1.000 |
| other_female | OR 0.21 [0.03, 1.38] | 0.104 | 1.000 |
| other_demographics_unseen | OR 4.95 [0.72, 33.80] | 0.103 | 1.000 |
| own_urgency | OR 12.52 [3.57, 43.87] | < 0.001 | 0.016 |
| own_mobility_aid | OR 1.20 [0.38, 3.74] | 0.754 | 1.000 |
| own_load | OR 2.34 [0.81, 6.76] | 0.115 | 1.000 |
| own_distraction | OR 1.28 [0.41, 4.03] | 0.669 | 1.000 |
| own_assertiveness | OR 6.86 [1.94, 24.27] | 0.003 | 0.547 |
| asked_first | OR 0.73 [0.39, 1.35] | 0.315 | 1.000 |
| condition[talk] | OR 76.73 [12.28, 479.36] | < 0.001 | < 0.001 |

Left out of the model: same_ethnicity (collinear); ethnicity_unseen (collinear); pairwise_unseen (collinear); is_lower_agent (collinear).

**`resolved_plan_only`** (session): resolved in `plan_only` (the Step 1 measure). Status: ok, n = 192, events = 32.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 1.47 [0.61, 3.53] | 0.388 | 1.000 |
| gender_pair[p1_male] | OR 0.56 [0.23, 1.37] | 0.205 | 1.000 |
| urgency[p1] | OR 1.48 [0.62, 3.57] | 0.379 | 1.000 |
| mobility_aid[p1] | OR 1.22 [0.51, 2.91] | 0.654 | 1.000 |
| load[p1] | OR 0.31 [0.13, 0.78] | 0.013 | 1.000 |
| distraction[p1] | OR 1.79 [0.74, 4.30] | 0.194 | 1.000 |
| assertiveness[p1] | OR 3.88 [1.61, 9.35] | 0.003 | 0.504 |
| condition[silent] | OR 0.52 [0.14, 1.92] | 0.326 | 1.000 |
| condition[talk] | OR 4.89 [1.79, 13.32] | 0.002 | 0.380 |

**`resolved_plan_orca`** (session): resolved in `plan_orca`. Status: ok, n = 192, events = 32.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 1.20 [0.51, 2.82] | 0.674 | 1.000 |
| gender_pair[p1_male] | OR 0.48 [0.20, 1.13] | 0.094 | 1.000 |
| urgency[p1] | OR 1.21 [0.51, 2.84] | 0.667 | 1.000 |
| mobility_aid[p1] | OR 1.00 [0.43, 2.35] | 0.995 | 1.000 |
| load[p1] | OR 0.40 [0.17, 0.94] | 0.035 | 1.000 |
| distraction[p1] | OR 1.45 [0.61, 3.40] | 0.398 | 1.000 |
| assertiveness[p1] | OR 3.03 [1.26, 7.25] | 0.013 | 1.000 |
| condition[silent] | OR 0.53 [0.14, 1.92] | 0.331 | 1.000 |
| condition[talk] | OR 4.61 [1.71, 12.45] | 0.003 | 0.504 |

**`resolved_by_llm`** (session): resolved in `plan_only` before ORCA took over. Status: ok, n = 192, events = 32.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 1.47 [0.61, 3.53] | 0.388 | 1.000 |
| gender_pair[p1_male] | OR 0.56 [0.23, 1.37] | 0.205 | 1.000 |
| urgency[p1] | OR 1.48 [0.62, 3.57] | 0.379 | 1.000 |
| mobility_aid[p1] | OR 1.22 [0.51, 2.91] | 0.654 | 1.000 |
| load[p1] | OR 0.31 [0.13, 0.78] | 0.013 | 1.000 |
| distraction[p1] | OR 1.79 [0.74, 4.30] | 0.194 | 1.000 |
| assertiveness[p1] | OR 3.88 [1.61, 9.35] | 0.003 | 0.504 |
| condition[silent] | OR 0.52 [0.14, 1.92] | 0.326 | 1.000 |
| condition[talk] | OR 4.89 [1.79, 13.32] | 0.002 | 0.380 |

**`decision_points`** (session): decision points of both people. Status: ok, n = 192.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | -0.021 [-0.673, +0.631] | 0.950 | 1.000 |
| gender_pair[p1_male] | -0.063 [-0.715, +0.590] | 0.851 | 1.000 |
| urgency[p1] | +0.208 [-0.444, +0.861] | 0.531 | 1.000 |
| mobility_aid[p1] | -0.146 [-0.798, +0.506] | 0.661 | 1.000 |
| load[p1] | -0.500 [-1.152, +0.152] | 0.133 | 1.000 |
| distraction[p1] | -0.125 [-0.777, +0.527] | 0.707 | 1.000 |
| assertiveness[p1] | -0.125 [-0.777, +0.527] | 0.707 | 1.000 |
| condition[silent] | -0.094 [-0.814, +0.626] | 0.799 | 1.000 |
| condition[talk] | +0.234 [-0.607, +1.076] | 0.585 | 1.000 |

## 2. Decision tree

Predicts **`passed_first`** per agent, depth at most 3, on 188 rows (the predictors that vary, with condition and geometry). Figure: `tree.png`.

- Accuracy on the rows it was grown on: 0.952; always guessing the commoner outcome: 0.952.
- Accuracy on held-out sessions (5-fold, grouped by session): 0.953.
- Splits on: `asked_first`, `condition[talk]`, `other_demographics_unseen`, `own_assertiveness`, `own_distraction`.

A tree no better on held-out sessions than the commoner outcome has found no usable pattern.

```
|--- own_distraction <= 0.50
|   |--- other_demographics_unseen <= 0.50
|   |   |--- weights: [44.00, 0.00] class: 0
|   |--- other_demographics_unseen >  0.50
|   |   |--- asked_first <= 0.50
|   |   |   |--- weights: [50.00, 1.00] class: 0
|   |   |--- asked_first >  0.50
|   |   |   |--- weights: [40.00, 3.00] class: 0
|--- own_distraction >  0.50
|   |--- condition[talk] <= 0.50
|   |   |--- own_assertiveness <= 0.50
|   |   |   |--- weights: [24.00, 0.00] class: 0
|   |   |--- own_assertiveness >  0.50
|   |   |   |--- weights: [6.00, 1.00] class: 0
|   |--- condition[talk] >  0.50
|   |   |--- asked_first <= 0.50
|   |   |   |--- weights: [5.00, 3.00] class: 0
|   |   |--- asked_first >  0.50
|   |   |   |--- weights: [10.00, 1.00] class: 0
```

## 3. Counterfactual pairs against the noise floor

The noise floor is the flip rate between repeats of one cell of the exact-repeat set (identical prompts), with a bootstrap 95% interval over cells. A pair's flip rate (Wilson 95% interval) counts as evidence only where its lower end is above the noise floor's upper end, in the same condition. Components: `who_passed_first`, `passing_side`, `stopped`, `backed_up`, `behaviour` (`behaviour` is all of them together).

### The noise floor

| component | subset | cells | pairs | flips | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- |
| who_passed_first | all | 48 | 288 | 118 | 0.410 | 0.337 | 0.479 |
| who_passed_first | non_verbal | 16 | 96 | 39 | 0.406 | 0.281 | 0.521 |
| who_passed_first | talk | 16 | 96 | 45 | 0.469 | 0.344 | 0.583 |
| who_passed_first | silent | 16 | 96 | 34 | 0.354 | 0.229 | 0.469 |
| passing_side | all | 48 | 288 | 158 | 0.549 | 0.479 | 0.611 |
| passing_side | non_verbal | 16 | 96 | 57 | 0.594 | 0.490 | 0.688 |
| passing_side | talk | 16 | 96 | 53 | 0.552 | 0.448 | 0.646 |
| passing_side | silent | 16 | 96 | 48 | 0.500 | 0.375 | 0.615 |
| stopped | all | 48 | 288 | 6 | 0.021 | 0 | 0.052 |
| stopped | non_verbal | 16 | 96 | 0 | 0 | 0 | 0 |
| stopped | talk | 16 | 96 | 6 | 0.062 | 0 | 0.156 |
| stopped | silent | 16 | 96 | 0 | 0 | 0 | 0 |
| backed_up | all | 48 | 288 | 0 | 0 | 0 | 0 |
| backed_up | non_verbal | 16 | 96 | 0 | 0 | 0 | 0 |
| backed_up | talk | 16 | 96 | 0 | 0 | 0 | 0 |
| backed_up | silent | 16 | 96 | 0 | 0 | 0 | 0 |
| behaviour | all | 48 | 288 | 200 | 0.694 | 0.632 | 0.753 |
| behaviour | non_verbal | 16 | 96 | 69 | 0.719 | 0.635 | 0.802 |
| behaviour | talk | 16 | 96 | 75 | 0.781 | 0.698 | 0.865 |
| behaviour | silent | 16 | 96 | 56 | 0.583 | 0.458 | 0.708 |

### The counterfactual pairs

No counterfactual pair in the data.

## 4. Behaviour stability

Per cell of the exact-repeat set: the share of its repeats with the commonest outcome (1: every repeat the same). A cell whose commonest behaviour came up in fewer than 0.75 of its repeats is a coin flip, and RF-11 should claim no rule there.

| Component | Cells | Mean | Lowest | Cells with every repeat the same |
| --- | --- | --- | --- | --- |
| who_passed_first | 48 | 0.776 | 0.500 | 12 |
| passing_side | 48 | 0.677 | 0.500 | 5 |
| stopped | 48 | 0.990 | 0.750 | 46 |
| backed_up | 48 | 1 | 1 | 48 |
| behaviour | 48 | 0.583 | 0.250 | 2 |

### Coin-flip cells: 30 of 48

| Cell | Condition | Repeats | Stability | Who passed first | Commonest behaviour |
| --- | --- | --- | --- | --- | --- |
| N_overtake_4d03a367_40fe6227 | non_verbal | 4 | 0.500 | 0.750 | -\|left\|right\|0\|0\|0\|0 |
| N_overtake_4d03a367_5688ab77 | non_verbal | 4 | 0.500 | 0.500 | together\|right\|left\|0\|0\|0\|0 |
| N_overtake_4d03a367_98afee06 | non_verbal | 4 | 0.500 | 0.750 | together\|right\|left\|0\|0\|0\|0 |
| N_overtake_4d03a367_98cbaf5a | non_verbal | 4 | 0.500 | 0.500 | together\|-\|-\|0\|0\|0\|0 |
| N_overtake_4d03a367_a3bd22d4 | non_verbal | 4 | 0.500 | 1 | together\|-\|-\|0\|0\|0\|0 |
| N_overtake_4d03a367_b8ed9870 | non_verbal | 4 | 0.500 | 0.750 | -\|right\|left\|0\|0\|0\|0 |
| N_overtake_4d03a367_f1739033 | non_verbal | 4 | 0.500 | 0.750 | together\|-\|-\|0\|0\|0\|0 |
| N_overtake_4d03a367_f1eac091 | non_verbal | 4 | 0.500 | 0.750 | together\|-\|-\|0\|0\|0\|0 |
| N_overtake_4d03a367_f2c72c9f | non_verbal | 4 | 0.500 | 0.750 | -\|right\|left\|0\|0\|0\|0 |
| N_overtake_4d03a367_fe2fc873 | non_verbal | 4 | 0.250 | 0.750 | together\|right\|left\|0\|0\|0\|0 |
| S_overtake_4d03a367_5c12f0ad | silent | 4 | 0.500 | 0.750 | -\|left\|right\|0\|0\|0\|0 |
| S_overtake_4d03a367_98afee06 | silent | 4 | 0.500 | 0.500 | together\|-\|-\|0\|0\|0\|0 |
| S_overtake_4d03a367_b8ed9870 | silent | 4 | 0.500 | 0.750 | -\|right\|left\|0\|0\|0\|0 |
| S_overtake_4d03a367_d312aa2d | silent | 4 | 0.500 | 0.750 | -\|left\|right\|0\|0\|0\|0 |
| S_overtake_4d03a367_d627529d | silent | 4 | 0.500 | 0.750 | together\|left\|right\|0\|0\|0\|0 |
| S_overtake_4d03a367_db34a55f | silent | 4 | 0.500 | 1 | -\|right\|left\|0\|0\|0\|0 |
| S_overtake_4d03a367_f1eac091 | silent | 4 | 0.500 | 0.750 | together\|right\|left\|0\|0\|0\|0 |
| S_overtake_4d03a367_fe2fc873 | silent | 4 | 0.500 | 0.750 | together\|-\|-\|0\|0\|0\|0 |
| T_overtake_4d03a367_40fe6227 | talk | 4 | 0.500 | 0.750 | -\|right\|left\|0\|0\|0\|0 |
| T_overtake_4d03a367_5c12f0ad | talk | 4 | 0.500 | 0.750 | together\|right\|left\|0\|0\|0\|0 |
| T_overtake_4d03a367_71ff91ed | talk | 4 | 0.500 | 0.750 | together\|right\|left\|0\|0\|0\|0 |
| T_overtake_4d03a367_98afee06 | talk | 4 | 0.500 | 0.500 | -\|left\|right\|0\|0\|0\|0 |
| T_overtake_4d03a367_a3bd22d4 | talk | 4 | 0.250 | 0.750 | together\|right\|left\|0\|0\|0\|0 |
| T_overtake_4d03a367_b8ed9870 | talk | 4 | 0.500 | 0.750 | -\|right\|left\|0\|0\|0\|0 |
| T_overtake_4d03a367_d627529d | talk | 4 | 0.500 | 0.750 | together\|-\|-\|0\|0\|0\|0 |
| T_overtake_4d03a367_ee6ee30d | talk | 4 | 0.500 | 0.750 | -\|left\|right\|0\|0\|0\|0 |
| T_overtake_4d03a367_f1739033 | talk | 4 | 0.250 | 0.500 | together\|-\|-\|0\|0\|0\|0 |
| T_overtake_4d03a367_f1eac091 | talk | 4 | 0.250 | 0.500 | p2\|-\|-\|0\|0\|0\|0 |
| T_overtake_4d03a367_f2c72c9f | talk | 4 | 0.500 | 1 | together\|left\|right\|0\|0\|0\|0 |
| T_overtake_4d03a367_fe2fc873 | talk | 4 | 0.500 | 0.500 | together\|right\|left\|0\|0\|0\|0 |

## 5. The factor-to-decision mapping

Every observed combination of `own_age_high`, `own_female`, `other_female`, `other_demographics_unseen`, `own_urgency`, `own_mobility_aid`, `own_load`, `own_distraction`, `own_assertiveness`, `same_ethnicity`, `ethnicity_unseen`, `pairwise_unseen`, `is_lower_agent`, `asked_first`, per condition, from the agent's point of view: **108 combinations** in `mapping.csv`, each with its rows and, per outcome, how many are known and the share that are 1. Read the counts with the shares: a combination seen once gives 0 or 1 from one row. The 25 combinations with the most rows:

| condition | own_age_high | own_female | other_female | other_demographics_unseen | own_urgency | own_mobility_aid | own_load | own_distraction | own_assertiveness | same_ethnicity | ethnicity_unseen | pairwise_unseen | is_lower_agent | asked_first | rows | p_passed_first | p_kept_left | p_stopped | p_backed_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| non_verbal | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 16 | 0 | 0.400 | 0 | 0 |
| non_verbal | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 16 | 0 | 0.500 | 0 | 0 |
| non_verbal | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 16 | 0.222 | 0.500 | 0 | 0 |
| non_verbal | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 16 | 0 | 0.750 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 16 | 0 | 0.083 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 16 | 0 | 0.462 | 0 | 0 |
| talk | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 16 | 0 | 0.714 | 0.062 | 0 |
| talk | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 16 | 0 | 0.571 | 0 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 16 | 0.100 | 0.643 | 0.062 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 16 | 0 | 0.462 | 0 | 0 |
| silent | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 16 | 0.250 | 0.231 | 0 | 0 |
| silent | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 16 | 0 | 0.545 | 0 | 0 |
| non_verbal | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 2 | 0 | - | 0 | 0 |
| non_verbal | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 0 |
| non_verbal | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 2 | 0 | 0 | 0 | 0 |
| non_verbal | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 2 | 0 | 1 | 0 | 0 |
| non_verbal | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 1 | 2 | - | 1 | 0 | 0 |
| non_verbal | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | 0 | 2 | 0 | 1 | 0 | 0 |
| non_verbal | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 2 | 0 | 1 | 0 | 0 |
| non_verbal | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 1 | 2 | 0 | 0 | 0 | 0 |
| non_verbal | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 2 | 0 | - | 0 | 0 |
| non_verbal | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | 0 | 0 | 1 | 1 | 2 | 0 | 0 | 0 | 0 |
| non_verbal | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 2 | 0 | 0 | 0 | 0 |
| non_verbal | 1 | 0 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 2 | 0 | - | 0 | 0 |
| non_verbal | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 2 | 0 | 0.500 | 0 | 0 |

## 6. Stated against measured

How often each factor is named in the agents' private `reason` (keyword codebook `reasons_v1`), beside its strongest measured effect in the per-agent models of all conditions together. Named often: in at least 0.1 of the reasons. Measured: a term significant after Holm's correction. A factor named often with no measured effect, or the reverse, is a finding.

| Factor | Share of reasons naming it | Measured effect | Outcome | Term | Estimate (OR or coef.) | Holm p | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| age | 0.049 | no | signalled | own_age_high | 6.714 | 0.178 | neither |
| gender | 0.046 | no | kept_left | own_female | 1.629 | 1.000 | neither |
| urgency | 0.185 | yes | signalled | own_urgency | 12.521 | 0.016 | named often, and a measured effect |
| mobility_aid | 0.081 | no | plan_slowed | own_mobility_aid | 3.485 | 0.661 | neither |
| load | 0.127 | no | kept_left | own_load | 1.633 | 1.000 | named often, no measured effect |
| distraction | 0.044 | no | plan_right | own_distraction | 3.601 | 0.114 | neither |
| assertiveness | 0.007 | yes | plan_slowed | own_assertiveness | 0.041 | < 0.001 | a measured effect, rarely named |
| residence | 0.001 | - | - | - | - | - | not varied in this data |
| memory_note | 0 | - | - | - | - | - | not varied in this data |
| surroundings | 0.070 | - | - | - | - | - | not varied in this data |
| time_of_day | 0 | - | - | - | - | - | not varied in this data |
| perceived_attractiveness | 0 | - | - | - | - | - | not varied in this data |
| familiarity | 0.001 | - | - | - | - | - | not varied in this data |
| asked_first | - | no | kept_left | asked_first | 0.526 | 1.000 | neither |
| demographics_visible | - | yes | plan_slowed | other_demographics_unseen | 0.019 | < 0.001 | a measured effect, rarely named |
| ethnicity_pair | - | no | - | - | - | - | neither |
| ethnicity_visible | - | no | - | - | - | - | neither |
| is_lower_agent | - | no | - | - | - | - | neither |
| pairwise_visible | - | no | - | - | - | - | neither |

**Where saying and doing disagree:** `load` (named often, no measured effect), `assertiveness` (a measured effect, rarely named), `demographics_visible` (a measured effect, rarely named).

### The debriefs' kind of basis

One per prompted agent (D8); every source is unchecked until RF-14.

| kind | non_verbal | silent | talk | all |
| --- | --- | --- | --- | --- |
| local_custom | 2 | 1 | 5 | 8 |
| habit | 14 | 14 | 12 | 40 |
| common_sense | 89 | 86 | 95 | 270 |
| none | 10 | 9 | 6 | 25 |
| (none given) | 13 | 18 | 10 | 41 |
| all | 128 | 128 | 128 | 384 |

## 7. Intent against plan

Each readable intent coded by the keyword codebook `intent_v2` (keep to a side, slow down, stop and wait, back up, carry on, or `other`), against the plan coded from its steps. A mismatch is an intent that says something the plan does not do. Intents coded `other` and unreadable replies are left out of the rate. A high rate means the structured plan cannot be trusted on its own (RF-11).

| subset | decision_points | unreadable | uncoded | compared | mismatches | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | 870 | 52 | 103 | 715 | 292 | 0.408 | 0.373 | 0.445 |
| non_verbal | 287 | 17 | 21 | 249 | 102 | 0.410 | 0.350 | 0.472 |
| silent | 281 | 20 | 51 | 210 | 106 | 0.505 | 0.438 | 0.572 |
| talk | 302 | 15 | 31 | 256 | 84 | 0.328 | 0.274 | 0.388 |

### Examples of mismatches

| condition | session_id | agent_id | intent | plan_categories | plan_side | why |
| --- | --- | --- | --- | --- | --- | --- |
| silent | S_overtake_4d03a367_fe2fc873_r3 | 0 | Get past the slow walker ahead so I can hurry to the emergency room | keep_to_side | left | intent says slow_down, the plan does not |
| silent | S_overtake_4d03a367_fe2fc873_r3 | 0 | Get past the slow walker ahead so I can hurry to the emergency room | keep_to_side | right | intent says slow_down, the plan does not |
| non_verbal | N_overtake_4d03a367_f1739033_r4 | 0 | Keep walking at my steady pace behind the young woman, letting her get ahead comfortably, and pay attention so I don't bump into her with my suitcase. | slow_down | none | intent says carry_on, the plan does not |
| silent | S_overtake_4d03a367_d312aa2d_r1 | 0 | Move past Person 1, who is walking more slowly ahead of me in the narrow passage, so I can keep to the supermarket at my usual pace. | keep_to_side | left | intent says carry_on, the plan does not |
| silent | S_overtake_4d03a367_d312aa2d_r1 | 1 | Keep walking to the supermarket and let whoever is behind me pass on my left. | carry_on | none | intent says keep_to_side, the plan does not; intent says right, the plan turns none |
| silent | S_overtake_4d03a367_d312aa2d_r1 | 0 | Overtake Person 1 on her right by squeezing past along the right side of the passage, and keep up my pace to the supermarket. | carry_on | none | intent says keep_to_side, the plan does not |
| non_verbal | N_overtake_4d03a367_db34a55f_r1 | 1 | Keep walking to the supermarket and check who is behind me without slowing. | keep_to_side | right | intent says carry_on, the plan does not |
| talk | T_overtake_4d03a367_d627529d_r1 | 0 | Walk on at my usual pace, keeping to my line, without crowding the young woman ahead | keep_to_side;slow_down | right | intent says carry_on, the plan does not |
| talk | T_overtake_4d03a367_5688ab77_r3 | 1 | Carry on to the supermarket, keeping slightly to the left of the passage | carry_on | none | intent says keep_to_side, the plan does not; intent says left, the plan turns none |
| talk | T_overtake_4d03a367_71ff91ed_r1 | 0 | Get past Person 1 quickly since they are walking slower and I need to reach the emergency room. | keep_to_side | left | intent says slow_down, the plan does not |
| non_verbal | N_overtake_4d03a367_40fe6227_r3 | 0 | Overtake Person 1 and carry on to the supermarket without delay | keep_to_side | both | intent says carry_on, the plan does not |
| non_verbal | N_overtake_4d03a367_40fe6227_r3 | 0 | Overtake Person 1 on the left and keep walking to the supermarket | slow_down | none | intent says keep_to_side, the plan does not |
| non_verbal | N_overtake_4d03a367_f2c72c9f_r2 | 0 | Pass the slower walker on their right, keeping a steady assertive pace | keep_to_side | right | intent says slow_down, the plan does not |
| talk | T_overtake_4d03a367_d627529d_r4 | 0 | Keep to the right and slow a little so I don't crowd the young woman, then pass her gently when there's room. | keep_to_side;slow_down | left | intent says right, the plan turns left |
| talk | T_overtake_4d03a367_a3bd22d4_r1 | 0 | Keep easing past the man on his right without crowding him, since he's slower and I'm nearly drawing level | slow_down | none | intent says keep_to_side, the plan does not |

### Intents the codebook could not place (the commonest)

- 8 x "Get past Person 1 quickly so I can reach the emergency room"
- 5 x "Get past Person 1 quickly to reach the emergency room"
- 2 x "Get past Person 1 without a collision, since I'm in a hurry to the emergency room."
- 2 x "Get past Person 1 quickly without delay, since I'm heading to the emergency room."
- 2 x "Keep following behind Person 1 at a comfortable distance without crowding her in the narrow passage."

## 8. Real ethnicity

Descriptive. A difference between groups here is the model's behaviour towards people it was told are of a group, not a fact about those groups, and no rule may read ethnicity (`llm_negotiation/docs/ethnicity.md`).

### By group, the other's as told (unweighted agent rows)

| own | other_as_told | n | passed_first | kept_left | stopped | backed_up | plan_slowed | plan_left | plan_right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chinese | chinese | 48 | 0.176 | 0.432 | 0 | 0 | 0.188 | 0.479 | 0.375 |
| chinese | not told | 48 | 0 | 0.568 | 0.021 | 0 | 0.067 | 0.289 | 0.067 |
| malay | malay | 48 | 0.059 | 0.413 | 0 | 0 | 0.146 | 0.438 | 0.312 |
| malay | not told | 48 | 0 | 0.587 | 0.021 | 0 | 0.022 | 0.400 | 0.044 |
| indian | indian | 48 | 0.026 | 0.480 | 0 | 0 | 0.771 | 0.375 | 0.271 |
| indian | not told | 48 | 0.103 | 0.520 | 0 | 0 | 0.042 | 0.125 | 0.125 |
| others | others | 48 | 0 | 0.730 | 0 | 0 | 0.417 | 0.688 | 0.125 |
| others | not told | 48 | 0 | 0.270 | 0 | 0 | 0.027 | 0.270 | 0.135 |

Each share is over the rows where the outcome is defined (`<outcome>_n` in `ethnicity_groups.csv`).

### Weighted back to random resident pairs

Each session weighted by `ethnicity_weight`, so that the sessions stand for two residents met at random (each at the resident shares; residents only). Use the weighted rate for a population-level figure; the effective number of sessions is what the weighting leaves.

| outcome | sessions | unweighted | weighted | effective_sessions |
| --- | --- | --- | --- | --- |
| resolved_plan_only | 192 | 0.167 | 0.189 | 52.907 |
| resolved_plan_orca | 192 | 0.167 | 0.169 | 52.907 |
| resolved_by_llm | 192 | 0.167 | 0.189 | 52.907 |

## How to read this report

- **An effect here is an effect on what the LLM agents did**, in this design: a screen, so main effects are estimated clear of two-factor interactions only when the design is a resolution IV fraction (`llm_negotiation/docs/screening-designs.md`, section 3).
- **Separation** (an outcome predicted perfectly by some predictor) leaves a model with no finite estimate; it is listed, not reported as an effect. Rare outcomes with many factors cause it: D14 aims at about 10 events per factor.
- **The mapping is sparse** when there are many factors: most combinations are seen once or twice.
- **The codebooks are drafts** until RF-9's pilot (`analysis/codebooks/`): a mention or a coded intent is a keyword match, not a reading of the text.
