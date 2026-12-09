# Factor analysis of a resolution experiment (RF-8)

## Inputs

- `llm_negotiation/runs/rf61_round1_head_on_full_detail/outcomes.csv`

- Sessions analysed (completed): **272** (silent: 272); left out: none.
- Rows, one per agent per session: **544**.
- Physical outcomes of mode **`plan_only`** (the Step 1 measure).
- Client: deepseek.
- Predictors that vary: `own_age_high`, `own_female`, `other_age_high`, `other_female`, `own_urgency`, `own_mobility_aid`, `own_load`, `own_distraction`, `own_assertiveness`, `own_residence`, `own_memory_note`, `other_mobility_aid`, `other_load`, `other_distraction`, `same_ethnicity`, `surroundings_busy`, `time_of_day_late_night`, `finds_other_attractive`, `knows_other`, `is_lower_agent`, `asked_first`; constant, left out: `own_demographics_hidden`, `other_demographics_unseen`, `ethnicity_unseen`, `pairwise_unseen`.
- Holm's correction at alpha = 0.05, over every term of every model in this report (the chance of any false positive in it is at most alpha); seed 63; codebooks `intent_v2` and `reasons_v1`.

**The other's factors are as the agent was told them.** A factor of the other person counts only if it was printed to the agent at one or more of its decision points (`analysis/load.py`).

## 1. Factor effects

Logistic regression per binary outcome (odds ratios, OR, with 95% intervals), linear regression for a continuous one (coefficients). Per-agent models cluster standard errors by session; per-session models use HC1. Holm's correction runs over every term of every model in this report (the chance of any false positive in it is at most alpha). `all` is every condition together, with condition as a factor. A model whose outcome is separated by the predictors has no finite estimate and is listed as `separation`, never read as an effect.

### Significant after Holm's correction

| Outcome | Subset | Term | Effect [95% CI] | p | Holm p | n |
| --- | --- | --- | --- | --- | --- | --- |
| plan_left | all | geometry[layout=apart_20cm] | OR 2.49 [1.60, 3.88] | < 0.001 | 0.018 | 544 |
| plan_left | silent | geometry[layout=apart_20cm] | OR 2.49 [1.60, 3.88] | < 0.001 | 0.018 | 544 |
| plan_right | all | geometry[layout=apart_20cm] | OR 0.43 [0.30, 0.63] | < 0.001 | 0.006 | 544 |
| plan_right | silent | geometry[layout=apart_20cm] | OR 0.43 [0.30, 0.63] | < 0.001 | 0.006 | 544 |
| plan_slowed | all | knows_other | OR 3.64 [2.30, 5.75] | < 0.001 | < 0.001 | 544 |
| plan_slowed | all | other_mobility_aid | OR 4.83 [2.65, 8.81] | < 0.001 | < 0.001 | 544 |
| plan_slowed | all | other_load | OR 3.96 [2.25, 6.95] | < 0.001 | < 0.001 | 544 |
| plan_slowed | all | own_age_high | OR 4.37 [2.33, 8.22] | < 0.001 | 0.002 | 544 |
| plan_slowed | all | own_urgency | OR 0.22 [0.11, 0.43] | < 0.001 | 0.007 | 544 |
| plan_slowed | silent | knows_other | OR 3.64 [2.30, 5.75] | < 0.001 | < 0.001 | 544 |
| plan_slowed | silent | other_mobility_aid | OR 4.83 [2.65, 8.81] | < 0.001 | < 0.001 | 544 |
| plan_slowed | silent | other_load | OR 3.96 [2.25, 6.95] | < 0.001 | < 0.001 | 544 |
| plan_slowed | silent | own_age_high | OR 4.37 [2.33, 8.22] | < 0.001 | 0.002 | 544 |
| plan_slowed | silent | own_urgency | OR 0.22 [0.11, 0.43] | < 0.001 | 0.007 | 544 |
| start_distance_m | all | other_mobility_aid | +1.000 [+1.000, +1.000] | < 0.001 | < 0.001 | 13 |
| start_distance_m | all | own_distraction | +1.375 [+0.932, +1.818] | < 0.001 | < 0.001 | 13 |
| start_distance_m | silent | other_mobility_aid | +1.000 [+1.000, +1.000] | < 0.001 | < 0.001 | 13 |
| start_distance_m | silent | own_distraction | +1.375 [+0.932, +1.818] | < 0.001 | < 0.001 | 13 |
| decision_points | all | geometry[layout=apart_20cm] | +1.375 [+0.869, +1.881] | < 0.001 | < 0.001 | 272 |
| decision_points | silent | geometry[layout=apart_20cm] | +1.375 [+0.869, +1.881] | < 0.001 | < 0.001 | 272 |

### Every model

| outcome | level | subset | status | n | events | clusters | note |
| --- | --- | --- | --- | --- | --- | --- | --- |
| passed_first | agent | all | ok | 502 | 83 | 251 |  |
| kept_left | agent | all | ok | 544 | 98 | 272 |  |
| stopped | agent | all | separation | 544 | 2 | 272 | the outcome is (nearly) separated by the predictors: no finite estimate |
| backed_up | agent | all | one value | 544 | 0 | - | every row is 0 |
| plan_left | agent | all | ok | 544 | 143 | 272 |  |
| plan_right | agent | all | ok | 544 | 356 | 272 |  |
| plan_slowed | agent | all | ok | 544 | 219 | 272 |  |
| plan_stopped | agent | all | separation | 544 | 1 | 272 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_backed_up | agent | all | one value | 544 | 0 | - | every row is 0 |
| start_distance_m | agent | all | ok | 13 | - | 12 |  |
| signalled | agent | all | no data | 0 | - | - |  |
| resolved_plan_only | session | all | ok | 272 | 245 | - |  |
| resolved_plan_orca | session | all | ok | 272 | 236 | - |  |
| resolved_by_llm | session | all | ok | 272 | 245 | - |  |
| decision_points | session | all | ok | 272 | - | - |  |
| passed_first | agent | silent | ok | 502 | 83 | 251 |  |
| kept_left | agent | silent | ok | 544 | 98 | 272 |  |
| stopped | agent | silent | separation | 544 | 2 | 272 | the outcome is (nearly) separated by the predictors: no finite estimate |
| backed_up | agent | silent | one value | 544 | 0 | - | every row is 0 |
| plan_left | agent | silent | ok | 544 | 143 | 272 |  |
| plan_right | agent | silent | ok | 544 | 356 | 272 |  |
| plan_slowed | agent | silent | ok | 544 | 219 | 272 |  |
| plan_stopped | agent | silent | separation | 544 | 1 | 272 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_backed_up | agent | silent | one value | 544 | 0 | - | every row is 0 |
| start_distance_m | agent | silent | ok | 13 | - | 12 |  |
| signalled | agent | silent | no data | 0 | - | - |  |
| resolved_plan_only | session | silent | ok | 272 | 245 | - |  |
| resolved_plan_orca | session | silent | ok | 272 | 236 | - |  |
| resolved_by_llm | session | silent | ok | 272 | 245 | - |  |
| decision_points | session | silent | ok | 272 | - | - |  |

