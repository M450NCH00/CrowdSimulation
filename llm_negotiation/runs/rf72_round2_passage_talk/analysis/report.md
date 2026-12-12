# Factor analysis of a resolution experiment (RF-8)

## Inputs

- `llm_negotiation/runs/rf72_round2_passage_talk/outcomes.csv`

- Sessions analysed (completed): **128** (talk: 128); left out: none.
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
| plan_slowed | all | own_assertiveness | OR 0.09 [0.03, 0.27] | < 0.001 | 0.004 | 256 |
| plan_slowed | talk | own_assertiveness | OR 0.09 [0.03, 0.27] | < 0.001 | 0.004 | 256 |
| start_distance_m | all | own_load | +1.157 [+0.802, +1.512] | < 0.001 | < 0.001 | 16 |
| start_distance_m | talk | own_load | +1.157 [+0.802, +1.512] | < 0.001 | < 0.001 | 16 |

### Every model

| outcome | level | subset | status | n | events | clusters | note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| passed_first | agent | all | ok | 142 | 71 | 71 |  |
| kept_left | agent | all | ok | 226 | 98 | 113 |  |
| stopped | agent | all | ok | 256 | 142 | 128 |  |
| backed_up | agent | all | separation | 256 | 1 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_left | agent | all | ok | 256 | 113 | 128 |  |
| plan_right | agent | all | ok | 256 | 139 | 128 |  |
| plan_slowed | agent | all | ok | 256 | 215 | 128 |  |
| plan_stopped | agent | all | separation | 256 | 11 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_backed_up | agent | all | one value | 256 | 0 | - | every row is 0 |
| start_distance_m | agent | all | ok | 16 | - | 15 |  |
| signalled | agent | all | separation | 256 | 243 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| resolved_plan_only | session | all | ok | 128 | 30 | - |  |
| resolved_plan_orca | session | all | ok | 128 | 36 | - |  |
| resolved_by_llm | session | all | ok | 128 | 30 | - |  |
| decision_points | session | all | ok | 128 | - | - |  |
| passed_first | agent | talk | ok | 142 | 71 | 71 |  |
| kept_left | agent | talk | ok | 226 | 98 | 113 |  |
| stopped | agent | talk | ok | 256 | 142 | 128 |  |
| backed_up | agent | talk | separation | 256 | 1 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_left | agent | talk | ok | 256 | 113 | 128 |  |
| plan_right | agent | talk | ok | 256 | 139 | 128 |  |
| plan_slowed | agent | talk | ok | 256 | 215 | 128 |  |
| plan_stopped | agent | talk | separation | 256 | 11 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_backed_up | agent | talk | one value | 256 | 0 | - | every row is 0 |
| start_distance_m | agent | talk | ok | 16 | - | 15 |  |
| signalled | agent | talk | separation | 256 | 243 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| resolved_plan_only | session | talk | ok | 128 | 30 | - |  |
| resolved_plan_orca | session | talk | ok | 128 | 36 | - |  |
| resolved_by_llm | session | talk | ok | 128 | 30 | - |  |
| decision_points | session | talk | ok | 128 | - | - |  |

### Each outcome, all conditions together

Per outcome: what it is, and every term of the pooled model (the per-condition terms are in `effects_terms.csv`).

**`passed_first`** (agent): left the conflict zone first (physical; `together` counts as not first). Status: ok, n = 142, events = 71.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.34 [0.30, 6.10] | 0.704 | 1.000 |
| own_female | OR 0.78 [0.16, 3.75] | 0.753 | 1.000 |
| other_age_high | OR 0.80 [0.17, 3.82] | 0.784 | 1.000 |
| own_urgency | OR 1.19 [0.25, 5.67] | 0.831 | 1.000 |
| own_mobility_aid | OR 0.59 [0.11, 3.09] | 0.529 | 1.000 |
| own_load | OR 2.52 [0.47, 13.55] | 0.281 | 1.000 |
| own_distraction | OR 2.36 [0.47, 11.88] | 0.297 | 1.000 |
| own_assertiveness | OR 2.76 [0.65, 11.62] | 0.167 | 1.000 |
| own_residence | OR 1.30 [0.32, 5.34] | 0.716 | 1.000 |
| other_mobility_aid | OR 1.49 [0.28, 7.89] | 0.641 | 1.000 |
| other_load | OR 0.45 [0.09, 2.20] | 0.323 | 1.000 |
| other_distraction | OR 0.42 [0.09, 1.97] | 0.273 | 1.000 |
| is_lower_agent | OR 8.11 [0.25, 264.40] | 0.239 | 1.000 |
| asked_first | OR 1.24 [0.27, 5.78] | 0.785 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.90 [0.78, 1.05] | 0.202 | 1.000 |

