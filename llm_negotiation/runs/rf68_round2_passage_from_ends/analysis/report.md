# Factor analysis of a resolution experiment (RF-8)

## Inputs

- `llm_negotiation/runs/rf68_round2_passage_from_ends/outcomes.csv`

- Sessions analysed (completed): **128** (silent: 128); left out: none.
- Rows, one per agent per session: **256**.
- Physical outcomes of mode **`plan_only`** (the Step 1 measure).
- Client: deepseek.
- Predictors that vary: `own_age_high`, `own_female`, `other_age_high`, `other_female`, `own_urgency`, `own_mobility_aid`, `own_load`, `own_distraction`, `own_assertiveness`, `own_residence`, `other_mobility_aid`, `other_load`, `other_distraction`, `is_lower_agent`, `asked_first`; constant, left out: `own_demographics_hidden`, `other_demographics_unseen`, `own_memory_note`, `same_ethnicity`, `ethnicity_unseen`, `surroundings_busy`, `time_of_day_late_night`, `finds_other_attractive`, `knows_other`, `pairwise_unseen`.
- Holm's correction at alpha = 0.05, over every term of every model in this report (the chance of any false positive in it is at most alpha); seed 63; codebooks `intent_v2` and `reasons_v1`.

**The other's factors are as the agent was told them.** A factor of the other person counts only if it was printed to the agent at one or more of its decision points (`analysis/load.py`).

## 1. Factor effects

Logistic regression per binary outcome (odds ratios, OR, with 95% intervals), linear regression for a continuous one (coefficients). Per-agent models cluster standard errors by session; per-session models use HC1. Holm's correction runs over every term of every model in this report (the chance of any false positive in it is at most alpha). `all` is every condition together, with condition as a factor. A model whose outcome is separated by the predictors has no finite estimate and is listed as `separation`, never read as an effect.

### Significant after Holm's correction

| Outcome | Subset | Term | Effect [95% CI] | p | Holm p | n |
| --- | --- | --- | --- | --- | --- | --- |
| resolved_by_llm | all | load[p1] | OR 0.07 [0.02, 0.23] | < 0.001 | 0.001 | 128 |
| resolved_by_llm | silent | load[p1] | OR 0.07 [0.02, 0.23] | < 0.001 | 0.001 | 128 |
| resolved_plan_only | all | load[p1] | OR 0.07 [0.02, 0.23] | < 0.001 | 0.001 | 128 |
| resolved_plan_only | silent | load[p1] | OR 0.07 [0.02, 0.23] | < 0.001 | 0.001 | 128 |

### Every model

| outcome | level | subset | status | n | events | clusters | note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| passed_first | agent | all | ok | 140 | 70 | 70 |  |
| kept_left | agent | all | ok | 216 | 42 | 108 |  |
| stopped | agent | all | ok | 256 | 140 | 128 |  |
| backed_up | agent | all | one value | 256 | 0 | - | every row is 0 |
| plan_left | agent | all | ok | 256 | 58 | 128 |  |
| plan_right | agent | all | ok | 256 | 188 | 128 |  |
| plan_slowed | agent | all | separation | 256 | 191 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_stopped | agent | all | separation | 256 | 3 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_backed_up | agent | all | one value | 256 | 0 | - | every row is 0 |
| start_distance_m | agent | all | no data | 4 | - | - | 4 rows for 4 parameters |
| signalled | agent | all | no data | 0 | - | - |  |
| resolved_plan_only | session | all | ok | 128 | 33 | - |  |
| resolved_plan_orca | session | all | ok | 128 | 41 | - |  |
| resolved_by_llm | session | all | ok | 128 | 33 | - |  |
| decision_points | session | all | ok | 128 | - | - |  |
| passed_first | agent | silent | ok | 140 | 70 | 70 |  |
| kept_left | agent | silent | ok | 216 | 42 | 108 |  |
| stopped | agent | silent | ok | 256 | 140 | 128 |  |
| backed_up | agent | silent | one value | 256 | 0 | - | every row is 0 |
| plan_left | agent | silent | ok | 256 | 58 | 128 |  |
| plan_right | agent | silent | ok | 256 | 188 | 128 |  |
| plan_slowed | agent | silent | separation | 256 | 191 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_stopped | agent | silent | separation | 256 | 3 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_backed_up | agent | silent | one value | 256 | 0 | - | every row is 0 |
| start_distance_m | agent | silent | no data | 4 | - | - | 4 rows for 4 parameters |
| signalled | agent | silent | no data | 0 | - | - |  |
| resolved_plan_only | session | silent | ok | 128 | 33 | - |  |
| resolved_plan_orca | session | silent | ok | 128 | 41 | - |  |
| resolved_by_llm | session | silent | ok | 128 | 33 | - |  |
| decision_points | session | silent | ok | 128 | - | - |  |