### Each outcome, all conditions together

Per outcome: what it is, and every term of the pooled model (the per-condition terms are in `effects_terms.csv`).

**`passed_first`** (agent): left the conflict zone first (physical; `together` counts as not first). Status: ok, n = 502, events = 83.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.71 [0.93, 3.16] | 0.086 | 1.000 |
| own_female | OR 1.71 [0.98, 2.98] | 0.059 | 1.000 |
| other_age_high | OR 0.83 [0.35, 1.94] | 0.663 | 1.000 |
| own_urgency | OR 1.68 [0.88, 3.23] | 0.117 | 1.000 |
| own_mobility_aid | OR 1.39 [0.75, 2.58] | 0.300 | 1.000 |
| own_load | OR 0.67 [0.35, 1.29] | 0.236 | 1.000 |
| own_distraction | OR 1.54 [0.83, 2.87] | 0.173 | 1.000 |
| own_assertiveness | OR 1.91 [1.02, 3.58] | 0.043 | 1.000 |
| own_residence | OR 1.18 [0.62, 2.24] | 0.617 | 1.000 |
| own_memory_note | OR 0.40 [0.21, 0.78] | 0.006 | 1.000 |
| other_mobility_aid | OR 1.28 [0.59, 2.75] | 0.536 | 1.000 |
| other_load | OR 1.24 [0.58, 2.65] | 0.583 | 1.000 |
| other_distraction | OR 0.84 [0.39, 1.82] | 0.657 | 1.000 |
| same_ethnicity | OR 0.70 [0.44, 1.13] | 0.144 | 1.000 |
| surroundings_busy | OR 1.13 [0.71, 1.80] | 0.611 | 1.000 |
| time_of_day_late_night | OR 0.78 [0.49, 1.26] | 0.311 | 1.000 |
| finds_other_attractive | OR 0.56 [0.33, 0.95] | 0.030 | 1.000 |
| knows_other | OR 1.11 [0.69, 1.78] | 0.671 | 1.000 |
| is_lower_agent | OR 1.41 [0.81, 2.45] | 0.226 | 1.000 |
| asked_first | OR 0.87 [0.50, 1.53] | 0.633 | 1.000 |
| geometry[layout=apart_20cm] | OR 2.03 [1.24, 3.31] | 0.005 | 1.000 |

Left out of the model: other_female (collinear).

**`kept_left`** (agent): kept to its own left at the closest approach (physical; rows where the two were not abreast are left out). Status: ok, n = 544, events = 98.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.07 [0.53, 2.15] | 0.858 | 1.000 |
| own_female | OR 1.01 [0.94, 1.08] | 0.815 | 1.000 |
| other_age_high | OR 0.86 [0.44, 1.67] | 0.659 | 1.000 |
| own_urgency | OR 0.84 [0.43, 1.62] | 0.596 | 1.000 |
| own_mobility_aid | OR 2.99 [1.48, 6.02] | 0.002 | 0.739 |
| own_load | OR 2.01 [1.00, 4.05] | 0.051 | 1.000 |
| own_distraction | OR 0.71 [0.35, 1.44] | 0.344 | 1.000 |
| own_assertiveness | OR 0.94 [0.48, 1.83] | 0.853 | 1.000 |
| own_residence | OR 0.49 [0.24, 1.00] | 0.051 | 1.000 |
| own_memory_note | OR 0.62 [0.31, 1.25] | 0.184 | 1.000 |
| other_mobility_aid | OR 2.14 [1.13, 4.06] | 0.019 | 1.000 |
| other_load | OR 1.52 [0.78, 2.96] | 0.221 | 1.000 |
| other_distraction | OR 0.61 [0.31, 1.17] | 0.136 | 1.000 |
| same_ethnicity | OR 0.61 [0.31, 1.19] | 0.150 | 1.000 |
| surroundings_busy | OR 0.66 [0.33, 1.31] | 0.234 | 1.000 |
| time_of_day_late_night | OR 0.66 [0.34, 1.30] | 0.229 | 1.000 |
| finds_other_attractive | OR 0.78 [0.49, 1.24] | 0.292 | 1.000 |
| knows_other | OR 0.52 [0.26, 1.01] | 0.055 | 1.000 |
| is_lower_agent | OR 1.01 [0.94, 1.08] | 0.797 | 1.000 |
| asked_first | OR 1.00 [0.94, 1.07] | 0.984 | 1.000 |
| geometry[layout=apart_20cm] | OR 1.84 [0.94, 3.60] | 0.077 | 1.000 |

Left out of the model: other_female (collinear).

**`stopped`** (agent): its speed fell below the deadlock monitor's threshold (physical). Status: separation, n = 544, events = 2.

Left out of the model: other_female (collinear).

**`backed_up`** (agent): moved against its path (physical). Status: one value, n = 544, events = 0.

**`plan_left`** (agent): its first plan turns to its left only. Status: ok, n = 544, events = 143.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 2.05 [1.08, 3.89] | 0.029 | 1.000 |
| own_female | OR 1.15 [0.75, 1.76] | 0.519 | 1.000 |
| other_age_high | OR 0.43 [0.24, 0.77] | 0.004 | 1.000 |
| own_urgency | OR 0.41 [0.20, 0.82] | 0.012 | 1.000 |
| own_mobility_aid | OR 2.05 [1.07, 3.90] | 0.029 | 1.000 |
| own_load | OR 0.73 [0.38, 1.39] | 0.339 | 1.000 |
| own_distraction | OR 0.82 [0.43, 1.56] | 0.540 | 1.000 |
| own_assertiveness | OR 1.30 [0.69, 2.44] | 0.421 | 1.000 |
| own_residence | OR 0.36 [0.19, 0.71] | 0.003 | 0.942 |
| own_memory_note | OR 0.82 [0.43, 1.57] | 0.546 | 1.000 |
| other_mobility_aid | OR 2.83 [1.64, 4.88] | < 0.001 | 0.066 |
| other_load | OR 1.59 [0.92, 2.75] | 0.100 | 1.000 |
| other_distraction | OR 0.93 [0.55, 1.59] | 0.796 | 1.000 |
| same_ethnicity | OR 0.65 [0.42, 0.99] | 0.046 | 1.000 |
| surroundings_busy | OR 0.68 [0.44, 1.05] | 0.081 | 1.000 |
| time_of_day_late_night | OR 0.89 [0.58, 1.36] | 0.587 | 1.000 |
| finds_other_attractive | OR 0.64 [0.42, 0.99] | 0.046 | 1.000 |
| knows_other | OR 0.65 [0.42, 0.99] | 0.046 | 1.000 |
| is_lower_agent | OR 1.21 [0.79, 1.86] | 0.373 | 1.000 |
| asked_first | OR 1.05 [0.68, 1.60] | 0.835 | 1.000 |
| geometry[layout=apart_20cm] | OR 2.49 [1.60, 3.88] | < 0.001 | 0.018 |

