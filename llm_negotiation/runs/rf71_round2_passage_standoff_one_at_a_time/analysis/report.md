# Factor analysis of a resolution experiment (RF-8)

## Inputs

- `llm_negotiation/runs/rf71_round2_passage_standoff_one_at_a_time/outcomes.csv`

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

None.

### Every model

| outcome | level | subset | status | n | events | clusters | note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| passed_first | agent | all | ok | 138 | 69 | 69 |  |
| kept_left | agent | all | ok | 246 | 60 | 123 |  |
| stopped | agent | all | ok | 256 | 124 | 128 |  |
| backed_up | agent | all | separation | 256 | 1 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_left | agent | all | ok | 256 | 62 | 128 |  |
| plan_right | agent | all | ok | 256 | 179 | 128 |  |
| plan_slowed | agent | all | ok | 256 | 185 | 128 |  |
| plan_stopped | agent | all | separation | 256 | 4 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_backed_up | agent | all | one value | 256 | 0 | - | every row is 0 |
| start_distance_m | agent | all | no data | 2 | - | - | 2 rows for 2 parameters |
| signalled | agent | all | no data | 0 | - | - |  |
| resolved_plan_only | session | all | ok | 128 | 23 | - |  |
| resolved_plan_orca | session | all | ok | 128 | 36 | - |  |
| resolved_by_llm | session | all | ok | 128 | 23 | - |  |
| decision_points | session | all | ok | 128 | - | - |  |
| passed_first | agent | silent | ok | 138 | 69 | 69 |  |
| kept_left | agent | silent | ok | 246 | 60 | 123 |  |
| stopped | agent | silent | ok | 256 | 124 | 128 |  |
| backed_up | agent | silent | separation | 256 | 1 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_left | agent | silent | ok | 256 | 62 | 128 |  |
| plan_right | agent | silent | ok | 256 | 179 | 128 |  |
| plan_slowed | agent | silent | ok | 256 | 185 | 128 |  |
| plan_stopped | agent | silent | separation | 256 | 4 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_backed_up | agent | silent | one value | 256 | 0 | - | every row is 0 |
| start_distance_m | agent | silent | no data | 2 | - | - | 2 rows for 2 parameters |
| signalled | agent | silent | no data | 0 | - | - |  |
| resolved_plan_only | session | silent | ok | 128 | 23 | - |  |
| resolved_plan_orca | session | silent | ok | 128 | 36 | - |  |
| resolved_by_llm | session | silent | ok | 128 | 23 | - |  |
| decision_points | session | silent | ok | 128 | - | - |  |

### Each outcome, all conditions together

Per outcome: what it is, and every term of the pooled model (the per-condition terms are in `effects_terms.csv`).

**`passed_first`** (agent): left the conflict zone first (physical; `together` counts as not first). Status: ok, n = 138, events = 69.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 3.22 [0.70, 14.88] | 0.134 | 1.000 |
| own_female | OR 0.11 [0.02, 0.69] | 0.018 | 1.000 |
| other_age_high | OR 0.38 [0.07, 2.03] | 0.259 | 1.000 |
| own_urgency | OR 1.50 [0.27, 8.46] | 0.643 | 1.000 |
| own_mobility_aid | OR 1.74 [0.37, 8.15] | 0.481 | 1.000 |
| own_load | OR 2.46 [0.34, 17.95] | 0.374 | 1.000 |
| own_distraction | OR 3.72 [0.52, 26.49] | 0.189 | 1.000 |
| own_assertiveness | OR 3.38 [0.54, 21.15] | 0.193 | 1.000 |
| own_residence | OR 2.73 [0.65, 11.53] | 0.171 | 1.000 |
| other_mobility_aid | OR 0.50 [0.10, 2.47] | 0.393 | 1.000 |
| other_load | OR 0.35 [0.05, 2.71] | 0.316 | 1.000 |
| other_distraction | OR 0.32 [0.04, 2.54] | 0.280 | 1.000 |
| is_lower_agent | OR 0.84 [0.02, 33.01] | 0.928 | 1.000 |
| asked_first | OR 0.13 [0.02, 0.78] | 0.026 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.14 [0.76, 1.71] | 0.523 | 1.000 |