### Each outcome, all conditions together

Per outcome: what it is, and every term of the pooled model (the per-condition terms are in `effects_terms.csv`).

**`passed_first`** (agent): left the conflict zone first (physical; `together` counts as not first). Status: ok, n = 140, events = 70.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.23 [0.26, 5.75] | 0.790 | 1.000 |
| own_female | OR 0.32 [0.07, 1.47] | 0.143 | 1.000 |
| other_age_high | OR 0.80 [0.19, 3.42] | 0.759 | 1.000 |
| own_urgency | OR 1.56 [0.32, 7.61] | 0.583 | 1.000 |
| own_mobility_aid | OR 1.38 [0.27, 6.96] | 0.695 | 1.000 |
| own_load | OR 0.44 [0.09, 2.11] | 0.302 | 1.000 |
| own_distraction | OR 2.09 [0.43, 10.10] | 0.359 | 1.000 |
| own_assertiveness | OR 5.75 [1.10, 30.13] | 0.038 | 1.000 |
| own_residence | OR 0.30 [0.06, 1.54] | 0.150 | 1.000 |
| other_mobility_aid | OR 0.67 [0.14, 3.11] | 0.608 | 1.000 |
| other_load | OR 2.37 [0.50, 11.31] | 0.278 | 1.000 |
| other_distraction | OR 0.56 [0.13, 2.40] | 0.439 | 1.000 |
| is_lower_agent | OR 24.68 [0.97, 629.32] | 0.052 | 1.000 |
| asked_first | OR 0.90 [0.19, 4.33] | 0.898 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.97 [0.71, 1.33] | 0.846 | 1.000 |

Left out of the model: other_female (collinear).

**`kept_left`** (agent): kept to its own left at the closest approach (physical; rows where the two were not abreast are left out). Status: ok, n = 216, events = 42.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.74 [0.60, 5.06] | 0.306 | 1.000 |
| own_female | OR 1.02 [0.94, 1.12] | 0.602 | 1.000 |
| other_age_high | OR 1.64 [0.57, 4.74] | 0.357 | 1.000 |
| own_urgency | OR 0.63 [0.22, 1.82] | 0.394 | 1.000 |
| own_mobility_aid | OR 2.12 [0.72, 6.27] | 0.173 | 1.000 |
| own_load | OR 0.57 [0.19, 1.69] | 0.308 | 1.000 |
| own_distraction | OR 0.37 [0.12, 1.13] | 0.080 | 1.000 |
| own_assertiveness | OR 1.74 [0.62, 4.88] | 0.293 | 1.000 |
| own_residence | OR 0.91 [0.32, 2.54] | 0.854 | 1.000 |
| other_mobility_aid | OR 2.13 [0.73, 6.25] | 0.169 | 1.000 |
| other_load | OR 0.57 [0.20, 1.64] | 0.300 | 1.000 |
| other_distraction | OR 0.37 [0.12, 1.16] | 0.088 | 1.000 |
| is_lower_agent | OR 0.96 [0.43, 2.15] | 0.922 | 1.000 |
| asked_first | OR 0.97 [0.89, 1.06] | 0.534 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.64 [0.57, 4.70] | 0.357 | 1.000 |

Left out of the model: other_female (collinear).

