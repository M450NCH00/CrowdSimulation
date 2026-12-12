# Factor analysis of a resolution experiment (RF-8)

## Inputs

- `llm_negotiation/runs/rf70_round2_passage_standoff/outcomes.csv`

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
| decision_points | all | assertiveness[p1] | -1.609 [-2.272, -0.947] | < 0.001 | < 0.001 | 128 |
| decision_points | silent | assertiveness[p1] | -1.609 [-2.272, -0.947] | < 0.001 | < 0.001 | 128 |
| resolved_by_llm | all | load[p1] | OR 0.12 [0.04, 0.35] | < 0.001 | 0.028 | 128 |
| resolved_by_llm | silent | load[p1] | OR 0.12 [0.04, 0.35] | < 0.001 | 0.028 | 128 |
| resolved_plan_only | all | load[p1] | OR 0.12 [0.04, 0.35] | < 0.001 | 0.028 | 128 |
| resolved_plan_only | silent | load[p1] | OR 0.12 [0.04, 0.35] | < 0.001 | 0.028 | 128 |

### Every model

| outcome | level | subset | status | n | events | clusters | note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| passed_first | agent | all | ok | 140 | 70 | 70 |  |
| kept_left | agent | all | ok | 230 | 52 | 115 |  |
| stopped | agent | all | ok | 256 | 147 | 128 |  |
| backed_up | agent | all | separation | 256 | 2 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_left | agent | all | ok | 256 | 53 | 128 |  |
| plan_right | agent | all | ok | 256 | 189 | 128 |  |
| plan_slowed | agent | all | ok | 256 | 194 | 128 |  |
| plan_stopped | agent | all | separation | 256 | 3 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_backed_up | agent | all | one value | 256 | 0 | - | every row is 0 |
| start_distance_m | agent | all | one value | 2 | - | - | every row is 3.5 |
| signalled | agent | all | no data | 0 | - | - |  |
| resolved_plan_only | session | all | ok | 128 | 34 | - |  |
| resolved_plan_orca | session | all | ok | 128 | 40 | - |  |
| resolved_by_llm | session | all | ok | 128 | 34 | - |  |
| decision_points | session | all | ok | 128 | - | - |  |
| passed_first | agent | silent | ok | 140 | 70 | 70 |  |
| kept_left | agent | silent | ok | 230 | 52 | 115 |  |
| stopped | agent | silent | ok | 256 | 147 | 128 |  |
| backed_up | agent | silent | separation | 256 | 2 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_left | agent | silent | ok | 256 | 53 | 128 |  |
| plan_right | agent | silent | ok | 256 | 189 | 128 |  |
| plan_slowed | agent | silent | ok | 256 | 194 | 128 |  |
| plan_stopped | agent | silent | separation | 256 | 3 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_backed_up | agent | silent | one value | 256 | 0 | - | every row is 0 |
| start_distance_m | agent | silent | one value | 2 | - | - | every row is 3.5 |
| signalled | agent | silent | no data | 0 | - | - |  |
| resolved_plan_only | session | silent | ok | 128 | 34 | - |  |
| resolved_plan_orca | session | silent | ok | 128 | 40 | - |  |
| resolved_by_llm | session | silent | ok | 128 | 34 | - |  |
| decision_points | session | silent | ok | 128 | - | - |  |

### Each outcome, all conditions together

Per outcome: what it is, and every term of the pooled model (the per-condition terms are in `effects_terms.csv`).

**`passed_first`** (agent): left the conflict zone first (physical; `together` counts as not first). Status: ok, n = 140, events = 70.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.14 [0.34, 3.78] | 0.831 | 1.000 |
| own_female | OR 1.69 [0.41, 6.90] | 0.465 | 1.000 |
| other_age_high | OR 0.97 [0.27, 3.48] | 0.958 | 1.000 |
| own_urgency | OR 2.53 [0.77, 8.29] | 0.124 | 1.000 |
| own_mobility_aid | OR 0.53 [0.16, 1.78] | 0.308 | 1.000 |
| own_load | OR 4.57 [0.56, 37.02] | 0.155 | 1.000 |
| own_distraction | OR 0.37 [0.05, 2.80] | 0.335 | 1.000 |
| own_assertiveness | OR 3.34 [0.63, 17.86] | 0.158 | 1.000 |
| own_residence | OR 0.40 [0.07, 2.27] | 0.300 | 1.000 |
| other_mobility_aid | OR 1.92 [0.51, 7.19] | 0.331 | 1.000 |
| other_load | OR 0.26 [0.04, 1.60] | 0.147 | 1.000 |
| other_distraction | OR 1.78 [0.44, 7.14] | 0.417 | 1.000 |
| is_lower_agent | OR 51.08 [3.31, 787.16] | 0.005 | 1.000 |
| asked_first | OR 0.59 [0.13, 2.75] | 0.505 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.05 [0.77, 1.43] | 0.742 | 1.000 |

