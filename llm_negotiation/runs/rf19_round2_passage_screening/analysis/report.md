# Factor analysis of a resolution experiment (RF-8)

## Inputs

- `llm_negotiation/runs/rf19_round2_passage_screening/outcomes.csv`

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
| passed_first | agent | all | no data | 0 | - | - |  |
| kept_left | agent | all | ok | 256 | 72 | 128 |  |
| stopped | agent | all | ok | 256 | 22 | 128 |  |
| backed_up | agent | all | one value | 256 | 0 | - | every row is 0 |
| plan_left | agent | all | ok | 177 | 70 | 118 |  |
| plan_right | agent | all | ok | 177 | 74 | 118 |  |
| plan_slowed | agent | all | separation | 177 | 13 | 118 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_stopped | agent | all | ok | 177 | 32 | 118 |  |
| plan_backed_up | agent | all | one value | 177 | 0 | - | every row is 0 |
| start_distance_m | agent | all | no data | 0 | - | - |  |
| signalled | agent | all | no data | 0 | - | - |  |
| resolved_plan_only | session | all | one value | 128 | 0 | - | every row is 0 |
| resolved_plan_orca | session | all | one value | 128 | 0 | - | every row is 0 |
| resolved_by_llm | session | all | one value | 128 | 0 | - | every row is 0 |
| decision_points | session | all | ok | 128 | - | - |  |
| passed_first | agent | silent | no data | 0 | - | - |  |
| kept_left | agent | silent | ok | 256 | 72 | 128 |  |
| stopped | agent | silent | ok | 256 | 22 | 128 |  |
| backed_up | agent | silent | one value | 256 | 0 | - | every row is 0 |
| plan_left | agent | silent | ok | 177 | 70 | 118 |  |
| plan_right | agent | silent | ok | 177 | 74 | 118 |  |
| plan_slowed | agent | silent | separation | 177 | 13 | 118 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_stopped | agent | silent | ok | 177 | 32 | 118 |  |
| plan_backed_up | agent | silent | one value | 177 | 0 | - | every row is 0 |
| start_distance_m | agent | silent | no data | 0 | - | - |  |
| signalled | agent | silent | no data | 0 | - | - |  |
| resolved_plan_only | session | silent | one value | 128 | 0 | - | every row is 0 |
| resolved_plan_orca | session | silent | one value | 128 | 0 | - | every row is 0 |
| resolved_by_llm | session | silent | one value | 128 | 0 | - | every row is 0 |
| decision_points | session | silent | ok | 128 | - | - |  |

### Each outcome, all conditions together

Per outcome: what it is, and every term of the pooled model (the per-condition terms are in `effects_terms.csv`).

**`passed_first`** (agent): left the conflict zone first (physical; `together` counts as not first). Status: no data, n = 0.

**`kept_left`** (agent): kept to its own left at the closest approach (physical; rows where the two were not abreast are left out). Status: ok, n = 256, events = 72.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 0.29 [0.12, 0.72] | 0.007 | 1.000 |
| own_female | OR 1.00 [0.95, 1.05] | 0.936 | 1.000 |
| other_age_high | OR 0.30 [0.12, 0.72] | 0.007 | 1.000 |
| own_urgency | OR 1.44 [0.61, 3.38] | 0.406 | 1.000 |
| own_mobility_aid | OR 0.70 [0.30, 1.64] | 0.412 | 1.000 |
| own_load | OR 0.42 [0.17, 1.01] | 0.052 | 1.000 |
| own_distraction | OR 1.71 [0.73, 4.02] | 0.215 | 1.000 |
| own_assertiveness | OR 1.40 [0.59, 3.28] | 0.444 | 1.000 |
| own_residence | OR 1.01 [0.43, 2.37] | 0.976 | 1.000 |
| other_mobility_aid | OR 0.70 [0.30, 1.64] | 0.412 | 1.000 |
| other_load | OR 0.42 [0.17, 0.99] | 0.047 | 1.000 |
| other_distraction | OR 1.70 [0.72, 4.00] | 0.223 | 1.000 |
| is_lower_agent | OR 0.69 [0.32, 1.52] | 0.361 | 1.000 |
| asked_first | OR 1.00 [0.95, 1.05] | 1.000 | 1.000 |
| geometry[start=rest;travelled=symmetric_30cm] | OR 2.03 [0.84, 4.91] | 0.115 | 1.000 |

Left out of the model: other_female (collinear).