Left out of the model: other_female (collinear).

**`kept_left`** (agent): kept to its own left at the closest approach (physical; rows where the two were not abreast are left out). Status: ok, n = 246, events = 60.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 0.61 [0.25, 1.49] | 0.278 | 1.000 |
| own_female | OR 1.00 [0.95, 1.06] | 0.933 | 1.000 |
| other_age_high | OR 0.62 [0.25, 1.49] | 0.285 | 1.000 |
| own_urgency | OR 1.17 [0.48, 2.83] | 0.736 | 1.000 |
| own_mobility_aid | OR 1.83 [0.76, 4.44] | 0.180 | 1.000 |
| own_load | OR 1.17 [0.48, 2.82] | 0.735 | 1.000 |
| own_distraction | OR 1.20 [0.50, 2.88] | 0.690 | 1.000 |
| own_assertiveness | OR 1.10 [0.45, 2.66] | 0.839 | 1.000 |
| own_residence | OR 0.61 [0.25, 1.47] | 0.272 | 1.000 |
| other_mobility_aid | OR 1.84 [0.76, 4.45] | 0.175 | 1.000 |
| other_load | OR 1.16 [0.48, 2.80] | 0.736 | 1.000 |
| other_distraction | OR 1.18 [0.49, 2.83] | 0.710 | 1.000 |
| is_lower_agent | OR 1.10 [0.51, 2.39] | 0.800 | 1.000 |
| asked_first | OR 1.00 [0.95, 1.05] | 0.929 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.59 [0.25, 1.43] | 0.246 | 1.000 |

Left out of the model: other_female (collinear).

**`stopped`** (agent): its speed fell below the deadlock monitor's threshold (physical). Status: ok, n = 256, events = 124.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.87 [0.78, 4.47] | 0.160 | 1.000 |
| own_female | OR 1.36 [0.74, 2.52] | 0.326 | 1.000 |
| other_age_high | OR 1.08 [0.49, 2.39] | 0.851 | 1.000 |
| own_urgency | OR 0.64 [0.27, 1.51] | 0.306 | 1.000 |
| own_mobility_aid | OR 1.58 [0.66, 3.74] | 0.301 | 1.000 |
| own_load | OR 0.75 [0.32, 1.78] | 0.519 | 1.000 |
| own_distraction | OR 0.75 [0.32, 1.78] | 0.521 | 1.000 |
| own_assertiveness | OR 0.32 [0.13, 0.80] | 0.015 | 1.000 |
| own_residence | OR 1.58 [0.67, 3.74] | 0.301 | 1.000 |
| other_mobility_aid | OR 1.46 [0.66, 3.24] | 0.354 | 1.000 |
| other_load | OR 1.08 [0.49, 2.39] | 0.851 | 1.000 |
| other_distraction | OR 1.25 [0.57, 2.78] | 0.576 | 1.000 |
| is_lower_agent | OR 0.28 [0.06, 1.29] | 0.103 | 1.000 |
| asked_first | OR 1.39 [0.75, 2.55] | 0.293 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.39 [0.80, 2.39] | 0.239 | 1.000 |

Left out of the model: other_female (collinear).

**`backed_up`** (agent): moved against its path (physical). Status: separation, n = 256, events = 1.

Left out of the model: other_female (collinear).