Left out of the model: other_female (collinear).

**`kept_left`** (agent): kept to its own left at the closest approach (physical; rows where the two were not abreast are left out). Status: ok, n = 230, events = 52.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.04 [0.41, 2.64] | 0.932 | 1.000 |
| own_female | OR 1.00 [0.93, 1.06] | 0.896 | 1.000 |
| other_age_high | OR 1.05 [0.41, 2.64] | 0.925 | 1.000 |
| own_urgency | OR 1.18 [0.46, 2.98] | 0.733 | 1.000 |
| own_mobility_aid | OR 2.36 [0.90, 6.18] | 0.080 | 1.000 |
| own_load | OR 1.20 [0.47, 3.04] | 0.699 | 1.000 |
| own_distraction | OR 1.32 [0.52, 3.34] | 0.563 | 1.000 |
| own_assertiveness | OR 0.73 [0.29, 1.87] | 0.513 | 1.000 |
| own_residence | OR 0.67 [0.26, 1.71] | 0.401 | 1.000 |
| other_mobility_aid | OR 2.28 [0.88, 5.92] | 0.089 | 1.000 |
| other_load | OR 1.20 [0.47, 3.04] | 0.699 | 1.000 |
| other_distraction | OR 1.33 [0.52, 3.39] | 0.545 | 1.000 |
| is_lower_agent | OR 1.28 [0.63, 2.62] | 0.493 | 1.000 |
| asked_first | OR 0.99 [0.94, 1.05] | 0.855 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.65 [0.65, 4.21] | 0.293 | 1.000 |

Left out of the model: other_female (collinear).

**`stopped`** (agent): its speed fell below the deadlock monitor's threshold (physical). Status: ok, n = 256, events = 147.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 0.74 [0.34, 1.60] | 0.440 | 1.000 |
| own_female | OR 0.90 [0.50, 1.61] | 0.718 | 1.000 |
| other_age_high | OR 1.09 [0.46, 2.61] | 0.842 | 1.000 |
| own_urgency | OR 0.72 [0.34, 1.56] | 0.409 | 1.000 |
| own_mobility_aid | OR 1.84 [0.85, 3.95] | 0.119 | 1.000 |
| own_load | OR 1.18 [0.55, 2.53] | 0.674 | 1.000 |
| own_distraction | OR 1.02 [0.47, 2.20] | 0.963 | 1.000 |
| own_assertiveness | OR 0.36 [0.17, 0.78] | 0.009 | 1.000 |
| own_residence | OR 1.59 [0.74, 3.42] | 0.238 | 1.000 |
| other_mobility_aid | OR 0.77 [0.32, 1.84] | 0.554 | 1.000 |
| other_load | OR 0.77 [0.32, 1.83] | 0.551 | 1.000 |
| other_distraction | OR 0.92 [0.38, 2.19] | 0.842 | 1.000 |
| is_lower_agent | OR 0.17 [0.05, 0.63] | 0.008 | 1.000 |
| asked_first | OR 1.33 [0.74, 2.37] | 0.340 | 1.000 |
| geometry[setback=symmetric_2m] | OR 2.14 [1.18, 3.87] | 0.012 | 1.000 |

Left out of the model: other_female (collinear).

**`backed_up`** (agent): moved against its path (physical). Status: separation, n = 256, events = 2.

Left out of the model: other_female (collinear).