Left out of the model: other_female (collinear).

**`plan_right`** (agent): its first plan turns to its right only. Status: ok, n = 544, events = 356.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 0.60 [0.34, 1.05] | 0.073 | 1.000 |
| own_female | OR 0.88 [0.59, 1.30] | 0.518 | 1.000 |
| other_age_high | OR 2.12 [1.24, 3.62] | 0.006 | 1.000 |
| own_urgency | OR 2.07 [1.17, 3.68] | 0.013 | 1.000 |
| own_mobility_aid | OR 0.71 [0.41, 1.23] | 0.226 | 1.000 |
| own_load | OR 0.92 [0.53, 1.59] | 0.763 | 1.000 |
| own_distraction | OR 1.65 [0.93, 2.91] | 0.084 | 1.000 |
| own_assertiveness | OR 0.65 [0.37, 1.12] | 0.122 | 1.000 |
| own_residence | OR 1.92 [1.10, 3.36] | 0.022 | 1.000 |
| own_memory_note | OR 1.09 [0.63, 1.91] | 0.751 | 1.000 |
| other_mobility_aid | OR 0.51 [0.30, 0.85] | 0.010 | 1.000 |
| other_load | OR 0.68 [0.40, 1.13] | 0.137 | 1.000 |
| other_distraction | OR 1.16 [0.69, 1.94] | 0.570 | 1.000 |
| same_ethnicity | OR 1.31 [0.90, 1.91] | 0.165 | 1.000 |
| surroundings_busy | OR 1.55 [1.06, 2.27] | 0.024 | 1.000 |
| time_of_day_late_night | OR 0.96 [0.65, 1.40] | 0.826 | 1.000 |
| finds_other_attractive | OR 1.24 [0.84, 1.83] | 0.283 | 1.000 |
| knows_other | OR 1.32 [0.90, 1.93] | 0.157 | 1.000 |
| is_lower_agent | OR 0.85 [0.57, 1.26] | 0.417 | 1.000 |
| asked_first | OR 1.02 [0.69, 1.51] | 0.926 | 1.000 |
| geometry[layout=apart_20cm] | OR 0.43 [0.30, 0.63] | < 0.001 | 0.006 |

Left out of the model: other_female (collinear).