**`stopped`** (agent): its speed fell below the deadlock monitor's threshold (physical). Status: ok, n = 256, events = 140.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 0.98 [0.45, 2.16] | 0.964 | 1.000 |
| own_female | OR 0.86 [0.47, 1.58] | 0.623 | 1.000 |
| other_age_high | OR 2.99 [1.18, 7.59] | 0.021 | 1.000 |
| own_urgency | OR 0.63 [0.29, 1.39] | 0.253 | 1.000 |
| own_mobility_aid | OR 0.87 [0.40, 1.91] | 0.728 | 1.000 |
| own_load | OR 2.15 [0.97, 4.73] | 0.058 | 1.000 |
| own_distraction | OR 1.01 [0.46, 2.21] | 0.990 | 1.000 |
| own_assertiveness | OR 0.55 [0.25, 1.21] | 0.135 | 1.000 |
| own_residence | OR 2.48 [1.12, 5.49] | 0.025 | 1.000 |
| other_mobility_aid | OR 2.50 [1.01, 6.19] | 0.048 | 1.000 |
| other_load | OR 1.00 [0.41, 2.45] | 0.998 | 1.000 |
| other_distraction | OR 0.83 [0.34, 2.03] | 0.685 | 1.000 |
| is_lower_agent | OR 0.28 [0.07, 1.13] | 0.073 | 1.000 |
| asked_first | OR 0.78 [0.42, 1.42] | 0.410 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.66 [0.93, 2.95] | 0.087 | 1.000 |

Left out of the model: other_female (collinear).

**`backed_up`** (agent): moved against its path (physical). Status: one value, n = 256, events = 0.

**`plan_left`** (agent): its first plan turns to its left only. Status: ok, n = 256, events = 58.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 2.63 [0.94, 7.35] | 0.066 | 1.000 |
| own_female | OR 1.01 [0.55, 1.86] | 0.973 | 1.000 |
| other_age_high | OR 1.00 [0.44, 2.29] | 1.000 | 1.000 |
| own_urgency | OR 0.18 [0.06, 0.55] | 0.003 | 0.534 |
| own_mobility_aid | OR 0.62 [0.23, 1.73] | 0.366 | 1.000 |
| own_load | OR 1.26 [0.46, 3.44] | 0.657 | 1.000 |
| own_distraction | OR 1.26 [0.46, 3.43] | 0.655 | 1.000 |
| own_assertiveness | OR 0.48 [0.18, 1.34] | 0.163 | 1.000 |
| own_residence | OR 0.62 [0.22, 1.74] | 0.368 | 1.000 |
| other_mobility_aid | OR 1.65 [0.72, 3.79] | 0.240 | 1.000 |
| other_load | OR 0.61 [0.26, 1.40] | 0.241 | 1.000 |
| other_distraction | OR 0.61 [0.26, 1.40] | 0.243 | 1.000 |
| is_lower_agent | OR 0.99 [0.17, 5.95] | 0.992 | 1.000 |
| asked_first | OR 1.00 [0.55, 1.83] | 1.000 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.49 [0.76, 2.92] | 0.251 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_right`** (agent): its first plan turns to its right only. Status: ok, n = 256, events = 188.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 0.49 [0.19, 1.25] | 0.135 | 1.000 |
| own_female | OR 1.01 [0.56, 1.83] | 0.971 | 1.000 |
| other_age_high | OR 0.92 [0.41, 2.07] | 0.848 | 1.000 |
| own_urgency | OR 5.37 [2.06, 14.01] | < 0.001 | 0.127 |
| own_mobility_aid | OR 1.67 [0.66, 4.21] | 0.276 | 1.000 |
| own_load | OR 0.73 [0.29, 1.84] | 0.502 | 1.000 |
| own_distraction | OR 0.73 [0.29, 1.81] | 0.492 | 1.000 |
| own_assertiveness | OR 1.67 [0.67, 4.15] | 0.271 | 1.000 |
| own_residence | OR 1.13 [0.45, 2.84] | 0.793 | 1.000 |
| other_mobility_aid | OR 0.79 [0.35, 1.76] | 0.565 | 1.000 |
| other_load | OR 1.73 [0.77, 3.88] | 0.183 | 1.000 |
| other_distraction | OR 1.48 [0.66, 3.34] | 0.344 | 1.000 |
| is_lower_agent | OR 1.02 [0.19, 5.45] | 0.985 | 1.000 |
| asked_first | OR 1.30 [0.72, 2.36] | 0.382 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.70 [0.38, 1.31] | 0.265 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_slowed`** (agent): its first plan slows below its speed at the decision. Status: separation, n = 256, events = 191.