**`plan_left`** (agent): its first plan turns to its left only. Status: ok, n = 256, events = 62.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 2.97 [0.87, 10.12] | 0.082 | 1.000 |
| own_female | OR 1.45 [0.80, 2.63] | 0.217 | 1.000 |
| other_age_high | OR 0.69 [0.31, 1.50] | 0.346 | 1.000 |
| own_urgency | OR 0.19 [0.05, 0.73] | 0.015 | 1.000 |
| own_mobility_aid | OR 2.34 [0.78, 7.04] | 0.131 | 1.000 |
| own_load | OR 0.29 [0.10, 0.88] | 0.029 | 1.000 |
| own_distraction | OR 9.36 [2.48, 35.32] | < 0.001 | 0.240 |
| own_assertiveness | OR 1.03 [0.33, 3.18] | 0.959 | 1.000 |
| own_residence | OR 1.16 [0.38, 3.55] | 0.791 | 1.000 |
| other_mobility_aid | OR 1.26 [0.57, 2.77] | 0.572 | 1.000 |
| other_load | OR 0.93 [0.42, 2.04] | 0.857 | 1.000 |
| other_distraction | OR 0.69 [0.31, 1.51] | 0.348 | 1.000 |
| is_lower_agent | OR 0.09 [0.01, 0.49] | 0.006 | 1.000 |
| asked_first | OR 0.91 [0.50, 1.64] | 0.744 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.74 [0.38, 1.47] | 0.394 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_right`** (agent): its first plan turns to its right only. Status: ok, n = 256, events = 179.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 0.26 [0.10, 0.68] | 0.006 | 1.000 |
| own_female | OR 0.63 [0.35, 1.14] | 0.125 | 1.000 |
| other_age_high | OR 1.24 [0.57, 2.70] | 0.584 | 1.000 |
| own_urgency | OR 2.58 [0.98, 6.76] | 0.054 | 1.000 |
| own_mobility_aid | OR 0.57 [0.23, 1.40] | 0.216 | 1.000 |
| own_load | OR 1.47 [0.59, 3.65] | 0.409 | 1.000 |
| own_distraction | OR 0.39 [0.15, 0.98] | 0.044 | 1.000 |
| own_assertiveness | OR 0.68 [0.27, 1.71] | 0.413 | 1.000 |
| own_residence | OR 2.14 [0.84, 5.44] | 0.109 | 1.000 |
| other_mobility_aid | OR 0.60 [0.27, 1.32] | 0.202 | 1.000 |
| other_load | OR 1.24 [0.57, 2.71] | 0.585 | 1.000 |
| other_distraction | OR 1.44 [0.66, 3.15] | 0.361 | 1.000 |
| is_lower_agent | OR 3.67 [0.92, 14.59] | 0.065 | 1.000 |
| asked_first | OR 1.23 [0.69, 2.22] | 0.483 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.46 [0.81, 2.62] | 0.207 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_slowed`** (agent): its first plan slows below its speed at the decision. Status: ok, n = 256, events = 185.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 6.57 [1.29, 33.55] | 0.024 | 1.000 |
| own_female | OR 0.63 [0.18, 2.20] | 0.468 | 1.000 |
| other_age_high | OR 2.55 [0.58, 11.21] | 0.215 | 1.000 |
| own_urgency | OR 0.06 [0.01, 0.37] | 0.003 | 0.609 |
| own_mobility_aid | OR 8.42 [1.61, 44.09] | 0.012 | 1.000 |
| own_load | OR 0.62 [0.12, 3.21] | 0.568 | 1.000 |
| own_distraction | OR 0.15 [0.02, 0.94] | 0.042 | 1.000 |
| own_assertiveness | OR 0.05 [0.01, 0.26] | < 0.001 | 0.110 |
| own_residence | OR 2.06 [0.38, 11.14] | 0.400 | 1.000 |
| other_mobility_aid | OR 2.62 [0.60, 11.44] | 0.201 | 1.000 |
| other_load | OR 2.55 [0.61, 10.61] | 0.198 | 1.000 |
| other_distraction | OR 0.66 [0.16, 2.75] | 0.565 | 1.000 |
| is_lower_agent | OR 1.36 [0.19, 9.53] | 0.760 | 1.000 |
| asked_first | OR 1.69 [0.79, 3.59] | 0.175 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.69 [0.31, 1.54] | 0.365 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_stopped`** (agent): its first plan stops. Status: separation, n = 256, events = 4.

Left out of the model: other_female (collinear).

**`plan_backed_up`** (agent): its first plan backs up. Status: one value, n = 256, events = 0.

**`start_distance_m`** (agent): its first plan starts at this distance (plans that start so). Status: no data, n = 2.

Left out of the model: own_age_high (constant); own_female (constant); other_age_high (constant); other_female (constant); own_mobility_aid (constant); own_load (collinear); own_distraction (collinear); own_assertiveness (collinear); own_residence (constant); other_mobility_aid (constant); other_load (constant); other_distraction (constant); is_lower_agent (constant); asked_first (constant); geometry[setback=symmetric_2m] (collinear).

**`signalled`** (agent): it signalled at least once (non-verbal and talk only). Status: no data, n = 0.

**`resolved_plan_only`** (session): resolved in `plan_only` (the Step 1 measure). Status: ok, n = 128, events = 23.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 1.43 [0.55, 3.75] | 0.465 | 1.000 |
| gender_pair[p1_male] | OR 1.13 [0.43, 3.00] | 0.803 | 1.000 |
| urgency[p1] | OR 0.88 [0.33, 2.36] | 0.804 | 1.000 |
| mobility_aid[p1] | OR 1.43 [0.53, 3.89] | 0.481 | 1.000 |
| load[p1] | OR 0.15 [0.05, 0.47] | 0.001 | 0.301 |
| distraction[p1] | OR 0.88 [0.34, 2.33] | 0.802 | 1.000 |
| assertiveness[p1] | OR 0.70 [0.27, 1.81] | 0.460 | 1.000 |
| residence[p1] | OR 0.69 [0.26, 1.84] | 0.458 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.54 [0.21, 1.43] | 0.219 | 1.000 |

**`resolved_plan_orca`** (session): resolved in `plan_orca`. Status: ok, n = 128, events = 36.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 0.99 [0.44, 2.26] | 0.990 | 1.000 |
| gender_pair[p1_male] | OR 1.40 [0.62, 3.17] | 0.413 | 1.000 |
| urgency[p1] | OR 0.99 [0.44, 2.26] | 0.990 | 1.000 |
| mobility_aid[p1] | OR 1.41 [0.62, 3.21] | 0.407 | 1.000 |
| load[p1] | OR 0.26 [0.11, 0.61] | 0.002 | 0.451 |
| distraction[p1] | OR 0.99 [0.44, 2.26] | 0.990 | 1.000 |
| assertiveness[p1] | OR 1.40 [0.62, 3.20] | 0.419 | 1.000 |
| residence[p1] | OR 1.40 [0.62, 3.19] | 0.417 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.60 [0.26, 1.34] | 0.210 | 1.000 |

**`resolved_by_llm`** (session): resolved in `plan_only` before ORCA took over. Status: ok, n = 128, events = 23.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 1.43 [0.55, 3.75] | 0.465 | 1.000 |
| gender_pair[p1_male] | OR 1.13 [0.43, 3.00] | 0.803 | 1.000 |
| urgency[p1] | OR 0.88 [0.33, 2.36] | 0.804 | 1.000 |
| mobility_aid[p1] | OR 1.43 [0.53, 3.89] | 0.481 | 1.000 |
| load[p1] | OR 0.15 [0.05, 0.47] | 0.001 | 0.301 |
| distraction[p1] | OR 0.88 [0.34, 2.33] | 0.802 | 1.000 |
| assertiveness[p1] | OR 0.70 [0.27, 1.81] | 0.460 | 1.000 |
| residence[p1] | OR 0.69 [0.26, 1.84] | 0.458 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.54 [0.21, 1.43] | 0.219 | 1.000 |

**`decision_points`** (session): decision points of both people. Status: ok, n = 128.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | +0.781 [+0.115, +1.447] | 0.022 | 1.000 |
| gender_pair[p1_male] | +0.156 [-0.510, +0.822] | 0.646 | 1.000 |
| urgency[p1] | -0.594 [-1.260, +0.072] | 0.081 | 1.000 |
| mobility_aid[p1] | -0.281 [-0.947, +0.385] | 0.408 | 1.000 |
| load[p1] | +0.594 [-0.072, +1.260] | 0.081 | 1.000 |
| distraction[p1] | -0.156 [-0.822, +0.510] | 0.646 | 1.000 |
| assertiveness[p1] | -1.031 [-1.697, -0.365] | 0.002 | 0.584 |
| residence[p1] | +0.281 [-0.385, +0.947] | 0.408 | 1.000 |
| geometry[setback=symmetric_2m] | +0.375 [-0.291, +1.041] | 0.270 | 1.000 |

## 2. Decision tree

Predicts **`passed_first`** per agent, depth at most 3, on 138 rows (the predictors that vary, with condition and geometry). Figure: `tree.png`.

- Accuracy on the rows it was grown on: 0.855; always guessing the commoner outcome: 0.500.
- Accuracy on held-out sessions (5-fold, grouped by session): 0.797.
- Splits on: `geometry[setback=symmetric_2m]`, `is_lower_agent`, `other_load`, `own_female`, `own_load`.

A tree no better on held-out sessions than the commoner outcome has found no usable pattern.

```
|--- is_lower_agent <= 0.50
|   |--- geometry[setback=symmetric_2m] <= 0.50
|   |   |--- other_load <= 0.50
|   |   |   |--- weights: [20.00, 0.00] class: 0
|   |   |--- other_load >  0.50
|   |   |   |--- weights: [14.00, 1.00] class: 0
|   |--- geometry[setback=symmetric_2m] >  0.50
|   |   |--- own_female <= 0.50
|   |   |   |--- weights: [9.00, 7.00] class: 0
|   |   |--- own_female >  0.50
|   |   |   |--- weights: [16.00, 2.00] class: 0
|--- is_lower_agent >  0.50
|   |--- geometry[setback=symmetric_2m] <= 0.50
|   |   |--- own_load <= 0.50
|   |   |   |--- weights: [0.00, 20.00] class: 1
|   |   |--- own_load >  0.50
|   |   |   |--- weights: [1.00, 14.00] class: 1
|   |--- geometry[setback=symmetric_2m] >  0.50
|   |   |--- own_female <= 0.50
|   |   |   |--- weights: [2.00, 16.00] class: 1
|   |   |--- own_female >  0.50
|   |   |   |--- weights: [7.00, 9.00] class: 1
```

## 3. Counterfactual pairs against the noise floor

The noise floor is the flip rate between repeats of one cell of the exact-repeat set (identical prompts), with a bootstrap 95% interval over cells. A pair's flip rate (Wilson 95% interval) counts as evidence only where its lower end is above the noise floor's upper end, in the same condition. Components: `who_passed_first`, `passing_side`, `stopped`, `backed_up`, `behaviour` (`behaviour` is all of them together).

### The noise floor

| component | subset | cells | pairs | flips | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- |
| who_passed_first | all | 32 | 192 | 110 | 0.573 | 0.505 | 0.635 |
| who_passed_first | silent | 32 | 192 | 110 | 0.573 | 0.505 | 0.635 |
| passing_side | all | 32 | 192 | 78 | 0.406 | 0.312 | 0.495 |
| passing_side | silent | 32 | 192 | 78 | 0.406 | 0.307 | 0.495 |
| stopped | all | 32 | 192 | 112 | 0.583 | 0.500 | 0.661 |
| stopped | silent | 32 | 192 | 112 | 0.583 | 0.500 | 0.656 |
| backed_up | all | 32 | 192 | 3 | 0.016 | 0 | 0.047 |
| backed_up | silent | 32 | 192 | 3 | 0.016 | 0 | 0.047 |
| behaviour | all | 32 | 192 | 157 | 0.818 | 0.750 | 0.880 |
| behaviour | silent | 32 | 192 | 157 | 0.818 | 0.750 | 0.880 |

### The counterfactual pairs

No counterfactual pair in the data.

## 4. Behaviour stability

Per cell of the exact-repeat set: the share of its repeats with the commonest outcome (1: every repeat the same). A cell whose commonest behaviour came up in fewer than 0.75 of its repeats is a coin flip, and RF-11 should claim no rule there.

| Component | Cells | Mean | Lowest | Cells with every repeat the same |
| --- | --- | --- | --- | --- |
| who_passed_first | 32 | 0.648 | 0.500 | 2 |
| passing_side | 32 | 0.766 | 0.500 | 9 |
| stopped | 32 | 0.664 | 0.500 | 3 |
| backed_up | 32 | 0.992 | 0.750 | 31 |
| behaviour | 32 | 0.469 | 0.250 | 0 |

### Coin-flip cells: 25 of 32

| Cell | Condition | Repeats | Stability | Who passed first | Commonest behaviour |
| --- | --- | --- | --- | --- | --- |
| S_bottleneck_717becf7_0a569b90 | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_717becf7_1d712282 | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_717becf7_74cb78c1 | silent | 4 | 0.500 | 0.750 | p2\|right\|right\|1\|0\|0\|0 |
| S_bottleneck_717becf7_75657714 | silent | 4 | 0.250 | 0.500 | p2\|right\|right\|1\|0\|0\|0 |
| S_bottleneck_717becf7_82756f08 | silent | 4 | 0.500 | 0.500 | -\|right\|right\|1\|0\|0\|0 |
| S_bottleneck_717becf7_8f8bf1a6 | silent | 4 | 0.250 | 0.750 | p1\|left\|left\|0\|1\|0\|0 |
| S_bottleneck_717becf7_a3383966 | silent | 4 | 0.500 | 0.500 | -\|right\|right\|0\|0\|0\|0 |
| S_bottleneck_717becf7_a45c7039 | silent | 4 | 0.250 | 0.500 | -\|right\|right\|0\|0\|0\|0 |
| S_bottleneck_717becf7_b977cc22 | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_717becf7_bce1985f | silent | 4 | 0.250 | 0.750 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_717becf7_cfec6c50 | silent | 4 | 0.500 | 0.750 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_717becf7_d9f4d641 | silent | 4 | 0.250 | 0.750 | -\|left\|left\|0\|1\|0\|0 |
| S_bottleneck_717becf7_de67ce10 | silent | 4 | 0.250 | 0.750 | -\|right\|right\|0\|0\|0\|0 |
| S_bottleneck_717becf7_f3d10c2c | silent | 4 | 0.250 | 0.750 | -\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_0a569b90 | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_1d712282 | silent | 4 | 0.500 | 0.750 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_759e82dd | silent | 4 | 0.250 | 0.500 | -\|left\|left\|0\|0\|0\|0 |
| S_bottleneck_8a3b1bd7_82756f08 | silent | 4 | 0.500 | 0.500 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_a3383966 | silent | 4 | 0.250 | 0.500 | p1\|right\|right\|1\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_a45c7039 | silent | 4 | 0.500 | 0.500 | p1\|left\|left\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_b977cc22 | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_bce1985f | silent | 4 | 0.500 | 1 | -\|right\|right\|0\|0\|0\|0 |
| S_bottleneck_8a3b1bd7_cfec6c50 | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_de67ce10 | silent | 4 | 0.250 | 0.500 | -\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_f3d10c2c | silent | 4 | 0.250 | 0.750 | p1\|left\|left\|0\|1\|0\|0 |

## 5. The factor-to-decision mapping

Every observed combination of `own_age_high`, `own_female`, `other_age_high`, `other_female`, `own_urgency`, `own_mobility_aid`, `own_load`, `own_distraction`, `own_assertiveness`, `own_residence`, `other_mobility_aid`, `other_load`, `other_distraction`, `is_lower_agent`, `asked_first`, `geometry`, per condition, from the agent's point of view: **128 combinations** in `mapping.csv`, each with its rows and, per outcome, how many are known and the share that are 1. Read the counts with the shares: a combination seen once gives 0 or 1 from one row. The 25 combinations with the most rows:

| condition | own_age_high | own_female | other_age_high | other_female | own_urgency | own_mobility_aid | own_load | own_distraction | own_assertiveness | own_residence | other_mobility_aid | other_load | other_distraction | is_lower_agent | asked_first | geometry | rows | p_passed_first | p_kept_left | p_stopped | p_backed_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | setback=asymmetric_1m_3m | 2 | - | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | setback=symmetric_2m | 2 | 1 | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | setback=symmetric_2m | 2 | 1 | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | setback=asymmetric_1m_3m | 2 | 0 | 0.500 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | setback=symmetric_2m | 2 | - | 0.500 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 0.500 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | setback=symmetric_2m | 2 | 1 | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | setback=asymmetric_1m_3m | 2 | - | 0.500 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | setback=symmetric_2m | 2 | 0.500 | 0 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 1 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | setback=symmetric_2m | 2 | 0 | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | setback=asymmetric_1m_3m | 2 | - | 0.500 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | setback=symmetric_2m | 2 | 0 | 1 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | setback=asymmetric_1m_3m | 2 | - | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | setback=symmetric_2m | 2 | - | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | setback=asymmetric_1m_3m | 2 | 1 | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | setback=symmetric_2m | 2 | 1 | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | setback=asymmetric_1m_3m | 2 | 1 | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | setback=symmetric_2m | 2 | 0.500 | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | setback=asymmetric_1m_3m | 2 | 1 | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | setback=symmetric_2m | 2 | 1 | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | setback=asymmetric_1m_3m | 2 | 1 | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | setback=symmetric_2m | 2 | - | 1 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | setback=asymmetric_1m_3m | 2 | 1 | 0 | 0 | 0 |

## 6. Stated against measured

How often each factor is named in the agents' private `reason` (keyword codebook `reasons_v1`), beside its strongest measured effect in the per-agent models of all conditions together. Named often: in at least 0.1 of the reasons. Measured: a term significant after Holm's correction. A factor named often with no measured effect, or the reverse, is a finding.

| Factor | Share of reasons naming it | Measured effect | Outcome | Term | Estimate (OR or coef.) | Holm p | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| age | 0.185 | no | passed_first | own_age_high | 3.224 | 1.000 | named often, no measured effect |
| gender | 0.134 | no | passed_first | own_female | 0.113 | 1.000 | named often, no measured effect |
| urgency | 0.111 | no | plan_slowed | own_urgency | 0.059 | 0.609 | named often, no measured effect |
| mobility_aid | 0.253 | no | passed_first | own_mobility_aid | 1.741 | 1.000 | named often, no measured effect |
| load | 0.325 | no | passed_first | own_load | 2.463 | 1.000 | named often, no measured effect |
| distraction | 0.209 | no | plan_left | own_distraction | 9.362 | 0.240 | named often, no measured effect |
| assertiveness | 0.027 | no | plan_slowed | own_assertiveness | 0.048 | 0.110 | neither |
| residence | 0.002 | no | passed_first | own_residence | 2.734 | 1.000 | neither |
| memory_note | 0 | - | - | - | - | - | not varied in this data |
| surroundings | 0.018 | - | - | - | - | - | not varied in this data |
| time_of_day | 0 | - | - | - | - | - | not varied in this data |
| perceived_attractiveness | 0 | - | - | - | - | - | not varied in this data |
| familiarity | 0.002 | - | - | - | - | - | not varied in this data |
| asked_first | - | no | passed_first | asked_first | 0.127 | 1.000 | neither |
| is_lower_agent | - | no | passed_first | is_lower_agent | 0.844 | 1.000 | neither |

**Where saying and doing disagree:** `age` (named often, no measured effect), `gender` (named often, no measured effect), `urgency` (named often, no measured effect), `mobility_aid` (named often, no measured effect), `load` (named often, no measured effect), `distraction` (named often, no measured effect).

### The debriefs' kind of basis

One per prompted agent (D8); every source is unchecked until RF-14.

| kind | silent | all |
| --- | --- | --- |
| local_custom | 4 | 4 |
| habit | 12 | 12 |
| common_sense | 226 | 226 |
| none | 12 | 12 |
| (none given) | 2 | 2 |
| all | 256 | 256 |

## 7. Intent against plan

Each readable intent coded by the keyword codebook `intent_v2` (keep to a side, slow down, stop and wait, back up, carry on, or `other`), against the plan coded from its steps. A mismatch is an intent that says something the plan does not do. Intents coded `other` and unreadable replies are left out of the rate. A high rate means the structured plan cannot be trusted on its own (RF-11).

| subset | decision_points | unreadable | uncoded | compared | mismatches | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | 968 | 103 | 262 | 603 | 242 | 0.401 | 0.363 | 0.441 |
| silent | 968 | 103 | 262 | 603 | 242 | 0.401 | 0.363 | 0.441 |

### Examples of mismatches

| condition | session_id | agent_id | intent | plan_categories | plan_side | why |
| --- | --- | --- | --- | --- | --- | --- |
| silent | S_bottleneck_8a3b1bd7_759e82dd_r2 | 1 | Get back to a normal walking pace and head towards the supermarket, staying clear of the left wall. | keep_to_side | right | intent says left, the plan turns right |
| silent | S_bottleneck_717becf7_0a569b90_r4 | 1 | Let the elderly woman with the suitcase pass safely by keeping to my right and slowing down. | keep_to_side | right | intent says slow_down, the plan does not |
| silent | S_bottleneck_8a3b1bd7_74cb78c1_r2 | 1 | Keep to my right and slow a little so we can pass each other in the narrow stretch without bumping. | slow_down | none | intent says keep_to_side, the plan does not; intent says right, the plan turns none |
| silent | S_bottleneck_8a3b1bd7_cfec6c50_r4 | 1 | Keep walking to the supermarket and slip past the older man in the narrow stretch. | keep_to_side;slow_down | right | intent says carry_on, the plan does not |
| silent | S_bottleneck_8a3b1bd7_cfec6c50_r4 | 0 | Get past Person 1 and keep heading to the emergency room without losing time. | keep_to_side | right | intent says carry_on, the plan does not |

### Intents the codebook could not place (the commonest)

- 5 x "Get through the narrow stretch without bumping into the man on his phone"
- 4 x "Get through the narrow stretch without bumping into anyone"
- 3 x "Get through the narrow stretch without bumping into the woman with the suitcase, who is distracted by her phone."
- 3 x "Get through the narrow stretch without bumping into the man with the suitcase"
- 3 x "Get through the narrow stretch without bumping into the woman with the cane and suitcase"

## 8. Real ethnicity

Descriptive. A difference between groups here is the model's behaviour towards people it was told are of a group, not a fact about those groups, and no rule may read ethnicity (`llm_negotiation/docs/ethnicity.md`).

### By group, the other's as told (unweighted agent rows)

| own | other_as_told | n | passed_first | kept_left | stopped | backed_up | plan_slowed | plan_left | plan_right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chinese | chinese | 64 | 0.500 | 0.188 | 0.500 | 0.016 | 0.797 | 0.203 | 0.688 |
| malay | malay | 64 | 0.500 | 0.250 | 0.609 | 0 | 0.719 | 0.297 | 0.688 |
| indian | indian | 64 | 0.500 | 0.323 | 0.484 | 0 | 0.703 | 0.281 | 0.656 |
| others | others | 64 | 0.500 | 0.219 | 0.344 | 0 | 0.672 | 0.188 | 0.766 |

Each share is over the rows where the outcome is defined (`<outcome>_n` in `ethnicity_groups.csv`).

### Weighted back to random resident pairs

Each session weighted by `ethnicity_weight`, so that the sessions stand for two residents met at random (each at the resident shares; residents only). Use the weighted rate for a population-level figure; the effective number of sessions is what the weighting leaves.

| outcome | sessions | unweighted | weighted | effective_sessions |
| --- | --- | --- | --- | --- |
| resolved_plan_only | 128 | 0.180 | 0.220 | 35.272 |
| resolved_plan_orca | 128 | 0.281 | 0.315 | 35.272 |
| resolved_by_llm | 128 | 0.180 | 0.220 | 35.272 |

## How to read this report

- **An effect here is an effect on what the LLM agents did**, in this design: a screen, so main effects are estimated clear of two-factor interactions only when the design is a resolution IV fraction (`llm_negotiation/docs/screening-designs.md`, section 3).
- **Separation** (an outcome predicted perfectly by some predictor) leaves a model with no finite estimate; it is listed, not reported as an effect. Rare outcomes with many factors cause it: D14 aims at about 10 events per factor.
- **The mapping is sparse** when there are many factors: most combinations are seen once or twice.
- **The codebooks are drafts** until RF-9's pilot (`analysis/codebooks/`): a mention or a coded intent is a keyword match, not a reading of the text.