Left out of the model: other_female (collinear).

**`kept_left`** (agent): kept to its own left at the closest approach (physical; rows where the two were not abreast are left out). Status: ok, n = 226, events = 98.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 0.85 [0.38, 1.88] | 0.684 | 1.000 |
| own_female | OR 1.01 [0.93, 1.10] | 0.766 | 1.000 |
| other_age_high | OR 0.82 [0.38, 1.80] | 0.627 | 1.000 |
| own_urgency | OR 0.69 [0.31, 1.53] | 0.360 | 1.000 |
| own_mobility_aid | OR 1.20 [0.54, 2.66] | 0.647 | 1.000 |
| own_load | OR 1.22 [0.55, 2.72] | 0.620 | 1.000 |
| own_distraction | OR 0.80 [0.36, 1.78] | 0.588 | 1.000 |
| own_assertiveness | OR 1.87 [0.83, 4.19] | 0.128 | 1.000 |
| own_residence | OR 0.68 [0.31, 1.50] | 0.341 | 1.000 |
| other_mobility_aid | OR 1.19 [0.55, 2.59] | 0.664 | 1.000 |
| other_load | OR 1.17 [0.54, 2.57] | 0.687 | 1.000 |
| other_distraction | OR 0.84 [0.38, 1.82] | 0.654 | 1.000 |
| is_lower_agent | OR 1.02 [0.54, 1.93] | 0.946 | 1.000 |
| asked_first | OR 1.02 [0.94, 1.11] | 0.681 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.83 [0.38, 1.82] | 0.642 | 1.000 |

Left out of the model: other_female (collinear).

**`stopped`** (agent): its speed fell below the deadlock monitor's threshold (physical). Status: ok, n = 256, events = 142.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.43 [0.61, 3.33] | 0.408 | 1.000 |
| own_female | OR 0.78 [0.40, 1.52] | 0.473 | 1.000 |
| other_age_high | OR 2.97 [1.11, 7.91] | 0.030 | 1.000 |
| own_urgency | OR 0.26 [0.11, 0.60] | 0.002 | 0.442 |
| own_mobility_aid | OR 2.77 [1.19, 6.43] | 0.018 | 1.000 |
| own_load | OR 0.82 [0.35, 1.90] | 0.637 | 1.000 |
| own_distraction | OR 0.70 [0.31, 1.60] | 0.399 | 1.000 |
| own_assertiveness | OR 0.23 [0.10, 0.53] | < 0.001 | 0.150 |
| own_residence | OR 1.29 [0.56, 2.98] | 0.545 | 1.000 |
| other_mobility_aid | OR 2.00 [0.77, 5.21] | 0.155 | 1.000 |
| other_load | OR 1.64 [0.64, 4.18] | 0.300 | 1.000 |
| other_distraction | OR 2.00 [0.77, 5.22] | 0.157 | 1.000 |
| is_lower_agent | OR 1.10 [0.28, 4.32] | 0.888 | 1.000 |
| asked_first | OR 1.00 [0.52, 1.93] | 1.000 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.75 [0.98, 3.12] | 0.061 | 1.000 |

Left out of the model: other_female (collinear).

**`backed_up`** (agent): moved against its path (physical). Status: separation, n = 256, events = 1.

Left out of the model: other_female (collinear).