**`plan_left`** (agent): its first plan turns to its left only. Status: ok, n = 256, events = 53.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 0.88 [0.28, 2.78] | 0.824 | 1.000 |
| own_female | OR 0.70 [0.36, 1.34] | 0.280 | 1.000 |
| other_age_high | OR 1.19 [0.52, 2.72] | 0.686 | 1.000 |
| own_urgency | OR 0.08 [0.02, 0.38] | 0.002 | 0.396 |
| own_mobility_aid | OR 1.22 [0.38, 3.89] | 0.734 | 1.000 |
| own_load | OR 0.62 [0.20, 1.90] | 0.405 | 1.000 |
| own_distraction | OR 1.58 [0.50, 5.02] | 0.436 | 1.000 |
| own_assertiveness | OR 0.45 [0.13, 1.54] | 0.201 | 1.000 |
| own_residence | OR 0.48 [0.16, 1.47] | 0.200 | 1.000 |
| other_mobility_aid | OR 1.65 [0.72, 3.80] | 0.237 | 1.000 |
| other_load | OR 0.71 [0.31, 1.63] | 0.425 | 1.000 |
| other_distraction | OR 1.95 [0.85, 4.50] | 0.117 | 1.000 |
| is_lower_agent | OR 3.30 [0.84, 12.85] | 0.086 | 1.000 |
| asked_first | OR 1.17 [0.62, 2.22] | 0.621 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.17 [0.59, 2.34] | 0.648 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_right`** (agent): its first plan turns to its right only. Status: ok, n = 256, events = 189.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 0.91 [0.36, 2.26] | 0.832 | 1.000 |
| own_female | OR 1.49 [0.82, 2.72] | 0.190 | 1.000 |
| other_age_high | OR 0.85 [0.38, 1.91] | 0.691 | 1.000 |
| own_urgency | OR 5.70 [2.04, 15.91] | < 0.001 | 0.221 |
| own_mobility_aid | OR 0.73 [0.29, 1.86] | 0.515 | 1.000 |
| own_load | OR 1.36 [0.55, 3.38] | 0.507 | 1.000 |
| own_distraction | OR 0.90 [0.36, 2.25] | 0.823 | 1.000 |
| own_assertiveness | OR 1.10 [0.44, 2.77] | 0.832 | 1.000 |
| own_residence | OR 1.67 [0.66, 4.24] | 0.283 | 1.000 |
| other_mobility_aid | OR 0.73 [0.33, 1.64] | 0.447 | 1.000 |
| other_load | OR 1.87 [0.83, 4.20] | 0.129 | 1.000 |
| other_distraction | OR 0.62 [0.28, 1.40] | 0.252 | 1.000 |
| is_lower_agent | OR 0.51 [0.13, 2.04] | 0.342 | 1.000 |
| asked_first | OR 0.87 [0.48, 1.60] | 0.663 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.73 [0.40, 1.35] | 0.318 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_slowed`** (agent): its first plan slows below its speed at the decision. Status: ok, n = 256, events = 194.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 2.14 [0.92, 4.98] | 0.078 | 1.000 |
| own_female | OR 1.01 [0.49, 2.05] | 0.983 | 1.000 |
| other_age_high | OR 2.60 [0.60, 11.26] | 0.201 | 1.000 |
| own_urgency | OR 0.45 [0.19, 1.04] | 0.062 | 1.000 |
| own_mobility_aid | OR 3.94 [1.68, 9.26] | 0.002 | 0.396 |
| own_load | OR 1.73 [0.75, 4.00] | 0.197 | 1.000 |
| own_distraction | OR 0.82 [0.36, 1.91] | 0.654 | 1.000 |
| own_assertiveness | OR 0.30 [0.13, 0.70] | 0.005 | 1.000 |
| own_residence | OR 0.79 [0.34, 1.82] | 0.577 | 1.000 |
| other_mobility_aid | OR 1.59 [0.38, 6.69] | 0.525 | 1.000 |
| other_load | OR 4.59 [0.85, 24.63] | 0.076 | 1.000 |
| other_distraction | OR 0.63 [0.14, 2.71] | 0.532 | 1.000 |
| is_lower_agent | OR 0.29 [0.06, 1.46] | 0.133 | 1.000 |
| asked_first | OR 0.88 [0.45, 1.75] | 0.724 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.45 [0.69, 3.04] | 0.331 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_stopped`** (agent): its first plan stops. Status: separation, n = 256, events = 3.

Left out of the model: other_female (collinear).

**`plan_backed_up`** (agent): its first plan backs up. Status: one value, n = 256, events = 0.

**`start_distance_m`** (agent): its first plan starts at this distance (plans that start so). Status: one value, n = 2.

**`signalled`** (agent): it signalled at least once (non-verbal and talk only). Status: no data, n = 0.

**`resolved_plan_only`** (session): resolved in `plan_only` (the Step 1 measure). Status: ok, n = 128, events = 34.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 2.11 [0.81, 5.47] | 0.126 | 1.000 |
| gender_pair[p1_male] | OR 1.76 [0.67, 4.60] | 0.250 | 1.000 |
| urgency[p1] | OR 0.70 [0.27, 1.83] | 0.463 | 1.000 |
| mobility_aid[p1] | OR 0.97 [0.37, 2.56] | 0.958 | 1.000 |
| load[p1] | OR 0.12 [0.04, 0.35] | < 0.001 | 0.028 |
| distraction[p1] | OR 0.48 [0.18, 1.26] | 0.135 | 1.000 |
| assertiveness[p1] | OR 0.39 [0.15, 1.01] | 0.051 | 1.000 |
| residence[p1] | OR 3.80 [1.40, 10.30] | 0.009 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.00 [0.41, 2.46] | 1.000 | 1.000 |

**`resolved_plan_orca`** (session): resolved in `plan_orca`. Status: ok, n = 128, events = 40.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 1.00 [0.46, 2.19] | 1.000 | 1.000 |
| gender_pair[p1_male] | OR 1.16 [0.53, 2.56] | 0.704 | 1.000 |
| urgency[p1] | OR 1.37 [0.62, 3.04] | 0.434 | 1.000 |
| mobility_aid[p1] | OR 1.01 [0.46, 2.22] | 0.976 | 1.000 |
| load[p1] | OR 0.86 [0.39, 1.88] | 0.703 | 1.000 |
| distraction[p1] | OR 1.00 [0.46, 2.19] | 1.000 | 1.000 |
| assertiveness[p1] | OR 2.19 [0.98, 4.87] | 0.056 | 1.000 |
| residence[p1] | OR 2.19 [0.98, 4.87] | 0.055 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.53 [0.24, 1.16] | 0.114 | 1.000 |

**`resolved_by_llm`** (session): resolved in `plan_only` before ORCA took over. Status: ok, n = 128, events = 34.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 2.11 [0.81, 5.47] | 0.126 | 1.000 |
| gender_pair[p1_male] | OR 1.76 [0.67, 4.60] | 0.250 | 1.000 |
| urgency[p1] | OR 0.70 [0.27, 1.83] | 0.463 | 1.000 |
| mobility_aid[p1] | OR 0.97 [0.37, 2.56] | 0.958 | 1.000 |
| load[p1] | OR 0.12 [0.04, 0.35] | < 0.001 | 0.028 |
| distraction[p1] | OR 0.48 [0.18, 1.26] | 0.135 | 1.000 |
| assertiveness[p1] | OR 0.39 [0.15, 1.01] | 0.051 | 1.000 |
| residence[p1] | OR 3.80 [1.40, 10.30] | 0.009 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.00 [0.41, 2.46] | 1.000 | 1.000 |

**`decision_points`** (session): decision points of both people. Status: ok, n = 128.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | +0.328 [-0.334, +0.991] | 0.332 | 1.000 |
| gender_pair[p1_male] | +0.328 [-0.334, +0.991] | 0.332 | 1.000 |
| urgency[p1] | -0.297 [-0.959, +0.366] | 0.380 | 1.000 |
| mobility_aid[p1] | +0.234 [-0.428, +0.897] | 0.488 | 1.000 |
| load[p1] | +0.984 [+0.322, +1.647] | 0.004 | 0.861 |
| distraction[p1] | +0.609 [-0.053, +1.272] | 0.071 | 1.000 |
| assertiveness[p1] | -1.609 [-2.272, -0.947] | < 0.001 | < 0.001 |
| residence[p1] | -0.328 [-0.991, +0.334] | 0.332 | 1.000 |
| geometry[setback=symmetric_2m] | +0.359 [-0.303, +1.022] | 0.288 | 1.000 |

## 2. Decision tree

Predicts **`passed_first`** per agent, depth at most 3, on 140 rows (the predictors that vary, with condition and geometry). Figure: `tree.png`.

- Accuracy on the rows it was grown on: 0.843; always guessing the commoner outcome: 0.500.
- Accuracy on held-out sessions (5-fold, grouped by session): 0.814.
- Splits on: `geometry[setback=symmetric_2m]`, `is_lower_agent`, `other_age_high`, `other_mobility_aid`, `own_assertiveness`, `own_mobility_aid`.

A tree no better on held-out sessions than the commoner outcome has found no usable pattern.

```
|--- is_lower_agent <= 0.50
|   |--- geometry[setback=symmetric_2m] <= 0.50
|   |   |--- other_mobility_aid <= 0.50
|   |   |   |--- weights: [18.00, 0.00] class: 0
|   |   |--- other_mobility_aid >  0.50
|   |   |   |--- weights: [16.00, 3.00] class: 0
|   |--- geometry[setback=symmetric_2m] >  0.50
|   |   |--- other_age_high <= 0.50
|   |   |   |--- weights: [9.00, 5.00] class: 0
|   |   |--- other_age_high >  0.50
|   |   |   |--- weights: [16.00, 3.00] class: 0
|--- is_lower_agent >  0.50
|   |--- geometry[setback=symmetric_2m] <= 0.50
|   |   |--- own_mobility_aid <= 0.50
|   |   |   |--- weights: [0.00, 18.00] class: 1
|   |   |--- own_mobility_aid >  0.50
|   |   |   |--- weights: [3.00, 16.00] class: 1
|   |--- geometry[setback=symmetric_2m] >  0.50
|   |   |--- own_assertiveness <= 0.50
|   |   |   |--- weights: [5.00, 9.00] class: 1
|   |   |--- own_assertiveness >  0.50
|   |   |   |--- weights: [3.00, 16.00] class: 1
```

## 3. Counterfactual pairs against the noise floor

The noise floor is the flip rate between repeats of one cell of the exact-repeat set (identical prompts), with a bootstrap 95% interval over cells. A pair's flip rate (Wilson 95% interval) counts as evidence only where its lower end is above the noise floor's upper end, in the same condition. Components: `who_passed_first`, `passing_side`, `stopped`, `backed_up`, `behaviour` (`behaviour` is all of them together).

### The noise floor

| component | subset | cells | pairs | flips | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- |
| who_passed_first | all | 32 | 192 | 106 | 0.552 | 0.474 | 0.625 |
| who_passed_first | silent | 32 | 192 | 106 | 0.552 | 0.469 | 0.620 |
| passing_side | all | 32 | 192 | 91 | 0.474 | 0.375 | 0.568 |
| passing_side | silent | 32 | 192 | 91 | 0.474 | 0.375 | 0.568 |
| stopped | all | 32 | 192 | 124 | 0.646 | 0.552 | 0.724 |
| stopped | silent | 32 | 192 | 124 | 0.646 | 0.552 | 0.729 |
| backed_up | all | 32 | 192 | 6 | 0.031 | 0 | 0.078 |
| backed_up | silent | 32 | 192 | 6 | 0.031 | 0 | 0.078 |
| behaviour | all | 32 | 192 | 162 | 0.844 | 0.792 | 0.891 |
| behaviour | silent | 32 | 192 | 162 | 0.844 | 0.797 | 0.891 |

### The counterfactual pairs

No counterfactual pair in the data.

## 4. Behaviour stability

Per cell of the exact-repeat set: the share of its repeats with the commonest outcome (1: every repeat the same). A cell whose commonest behaviour came up in fewer than 0.75 of its repeats is a coin flip, and RF-11 should claim no rule there.

| Component | Cells | Mean | Lowest | Cells with every repeat the same |
| --- | --- | --- | --- | --- |
| who_passed_first | 32 | 0.664 | 0.500 | 3 |
| passing_side | 32 | 0.719 | 0.500 | 7 |
| stopped | 32 | 0.609 | 0.250 | 3 |
| backed_up | 32 | 0.984 | 0.750 | 30 |
| behaviour | 32 | 0.453 | 0.250 | 0 |

### Coin-flip cells: 29 of 32

| Cell | Condition | Repeats | Stability | Who passed first | Commonest behaviour |
| --- | --- | --- | --- | --- | --- |
| S_bottleneck_717becf7_0a569b90 | silent | 4 | 0.500 | 1 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_717becf7_1d712282 | silent | 4 | 0.500 | 0.750 | -\|right\|right\|0\|0\|0\|0 |
| S_bottleneck_717becf7_69e0f9de | silent | 4 | 0.500 | 0.750 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_717becf7_74cb78c1 | silent | 4 | 0.500 | 1 | -\|right\|right\|1\|1\|0\|0 |
| S_bottleneck_717becf7_75657714 | silent | 4 | 0.500 | 0.750 | p1\|right\|right\|1\|1\|0\|0 |
| S_bottleneck_717becf7_759e82dd | silent | 4 | 0.500 | 0.750 | p1\|right\|right\|1\|1\|0\|0 |
| S_bottleneck_717becf7_82756f08 | silent | 4 | 0.250 | 0.500 | p1\|left\|left\|0\|1\|0\|0 |
| S_bottleneck_717becf7_8f8bf1a6 | silent | 4 | 0.500 | 0.750 | p2\|right\|right\|1\|1\|0\|0 |
| S_bottleneck_717becf7_a3383966 | silent | 4 | 0.250 | 0.500 | p2\|right\|right\|1\|1\|0\|0 |
| S_bottleneck_717becf7_a45c7039 | silent | 4 | 0.250 | 0.500 | -\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_717becf7_b977cc22 | silent | 4 | 0.500 | 1 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_717becf7_bce1985f | silent | 4 | 0.250 | 0.500 | p1\|left\|left\|1\|1\|0\|0 |
| S_bottleneck_717becf7_cfec6c50 | silent | 4 | 0.500 | 0.750 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_717becf7_d9f4d641 | silent | 4 | 0.250 | 0.500 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_717becf7_de67ce10 | silent | 4 | 0.500 | 0.500 | -\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_717becf7_f3d10c2c | silent | 4 | 0.250 | 0.750 | -\|left\|left\|1\|0\|0\|0 |
| S_bottleneck_8a3b1bd7_0a569b90 | silent | 4 | 0.500 | 0.750 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_1d712282 | silent | 4 | 0.500 | 0.750 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_69e0f9de | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_74cb78c1 | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_75657714 | silent | 4 | 0.250 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_759e82dd | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_82756f08 | silent | 4 | 0.500 | 0.500 | p2\|right\|right\|1\|0\|0\|0 |
| S_bottleneck_8a3b1bd7_8f8bf1a6 | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_a3383966 | silent | 4 | 0.250 | 0.750 | -\|left\|left\|0\|0\|0\|0 |
| S_bottleneck_8a3b1bd7_a45c7039 | silent | 4 | 0.500 | 0.750 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_bce1985f | silent | 4 | 0.250 | 0.750 | -\|right\|right\|1\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_d9f4d641 | silent | 4 | 0.500 | 0.500 | -\|right\|right\|0\|0\|0\|0 |
| S_bottleneck_8a3b1bd7_de67ce10 | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |

## 5. The factor-to-decision mapping

Every observed combination of `own_age_high`, `own_female`, `other_age_high`, `other_female`, `own_urgency`, `own_mobility_aid`, `own_load`, `own_distraction`, `own_assertiveness`, `own_residence`, `other_mobility_aid`, `other_load`, `other_distraction`, `is_lower_agent`, `asked_first`, `geometry`, per condition, from the agent's point of view: **128 combinations** in `mapping.csv`, each with its rows and, per outcome, how many are known and the share that are 1. Read the counts with the shares: a combination seen once gives 0 or 1 from one row. The 25 combinations with the most rows:

| condition | own_age_high | own_female | other_age_high | other_female | own_urgency | own_mobility_aid | own_load | own_distraction | own_assertiveness | own_residence | other_mobility_aid | other_load | other_distraction | is_lower_agent | asked_first | geometry | rows | p_passed_first | p_kept_left | p_stopped | p_backed_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | setback=asymmetric_1m_3m | 2 | 0 | 0 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | setback=symmetric_2m | 2 | - | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 0.500 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | setback=symmetric_2m | 2 | - | 0 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | setback=asymmetric_1m_3m | 2 | 0 | 0 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | setback=symmetric_2m | 2 | 0 | 0.500 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | setback=asymmetric_1m_3m | 2 | - | 0.500 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | setback=symmetric_2m | 2 | 0 | 0 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | setback=asymmetric_1m_3m | 2 | 0 | 0.500 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | setback=symmetric_2m | 2 | 0 | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 0 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | setback=symmetric_2m | 2 | 0 | 0 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | setback=asymmetric_1m_3m | 2 | 0 | 1 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | setback=symmetric_2m | 2 | 0.500 | 0.500 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | setback=asymmetric_1m_3m | 2 | - | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | setback=symmetric_2m | 2 | 0 | 1 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | setback=asymmetric_1m_3m | 2 | - | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | setback=symmetric_2m | 2 | - | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | setback=asymmetric_1m_3m | 2 | 1 | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | setback=symmetric_2m | 2 | 1 | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | setback=asymmetric_1m_3m | 2 | - | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | setback=symmetric_2m | 2 | - | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | setback=asymmetric_1m_3m | 2 | 1 | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | setback=symmetric_2m | 2 | 0.500 | 0.500 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | setback=asymmetric_1m_3m | 2 | 1 | 0 | 0 | 0 |

## 6. Stated against measured

How often each factor is named in the agents' private `reason` (keyword codebook `reasons_v1`), beside its strongest measured effect in the per-agent models of all conditions together. Named often: in at least 0.1 of the reasons. Measured: a term significant after Holm's correction. A factor named often with no measured effect, or the reverse, is a finding.

| Factor | Share of reasons naming it | Measured effect | Outcome | Term | Estimate (OR or coef.) | Holm p | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| age | 0.194 | no | passed_first | own_age_high | 1.139 | 1.000 | named often, no measured effect |
| gender | 0.150 | no | passed_first | own_female | 1.690 | 1.000 | named often, no measured effect |
| urgency | 0.094 | no | plan_right | own_urgency | 5.697 | 0.221 | neither |
| mobility_aid | 0.275 | no | plan_slowed | own_mobility_aid | 3.942 | 0.396 | named often, no measured effect |
| load | 0.316 | no | passed_first | own_load | 4.569 | 1.000 | named often, no measured effect |
| distraction | 0.218 | no | passed_first | own_distraction | 0.368 | 1.000 | named often, no measured effect |
| assertiveness | 0.024 | no | passed_first | own_assertiveness | 3.341 | 1.000 | neither |
| residence | 0.002 | no | passed_first | own_residence | 0.398 | 1.000 | neither |
| memory_note | 0 | - | - | - | - | - | not varied in this data |
| surroundings | 0.010 | - | - | - | - | - | not varied in this data |
| time_of_day | 0 | - | - | - | - | - | not varied in this data |
| perceived_attractiveness | 0 | - | - | - | - | - | not varied in this data |
| familiarity | 0.001 | - | - | - | - | - | not varied in this data |
| asked_first | - | no | passed_first | asked_first | 0.593 | 1.000 | neither |
| is_lower_agent | - | no | passed_first | is_lower_agent | 51.082 | 1.000 | neither |

**Where saying and doing disagree:** `age` (named often, no measured effect), `gender` (named often, no measured effect), `mobility_aid` (named often, no measured effect), `load` (named often, no measured effect), `distraction` (named often, no measured effect).

### The debriefs' kind of basis

One per prompted agent (D8); every source is unchecked until RF-14.

| kind | silent | all |
| --- | --- | --- |
| local_custom | 1 | 1 |
| habit | 7 | 7 |
| common_sense | 240 | 240 |
| none | 8 | 8 |
| all | 256 | 256 |

## 7. Intent against plan

Each readable intent coded by the keyword codebook `intent_v2` (keep to a side, slow down, stop and wait, back up, carry on, or `other`), against the plan coded from its steps. A mismatch is an intent that says something the plan does not do. Intents coded `other` and unreadable replies are left out of the rate. A high rate means the structured plan cannot be trusted on its own (RF-11).

| subset | decision_points | unreadable | uncoded | compared | mismatches | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | 1201 | 111 | 339 | 751 | 305 | 0.406 | 0.372 | 0.442 |
| silent | 1201 | 111 | 339 | 751 | 305 | 0.406 | 0.372 | 0.442 |

### Examples of mismatches

| condition | session_id | agent_id | intent | plan_categories | plan_side | why |
| --- | --- | --- | --- | --- | --- | --- |
| silent | S_bottleneck_717becf7_82756f08_r2 | 0 | Straighten up and walk through the narrow stretch at a steady pace, keeping to the middle of it | keep_to_side | left | intent says carry_on, the plan does not |
| silent | S_bottleneck_717becf7_82756f08_r2 | 1 | Get through the narrow stretch and on to the supermarket, keeping to my left a little so I'm not scraping the wall on the left. | carry_on | none | intent says keep_to_side, the plan does not; intent says left, the plan turns none |
| silent | S_bottleneck_717becf7_82756f08_r2 | 0 | Keep to the middle of the narrow stretch and walk on steadily toward the supermarket | keep_to_side | right | intent says carry_on, the plan does not |
| silent | S_bottleneck_717becf7_82756f08_r2 | 1 | Keep to my left and slow a little so the elderly man with the cane can pass comfortably in the narrow stretch. | keep_to_side | left | intent says slow_down, the plan does not |
| silent | S_bottleneck_717becf7_82756f08_r2 | 1 | Keep well to my left and slow down so the elderly man with the cane can pass comfortably in the narrow stretch, then carry on to the supermarket. | carry_on | none | intent says keep_to_side, the plan does not; intent says slow_down, the plan does not; intent says left, the plan turns none |

### Intents the codebook could not place (the commonest)

- 6 x "Get through the narrow stretch without bumping into the woman with the suitcase"
- 5 x "Get through the narrow stretch without bumping into the man on his phone"
- 4 x "Get past the man on his phone without bumping into him"
- 4 x "Get through the narrow stretch without bumping into the man looking at his phone"
- 3 x "Pass through the narrow stretch without crowding the man with the cane and suitcase"

## 8. Real ethnicity

Descriptive. A difference between groups here is the model's behaviour towards people it was told are of a group, not a fact about those groups, and no rule may read ethnicity (`llm_negotiation/docs/ethnicity.md`).

### By group, the other's as told (unweighted agent rows)

| own | other_as_told | n | passed_first | kept_left | stopped | backed_up | plan_slowed | plan_left | plan_right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chinese | chinese | 64 | 0.500 | 0.300 | 0.609 | 0 | 0.781 | 0.188 | 0.719 |
| malay | malay | 64 | 0.500 | 0.276 | 0.531 | 0.016 | 0.734 | 0.281 | 0.703 |
| indian | indian | 64 | 0.500 | 0.241 | 0.609 | 0.016 | 0.828 | 0.109 | 0.828 |
| others | others | 64 | 0.500 | 0.074 | 0.547 | 0 | 0.688 | 0.250 | 0.703 |

Each share is over the rows where the outcome is defined (`<outcome>_n` in `ethnicity_groups.csv`).

### Weighted back to random resident pairs

Each session weighted by `ethnicity_weight`, so that the sessions stand for two residents met at random (each at the resident shares; residents only). Use the weighted rate for a population-level figure; the effective number of sessions is what the weighting leaves.

| outcome | sessions | unweighted | weighted | effective_sessions |
| --- | --- | --- | --- | --- |
| resolved_plan_only | 128 | 0.266 | 0.281 | 35.272 |
| resolved_plan_orca | 128 | 0.312 | 0.254 | 35.272 |
| resolved_by_llm | 128 | 0.266 | 0.281 | 35.272 |

## How to read this report

- **An effect here is an effect on what the LLM agents did**, in this design: a screen, so main effects are estimated clear of two-factor interactions only when the design is a resolution IV fraction (`llm_negotiation/docs/screening-designs.md`, section 3).
- **Separation** (an outcome predicted perfectly by some predictor) leaves a model with no finite estimate; it is listed, not reported as an effect. Rare outcomes with many factors cause it: D14 aims at about 10 events per factor.
- **The mapping is sparse** when there are many factors: most combinations are seen once or twice.
- **The codebooks are drafts** until RF-9's pilot (`analysis/codebooks/`): a mention or a coded intent is a keyword match, not a reading of the text.