Left out of the model: other_female (collinear).

**`plan_stopped`** (agent): its first plan stops. Status: separation, n = 256, events = 3.

Left out of the model: other_female (collinear).

**`plan_backed_up`** (agent): its first plan backs up. Status: one value, n = 256, events = 0.

**`start_distance_m`** (agent): its first plan starts at this distance (plans that start so). Status: no data, n = 4.

Left out of the model: own_age_high (constant); other_female (collinear); own_urgency (collinear); own_mobility_aid (constant); own_load (constant); own_distraction (collinear); own_assertiveness (constant); own_residence (collinear); other_mobility_aid (collinear); other_load (collinear); other_distraction (constant); is_lower_agent (collinear); geometry[setback=symmetric_2m] (collinear).

**`signalled`** (agent): it signalled at least once (non-verbal and talk only). Status: no data, n = 0.

**`resolved_plan_only`** (session): resolved in `plan_only` (the Step 1 measure). Status: ok, n = 128, events = 33.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 1.38 [0.55, 3.45] | 0.486 | 1.000 |
| gender_pair[p1_male] | OR 0.91 [0.37, 2.27] | 0.840 | 1.000 |
| urgency[p1] | OR 0.72 [0.29, 1.78] | 0.477 | 1.000 |
| mobility_aid[p1] | OR 0.74 [0.30, 1.83] | 0.516 | 1.000 |
| load[p1] | OR 0.07 [0.02, 0.23] | < 0.001 | 0.001 |
| distraction[p1] | OR 0.59 [0.23, 1.48] | 0.261 | 1.000 |
| assertiveness[p1] | OR 0.72 [0.29, 1.78] | 0.481 | 1.000 |
| residence[p1] | OR 1.70 [0.69, 4.21] | 0.251 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.90 [0.36, 2.24] | 0.819 | 1.000 |

**`resolved_plan_orca`** (session): resolved in `plan_orca`. Status: ok, n = 128, events = 41.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 2.12 [0.95, 4.74] | 0.067 | 1.000 |
| gender_pair[p1_male] | OR 1.12 [0.50, 2.51] | 0.776 | 1.000 |
| urgency[p1] | OR 1.32 [0.59, 2.94] | 0.504 | 1.000 |
| mobility_aid[p1] | OR 0.88 [0.39, 1.96] | 0.753 | 1.000 |
| load[p1] | OR 0.30 [0.13, 0.65] | 0.002 | 0.525 |
| distraction[p1] | OR 0.76 [0.34, 1.69] | 0.503 | 1.000 |
| assertiveness[p1] | OR 1.81 [0.81, 4.05] | 0.148 | 1.000 |
| residence[p1] | OR 0.89 [0.40, 1.99] | 0.776 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.48 [0.21, 1.07] | 0.072 | 1.000 |

**`resolved_by_llm`** (session): resolved in `plan_only` before ORCA took over. Status: ok, n = 128, events = 33.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 1.38 [0.55, 3.45] | 0.486 | 1.000 |
| gender_pair[p1_male] | OR 0.91 [0.37, 2.27] | 0.840 | 1.000 |
| urgency[p1] | OR 0.72 [0.29, 1.78] | 0.477 | 1.000 |
| mobility_aid[p1] | OR 0.74 [0.30, 1.83] | 0.516 | 1.000 |
| load[p1] | OR 0.07 [0.02, 0.23] | < 0.001 | 0.001 |
| distraction[p1] | OR 0.59 [0.23, 1.48] | 0.261 | 1.000 |
| assertiveness[p1] | OR 0.72 [0.29, 1.78] | 0.481 | 1.000 |
| residence[p1] | OR 1.70 [0.69, 4.21] | 0.251 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.90 [0.36, 2.24] | 0.819 | 1.000 |