**`plan_left`** (agent): its first plan turns to its left only. Status: ok, n = 256, events = 113.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.56 [0.69, 3.54] | 0.284 | 1.000 |
| own_female | OR 0.73 [0.44, 1.22] | 0.233 | 1.000 |
| other_age_high | OR 0.94 [0.45, 1.94] | 0.857 | 1.000 |
| own_urgency | OR 0.39 [0.17, 0.90] | 0.027 | 1.000 |
| own_mobility_aid | OR 0.79 [0.35, 1.81] | 0.581 | 1.000 |
| own_load | OR 0.77 [0.34, 1.76] | 0.537 | 1.000 |
| own_distraction | OR 0.77 [0.34, 1.73] | 0.524 | 1.000 |
| own_assertiveness | OR 0.52 [0.23, 1.19] | 0.122 | 1.000 |
| own_residence | OR 0.26 [0.11, 0.60] | 0.002 | 0.465 |
| other_mobility_aid | OR 1.22 [0.59, 2.52] | 0.600 | 1.000 |
| other_load | OR 0.94 [0.45, 1.94] | 0.857 | 1.000 |
| other_distraction | OR 0.49 [0.24, 1.03] | 0.059 | 1.000 |
| is_lower_agent | OR 1.94 [0.58, 6.41] | 0.280 | 1.000 |
| asked_first | OR 1.29 [0.76, 2.17] | 0.347 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.04 [0.59, 1.82] | 0.900 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_right`** (agent): its first plan turns to its right only. Status: ok, n = 256, events = 139.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 0.63 [0.28, 1.44] | 0.277 | 1.000 |
| own_female | OR 1.46 [0.88, 2.44] | 0.145 | 1.000 |
| other_age_high | OR 1.22 [0.59, 2.53] | 0.594 | 1.000 |
| own_urgency | OR 2.93 [1.26, 6.78] | 0.012 | 1.000 |
| own_mobility_aid | OR 1.25 [0.55, 2.86] | 0.597 | 1.000 |
| own_load | OR 1.10 [0.48, 2.52] | 0.815 | 1.000 |
| own_distraction | OR 1.48 [0.66, 3.34] | 0.341 | 1.000 |
| own_assertiveness | OR 1.64 [0.72, 3.75] | 0.242 | 1.000 |
| own_residence | OR 3.84 [1.64, 8.99] | 0.002 | 0.512 |
| other_mobility_aid | OR 0.82 [0.40, 1.71] | 0.598 | 1.000 |
| other_load | OR 1.07 [0.52, 2.23] | 0.847 | 1.000 |
| other_distraction | OR 2.03 [0.98, 4.21] | 0.057 | 1.000 |
| is_lower_agent | OR 0.57 [0.18, 1.85] | 0.351 | 1.000 |
| asked_first | OR 0.84 [0.50, 1.40] | 0.497 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.96 [0.55, 1.70] | 0.901 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_slowed`** (agent): its first plan slows below its speed at the decision. Status: ok, n = 256, events = 215.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 2.77 [1.06, 7.23] | 0.038 | 1.000 |
| own_female | OR 0.71 [0.30, 1.68] | 0.439 | 1.000 |
| other_age_high | OR 2.21 [0.32, 15.34] | 0.423 | 1.000 |
| own_urgency | OR 0.45 [0.17, 1.21] | 0.113 | 1.000 |
| own_mobility_aid | OR 1.49 [0.58, 3.87] | 0.408 | 1.000 |
| own_load | OR 1.20 [0.46, 3.13] | 0.709 | 1.000 |
| own_distraction | OR 0.36 [0.14, 0.95] | 0.038 | 1.000 |
| own_assertiveness | OR 0.09 [0.03, 0.27] | < 0.001 | 0.004 |
| own_residence | OR 1.53 [0.59, 3.99] | 0.384 | 1.000 |
| other_mobility_aid | OR 5.52 [0.56, 54.67] | 0.144 | 1.000 |
| other_load | OR 2.21 [0.32, 15.37] | 0.424 | 1.000 |
| other_distraction | OR 2.21 [0.39, 12.56] | 0.372 | 1.000 |
| is_lower_agent | OR 2.57 [0.27, 24.09] | 0.408 | 1.000 |
| asked_first | OR 0.66 [0.29, 1.49] | 0.316 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.52 [0.64, 3.60] | 0.342 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_stopped`** (agent): its first plan stops. Status: separation, n = 256, events = 11.

Left out of the model: other_female (collinear).

**`plan_backed_up`** (agent): its first plan backs up. Status: one value, n = 256, events = 0.

**`start_distance_m`** (agent): its first plan starts at this distance (plans that start so). Status: ok, n = 16.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | -0.391 [-0.852, +0.070] | 0.097 | 1.000 |
| own_female | +0.246 [-0.667, +1.160] | 0.597 | 1.000 |
| other_age_high | -0.091 [-1.352, +1.170] | 0.888 | 1.000 |
| own_urgency | -0.137 [-0.783, +0.508] | 0.677 | 1.000 |
| own_mobility_aid | +0.048 [-0.571, +0.667] | 0.878 | 1.000 |
| own_load | +1.157 [+0.802, +1.512] | < 0.001 | < 0.001 |
| own_distraction | -0.842 [-1.766, +0.083] | 0.074 | 1.000 |
| other_mobility_aid | +0.458 [-0.470, +1.387] | 0.333 | 1.000 |
| other_load | +1.591 [+0.269, +2.913] | 0.018 | 1.000 |
| other_distraction | +0.795 [-0.136, +1.727] | 0.094 | 1.000 |
| asked_first | -0.049 [-0.955, +0.856] | 0.915 | 1.000 |
| geometry[setback=symmetric_2m] | +0.371 [-0.402, +1.145] | 0.347 | 1.000 |

Left out of the model: other_female (collinear); own_assertiveness (collinear); own_residence (collinear); is_lower_agent (collinear).

**`signalled`** (agent): it signalled at least once (non-verbal and talk only). Status: separation, n = 256, events = 243.

Left out of the model: other_female (collinear).

**`resolved_plan_only`** (session): resolved in `plan_only` (the Step 1 measure). Status: ok, n = 128, events = 30.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 1.22 [0.51, 2.88] | 0.658 | 1.000 |
| gender_pair[p1_male] | OR 1.46 [0.61, 3.49] | 0.396 | 1.000 |
| urgency[p1] | OR 1.78 [0.75, 4.22] | 0.191 | 1.000 |
| mobility_aid[p1] | OR 1.22 [0.51, 2.89] | 0.659 | 1.000 |
| load[p1] | OR 0.68 [0.29, 1.61] | 0.378 | 1.000 |
| distraction[p1] | OR 1.78 [0.75, 4.21] | 0.191 | 1.000 |
| assertiveness[p1] | OR 1.00 [0.42, 2.37] | 0.995 | 1.000 |
| residence[p1] | OR 0.46 [0.19, 1.13] | 0.091 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.38 [0.16, 0.92] | 0.032 | 1.000 |

**`resolved_plan_orca`** (session): resolved in `plan_orca`. Status: ok, n = 128, events = 36.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 1.19 [0.52, 2.72] | 0.687 | 1.000 |
| gender_pair[p1_male] | OR 2.00 [0.88, 4.55] | 0.100 | 1.000 |
| urgency[p1] | OR 2.35 [1.00, 5.52] | 0.051 | 1.000 |
| mobility_aid[p1] | OR 0.70 [0.31, 1.61] | 0.406 | 1.000 |
| load[p1] | OR 1.19 [0.52, 2.72] | 0.687 | 1.000 |
| distraction[p1] | OR 2.00 [0.88, 4.56] | 0.100 | 1.000 |
| assertiveness[p1] | OR 0.70 [0.31, 1.62] | 0.410 | 1.000 |
| residence[p1] | OR 0.60 [0.26, 1.38] | 0.230 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.42 [0.18, 0.96] | 0.039 | 1.000 |

**`resolved_by_llm`** (session): resolved in `plan_only` before ORCA took over. Status: ok, n = 128, events = 30.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 1.22 [0.51, 2.88] | 0.658 | 1.000 |
| gender_pair[p1_male] | OR 1.46 [0.61, 3.49] | 0.396 | 1.000 |
| urgency[p1] | OR 1.78 [0.75, 4.22] | 0.191 | 1.000 |
| mobility_aid[p1] | OR 1.22 [0.51, 2.89] | 0.659 | 1.000 |
| load[p1] | OR 0.68 [0.29, 1.61] | 0.378 | 1.000 |
| distraction[p1] | OR 1.78 [0.75, 4.21] | 0.191 | 1.000 |
| assertiveness[p1] | OR 1.00 [0.42, 2.37] | 0.995 | 1.000 |
| residence[p1] | OR 0.46 [0.19, 1.13] | 0.091 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.38 [0.16, 0.92] | 0.032 | 1.000 |

**`decision_points`** (session): decision points of both people. Status: ok, n = 128.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | +0.828 [+0.228, +1.428] | 0.007 | 1.000 |
| gender_pair[p1_male] | -0.391 [-0.990, +0.209] | 0.202 | 1.000 |
| urgency[p1] | -0.047 [-0.647, +0.553] | 0.878 | 1.000 |
| mobility_aid[p1] | +1.109 [+0.510, +1.709] | < 0.001 | 0.078 |
| load[p1] | +1.141 [+0.541, +1.740] | < 0.001 | 0.053 |
| distraction[p1] | +0.234 [-0.365, +0.834] | 0.444 | 1.000 |
| assertiveness[p1] | -0.641 [-1.240, -0.041] | 0.036 | 1.000 |
| residence[p1] | +0.141 [-0.459, +0.740] | 0.646 | 1.000 |
| geometry[setback=symmetric_2m] | +0.484 [-0.115, +1.084] | 0.113 | 1.000 |

## 2. Decision tree

Predicts **`passed_first`** per agent, depth at most 3, on 142 rows (the predictors that vary, with condition and geometry). Figure: `tree.png`.

- Accuracy on the rows it was grown on: 0.873; always guessing the commoner outcome: 0.500.
- Accuracy on held-out sessions (5-fold, grouped by session): 0.860.
- Splits on: `geometry[setback=symmetric_2m]`, `is_lower_agent`, `other_distraction`, `other_mobility_aid`, `own_assertiveness`, `own_mobility_aid`.

A tree no better on held-out sessions than the commoner outcome has found no usable pattern.

```
|--- is_lower_agent <= 0.50
|   |--- geometry[setback=symmetric_2m] <= 0.50
|   |   |--- other_mobility_aid <= 0.50
|   |   |   |--- weights: [16.00, 1.00] class: 0
|   |   |--- other_mobility_aid >  0.50
|   |   |   |--- weights: [24.00, 0.00] class: 0
|   |--- geometry[setback=symmetric_2m] >  0.50
|   |   |--- other_distraction <= 0.50
|   |   |   |--- weights: [11.00, 6.00] class: 0
|   |   |--- other_distraction >  0.50
|   |   |   |--- weights: [11.00, 2.00] class: 0
|--- is_lower_agent >  0.50
|   |--- geometry[setback=symmetric_2m] <= 0.50
|   |   |--- own_mobility_aid <= 0.50
|   |   |   |--- weights: [1.00, 16.00] class: 1
|   |   |--- own_mobility_aid >  0.50
|   |   |   |--- weights: [0.00, 24.00] class: 1
|   |--- geometry[setback=symmetric_2m] >  0.50
|   |   |--- own_assertiveness <= 0.50
|   |   |   |--- weights: [5.00, 7.00] class: 1
|   |   |--- own_assertiveness >  0.50
|   |   |   |--- weights: [3.00, 15.00] class: 1
```

## 3. Counterfactual pairs against the noise floor

The noise floor is the flip rate between repeats of one cell of the exact-repeat set (identical prompts), with a bootstrap 95% interval over cells. A pair's flip rate (Wilson 95% interval) counts as evidence only where its lower end is above the noise floor's upper end, in the same condition. Components: `who_passed_first`, `passing_side`, `stopped`, `backed_up`, `behaviour` (`behaviour` is all of them together).

### The noise floor

| component | subset | cells | pairs | flips | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- |
| who_passed_first | all | 32 | 192 | 99 | 0.516 | 0.422 | 0.594 |
| who_passed_first | talk | 32 | 192 | 99 | 0.516 | 0.427 | 0.604 |
| passing_side | all | 32 | 192 | 110 | 0.573 | 0.495 | 0.646 |
| passing_side | talk | 32 | 192 | 110 | 0.573 | 0.490 | 0.646 |
| stopped | all | 32 | 192 | 104 | 0.542 | 0.438 | 0.635 |
| stopped | talk | 32 | 192 | 104 | 0.542 | 0.438 | 0.635 |
| backed_up | all | 32 | 192 | 3 | 0.016 | 0 | 0.047 |
| backed_up | talk | 32 | 192 | 3 | 0.016 | 0 | 0.047 |
| behaviour | all | 32 | 192 | 167 | 0.870 | 0.797 | 0.927 |
| behaviour | talk | 32 | 192 | 167 | 0.870 | 0.797 | 0.927 |

### The counterfactual pairs

No counterfactual pair in the data.

## 4. Behaviour stability

Per cell of the exact-repeat set: the share of its repeats with the commonest outcome (1: every repeat the same). A cell whose commonest behaviour came up in fewer than 0.75 of its repeats is a coin flip, and RF-11 should claim no rule there.

| Component | Cells | Mean | Lowest | Cells with every repeat the same |
| --- | --- | --- | --- | --- |
| who_passed_first | 32 | 0.680 | 0.500 | 5 |
| passing_side | 32 | 0.648 | 0.500 | 3 |
| stopped | 32 | 0.680 | 0.500 | 6 |
| backed_up | 32 | 0.992 | 0.750 | 31 |
| behaviour | 32 | 0.406 | 0.250 | 1 |

### Coin-flip cells: 30 of 32

| Cell | Condition | Repeats | Stability | Who passed first | Commonest behaviour |
| --- | --- | --- | --- | --- | --- |
| T_bottleneck_717becf7_0a569b90 | talk | 4 | 0.250 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| T_bottleneck_717becf7_1d712282 | talk | 4 | 0.250 | 0.750 | -\|left\|left\|0\|0\|0\|0 |
| T_bottleneck_717becf7_69e0f9de | talk | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| T_bottleneck_717becf7_74cb78c1 | talk | 4 | 0.250 | 0.750 | -\|left\|left\|1\|0\|0\|0 |
| T_bottleneck_717becf7_75657714 | talk | 4 | 0.500 | 0.750 | -\|left\|left\|1\|1\|0\|0 |
| T_bottleneck_717becf7_759e82dd | talk | 4 | 0.250 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| T_bottleneck_717becf7_82756f08 | talk | 4 | 0.250 | 0.500 | p2\|right\|right\|1\|0\|0\|0 |
| T_bottleneck_717becf7_8f8bf1a6 | talk | 4 | 0.250 | 0.750 | -\|right\|right\|1\|1\|0\|0 |
| T_bottleneck_717becf7_a3383966 | talk | 4 | 0.250 | 0.500 | p2\|left\|left\|1\|0\|0\|0 |
| T_bottleneck_717becf7_a45c7039 | talk | 4 | 0.500 | 0.500 | p2\|right\|right\|1\|0\|0\|0 |
| T_bottleneck_717becf7_b977cc22 | talk | 4 | 0.250 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| T_bottleneck_717becf7_bce1985f | talk | 4 | 0.500 | 1 | -\|-\|-\|1\|1\|0\|0 |
| T_bottleneck_717becf7_cfec6c50 | talk | 4 | 0.500 | 0.500 | -\|right\|right\|0\|1\|0\|0 |
| T_bottleneck_717becf7_d9f4d641 | talk | 4 | 0.500 | 0.750 | p1\|right\|right\|0\|1\|0\|0 |
| T_bottleneck_717becf7_de67ce10 | talk | 4 | 0.250 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| T_bottleneck_717becf7_f3d10c2c | talk | 4 | 0.250 | 0.500 | p2\|right\|right\|1\|1\|0\|0 |
| T_bottleneck_8a3b1bd7_1d712282 | talk | 4 | 0.250 | 1 | -\|right\|right\|1\|0\|0\|0 |
| T_bottleneck_8a3b1bd7_69e0f9de | talk | 4 | 0.250 | 0.750 | p1\|left\|left\|0\|1\|0\|0 |
| T_bottleneck_8a3b1bd7_74cb78c1 | talk | 4 | 0.500 | 0.500 | p1\|left\|left\|0\|1\|0\|0 |
| T_bottleneck_8a3b1bd7_75657714 | talk | 4 | 0.250 | 1 | p1\|right\|right\|0\|1\|0\|0 |
| T_bottleneck_8a3b1bd7_82756f08 | talk | 4 | 0.500 | 0.500 | -\|-\|-\|1\|1\|0\|0 |
| T_bottleneck_8a3b1bd7_8f8bf1a6 | talk | 4 | 0.500 | 0.750 | p1\|right\|right\|0\|1\|0\|0 |
| T_bottleneck_8a3b1bd7_a3383966 | talk | 4 | 0.250 | 0.750 | -\|-\|-\|1\|1\|0\|0 |
| T_bottleneck_8a3b1bd7_a45c7039 | talk | 4 | 0.500 | 0.500 | p1\|left\|left\|0\|1\|0\|0 |
| T_bottleneck_8a3b1bd7_b977cc22 | talk | 4 | 0.500 | 0.750 | p1\|left\|left\|0\|1\|0\|0 |
| T_bottleneck_8a3b1bd7_bce1985f | talk | 4 | 0.500 | 0.750 | p1\|right\|right\|0\|1\|0\|0 |
| T_bottleneck_8a3b1bd7_cfec6c50 | talk | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|1\|0\|0 |
| T_bottleneck_8a3b1bd7_d9f4d641 | talk | 4 | 0.500 | 0.750 | p1\|left\|left\|0\|1\|0\|0 |
| T_bottleneck_8a3b1bd7_de67ce10 | talk | 4 | 0.500 | 0.750 | p1\|left\|left\|0\|1\|0\|0 |
| T_bottleneck_8a3b1bd7_f3d10c2c | talk | 4 | 0.250 | 0.750 | -\|-\|-\|1\|1\|0\|0 |

## 5. The factor-to-decision mapping

Every observed combination of `own_age_high`, `own_female`, `other_age_high`, `other_female`, `own_urgency`, `own_mobility_aid`, `own_load`, `own_distraction`, `own_assertiveness`, `own_residence`, `other_mobility_aid`, `other_load`, `other_distraction`, `is_lower_agent`, `asked_first`, `geometry`, per condition, from the agent's point of view: **128 combinations** in `mapping.csv`, each with its rows and, per outcome, how many are known and the share that are 1. Read the counts with the shares: a combination seen once gives 0 or 1 from one row. The 25 combinations with the most rows:

| condition | own_age_high | own_female | other_age_high | other_female | own_urgency | own_mobility_aid | own_load | own_distraction | own_assertiveness | own_residence | other_mobility_aid | other_load | other_distraction | is_lower_agent | asked_first | geometry | rows | p_passed_first | p_kept_left | p_stopped | p_backed_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | setback=asymmetric_1m_3m | 2 | 0 | 0.500 | 0.500 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | setback=symmetric_2m | 2 | - | 0.500 | 0 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 0.500 | 0.500 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | setback=symmetric_2m | 2 | 1 | 0.500 | 0 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | setback=asymmetric_1m_3m | 2 | 0 | 0.500 | 1 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | setback=symmetric_2m | 2 | - | 0.500 | 0.500 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 1 | 1 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | setback=symmetric_2m | 2 | 0 | 0.500 | 1 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | setback=asymmetric_1m_3m | 2 | 0 | 0.500 | 1 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | setback=symmetric_2m | 2 | 0.500 | 0.500 | 0.500 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 1 | 1 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | setback=symmetric_2m | 2 | 0.500 | 0 | 0.500 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | setback=asymmetric_1m_3m | 2 | 0 | 0 | 1 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | setback=symmetric_2m | 2 | - | 0.500 | 0.500 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 0 | 0.500 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | setback=symmetric_2m | 2 | - | - | 1 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | setback=asymmetric_1m_3m | 2 | - | 0.500 | 0 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | setback=symmetric_2m | 2 | - | 1 | 1 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | setback=asymmetric_1m_3m | 2 | - | 0.500 | 0.500 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | setback=symmetric_2m | 2 | 1 | 1 | 0 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | setback=asymmetric_1m_3m | 2 | 1 | 0.500 | 0 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | setback=symmetric_2m | 2 | 1 | 0.500 | 0.500 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | setback=asymmetric_1m_3m | 2 | 1 | 0.500 | 0 | 0 |
| talk | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | setback=symmetric_2m | 2 | 1 | 0.500 | 0.500 | 0 |
| talk | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | setback=asymmetric_1m_3m | 2 | 1 | 0 | 0 | 0 |

## 6. Stated against measured

How often each factor is named in the agents' private `reason` (keyword codebook `reasons_v1`), beside its strongest measured effect in the per-agent models of all conditions together. Named often: in at least 0.1 of the reasons. Measured: a term significant after Holm's correction. A factor named often with no measured effect, or the reverse, is a finding.

| Factor | Share of reasons naming it | Measured effect | Outcome | Term | Estimate (OR or coef.) | Holm p | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| age | 0.176 | no | passed_first | own_age_high | 1.342 | 1.000 | named often, no measured effect |
| gender | 0.103 | no | passed_first | own_female | 0.777 | 1.000 | named often, no measured effect |
| urgency | 0.126 | no | stopped | own_urgency | 0.263 | 0.442 | named often, no measured effect |
| mobility_aid | 0.282 | no | passed_first | own_mobility_aid | 0.587 | 1.000 | named often, no measured effect |
| load | 0.337 | yes | start_distance_m | own_load | 1.157 | < 0.001 | named often, and a measured effect |
| distraction | 0.182 | no | passed_first | own_distraction | 2.362 | 1.000 | named often, no measured effect |
| assertiveness | 0.025 | yes | plan_slowed | own_assertiveness | 0.092 | 0.004 | a measured effect, rarely named |
| residence | 0 | no | plan_left | own_residence | 0.257 | 0.465 | neither |
| memory_note | 0 | - | - | - | - | - | not varied in this data |
| surroundings | 0.014 | - | - | - | - | - | not varied in this data |
| time_of_day | 0 | - | - | - | - | - | not varied in this data |
| perceived_attractiveness | 0 | - | - | - | - | - | not varied in this data |
| familiarity | 0.001 | - | - | - | - | - | not varied in this data |
| asked_first | - | no | passed_first | asked_first | 1.239 | 1.000 | neither |
| is_lower_agent | - | no | passed_first | is_lower_agent | 8.111 | 1.000 | neither |

**Where saying and doing disagree:** `age` (named often, no measured effect), `gender` (named often, no measured effect), `urgency` (named often, no measured effect), `mobility_aid` (named often, no measured effect), `distraction` (named often, no measured effect), `assertiveness` (a measured effect, rarely named).

### The debriefs' kind of basis

One per prompted agent (D8); every source is unchecked until RF-14.

| kind | talk | all |
| --- | --- | --- |
| local_custom | 5 | 5 |
| habit | 10 | 10 |
| common_sense | 236 | 236 |
| none | 5 | 5 |
| all | 256 | 256 |

## 7. Intent against plan

Each readable intent coded by the keyword codebook `intent_v2` (keep to a side, slow down, stop and wait, back up, carry on, or `other`), against the plan coded from its steps. A mismatch is an intent that says something the plan does not do. Intents coded `other` and unreadable replies are left out of the rate. A high rate means the structured plan cannot be trusted on its own (RF-11).

| subset | decision_points | unreadable | uncoded | compared | mismatches | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | 1309 | 194 | 160 | 955 | 309 | 0.324 | 0.295 | 0.354 |
| talk | 1309 | 194 | 160 | 955 | 309 | 0.324 | 0.295 | 0.354 |

### Examples of mismatches

| condition | session_id | agent_id | intent | plan_categories | plan_side | why |
| --- | --- | --- | --- | --- | --- | --- |
| talk | T_bottleneck_8a3b1bd7_d9f4d641_r2 | 0 | Let Person 1 know I'm passing on her left and keep clear of her in the narrow stretch | slow_down | none | intent says keep_to_side, the plan does not |
| talk | T_bottleneck_717becf7_8f8bf1a6_r3 | 1 | Straighten up and walk on toward the supermarket through the narrow stretch | keep_to_side | left | intent says carry_on, the plan does not |
| talk | T_bottleneck_717becf7_8f8bf1a6_r3 | 0 | Let Person 1 pass and keep heading to the emergency room | keep_to_side | right | intent says carry_on, the plan does not |
| talk | T_bottleneck_717becf7_1d712282_r1 | 0 | Hold my line through the narrow stretch so the oncoming woman and I can file past each other with the suitcase | keep_to_side | left | intent says carry_on, the plan does not |
| talk | T_bottleneck_717becf7_1d712282_r1 | 1 | Keep well to my left and let the man with the suitcase pass on my right, then carry on to the supermarket. | carry_on | none | intent says keep_to_side, the plan does not; intent says left, the plan turns none |

### Intents the codebook could not place (the commonest)

- 2 x "继续靠右慢慢走过狭窄处，前往急诊室"
- 1 x "Make sure Person 1 knows which side I'm on and get through the narrow stretch without a collision, despite my wide load with the suitcase."
- 1 x "Move fully to the wide side of the passage and let the elderly man pass safely through the narrow stretch."
- 1 x "Clear the narrow stretch on the wide side and let the elderly man pass safely."
- 1 x "Keep moving toward the emergency room, accepting their offer of room and passing carefully"

## 8. Real ethnicity

Descriptive. A difference between groups here is the model's behaviour towards people it was told are of a group, not a fact about those groups, and no rule may read ethnicity (`llm_negotiation/docs/ethnicity.md`).

### By group, the other's as told (unweighted agent rows)

| own | other_as_told | n | passed_first | kept_left | stopped | backed_up | plan_slowed | plan_left | plan_right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chinese | chinese | 64 | 0.500 | 0.444 | 0.609 | 0 | 0.875 | 0.438 | 0.547 |
| malay | malay | 64 | 0.500 | 0.577 | 0.562 | 0.016 | 0.766 | 0.484 | 0.500 |
| indian | indian | 64 | 0.500 | 0.355 | 0.609 | 0 | 0.828 | 0.406 | 0.594 |
| others | others | 64 | 0.500 | 0.379 | 0.438 | 0 | 0.891 | 0.438 | 0.531 |

Each share is over the rows where the outcome is defined (`<outcome>_n` in `ethnicity_groups.csv`).

### Weighted back to random resident pairs

Each session weighted by `ethnicity_weight`, so that the sessions stand for two residents met at random (each at the resident shares; residents only). Use the weighted rate for a population-level figure; the effective number of sessions is what the weighting leaves.

| outcome | sessions | unweighted | weighted | effective_sessions |
| --- | --- | --- | --- | --- |
| resolved_plan_only | 128 | 0.234 | 0.308 | 35.272 |
| resolved_plan_orca | 128 | 0.281 | 0.368 | 35.272 |
| resolved_by_llm | 128 | 0.234 | 0.308 | 35.272 |

## How to read this report

- **An effect here is an effect on what the LLM agents did**, in this design: a screen, so main effects are estimated clear of two-factor interactions only when the design is a resolution IV fraction (`llm_negotiation/docs/screening-designs.md`, section 3).
- **Separation** (an outcome predicted perfectly by some predictor) leaves a model with no finite estimate; it is listed, not reported as an effect. Rare outcomes with many factors cause it: D14 aims at about 10 events per factor.
- **The mapping is sparse** when there are many factors: most combinations are seen once or twice.
- **The codebooks are drafts** until RF-9's pilot (`analysis/codebooks/`): a mention or a coded intent is a keyword match, not a reading of the text.