**`stopped`** (agent): its speed fell below the deadlock monitor's threshold (physical). Status: ok, n = 256, events = 22.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.22 [0.35, 4.29] | 0.758 | 1.000 |
| own_female | OR 0.67 [0.28, 1.58] | 0.359 | 1.000 |
| other_age_high | OR 2.31 [0.73, 7.37] | 0.156 | 1.000 |
| own_urgency | OR 0.82 [0.24, 2.85] | 0.755 | 1.000 |
| own_mobility_aid | OR 6.65 [0.59, 75.25] | 0.126 | 1.000 |
| own_load | OR 0.82 [0.23, 2.89] | 0.758 | 1.000 |
| own_distraction | OR 0.89 [0.16, 4.98] | 0.894 | 1.000 |
| own_assertiveness | OR 0.15 [0.01, 1.70] | 0.126 | 1.000 |
| own_residence | OR 1.22 [0.35, 4.23] | 0.755 | 1.000 |
| other_mobility_aid | OR 5.04 [1.17, 21.72] | 0.030 | 1.000 |
| other_load | OR 2.31 [0.64, 8.32] | 0.200 | 1.000 |
| other_distraction | OR 0.61 [0.18, 2.04] | 0.427 | 1.000 |
| is_lower_agent | OR 1.31 [0.06, 26.96] | 0.862 | 1.000 |
| asked_first | OR 1.00 [0.41, 2.43] | 1.000 | 1.000 |
| geometry[start=rest;travelled=symmetric_30cm] | OR 1.00 [0.37, 2.73] | 1.000 | 1.000 |

Left out of the model: other_female (collinear).

**`backed_up`** (agent): moved against its path (physical). Status: one value, n = 256, events = 0.

**`plan_left`** (agent): its first plan turns to its left only. Status: ok, n = 177, events = 70.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 0.70 [0.26, 1.86] | 0.471 | 1.000 |
| own_female | OR 1.38 [0.66, 2.88] | 0.389 | 1.000 |
| other_age_high | OR 0.81 [0.27, 2.39] | 0.699 | 1.000 |
| own_urgency | OR 1.79 [0.67, 4.75] | 0.245 | 1.000 |
| own_mobility_aid | OR 0.54 [0.20, 1.45] | 0.220 | 1.000 |
| own_load | OR 0.40 [0.15, 1.05] | 0.062 | 1.000 |
| own_distraction | OR 1.16 [0.44, 3.03] | 0.767 | 1.000 |
| own_assertiveness | OR 3.05 [1.15, 8.07] | 0.025 | 1.000 |
| own_residence | OR 1.37 [0.53, 3.57] | 0.517 | 1.000 |
| other_mobility_aid | OR 2.86 [1.00, 8.18] | 0.051 | 1.000 |
| other_load | OR 1.39 [0.48, 4.04] | 0.541 | 1.000 |
| other_distraction | OR 2.95 [0.98, 8.91] | 0.055 | 1.000 |
| is_lower_agent | OR 5.89 [0.97, 35.79] | 0.054 | 1.000 |
| asked_first | OR 1.73 [0.83, 3.57] | 0.142 | 1.000 |
| geometry[start=rest;travelled=symmetric_30cm] | OR 1.11 [0.56, 2.18] | 0.772 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_right`** (agent): its first plan turns to its right only. Status: ok, n = 177, events = 74.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.81 [0.70, 4.68] | 0.224 | 1.000 |
| own_female | OR 0.81 [0.40, 1.63] | 0.554 | 1.000 |
| other_age_high | OR 1.23 [0.48, 3.20] | 0.666 | 1.000 |
| own_urgency | OR 0.76 [0.29, 1.97] | 0.573 | 1.000 |
| own_mobility_aid | OR 0.73 [0.28, 1.90] | 0.517 | 1.000 |
| own_load | OR 1.49 [0.58, 3.81] | 0.406 | 1.000 |
| own_distraction | OR 2.47 [0.96, 6.39] | 0.062 | 1.000 |
| own_assertiveness | OR 0.74 [0.28, 1.91] | 0.532 | 1.000 |
| own_residence | OR 1.30 [0.51, 3.34] | 0.586 | 1.000 |
| other_mobility_aid | OR 0.39 [0.15, 1.02] | 0.055 | 1.000 |
| other_load | OR 0.83 [0.32, 2.14] | 0.693 | 1.000 |
| other_distraction | OR 0.59 [0.23, 1.53] | 0.280 | 1.000 |
| is_lower_agent | OR 0.14 [0.03, 0.71] | 0.018 | 1.000 |
| asked_first | OR 0.63 [0.31, 1.28] | 0.200 | 1.000 |
| geometry[start=rest;travelled=symmetric_30cm] | OR 0.97 [0.51, 1.84] | 0.929 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_slowed`** (agent): its first plan slows below its speed at the decision. Status: separation, n = 177, events = 13.