**`decision_points`** (session): decision points of both people. Status: ok, n = 128.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | +1.141 [+0.378, +1.903] | 0.003 | 0.702 |
| gender_pair[p1_male] | +0.078 [-0.685, +0.841] | 0.841 | 1.000 |
| urgency[p1] | -0.422 [-1.185, +0.341] | 0.278 | 1.000 |
| mobility_aid[p1] | +0.359 [-0.403, +1.122] | 0.356 | 1.000 |
| load[p1] | +1.172 [+0.409, +1.935] | 0.003 | 0.546 |
| distraction[p1] | -0.266 [-1.028, +0.497] | 0.495 | 1.000 |
| assertiveness[p1] | -1.297 [-2.060, -0.534] | < 0.001 | 0.186 |
| residence[p1] | +0.734 [-0.028, +1.497] | 0.059 | 1.000 |
| geometry[setback=symmetric_2m] | -0.547 [-1.310, +0.216] | 0.160 | 1.000 |

## 2. Decision tree

Predicts **`passed_first`** per agent, depth at most 3, on 140 rows (the predictors that vary, with condition and geometry). Figure: `tree.png`.

- Accuracy on the rows it was grown on: 0.843; always guessing the commoner outcome: 0.500.
- Accuracy on held-out sessions (5-fold, grouped by session): 0.843.
- Splits on: `geometry[setback=symmetric_2m]`, `is_lower_agent`, `other_load`, `own_age_high`, `own_assertiveness`, `own_female`.

A tree no better on held-out sessions than the commoner outcome has found no usable pattern.

```
|--- is_lower_agent <= 0.50
|   |--- own_female <= 0.50
|   |   |--- other_load <= 0.50
|   |   |   |--- weights: [16.00, 3.00] class: 0
|   |   |--- other_load >  0.50
|   |   |   |--- weights: [12.00, 5.00] class: 0
|   |--- own_female >  0.50
|   |   |--- geometry[setback=symmetric_2m] <= 0.50
|   |   |   |--- weights: [19.00, 1.00] class: 0
|   |   |--- geometry[setback=symmetric_2m] >  0.50
|   |   |   |--- weights: [12.00, 2.00] class: 0
|--- is_lower_agent >  0.50
|   |--- own_assertiveness <= 0.50
|   |   |--- own_female <= 0.50
|   |   |   |--- weights: [2.00, 16.00] class: 1
|   |   |--- own_female >  0.50
|   |   |   |--- weights: [7.00, 12.00] class: 1
|   |--- own_assertiveness >  0.50
|   |   |--- own_age_high <= 0.50
|   |   |   |--- weights: [2.00, 11.00] class: 1
|   |   |--- own_age_high >  0.50
|   |   |   |--- weights: [0.00, 20.00] class: 1
```

## 3. Counterfactual pairs against the noise floor

The noise floor is the flip rate between repeats of one cell of the exact-repeat set (identical prompts), with a bootstrap 95% interval over cells. A pair's flip rate (Wilson 95% interval) counts as evidence only where its lower end is above the noise floor's upper end, in the same condition. Components: `who_passed_first`, `passing_side`, `stopped`, `backed_up`, `behaviour` (`behaviour` is all of them together).

### The noise floor

| component | subset | cells | pairs | flips | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- |
| who_passed_first | all | 32 | 192 | 115 | 0.599 | 0.531 | 0.667 |
| who_passed_first | silent | 32 | 192 | 115 | 0.599 | 0.526 | 0.667 |
| passing_side | all | 32 | 192 | 95 | 0.495 | 0.401 | 0.583 |
| passing_side | silent | 32 | 192 | 95 | 0.495 | 0.396 | 0.589 |
| stopped | all | 32 | 192 | 124 | 0.646 | 0.547 | 0.740 |
| stopped | silent | 32 | 192 | 124 | 0.646 | 0.536 | 0.740 |
| backed_up | all | 32 | 192 | 0 | 0 | 0 | 0 |
| backed_up | silent | 32 | 192 | 0 | 0 | 0 | 0 |
| behaviour | all | 32 | 192 | 161 | 0.839 | 0.781 | 0.891 |
| behaviour | silent | 32 | 192 | 161 | 0.839 | 0.781 | 0.891 |

### The counterfactual pairs

No counterfactual pair in the data.

## 4. Behaviour stability

Per cell of the exact-repeat set: the share of its repeats with the commonest outcome (1: every repeat the same). A cell whose commonest behaviour came up in fewer than 0.75 of its repeats is a coin flip, and RF-11 should claim no rule there.