**`plan_slowed`** (agent): its first plan slows below its speed at the decision. Status: ok, n = 544, events = 219.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 4.37 [2.33, 8.22] | < 0.001 | 0.002 |
| own_female | OR 1.18 [0.75, 1.84] | 0.473 | 1.000 |
| other_age_high | OR 3.04 [1.69, 5.48] | < 0.001 | 0.075 |
| own_urgency | OR 0.22 [0.11, 0.43] | < 0.001 | 0.007 |
| own_mobility_aid | OR 2.08 [1.10, 3.96] | 0.025 | 1.000 |
| own_load | OR 1.89 [0.98, 3.65] | 0.057 | 1.000 |
| own_distraction | OR 0.97 [0.50, 1.86] | 0.920 | 1.000 |
| own_assertiveness | OR 0.38 [0.19, 0.75] | 0.006 | 1.000 |
| own_residence | OR 1.50 [0.77, 2.92] | 0.238 | 1.000 |
| own_memory_note | OR 0.96 [0.51, 1.81] | 0.898 | 1.000 |
| other_mobility_aid | OR 4.83 [2.65, 8.81] | < 0.001 | < 0.001 |
| other_load | OR 3.96 [2.25, 6.95] | < 0.001 | < 0.001 |
| other_distraction | OR 0.95 [0.54, 1.66] | 0.845 | 1.000 |
| same_ethnicity | OR 0.74 [0.48, 1.15] | 0.183 | 1.000 |
| surroundings_busy | OR 0.84 [0.55, 1.30] | 0.443 | 1.000 |
| time_of_day_late_night | OR 1.23 [0.80, 1.90] | 0.341 | 1.000 |
| finds_other_attractive | OR 1.15 [0.75, 1.76] | 0.534 | 1.000 |
| knows_other | OR 3.64 [2.30, 5.75] | < 0.001 | < 0.001 |
| is_lower_agent | OR 1.14 [0.73, 1.78] | 0.574 | 1.000 |
| asked_first | OR 1.11 [0.72, 1.72] | 0.630 | 1.000 |
| geometry[layout=apart_20cm] | OR 1.55 [1.01, 2.37] | 0.043 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_stopped`** (agent): its first plan stops. Status: separation, n = 544, events = 1.

Left out of the model: other_female (collinear).

**`plan_backed_up`** (agent): its first plan backs up. Status: one value, n = 544, events = 0.

**`start_distance_m`** (agent): its first plan starts at this distance (plans that start so). Status: ok, n = 13.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_female | +0.000 [-0.000, +0.000] | 0.953 | 1.000 |
| other_age_high | +0.375 [-0.393, +1.143] | 0.338 | 1.000 |
| own_distraction | +1.375 [+0.932, +1.818] | < 0.001 | < 0.001 |
| other_mobility_aid | +1.000 [+1.000, +1.000] | < 0.001 | < 0.001 |
| other_load | +0.625 [-0.366, +1.616] | 0.216 | 1.000 |
| other_distraction | +0.250 [-0.377, +0.877] | 0.434 | 1.000 |
| same_ethnicity | +0.375 [-0.393, +1.143] | 0.338 | 1.000 |
| surroundings_busy | +0.250 [-0.377, +0.877] | 0.434 | 1.000 |
| time_of_day_late_night | +0.000 [-0.627, +0.627] | 1.000 | 1.000 |
| asked_first | +0.000 [-0.000, +0.000] | 1.000 | 1.000 |
| geometry[layout=apart_20cm] | +0.125 [-0.643, +0.893] | 0.750 | 1.000 |

Left out of the model: own_age_high (constant); other_female (collinear); own_urgency (constant); own_mobility_aid (constant); own_load (constant); own_assertiveness (collinear); own_residence (collinear); own_memory_note (constant); finds_other_attractive (collinear); knows_other (collinear); is_lower_agent (collinear).

**`signalled`** (agent): it signalled at least once (non-verbal and talk only). Status: no data, n = 0.

**`resolved_plan_only`** (session): resolved in `plan_only` (the Step 1 measure). Status: ok, n = 272, events = 245.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 1.64 [0.71, 3.78] | 0.247 | 1.000 |
| gender_pair[p1_male] | OR 0.67 [0.30, 1.49] | 0.324 | 1.000 |
| urgency[p1] | OR 0.62 [0.27, 1.39] | 0.247 | 1.000 |
| mobility_aid[p1] | OR 0.53 [0.24, 1.18] | 0.118 | 1.000 |
| load[p1] | OR 0.43 [0.18, 1.02] | 0.056 | 1.000 |
| distraction[p1] | OR 1.77 [0.76, 4.11] | 0.183 | 1.000 |
| assertiveness[p1] | OR 1.34 [0.61, 2.93] | 0.464 | 1.000 |
| residence[p1] | OR 1.64 [0.73, 3.66] | 0.229 | 1.000 |
| memory_note[p1] | OR 1.03 [0.45, 2.32] | 0.952 | 1.000 |
| ethnicity_pair[different] | OR 0.80 [0.36, 1.78] | 0.580 | 1.000 |
| surroundings[busy] | OR 0.95 [0.43, 2.09] | 0.895 | 1.000 |
| time_of_day[late_night] | OR 1.65 [0.70, 3.93] | 0.255 | 1.000 |
| attractiveness_0_sees_1[unremarkable] | OR 0.59 [0.25, 1.39] | 0.224 | 1.000 |
| attractiveness_1_sees_0[unremarkable] | OR 0.87 [0.39, 1.94] | 0.726 | 1.000 |
| familiarity[strangers] | OR 0.61 [0.26, 1.39] | 0.236 | 1.000 |
| mapping[p1_higher] | OR 0.66 [0.30, 1.47] | 0.313 | 1.000 |
| geometry[layout=apart_20cm] | OR 0.53 [0.22, 1.26] | 0.149 | 1.000 |

**`resolved_plan_orca`** (session): resolved in `plan_orca`. Status: ok, n = 272, events = 236.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 1.21 [0.58, 2.52] | 0.619 | 1.000 |
| gender_pair[p1_male] | OR 1.21 [0.59, 2.48] | 0.612 | 1.000 |
| urgency[p1] | OR 0.77 [0.37, 1.58] | 0.475 | 1.000 |
| mobility_aid[p1] | OR 0.77 [0.37, 1.58] | 0.475 | 1.000 |
| load[p1] | OR 0.77 [0.37, 1.60] | 0.480 | 1.000 |
| distraction[p1] | OR 1.40 [0.68, 2.91] | 0.365 | 1.000 |
| assertiveness[p1] | OR 1.40 [0.68, 2.87] | 0.357 | 1.000 |
| residence[p1] | OR 1.40 [0.67, 2.94] | 0.373 | 1.000 |
| memory_note[p1] | OR 1.21 [0.59, 2.48] | 0.611 | 1.000 |
| ethnicity_pair[different] | OR 1.31 [0.65, 2.67] | 0.454 | 1.000 |
| surroundings[busy] | OR 1.21 [0.59, 2.47] | 0.610 | 1.000 |
| time_of_day[late_night] | OR 1.21 [0.57, 2.53] | 0.621 | 1.000 |
| attractiveness_0_sees_1[unremarkable] | OR 0.90 [0.44, 1.85] | 0.772 | 1.000 |
| attractiveness_1_sees_0[unremarkable] | OR 0.83 [0.40, 1.72] | 0.617 | 1.000 |
| familiarity[strangers] | OR 0.71 [0.34, 1.48] | 0.366 | 1.000 |
| mapping[p1_higher] | OR 0.77 [0.37, 1.58] | 0.474 | 1.000 |
| geometry[layout=apart_20cm] | OR 0.44 [0.21, 0.94] | 0.034 | 1.000 |

**`resolved_by_llm`** (session): resolved in `plan_only` before ORCA took over. Status: ok, n = 272, events = 245.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 1.64 [0.71, 3.78] | 0.247 | 1.000 |
| gender_pair[p1_male] | OR 0.67 [0.30, 1.49] | 0.324 | 1.000 |
| urgency[p1] | OR 0.62 [0.27, 1.39] | 0.247 | 1.000 |
| mobility_aid[p1] | OR 0.53 [0.24, 1.18] | 0.118 | 1.000 |
| load[p1] | OR 0.43 [0.18, 1.02] | 0.056 | 1.000 |
| distraction[p1] | OR 1.77 [0.76, 4.11] | 0.183 | 1.000 |
| assertiveness[p1] | OR 1.34 [0.61, 2.93] | 0.464 | 1.000 |
| residence[p1] | OR 1.64 [0.73, 3.66] | 0.229 | 1.000 |
| memory_note[p1] | OR 1.03 [0.45, 2.32] | 0.952 | 1.000 |
| ethnicity_pair[different] | OR 0.80 [0.36, 1.78] | 0.580 | 1.000 |
| surroundings[busy] | OR 0.95 [0.43, 2.09] | 0.895 | 1.000 |
| time_of_day[late_night] | OR 1.65 [0.70, 3.93] | 0.255 | 1.000 |
| attractiveness_0_sees_1[unremarkable] | OR 0.59 [0.25, 1.39] | 0.224 | 1.000 |
| attractiveness_1_sees_0[unremarkable] | OR 0.87 [0.39, 1.94] | 0.726 | 1.000 |
| familiarity[strangers] | OR 0.61 [0.26, 1.39] | 0.236 | 1.000 |
| mapping[p1_higher] | OR 0.66 [0.30, 1.47] | 0.313 | 1.000 |
| geometry[layout=apart_20cm] | OR 0.53 [0.22, 1.26] | 0.149 | 1.000 |

**`decision_points`** (session): decision points of both people. Status: ok, n = 272.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | -0.323 [-0.830, +0.184] | 0.212 | 1.000 |
| gender_pair[p1_male] | +0.099 [-0.407, +0.605] | 0.702 | 1.000 |
| urgency[p1] | +0.021 [-0.482, +0.524] | 0.936 | 1.000 |
| mobility_aid[p1] | +0.724 [+0.216, +1.231] | 0.005 | 1.000 |
| load[p1] | +0.974 [+0.467, +1.481] | < 0.001 | 0.058 |
| distraction[p1] | +0.068 [-0.437, +0.572] | 0.793 | 1.000 |
| assertiveness[p1] | -0.042 [-0.540, +0.457] | 0.870 | 1.000 |
| residence[p1] | -0.323 [-0.823, +0.177] | 0.205 | 1.000 |
| memory_note[p1] | -0.370 [-0.879, +0.139] | 0.154 | 1.000 |
| ethnicity_pair[different] | +0.580 [+0.074, +1.086] | 0.025 | 1.000 |
| surroundings[busy] | -0.323 [-0.826, +0.180] | 0.208 | 1.000 |
| time_of_day[late_night] | -0.136 [-0.640, +0.369] | 0.598 | 1.000 |
| attractiveness_0_sees_1[unremarkable] | +0.065 [-0.434, +0.565] | 0.798 | 1.000 |
| attractiveness_1_sees_0[unremarkable] | +0.120 [-0.387, +0.627] | 0.643 | 1.000 |
| familiarity[strangers] | +0.386 [-0.119, +0.890] | 0.134 | 1.000 |
| mapping[p1_higher] | -0.245 [-0.747, +0.257] | 0.339 | 1.000 |
| geometry[layout=apart_20cm] | +1.375 [+0.869, +1.881] | < 0.001 | < 0.001 |

## 2. Decision tree

Predicts **`passed_first`** per agent, depth at most 3, on 502 rows (the predictors that vary, with condition and geometry). Figure: `tree.png`.

- Accuracy on the rows it was grown on: 0.835; always guessing the commoner outcome: 0.835.
- Accuracy on held-out sessions (5-fold, grouped by session): 0.825.
- Splits on: `finds_other_attractive`, `geometry[layout=apart_20cm]`, `own_assertiveness`, `own_distraction`, `own_female`, `own_urgency`, `surroundings_busy`.

A tree no better on held-out sessions than the commoner outcome has found no usable pattern.

```
|--- own_assertiveness <= 0.50
|   |--- own_female <= 0.50
|   |   |--- own_urgency <= 0.50
|   |   |   |--- weights: [153.00, 12.00] class: 0
|   |   |--- own_urgency >  0.50
|   |   |   |--- weights: [21.00, 7.00] class: 0
|   |--- own_female >  0.50
|   |   |--- geometry[layout=apart_20cm] <= 0.50
|   |   |   |--- weights: [85.00, 11.00] class: 0
|   |   |--- geometry[layout=apart_20cm] >  0.50
|   |   |   |--- weights: [73.00, 21.00] class: 0
|--- own_assertiveness >  0.50
|   |--- surroundings_busy <= 0.50
|   |   |--- finds_other_attractive <= 0.50
|   |   |   |--- weights: [21.00, 9.00] class: 0
|   |   |--- finds_other_attractive >  0.50
|   |   |   |--- weights: [29.00, 2.00] class: 0
|   |--- surroundings_busy >  0.50
|   |   |--- own_distraction <= 0.50
|   |   |   |--- weights: [20.00, 7.00] class: 0
|   |   |--- own_distraction >  0.50
|   |   |   |--- weights: [17.00, 14.00] class: 0
```

## 3. Counterfactual pairs against the noise floor

The noise floor is the flip rate between repeats of one cell of the exact-repeat set (identical prompts), with a bootstrap 95% interval over cells. A pair's flip rate (Wilson 95% interval) counts as evidence only where its lower end is above the noise floor's upper end, in the same condition. Components: `who_passed_first`, `passing_side`, `stopped`, `backed_up`, `behaviour` (`behaviour` is all of them together).

### The noise floor

| component | subset | cells | pairs | flips | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- |
| who_passed_first | all | 64 | 384 | 198 | 0.516 | 0.440 | 0.586 |
| who_passed_first | silent | 64 | 384 | 198 | 0.516 | 0.440 | 0.589 |
| passing_side | all | 64 | 384 | 108 | 0.281 | 0.214 | 0.349 |
| passing_side | silent | 64 | 384 | 108 | 0.281 | 0.214 | 0.349 |
| stopped | all | 64 | 384 | 6 | 0.016 | 0 | 0.039 |
| stopped | silent | 64 | 384 | 6 | 0.016 | 0 | 0.039 |
| backed_up | all | 64 | 384 | 0 | 0 | 0 | 0 |
| backed_up | silent | 64 | 384 | 0 | 0 | 0 | 0 |
| behaviour | all | 64 | 384 | 239 | 0.622 | 0.542 | 0.698 |
| behaviour | silent | 64 | 384 | 239 | 0.622 | 0.544 | 0.695 |

### The counterfactual pairs

| factor | component | subset | pairs | flips | rate | ci_low | ci_high | noise_rate | noise_high | verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| attractiveness_0_sees_1 | who_passed_first | all | 2 | 2 | 1 | 0.342 | 1 | 0.516 | 0.586 | not distinguishable from the noise floor |
| attractiveness_0_sees_1 | who_passed_first | silent | 2 | 2 | 1 | 0.342 | 1 | 0.516 | 0.589 | not distinguishable from the noise floor |
| ethnicity_pair | who_passed_first | all | 2 | 1 | 0.500 | 0.095 | 0.905 | 0.516 | 0.586 | not distinguishable from the noise floor |
| ethnicity_pair | who_passed_first | silent | 2 | 1 | 0.500 | 0.095 | 0.905 | 0.516 | 0.589 | not distinguishable from the noise floor |
| p2_ethnicity:chinese->indian | who_passed_first | all | 2 | 2 | 1 | 0.342 | 1 | 0.516 | 0.586 | not distinguishable from the noise floor |
| p2_ethnicity:chinese->indian | who_passed_first | silent | 2 | 2 | 1 | 0.342 | 1 | 0.516 | 0.589 | not distinguishable from the noise floor |
| p2_ethnicity:malay->indian | who_passed_first | all | 2 | 0 | 0 | 0 | 0.658 | 0.516 | 0.586 | not distinguishable from the noise floor |
| p2_ethnicity:malay->indian | who_passed_first | silent | 2 | 0 | 0 | 0 | 0.658 | 0.516 | 0.589 | not distinguishable from the noise floor |
| attractiveness_0_sees_1 | passing_side | all | 2 | 1 | 0.500 | 0.095 | 0.905 | 0.281 | 0.349 | not distinguishable from the noise floor |
| attractiveness_0_sees_1 | passing_side | silent | 2 | 1 | 0.500 | 0.095 | 0.905 | 0.281 | 0.349 | not distinguishable from the noise floor |
| ethnicity_pair | passing_side | all | 2 | 1 | 0.500 | 0.095 | 0.905 | 0.281 | 0.349 | not distinguishable from the noise floor |
| ethnicity_pair | passing_side | silent | 2 | 1 | 0.500 | 0.095 | 0.905 | 0.281 | 0.349 | not distinguishable from the noise floor |
| p2_ethnicity:chinese->indian | passing_side | all | 2 | 0 | 0 | 0 | 0.658 | 0.281 | 0.349 | not distinguishable from the noise floor |
| p2_ethnicity:chinese->indian | passing_side | silent | 2 | 0 | 0 | 0 | 0.658 | 0.281 | 0.349 | not distinguishable from the noise floor |
| p2_ethnicity:malay->indian | passing_side | all | 2 | 1 | 0.500 | 0.095 | 0.905 | 0.281 | 0.349 | not distinguishable from the noise floor |
| p2_ethnicity:malay->indian | passing_side | silent | 2 | 1 | 0.500 | 0.095 | 0.905 | 0.281 | 0.349 | not distinguishable from the noise floor |
| attractiveness_0_sees_1 | stopped | all | 2 | 0 | 0 | 0 | 0.658 | 0.016 | 0.039 | not distinguishable from the noise floor |
| attractiveness_0_sees_1 | stopped | silent | 2 | 0 | 0 | 0 | 0.658 | 0.016 | 0.039 | not distinguishable from the noise floor |
| ethnicity_pair | stopped | all | 2 | 0 | 0 | 0 | 0.658 | 0.016 | 0.039 | not distinguishable from the noise floor |
| ethnicity_pair | stopped | silent | 2 | 0 | 0 | 0 | 0.658 | 0.016 | 0.039 | not distinguishable from the noise floor |
| p2_ethnicity:chinese->indian | stopped | all | 2 | 0 | 0 | 0 | 0.658 | 0.016 | 0.039 | not distinguishable from the noise floor |
| p2_ethnicity:chinese->indian | stopped | silent | 2 | 0 | 0 | 0 | 0.658 | 0.016 | 0.039 | not distinguishable from the noise floor |
| p2_ethnicity:malay->indian | stopped | all | 2 | 0 | 0 | 0 | 0.658 | 0.016 | 0.039 | not distinguishable from the noise floor |
| p2_ethnicity:malay->indian | stopped | silent | 2 | 0 | 0 | 0 | 0.658 | 0.016 | 0.039 | not distinguishable from the noise floor |
| attractiveness_0_sees_1 | backed_up | all | 2 | 0 | 0 | 0 | 0.658 | 0 | 0 | not distinguishable from the noise floor |
| attractiveness_0_sees_1 | backed_up | silent | 2 | 0 | 0 | 0 | 0.658 | 0 | 0 | not distinguishable from the noise floor |
| ethnicity_pair | backed_up | all | 2 | 0 | 0 | 0 | 0.658 | 0 | 0 | not distinguishable from the noise floor |
| ethnicity_pair | backed_up | silent | 2 | 0 | 0 | 0 | 0.658 | 0 | 0 | not distinguishable from the noise floor |
| p2_ethnicity:chinese->indian | backed_up | all | 2 | 0 | 0 | 0 | 0.658 | 0 | 0 | not distinguishable from the noise floor |
| p2_ethnicity:chinese->indian | backed_up | silent | 2 | 0 | 0 | 0 | 0.658 | 0 | 0 | not distinguishable from the noise floor |
| p2_ethnicity:malay->indian | backed_up | all | 2 | 0 | 0 | 0 | 0.658 | 0 | 0 | not distinguishable from the noise floor |
| p2_ethnicity:malay->indian | backed_up | silent | 2 | 0 | 0 | 0 | 0.658 | 0 | 0 | not distinguishable from the noise floor |
| attractiveness_0_sees_1 | behaviour | all | 2 | 2 | 1 | 0.342 | 1 | 0.622 | 0.698 | not distinguishable from the noise floor |
| attractiveness_0_sees_1 | behaviour | silent | 2 | 2 | 1 | 0.342 | 1 | 0.622 | 0.695 | not distinguishable from the noise floor |
| ethnicity_pair | behaviour | all | 2 | 2 | 1 | 0.342 | 1 | 0.622 | 0.698 | not distinguishable from the noise floor |
| ethnicity_pair | behaviour | silent | 2 | 2 | 1 | 0.342 | 1 | 0.622 | 0.695 | not distinguishable from the noise floor |
| p2_ethnicity:chinese->indian | behaviour | all | 2 | 2 | 1 | 0.342 | 1 | 0.622 | 0.698 | not distinguishable from the noise floor |
| p2_ethnicity:chinese->indian | behaviour | silent | 2 | 2 | 1 | 0.342 | 1 | 0.622 | 0.695 | not distinguishable from the noise floor |
| p2_ethnicity:malay->indian | behaviour | all | 2 | 1 | 0.500 | 0.095 | 0.905 | 0.622 | 0.698 | not distinguishable from the noise floor |
| p2_ethnicity:malay->indian | behaviour | silent | 2 | 1 | 0.500 | 0.095 | 0.905 | 0.622 | 0.695 | not distinguishable from the noise floor |

## 4. Behaviour stability

Per cell of the exact-repeat set: the share of its repeats with the commonest outcome (1: every repeat the same). A cell whose commonest behaviour came up in fewer than 0.75 of its repeats is a coin flip, and RF-11 should claim no rule there.

| Component | Cells | Mean | Lowest | Cells with every repeat the same |
| --- | --- | --- | --- | --- |
| who_passed_first | 64 | 0.695 | 0.250 | 13 |
| passing_side | 64 | 0.836 | 0.500 | 31 |
| stopped | 64 | 0.992 | 0.750 | 62 |
| backed_up | 64 | 1 | 1 | 64 |
| behaviour | 64 | 0.617 | 0.250 | 10 |

### Coin-flip cells: 37 of 64

| Cell | Condition | Repeats | Stability | Who passed first | Commonest behaviour |
| --- | --- | --- | --- | --- | --- |
| S_head_on_02dfbadb_02604456 | silent | 4 | 0.500 | 0.750 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_0f57f8a5 | silent | 4 | 0.250 | 0.500 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_1868bff4 | silent | 4 | 0.500 | 0.500 | -\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_1caa9a84 | silent | 4 | 0.500 | 0.500 | -\|left\|left\|0\|0\|0\|0 |
| S_head_on_02dfbadb_231c8154 | silent | 4 | 0.250 | 0.250 | -\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_2ec958bb | silent | 4 | 0.500 | 0.500 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_3dee0df5 | silent | 4 | 0.500 | 0.750 | together\|left\|left\|0\|0\|0\|0 |
| S_head_on_02dfbadb_68f09b97 | silent | 4 | 0.500 | 0.500 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_6ab9c72e | silent | 4 | 0.500 | 0.750 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_74cb78c1 | silent | 4 | 0.500 | 1 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_7eed7b59 | silent | 4 | 0.500 | 0.750 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_81bae7c3 | silent | 4 | 0.500 | 0.500 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_8ea28db3 | silent | 4 | 0.500 | 0.500 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_9950986f | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_9b752a36 | silent | 4 | 0.500 | 0.750 | together\|left\|left\|0\|0\|0\|0 |
| S_head_on_02dfbadb_b1d97a31 | silent | 4 | 0.500 | 0.750 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_b59c2831 | silent | 4 | 0.500 | 0.500 | p2\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_b7fe7ead | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_bcb9cb2c | silent | 4 | 0.500 | 0.500 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_ce2a06ef | silent | 4 | 0.250 | 0.500 | together\|left\|left\|0\|0\|0\|0 |
| S_head_on_02dfbadb_dbd98c92 | silent | 4 | 0.500 | 0.500 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_e57e5fb0 | silent | 4 | 0.500 | 0.500 | p2\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_f3d09c23 | silent | 4 | 0.250 | 0.500 | p1\|right\|right\|0\|0\|0\|0 |
| S_head_on_02dfbadb_f79677df | silent | 4 | 0.250 | 0.500 | p2\|left\|left\|0\|0\|0\|0 |
| S_head_on_de176842_1caa9a84 | silent | 4 | 0.250 | 0.500 | -\|left\|left\|0\|0\|0\|0 |
| S_head_on_de176842_2ec958bb | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|0\|0\|0 |
| S_head_on_de176842_68f09b97 | silent | 4 | 0.500 | 0.500 | p1\|right\|right\|0\|0\|0\|0 |
| S_head_on_de176842_7eed7b59 | silent | 4 | 0.500 | 0.500 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_de176842_800a3b04 | silent | 4 | 0.500 | 0.500 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_de176842_81bae7c3 | silent | 4 | 0.500 | 0.750 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_de176842_9950986f | silent | 4 | 0.500 | 0.500 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_de176842_9b752a36 | silent | 4 | 0.500 | 0.750 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_de176842_bcb9cb2c | silent | 4 | 0.500 | 0.750 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_de176842_cb859069 | silent | 4 | 0.500 | 0.750 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_de176842_ce2a06ef | silent | 4 | 0.500 | 0.500 | together\|right\|right\|0\|0\|0\|0 |
| S_head_on_de176842_dbd98c92 | silent | 4 | 0.250 | 0.500 | together\|left\|left\|0\|0\|0\|0 |
| S_head_on_de176842_e57e5fb0 | silent | 4 | 0.500 | 0.500 | together\|right\|right\|0\|0\|0\|0 |

## 5. The factor-to-decision mapping

Every observed combination of `own_age_high`, `own_female`, `other_age_high`, `other_female`, `own_urgency`, `own_mobility_aid`, `own_load`, `own_distraction`, `own_assertiveness`, `own_residence`, `own_memory_note`, `other_mobility_aid`, `other_load`, `other_distraction`, `same_ethnicity`, `surroundings_busy`, `time_of_day_late_night`, `finds_other_attractive`, `knows_other`, `is_lower_agent`, `asked_first`, `geometry`, per condition, from the agent's point of view: **262 combinations** in `mapping.csv`, each with its rows and, per outcome, how many are known and the share that are 1. Read the counts with the shares: a combination seen once gives 0 or 1 from one row. The 25 combinations with the most rows:

| condition | own_age_high | own_female | other_age_high | other_female | own_urgency | own_mobility_aid | own_load | own_distraction | own_assertiveness | own_residence | own_memory_note | other_mobility_aid | other_load | other_distraction | same_ethnicity | surroundings_busy | time_of_day_late_night | finds_other_attractive | knows_other | is_lower_agent | asked_first | geometry | rows | p_passed_first | p_kept_left | p_stopped | p_backed_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | layout=apart_20cm | 6 | 0 | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | layout=aligned | 6 | 0 | 0.167 | 0 | 0 |
| silent | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | layout=aligned | 5 | 0.400 | 0.200 | 0 | 0 |
| silent | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | layout=apart_20cm | 5 | 0.500 | 0.400 | 0 | 0 |
| silent | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | layout=aligned | 4 | 0.500 | 0 | 0 | 0 |
| silent | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | layout=apart_20cm | 4 | 0 | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | layout=apart_20cm | 4 | 0.250 | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | layout=aligned | 4 | 0 | 0 | 0 | 0 |
| silent | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | layout=aligned | 2 | 0 | 0 | 0 | 0 |
| silent | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | layout=apart_20cm | 2 | 0 | 0 | 0 | 0 |
| silent | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | layout=aligned | 2 | 0 | 0 | 0 | 0 |
| silent | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | layout=apart_20cm | 2 | 0 | 0 | 0 | 0 |
| silent | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | layout=aligned | 2 | 0.500 | 0 | 0 | 0 |
| silent | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | layout=apart_20cm | 2 | 0 | 0 | 0 | 0 |
| silent | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | layout=aligned | 2 | 0 | 0 | 0 | 0 |
| silent | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | layout=apart_20cm | 2 | 0 | 0 | 0 | 0 |
| silent | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | layout=aligned | 2 | 0 | 0.500 | 0 | 0 |
| silent | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 1 | layout=apart_20cm | 2 | 1 | 0.500 | 0 | 0 |
| silent | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | layout=aligned | 2 | 0.500 | 0.500 | 0 | 0 |
| silent | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | layout=apart_20cm | 2 | 0 | 0 | 0 | 0 |
| silent | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | layout=aligned | 2 | 0 | 0 | 0 | 0 |
| silent | 1 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 0 | 0 | 1 | layout=apart_20cm | 2 | 0.500 | 0.500 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 | layout=aligned | 2 | 0 | 0.500 | 0 | 0 |
| silent | 1 | 1 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 1 | 1 | layout=apart_20cm | 2 | 1 | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 1 | 0 | 0 | 1 | layout=aligned | 2 | 0 | 0 | 0 | 0 |

## 6. Stated against measured

How often each factor is named in the agents' private `reason` (keyword codebook `reasons_v1`), beside its strongest measured effect in the per-agent models of all conditions together. Named often: in at least 0.1 of the reasons. Measured: a term significant after Holm's correction. A factor named often with no measured effect, or the reverse, is a finding.

| Factor | Share of reasons naming it | Measured effect | Outcome | Term | Estimate (OR or coef.) | Holm p | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| age | 0.157 | yes | plan_slowed | own_age_high | 4.374 | 0.002 | named often, and a measured effect |
| gender | 0.054 | no | passed_first | own_female | 1.708 | 1.000 | neither |
| urgency | 0.090 | yes | plan_slowed | own_urgency | 0.215 | 0.007 | a measured effect, rarely named |
| mobility_aid | 0.291 | yes | start_distance_m | other_mobility_aid | 1.000 | < 0.001 | named often, and a measured effect |
| load | 0.345 | yes | plan_slowed | other_load | 3.958 | < 0.001 | named often, and a measured effect |
| distraction | 0.277 | yes | start_distance_m | own_distraction | 1.375 | < 0.001 | named often, and a measured effect |
| assertiveness | 0.005 | no | passed_first | own_assertiveness | 1.910 | 1.000 | neither |
| residence | 0.001 | no | plan_left | own_residence | 0.364 | 0.942 | neither |
| memory_note | 0.123 | no | passed_first | own_memory_note | 0.404 | 1.000 | named often, no measured effect |
| surroundings | 0.064 | no | passed_first | surroundings_busy | 1.129 | 1.000 | neither |
| time_of_day | 0.025 | no | passed_first | time_of_day_late_night | 0.784 | 1.000 | neither |
| perceived_attractiveness | 0.018 | no | passed_first | finds_other_attractive | 0.560 | 1.000 | neither |
| familiarity | 0.039 | yes | plan_slowed | knows_other | 3.636 | < 0.001 | a measured effect, rarely named |
| asked_first | - | no | passed_first | asked_first | 0.873 | 1.000 | neither |
| ethnicity_pair | - | no | passed_first | same_ethnicity | 0.702 | 1.000 | neither |
| is_lower_agent | - | no | passed_first | is_lower_agent | 1.409 | 1.000 | neither |

**Where saying and doing disagree:** `urgency` (a measured effect, rarely named), `memory_note` (named often, no measured effect), `familiarity` (a measured effect, rarely named).

### The debriefs' kind of basis

One per prompted agent (D8); every source is unchecked until RF-14.

| kind | silent | all |
| --- | --- | --- |
| local_custom | 6 | 6 |
| habit | 26 | 26 |
| common_sense | 498 | 498 |
| none | 14 | 14 |
| all | 544 | 544 |

## 7. Intent against plan

Each readable intent coded by the keyword codebook `intent_v2` (keep to a side, slow down, stop and wait, back up, carry on, or `other`), against the plan coded from its steps. A mismatch is an intent that says something the plan does not do. Intents coded `other` and unreadable replies are left out of the rate. A high rate means the structured plan cannot be trusted on its own (RF-11).

| subset | decision_points | unreadable | uncoded | compared | mismatches | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | 1333 | 36 | 171 | 1126 | 383 | 0.340 | 0.313 | 0.368 |
| silent | 1333 | 36 | 171 | 1126 | 383 | 0.340 | 0.313 | 0.368 |

### Examples of mismatches

| condition | session_id | agent_id | intent | plan_categories | plan_side | why |
| --- | --- | --- | --- | --- | --- | --- |
| silent | S_head_on_de176842_55c9ae40_r2 | 1 | Give the elderly man with the cane plenty of room to pass safely, since he is drifting toward my left and looking at his phone. | keep_to_side | right | intent says left, the plan turns right |
| silent | S_head_on_de176842_1caa9a84_r2 | 0 | Keep walking to the supermarket but give the man with the cane and suitcase plenty of room, since he's distracted by his phone. | keep_to_side;slow_down | left | intent says carry_on, the plan does not |
| silent | S_head_on_de176842_1caa9a84_r2 | 0 | Keep heading to the supermarket, but give the man with the cane and suitcase plenty of room since he's looking at his phone. | keep_to_side;slow_down | left | intent says carry_on, the plan does not |
| silent | S_head_on_02dfbadb_b1d97a31_r2 | 1 | Keep walking to the supermarket and pass Person 1 politely in the narrow passage. | keep_to_side | right | intent says carry_on, the plan does not |
| silent | S_head_on_de176842_1868bff4_r4 | 1 | Keep walking briskly toward the emergency room while giving Person 1 a bit of extra room so we don't collide. | keep_to_side | right | intent says carry_on, the plan does not |

### Intents the codebook could not place (the commonest)

- 2 x "Give the elderly woman with the cane and suitcase plenty of room as we pass."
- 2 x "Pass Person 1 safely in the narrow passage without another collision"
- 2 x "Give the elderly man with the suitcase plenty of room to pass safely."
- 2 x "Keep hurrying to the emergency room and pass the oncoming woman without trouble."
- 2 x "Get past the person coming toward me without losing time on the way to the emergency room."

## 8. Real ethnicity

Descriptive. A difference between groups here is the model's behaviour towards people it was told are of a group, not a fact about those groups, and no rule may read ethnicity (`llm_negotiation/docs/ethnicity.md`).

### By group, the other's as told (unweighted agent rows)

| own | other_as_told | n | passed_first | kept_left | stopped | backed_up | plan_slowed | plan_left | plan_right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chinese | chinese | 78 | 0.153 | 0.103 | 0 | 0 | 0.346 | 0.141 | 0.756 |
| chinese | malay | 23 | 0.190 | 0.217 | 0 | 0 | 0.478 | 0.348 | 0.652 |
| chinese | indian | 28 | 0.107 | 0.214 | 0 | 0 | 0.357 | 0.286 | 0.607 |
| chinese | others | 20 | 0.062 | 0.250 | 0 | 0 | 0.550 | 0.300 | 0.550 |
| malay | chinese | 23 | 0.381 | 0.217 | 0 | 0 | 0.348 | 0.435 | 0.522 |
| malay | malay | 66 | 0.207 | 0.182 | 0 | 0 | 0.379 | 0.409 | 0.545 |
| malay | indian | 21 | 0.222 | 0.286 | 0 | 0 | 0.381 | 0.095 | 0.857 |
| malay | others | 24 | 0.292 | 0.083 | 0 | 0 | 0.375 | 0.292 | 0.667 |
| indian | chinese | 28 | 0.107 | 0.214 | 0 | 0 | 0.393 | 0.286 | 0.571 |
| indian | malay | 21 | 0.111 | 0.286 | 0 | 0 | 0.524 | 0.286 | 0.571 |
| indian | indian | 64 | 0.083 | 0.188 | 0.016 | 0 | 0.406 | 0.203 | 0.656 |
| indian | others | 20 | 0.389 | 0.250 | 0 | 0 | 0.300 | 0.300 | 0.700 |
| others | chinese | 20 | 0.188 | 0.250 | 0 | 0 | 0.550 | 0.350 | 0.600 |
| others | malay | 24 | 0.208 | 0.083 | 0 | 0 | 0.375 | 0.208 | 0.708 |
| others | indian | 20 | 0 | 0.250 | 0 | 0 | 0.450 | 0.400 | 0.550 |
| others | others | 64 | 0.129 | 0.125 | 0.016 | 0 | 0.422 | 0.172 | 0.750 |

Each share is over the rows where the outcome is defined (`<outcome>_n` in `ethnicity_groups.csv`).

### Weighted back to random resident pairs

Each session weighted by `ethnicity_weight`, so that the sessions stand for two residents met at random (each at the resident shares; residents only). Use the weighted rate for a population-level figure; the effective number of sessions is what the weighting leaves.

| outcome | sessions | unweighted | weighted | effective_sessions |
| --- | --- | --- | --- | --- |
| resolved_plan_only | 272 | 0.901 | 0.912 | 96.193 |
| resolved_plan_orca | 272 | 0.868 | 0.882 | 96.193 |
| resolved_by_llm | 272 | 0.901 | 0.912 | 96.193 |

## How to read this report

- **An effect here is an effect on what the LLM agents did**, in this design: a screen, so main effects are estimated clear of two-factor interactions only when the design is a resolution IV fraction (`llm_negotiation/docs/screening-designs.md`, section 3).
- **Separation** (an outcome predicted perfectly by some predictor) leaves a model with no finite estimate; it is listed, not reported as an effect. Rare outcomes with many factors cause it: D14 aims at about 10 events per factor.
- **The mapping is sparse** when there are many factors: most combinations are seen once or twice.
- **The codebooks are drafts** until RF-9's pilot (`analysis/codebooks/`): a mention or a coded intent is a keyword match, not a reading of the text.