Left out of the model: other_female (collinear).

**`plan_stopped`** (agent): its first plan stops. Status: ok, n = 177, events = 32.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 4.07 [0.81, 20.38] | 0.088 | 1.000 |
| own_female | OR 0.70 [0.27, 1.83] | 0.463 | 1.000 |
| other_age_high | OR 4.16 [1.29, 13.39] | 0.017 | 1.000 |
| own_urgency | OR 0.45 [0.11, 1.81] | 0.261 | 1.000 |
| own_mobility_aid | OR 3.81 [0.67, 21.56] | 0.130 | 1.000 |
| own_load | OR 2.84 [0.70, 11.58] | 0.146 | 1.000 |
| own_distraction | OR 0.33 [0.07, 1.50] | 0.152 | 1.000 |
| own_assertiveness | OR 0.10 [0.01, 0.72] | 0.022 | 1.000 |
| own_residence | OR 1.65 [0.39, 7.02] | 0.498 | 1.000 |
| other_mobility_aid | OR 4.06 [1.22, 13.45] | 0.022 | 1.000 |
| other_load | OR 2.27 [0.57, 8.99] | 0.242 | 1.000 |
| other_distraction | OR 0.74 [0.22, 2.55] | 0.635 | 1.000 |
| is_lower_agent | OR 1.28 [0.13, 13.01] | 0.837 | 1.000 |
| asked_first | OR 1.61 [0.60, 4.31] | 0.339 | 1.000 |
| geometry[start=rest;travelled=symmetric_30cm] | OR 0.74 [0.28, 1.96] | 0.547 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_backed_up`** (agent): its first plan backs up. Status: one value, n = 177, events = 0.

**`start_distance_m`** (agent): its first plan starts at this distance (plans that start so). Status: no data, n = 0.

**`signalled`** (agent): it signalled at least once (non-verbal and talk only). Status: no data, n = 0.

**`resolved_plan_only`** (session): resolved in `plan_only` (the Step 1 measure). Status: one value, n = 128, events = 0.

**`resolved_plan_orca`** (session): resolved in `plan_orca`. Status: one value, n = 128, events = 0.

**`resolved_by_llm`** (session): resolved in `plan_only` before ORCA took over. Status: one value, n = 128, events = 0.

**`decision_points`** (session): decision points of both people. Status: ok, n = 128.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | +0.203 [-0.091, +0.497] | 0.176 | 1.000 |
| gender_pair[p1_male] | +0.266 [-0.028, +0.560] | 0.077 | 1.000 |
| urgency[p1] | -0.203 [-0.497, +0.091] | 0.176 | 1.000 |
| mobility_aid[p1] | +0.266 [-0.028, +0.560] | 0.077 | 1.000 |
| load[p1] | -0.203 [-0.497, +0.091] | 0.176 | 1.000 |
| distraction[p1] | -0.266 [-0.560, +0.028] | 0.077 | 1.000 |
| assertiveness[p1] | -0.266 [-0.560, +0.028] | 0.077 | 1.000 |
| residence[p1] | +0.203 [-0.091, +0.497] | 0.176 | 1.000 |
| geometry[start=rest;travelled=symmetric_30cm] | +0.266 [-0.028, +0.560] | 0.077 | 1.000 |

## 2. Decision tree

Predicts **`passed_first`** per agent, depth at most 3, on 0 rows (the predictors that vary, with condition and geometry). Figure: `tree.png`.

the outcome takes one value (or none): no tree

## 3. Counterfactual pairs against the noise floor

The noise floor is the flip rate between repeats of one cell of the exact-repeat set (identical prompts), with a bootstrap 95% interval over cells. A pair's flip rate (Wilson 95% interval) counts as evidence only where its lower end is above the noise floor's upper end, in the same condition. Components: `who_passed_first`, `passing_side`, `stopped`, `backed_up`, `behaviour` (`behaviour` is all of them together).

### The noise floor

| component | subset | cells | pairs | flips | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- |
| who_passed_first | all | 32 | 192 | 0 | 0 | 0 | 0 |
| who_passed_first | silent | 32 | 192 | 0 | 0 | 0 | 0 |
| passing_side | all | 32 | 192 | 68 | 0.354 | 0.260 | 0.443 |
| passing_side | silent | 32 | 192 | 68 | 0.354 | 0.255 | 0.443 |
| stopped | all | 32 | 192 | 45 | 0.234 | 0.135 | 0.339 |
| stopped | silent | 32 | 192 | 45 | 0.234 | 0.135 | 0.333 |
| backed_up | all | 32 | 192 | 0 | 0 | 0 | 0 |
| backed_up | silent | 32 | 192 | 0 | 0 | 0 | 0 |
| behaviour | all | 32 | 192 | 101 | 0.526 | 0.438 | 0.615 |
| behaviour | silent | 32 | 192 | 101 | 0.526 | 0.427 | 0.615 |

### The counterfactual pairs

No counterfactual pair in the data.

## 4. Behaviour stability

Per cell of the exact-repeat set: the share of its repeats with the commonest outcome (1: every repeat the same). A cell whose commonest behaviour came up in fewer than 0.75 of its repeats is a coin flip, and RF-11 should claim no rule there.

| Component | Cells | Mean | Lowest | Cells with every repeat the same |
| --- | --- | --- | --- | --- |
| who_passed_first | 32 | 1 | 1 | 32 |
| passing_side | 32 | 0.797 | 0.500 | 11 |
| stopped | 32 | 0.867 | 0.500 | 19 |
| backed_up | 32 | 1 | 1 | 32 |
| behaviour | 32 | 0.695 | 0.500 | 5 |

### Coin-flip cells: 12 of 32

| Cell | Condition | Repeats | Stability | Who passed first | Commonest behaviour |
| --- | --- | --- | --- | --- | --- |
| S_passage_03a2a59a_82756f08 | silent | 4 | 0.500 | 1 | -\|right\|right\|0\|0\|0\|0 |
| S_passage_03a2a59a_a45c7039 | silent | 4 | 0.500 | 1 | -\|left\|left\|0\|0\|0\|0 |
| S_passage_03a2a59a_b977cc22 | silent | 4 | 0.500 | 1 | -\|right\|right\|0\|1\|0\|0 |
| S_passage_03a2a59a_bce1985f | silent | 4 | 0.500 | 1 | -\|right\|right\|0\|0\|0\|0 |
| S_passage_03a2a59a_f3d10c2c | silent | 4 | 0.500 | 1 | -\|left\|left\|0\|0\|0\|0 |
| S_passage_889517b0_1d712282 | silent | 4 | 0.500 | 1 | -\|right\|right\|0\|0\|0\|0 |
| S_passage_889517b0_69e0f9de | silent | 4 | 0.500 | 1 | -\|right\|right\|0\|1\|0\|0 |
| S_passage_889517b0_75657714 | silent | 4 | 0.500 | 1 | -\|right\|right\|0\|0\|0\|0 |
| S_passage_889517b0_759e82dd | silent | 4 | 0.500 | 1 | -\|right\|right\|0\|0\|0\|0 |
| S_passage_889517b0_8f8bf1a6 | silent | 4 | 0.500 | 1 | -\|right\|right\|0\|0\|0\|0 |
| S_passage_889517b0_cfec6c50 | silent | 4 | 0.500 | 1 | -\|right\|right\|0\|0\|0\|0 |
| S_passage_889517b0_d9f4d641 | silent | 4 | 0.500 | 1 | -\|left\|left\|0\|0\|0\|0 |

## 5. The factor-to-decision mapping

Every observed combination of `own_age_high`, `own_female`, `other_age_high`, `other_female`, `own_urgency`, `own_mobility_aid`, `own_load`, `own_distraction`, `own_assertiveness`, `own_residence`, `other_mobility_aid`, `other_load`, `other_distraction`, `is_lower_agent`, `asked_first`, `geometry`, per condition, from the agent's point of view: **128 combinations** in `mapping.csv`, each with its rows and, per outcome, how many are known and the share that are 1. Read the counts with the shares: a combination seen once gives 0 or 1 from one row. The 25 combinations with the most rows:

| condition | own_age_high | own_female | other_age_high | other_female | own_urgency | own_mobility_aid | own_load | own_distraction | own_assertiveness | own_residence | other_mobility_aid | other_load | other_distraction | is_lower_agent | asked_first | geometry | rows | p_passed_first | p_kept_left | p_stopped | p_backed_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | start=rest;travelled=asymmetric_30cm | 2 | - | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | start=rest;travelled=symmetric_30cm | 2 | - | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | start=rest;travelled=asymmetric_30cm | 2 | - | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | start=rest;travelled=symmetric_30cm | 2 | - | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | start=rest;travelled=asymmetric_30cm | 2 | - | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | start=rest;travelled=symmetric_30cm | 2 | - | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | start=rest;travelled=asymmetric_30cm | 2 | - | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | start=rest;travelled=symmetric_30cm | 2 | - | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | start=rest;travelled=asymmetric_30cm | 2 | - | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | start=rest;travelled=symmetric_30cm | 2 | - | 1 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | start=rest;travelled=asymmetric_30cm | 2 | - | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | start=rest;travelled=symmetric_30cm | 2 | - | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | start=rest;travelled=asymmetric_30cm | 2 | - | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | start=rest;travelled=symmetric_30cm | 2 | - | 1 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | start=rest;travelled=asymmetric_30cm | 2 | - | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | start=rest;travelled=symmetric_30cm | 2 | - | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | start=rest;travelled=asymmetric_30cm | 2 | - | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | start=rest;travelled=symmetric_30cm | 2 | - | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | start=rest;travelled=asymmetric_30cm | 2 | - | 0.500 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | start=rest;travelled=symmetric_30cm | 2 | - | 0 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | start=rest;travelled=asymmetric_30cm | 2 | - | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | start=rest;travelled=symmetric_30cm | 2 | - | 1 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | start=rest;travelled=asymmetric_30cm | 2 | - | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | start=rest;travelled=symmetric_30cm | 2 | - | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | start=rest;travelled=asymmetric_30cm | 2 | - | 0.500 | 0 | 0 |

## 6. Stated against measured

How often each factor is named in the agents' private `reason` (keyword codebook `reasons_v1`), beside its strongest measured effect in the per-agent models of all conditions together. Named often: in at least 0.1 of the reasons. Measured: a term significant after Holm's correction. A factor named often with no measured effect, or the reverse, is a finding.

| Factor | Share of reasons naming it | Measured effect | Outcome | Term | Estimate (OR or coef.) | Holm p | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| age | 0.129 | no | kept_left | own_age_high | 0.293 | 1.000 | named often, no measured effect |
| gender | 0.113 | no | kept_left | own_female | 1.002 | 1.000 | named often, no measured effect |
| urgency | 0.139 | no | kept_left | own_urgency | 1.437 | 1.000 | named often, no measured effect |
| mobility_aid | 0.314 | no | kept_left | own_mobility_aid | 0.702 | 1.000 | named often, no measured effect |
| load | 0.356 | no | kept_left | own_load | 0.415 | 1.000 | named often, no measured effect |
| distraction | 0.211 | no | kept_left | own_distraction | 1.713 | 1.000 | named often, no measured effect |
| assertiveness | 0.026 | no | kept_left | own_assertiveness | 1.396 | 1.000 | neither |
| residence | 0 | no | kept_left | own_residence | 1.013 | 1.000 | neither |
| memory_note | 0 | - | - | - | - | - | not varied in this data |
| surroundings | 0.021 | - | - | - | - | - | not varied in this data |
| time_of_day | 0 | - | - | - | - | - | not varied in this data |
| perceived_attractiveness | 0 | - | - | - | - | - | not varied in this data |
| familiarity | 0.005 | - | - | - | - | - | not varied in this data |
| asked_first | - | no | kept_left | asked_first | 1 | 1.000 | neither |
| is_lower_agent | - | no | kept_left | is_lower_agent | 0.693 | 1.000 | neither |

**Where saying and doing disagree:** `age` (named often, no measured effect), `gender` (named often, no measured effect), `urgency` (named often, no measured effect), `mobility_aid` (named often, no measured effect), `load` (named often, no measured effect), `distraction` (named often, no measured effect).

### The debriefs' kind of basis

One per prompted agent (D8); every source is unchecked until RF-14.

| kind | silent | all |
| --- | --- | --- |
| local_custom | 1 | 1 |
| habit | 1 | 1 |
| common_sense | 169 | 169 |
| none | 6 | 6 |
| (none given) | 79 | 79 |
| all | 256 | 256 |

## 7. Intent against plan

Each readable intent coded by the keyword codebook `intent_v2` (keep to a side, slow down, stop and wait, back up, carry on, or `other`), against the plan coded from its steps. A mismatch is an intent that says something the plan does not do. Intents coded `other` and unreadable replies are left out of the rate. A high rate means the structured plan cannot be trusted on its own (RF-11).

| subset | decision_points | unreadable | uncoded | compared | mismatches | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | 277 | 83 | 120 | 74 | 42 | 0.568 | 0.454 | 0.674 |
| silent | 277 | 83 | 120 | 74 | 42 | 0.568 | 0.454 | 0.674 |

### Examples of mismatches

| condition | session_id | agent_id | intent | plan_categories | plan_side | why |
| --- | --- | --- | --- | --- | --- | --- |
| silent | S_passage_03a2a59a_1d712282_r2 | 1 | Get past the man with the suitcase so I can carry on to the supermarket. | keep_to_side | right | intent says carry_on, the plan does not |
| silent | S_passage_889517b0_74cb78c1_r2 | 0 | get past the man standing in the narrow passage so I can continue to the supermarket | keep_to_side | right | intent says carry_on, the plan does not |
| silent | S_passage_03a2a59a_8f8bf1a6_r1 | 0 | Get past the person ahead so I can keep heading to the emergency room | keep_to_side | left | intent says carry_on, the plan does not |
| silent | S_passage_03a2a59a_d9f4d641_r3 | 0 | I want to get past the person standing in the passage and continue to the supermarket. | keep_to_side | both | intent says carry_on, the plan does not |
| silent | S_passage_889517b0_d9f4d641_r3 | 1 | Make room for the slow-walking man with the cane to get past me in this narrow passage. | keep_to_side;stop_and_wait | right | intent says slow_down, the plan does not |

### Intents the codebook could not place (the commonest)

- 4 x "Get past the person blocking the narrow passage so I can reach the emergency room."
- 2 x "Get past the person blocking the narrow passage so I can reach the emergency room"
- 2 x "Get past the person standing in the narrow passage so I can reach the emergency room."
- 2 x "Get past the man blocking the narrow passage so I can hurry to the emergency room"
- 2 x "Get past the man blocking the narrow passage so I can reach the emergency room quickly."

## 8. Real ethnicity

Descriptive. A difference between groups here is the model's behaviour towards people it was told are of a group, not a fact about those groups, and no rule may read ethnicity (`llm_negotiation/docs/ethnicity.md`).

### By group, the other's as told (unweighted agent rows)

| own | other_as_told | n | passed_first | kept_left | stopped | backed_up | plan_slowed | plan_left | plan_right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chinese | chinese | 64 | - | 0.344 | 0.094 | 0 | 0.065 | 0.348 | 0.413 |
| malay | malay | 64 | - | 0.312 | 0.078 | 0 | 0.082 | 0.469 | 0.408 |
| indian | indian | 64 | - | 0.219 | 0.047 | 0 | 0.050 | 0.325 | 0.550 |
| others | others | 64 | - | 0.250 | 0.125 | 0 | 0.095 | 0.429 | 0.310 |

Each share is over the rows where the outcome is defined (`<outcome>_n` in `ethnicity_groups.csv`).

### Weighted back to random resident pairs

Each session weighted by `ethnicity_weight`, so that the sessions stand for two residents met at random (each at the resident shares; residents only). Use the weighted rate for a population-level figure; the effective number of sessions is what the weighting leaves.

| outcome | sessions | unweighted | weighted | effective_sessions |
| --- | --- | --- | --- | --- |
| resolved_plan_only | 128 | 0 | 0 | 35.272 |
| resolved_plan_orca | 128 | 0 | 0 | 35.272 |
| resolved_by_llm | 128 | 0 | 0 | 35.272 |

## How to read this report

- **An effect here is an effect on what the LLM agents did**, in this design: a screen, so main effects are estimated clear of two-factor interactions only when the design is a resolution IV fraction (`llm_negotiation/docs/screening-designs.md`, section 3).
- **Separation** (an outcome predicted perfectly by some predictor) leaves a model with no finite estimate; it is listed, not reported as an effect. Rare outcomes with many factors cause it: D14 aims at about 10 events per factor.
- **The mapping is sparse** when there are many factors: most combinations are seen once or twice.
- **The codebooks are drafts** until RF-9's pilot (`analysis/codebooks/`): a mention or a coded intent is a keyword match, not a reading of the text.