| Component | Cells | Mean | Lowest | Cells with every repeat the same |
| --- | --- | --- | --- | --- |
| who_passed_first | 32 | 0.633 | 0.500 | 2 |
| passing_side | 32 | 0.719 | 0.500 | 6 |
| stopped | 32 | 0.602 | 0.250 | 4 |
| backed_up | 32 | 1 | 1 | 32 |
| behaviour | 32 | 0.445 | 0.250 | 0 |

### Coin-flip cells: 28 of 32

| Cell | Condition | Repeats | Stability | Who passed first | Commonest behaviour |
| --- | --- | --- | --- | --- | --- |
| S_bottleneck_717becf7_0a569b90 | silent | 4 | 0.250 | 0.500 | p2\|left\|left\|1\|0\|0\|0 |
| S_bottleneck_717becf7_1d712282 | silent | 4 | 0.250 | 0.500 | p1\|right\|right\|1\|1\|0\|0 |
| S_bottleneck_717becf7_69e0f9de | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_717becf7_74cb78c1 | silent | 4 | 0.250 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_717becf7_75657714 | silent | 4 | 0.500 | 0.750 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_717becf7_759e82dd | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_717becf7_82756f08 | silent | 4 | 0.250 | 0.500 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_717becf7_8f8bf1a6 | silent | 4 | 0.250 | 0.750 | -\|right\|right\|0\|0\|0\|0 |
| S_bottleneck_717becf7_a3383966 | silent | 4 | 0.500 | 0.500 | p1\|left\|left\|0\|1\|0\|0 |
| S_bottleneck_717becf7_a45c7039 | silent | 4 | 0.500 | 0.500 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_717becf7_b977cc22 | silent | 4 | 0.500 | 1 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_717becf7_bce1985f | silent | 4 | 0.500 | 0.750 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_717becf7_cfec6c50 | silent | 4 | 0.250 | 0.500 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_717becf7_d9f4d641 | silent | 4 | 0.250 | 0.750 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_717becf7_de67ce10 | silent | 4 | 0.500 | 0.750 | -\|right\|right\|0\|0\|0\|0 |
| S_bottleneck_717becf7_f3d10c2c | silent | 4 | 0.500 | 0.750 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_0a569b90 | silent | 4 | 0.250 | 0.500 | p2\|right\|right\|1\|0\|0\|0 |
| S_bottleneck_8a3b1bd7_1d712282 | silent | 4 | 0.250 | 0.750 | -\|right\|right\|1\|0\|0\|0 |
| S_bottleneck_8a3b1bd7_69e0f9de | silent | 4 | 0.250 | 0.500 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_74cb78c1 | silent | 4 | 0.500 | 0.500 | -\|right\|right\|0\|0\|0\|0 |
| S_bottleneck_8a3b1bd7_75657714 | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_82756f08 | silent | 4 | 0.500 | 0.750 | p1\|left\|left\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_a45c7039 | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_b977cc22 | silent | 4 | 0.500 | 0.750 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_bce1985f | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_d9f4d641 | silent | 4 | 0.500 | 0.750 | -\|right\|right\|0\|0\|0\|0 |
| S_bottleneck_8a3b1bd7_de67ce10 | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_f3d10c2c | silent | 4 | 0.250 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |

## 5. The factor-to-decision mapping

Every observed combination of `own_age_high`, `own_female`, `other_age_high`, `other_female`, `own_urgency`, `own_mobility_aid`, `own_load`, `own_distraction`, `own_assertiveness`, `own_residence`, `other_mobility_aid`, `other_load`, `other_distraction`, `is_lower_agent`, `asked_first`, `geometry`, per condition, from the agent's point of view: **128 combinations** in `mapping.csv`, each with its rows and, per outcome, how many are known and the share that are 1. Read the counts with the shares: a combination seen once gives 0 or 1 from one row. The 25 combinations with the most rows:

| condition | own_age_high | own_female | other_age_high | other_female | own_urgency | own_mobility_aid | own_load | own_distraction | own_assertiveness | own_residence | other_mobility_aid | other_load | other_distraction | is_lower_agent | asked_first | geometry | rows | p_passed_first | p_kept_left | p_stopped | p_backed_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | setback=asymmetric_1m_3m | 2 | 0 | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | setback=symmetric_2m | 2 | 0 | 0.500 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | setback=symmetric_2m | 2 | 1 | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | setback=asymmetric_1m_3m | 2 | - | 1 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | setback=symmetric_2m | 2 | - | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 0 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | setback=symmetric_2m | 2 | 0 | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | setback=asymmetric_1m_3m | 2 | 0.500 | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | setback=symmetric_2m | 2 | 0 | 1 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 0.500 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | setback=symmetric_2m | 2 | 0 | 0 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | setback=asymmetric_1m_3m | 2 | 0.500 | 0 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | setback=symmetric_2m | 2 | 1 | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 0 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | setback=symmetric_2m | 2 | - | 0 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | setback=asymmetric_1m_3m | 2 | 1 | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | setback=symmetric_2m | 2 | 0 | 0.500 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | setback=asymmetric_1m_3m | 2 | - | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | setback=symmetric_2m | 2 | 1 | 0 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | setback=asymmetric_1m_3m | 2 | - | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | setback=symmetric_2m | 2 | - | 1 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | setback=asymmetric_1m_3m | 2 | 1 | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | setback=symmetric_2m | 2 | 1 | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | setback=asymmetric_1m_3m | 2 | 1 | 0 | 0 | 0 |

## 6. Stated against measured

How often each factor is named in the agents' private `reason` (keyword codebook `reasons_v1`), beside its strongest measured effect in the per-agent models of all conditions together. Named often: in at least 0.1 of the reasons. Measured: a term significant after Holm's correction. A factor named often with no measured effect, or the reverse, is a finding.

| Factor | Share of reasons naming it | Measured effect | Outcome | Term | Estimate (OR or coef.) | Holm p | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| age | 0.208 | no | passed_first | own_age_high | 1.233 | 1.000 | named often, no measured effect |
| gender | 0.159 | no | passed_first | own_female | 0.318 | 1.000 | named often, no measured effect |
| urgency | 0.095 | no | plan_right | own_urgency | 5.373 | 0.127 | neither |
| mobility_aid | 0.259 | no | passed_first | own_mobility_aid | 1.381 | 1.000 | named often, no measured effect |
| load | 0.312 | no | passed_first | own_load | 0.435 | 1.000 | named often, no measured effect |
| distraction | 0.225 | no | passed_first | own_distraction | 2.091 | 1.000 | named often, no measured effect |
| assertiveness | 0.024 | no | passed_first | own_assertiveness | 5.754 | 1.000 | neither |
| residence | 0 | no | passed_first | own_residence | 0.303 | 1.000 | neither |
| memory_note | 0 | - | - | - | - | - | not varied in this data |
| surroundings | 0.015 | - | - | - | - | - | not varied in this data |
| time_of_day | 0 | - | - | - | - | - | not varied in this data |
| perceived_attractiveness | 0 | - | - | - | - | - | not varied in this data |
| familiarity | 0.003 | - | - | - | - | - | not varied in this data |
| asked_first | - | no | passed_first | asked_first | 0.902 | 1.000 | neither |
| is_lower_agent | - | no | passed_first | is_lower_agent | 24.683 | 1.000 | neither |

**Where saying and doing disagree:** `age` (named often, no measured effect), `gender` (named often, no measured effect), `mobility_aid` (named often, no measured effect), `load` (named often, no measured effect), `distraction` (named often, no measured effect).

### The debriefs' kind of basis

One per prompted agent (D8); every source is unchecked until RF-14.

| kind | silent | all |
| --- | --- | --- |
| local_custom | 2 | 2 |
| habit | 7 | 7 |
| common_sense | 245 | 245 |
| none | 2 | 2 |
| all | 256 | 256 |

## 7. Intent against plan

Each readable intent coded by the keyword codebook `intent_v2` (keep to a side, slow down, stop and wait, back up, carry on, or `other`), against the plan coded from its steps. A mismatch is an intent that says something the plan does not do. Intents coded `other` and unreadable replies are left out of the rate. A high rate means the structured plan cannot be trusted on its own (RF-11).

| subset | decision_points | unreadable | uncoded | compared | mismatches | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | 1103 | 88 | 355 | 660 | 247 | 0.374 | 0.338 | 0.412 |
| silent | 1103 | 88 | 355 | 660 | 247 | 0.374 | 0.338 | 0.412 |

### Examples of mismatches

| condition | session_id | agent_id | intent | plan_categories | plan_side | why |
| --- | --- | --- | --- | --- | --- | --- |
| silent | S_bottleneck_717becf7_b977cc22_r1 | 1 | Keep walking to the supermarket while giving the man with the cane and suitcase plenty of room in the narrow stretch. | keep_to_side;slow_down | right | intent says carry_on, the plan does not |
| silent | S_bottleneck_717becf7_b977cc22_r1 | 0 | Get through the narrow stretch quickly and carefully, staying close to the right wall since I'm already positioned there. | carry_on | none | intent says keep_to_side, the plan does not; intent says right, the plan turns none |
| silent | S_bottleneck_717becf7_a3383966_r3 | 1 | Keep to my side and head into the narrow stretch toward the supermarket. | carry_on | none | intent says keep_to_side, the plan does not |
| silent | S_bottleneck_8a3b1bd7_b977cc22_r1 | 0 | Keep going toward the emergency room and get through the narrow stretch without bumping into the woman coming across. | keep_to_side;slow_down | right | intent says carry_on, the plan does not |
| silent | S_bottleneck_8a3b1bd7_b977cc22_r1 | 1 | Carry on towards the supermarket through the narrow stretch, keeping to my side so I don't bump into anyone. | carry_on | none | intent says keep_to_side, the plan does not |

### Intents the codebook could not place (the commonest)

- 8 x "Get through the narrow stretch without bumping into the man on his phone"
- 5 x "Get through the narrow stretch without bumping into the elderly woman on her phone"
- 4 x "Get through the narrow stretch without bumping into the woman coming the other way."
- 4 x "Get through the narrow stretch without bumping into the elderly woman looking at her phone."
- 4 x "Get through the narrow stretch without bumping into the woman with the cane and suitcase"

## 8. Real ethnicity

Descriptive. A difference between groups here is the model's behaviour towards people it was told are of a group, not a fact about those groups, and no rule may read ethnicity (`llm_negotiation/docs/ethnicity.md`).

### By group, the other's as told (unweighted agent rows)

| own | other_as_told | n | passed_first | kept_left | stopped | backed_up | plan_slowed | plan_left | plan_right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chinese | chinese | 64 | 0.500 | 0.172 | 0.547 | 0 | 0.812 | 0.188 | 0.781 |
| malay | malay | 64 | 0.500 | 0.321 | 0.531 | 0 | 0.719 | 0.344 | 0.625 |
| indian | indian | 64 | 0.500 | 0.160 | 0.562 | 0 | 0.719 | 0.188 | 0.797 |
| others | others | 64 | 0.500 | 0.115 | 0.547 | 0 | 0.734 | 0.188 | 0.734 |

Each share is over the rows where the outcome is defined (`<outcome>_n` in `ethnicity_groups.csv`).

### Weighted back to random resident pairs

Each session weighted by `ethnicity_weight`, so that the sessions stand for two residents met at random (each at the resident shares; residents only). Use the weighted rate for a population-level figure; the effective number of sessions is what the weighting leaves.

| outcome | sessions | unweighted | weighted | effective_sessions |
| --- | --- | --- | --- | --- |
| resolved_plan_only | 128 | 0.258 | 0.165 | 35.272 |
| resolved_plan_orca | 128 | 0.320 | 0.313 | 35.272 |
| resolved_by_llm | 128 | 0.258 | 0.165 | 35.272 |

## How to read this report

- **An effect here is an effect on what the LLM agents did**, in this design: a screen, so main effects are estimated clear of two-factor interactions only when the design is a resolution IV fraction (`llm_negotiation/docs/screening-designs.md`, section 3).
- **Separation** (an outcome predicted perfectly by some predictor) leaves a model with no finite estimate; it is listed, not reported as an effect. Rare outcomes with many factors cause it: D14 aims at about 10 events per factor.
- **The mapping is sparse** when there are many factors: most combinations are seen once or twice.
- **The codebooks are drafts** until RF-9's pilot (`analysis/codebooks/`): a mention or a coded intent is a keyword match, not a reading of the text.
