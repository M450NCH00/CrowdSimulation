# Factor analysis of a resolution experiment (RF-8)

## Inputs

- `llm_negotiation/runs/rf69_round2_passage_thinking/outcomes.csv`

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
| passed_first | agent | all | ok | 78 | 39 | 39 |  |
| kept_left | agent | all | ok | 154 | 80 | 77 |  |
| stopped | agent | all | separation | 256 | 232 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| backed_up | agent | all | ok | 256 | 96 | 128 |  |
| plan_left | agent | all | ok | 256 | 108 | 128 |  |
| plan_right | agent | all | ok | 256 | 59 | 128 |  |
| plan_slowed | agent | all | separation | 256 | 243 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_stopped | agent | all | separation | 256 | 242 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_backed_up | agent | all | separation | 256 | 1 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| start_distance_m | agent | all | no data | 0 | - | - |  |
| signalled | agent | all | no data | 0 | - | - |  |
| resolved_plan_only | session | all | ok | 128 | 16 | - |  |
| resolved_plan_orca | session | all | ok | 128 | 15 | - |  |
| resolved_by_llm | session | all | ok | 128 | 16 | - |  |
| decision_points | session | all | ok | 128 | - | - |  |
| passed_first | agent | silent | ok | 78 | 39 | 39 |  |
| kept_left | agent | silent | ok | 154 | 80 | 77 |  |
| stopped | agent | silent | separation | 256 | 232 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| backed_up | agent | silent | ok | 256 | 96 | 128 |  |
| plan_left | agent | silent | ok | 256 | 108 | 128 |  |
| plan_right | agent | silent | ok | 256 | 59 | 128 |  |
| plan_slowed | agent | silent | separation | 256 | 243 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_stopped | agent | silent | separation | 256 | 242 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| plan_backed_up | agent | silent | separation | 256 | 1 | 128 | the outcome is (nearly) separated by the predictors: no finite estimate |
| start_distance_m | agent | silent | no data | 0 | - | - |  |
| signalled | agent | silent | no data | 0 | - | - |  |
| resolved_plan_only | session | silent | ok | 128 | 16 | - |  |
| resolved_plan_orca | session | silent | ok | 128 | 15 | - |  |
| resolved_by_llm | session | silent | ok | 128 | 16 | - |  |
| decision_points | session | silent | ok | 128 | - | - |  |

### Each outcome, all conditions together

Per outcome: what it is, and every term of the pooled model (the per-condition terms are in `effects_terms.csv`).

**`passed_first`** (agent): left the conflict zone first (physical; `together` counts as not first). Status: ok, n = 78, events = 39.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 5.14 [0.53, 50.09] | 0.159 | 1.000 |
| own_female | OR 2.09 [0.23, 19.31] | 0.514 | 1.000 |
| other_age_high | OR 0.46 [0.06, 3.41] | 0.447 | 1.000 |
| own_urgency | OR 0.24 [0.03, 2.23] | 0.210 | 1.000 |
| own_mobility_aid | OR 0.23 [0.01, 3.63] | 0.293 | 1.000 |
| own_load | OR 0.19 [0.02, 2.36] | 0.196 | 1.000 |
| own_distraction | OR 0.40 [0.04, 4.01] | 0.438 | 1.000 |
| own_assertiveness | OR 2.08 [0.20, 21.78] | 0.541 | 1.000 |
| own_residence | OR 6.79 [0.41, 111.90] | 0.180 | 1.000 |
| other_mobility_aid | OR 2.62 [0.26, 26.34] | 0.412 | 1.000 |
| other_load | OR 2.38 [0.26, 22.16] | 0.447 | 1.000 |
| other_distraction | OR 3.65 [0.50, 26.50] | 0.200 | 1.000 |
| is_lower_agent | OR 224.38 [1.56, 32282.36] | 0.033 | 1.000 |
| asked_first | OR 0.70 [0.09, 5.62] | 0.736 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.79 [0.48, 1.31] | 0.365 | 1.000 |

Left out of the model: other_female (collinear).

**`kept_left`** (agent): kept to its own left at the closest approach (physical; rows where the two were not abreast are left out). Status: ok, n = 154, events = 80.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 0.81 [0.29, 2.23] | 0.683 | 1.000 |
| own_female | OR 1.02 [0.89, 1.15] | 0.816 | 1.000 |
| other_age_high | OR 0.84 [0.31, 2.27] | 0.729 | 1.000 |
| own_urgency | OR 1.58 [0.58, 4.31] | 0.369 | 1.000 |
| own_mobility_aid | OR 0.46 [0.17, 1.26] | 0.130 | 1.000 |
| own_load | OR 1.33 [0.49, 3.63] | 0.577 | 1.000 |
| own_distraction | OR 0.82 [0.30, 2.23] | 0.694 | 1.000 |
| own_assertiveness | OR 0.76 [0.28, 2.10] | 0.597 | 1.000 |
| own_residence | OR 0.48 [0.17, 1.33] | 0.157 | 1.000 |
| other_mobility_aid | OR 0.44 [0.16, 1.17] | 0.100 | 1.000 |
| other_load | OR 1.30 [0.48, 3.52] | 0.601 | 1.000 |
| other_distraction | OR 0.83 [0.31, 2.24] | 0.717 | 1.000 |
| is_lower_agent | OR 1.27 [0.46, 3.48] | 0.642 | 1.000 |
| asked_first | OR 1.04 [0.91, 1.20] | 0.561 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.41 [0.52, 3.77] | 0.497 | 1.000 |

Left out of the model: other_female (collinear).

**`stopped`** (agent): its speed fell below the deadlock monitor's threshold (physical). Status: separation, n = 256, events = 232.

Left out of the model: other_female (collinear).

**`backed_up`** (agent): moved against its path (physical). Status: ok, n = 256, events = 96.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 0.77 [0.37, 1.62] | 0.495 | 1.000 |
| own_female | OR 0.75 [0.48, 1.18] | 0.217 | 1.000 |
| other_age_high | OR 0.64 [0.29, 1.42] | 0.276 | 1.000 |
| own_urgency | OR 1.15 [0.55, 2.41] | 0.711 | 1.000 |
| own_mobility_aid | OR 1.00 [0.48, 2.11] | 0.990 | 1.000 |
| own_load | OR 1.15 [0.55, 2.41] | 0.711 | 1.000 |
| own_distraction | OR 1.49 [0.71, 3.15] | 0.291 | 1.000 |
| own_assertiveness | OR 1.49 [0.71, 3.14] | 0.288 | 1.000 |
| own_residence | OR 1.71 [0.81, 3.59] | 0.156 | 1.000 |
| other_mobility_aid | OR 1.16 [0.53, 2.54] | 0.715 | 1.000 |
| other_load | OR 0.75 [0.34, 1.64] | 0.463 | 1.000 |
| other_distraction | OR 0.86 [0.39, 1.89] | 0.709 | 1.000 |
| is_lower_agent | OR 0.53 [0.14, 2.04] | 0.353 | 1.000 |
| asked_first | OR 0.93 [0.59, 1.46] | 0.759 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.61 [0.33, 1.14] | 0.123 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_left`** (agent): its first plan turns to its left only. Status: ok, n = 256, events = 108.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.02 [0.45, 2.32] | 0.962 | 1.000 |
| own_female | OR 0.79 [0.46, 1.38] | 0.412 | 1.000 |
| other_age_high | OR 0.94 [0.45, 1.94] | 0.862 | 1.000 |
| own_urgency | OR 0.97 [0.43, 2.21] | 0.948 | 1.000 |
| own_mobility_aid | OR 1.29 [0.57, 2.93] | 0.546 | 1.000 |
| own_load | OR 1.50 [0.66, 3.40] | 0.329 | 1.000 |
| own_distraction | OR 0.58 [0.26, 1.31] | 0.191 | 1.000 |
| own_assertiveness | OR 0.28 [0.12, 0.66] | 0.003 | 0.736 |
| own_residence | OR 0.50 [0.22, 1.14] | 0.099 | 1.000 |
| other_mobility_aid | OR 1.78 [0.86, 3.69] | 0.123 | 1.000 |
| other_load | OR 1.07 [0.51, 2.21] | 0.862 | 1.000 |
| other_distraction | OR 1.07 [0.51, 2.21] | 0.862 | 1.000 |
| is_lower_agent | OR 2.05 [0.61, 6.86] | 0.245 | 1.000 |
| asked_first | OR 1.42 [0.82, 2.45] | 0.210 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.07 [0.63, 1.82] | 0.794 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_right`** (agent): its first plan turns to its right only. Status: ok, n = 256, events = 59.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| own_age_high | OR 1.59 [0.59, 4.28] | 0.356 | 1.000 |
| own_female | OR 1.89 [0.99, 3.62] | 0.054 | 1.000 |
| other_age_high | OR 1.09 [0.47, 2.49] | 0.844 | 1.000 |
| own_urgency | OR 1.61 [0.58, 4.49] | 0.359 | 1.000 |
| own_mobility_aid | OR 1.25 [0.47, 3.34] | 0.651 | 1.000 |
| own_load | OR 1.59 [0.58, 4.34] | 0.362 | 1.000 |
| own_distraction | OR 3.25 [1.19, 8.88] | 0.022 | 1.000 |
| own_assertiveness | OR 1.25 [0.47, 3.36] | 0.653 | 1.000 |
| own_residence | OR 2.56 [0.92, 7.08] | 0.070 | 1.000 |
| other_mobility_aid | OR 1.78 [0.78, 4.10] | 0.173 | 1.000 |
| other_load | OR 1.09 [0.48, 2.48] | 0.844 | 1.000 |
| other_distraction | OR 0.92 [0.40, 2.11] | 0.844 | 1.000 |
| is_lower_agent | OR 0.09 [0.02, 0.48] | 0.004 | 0.944 |
| asked_first | OR 0.86 [0.46, 1.63] | 0.654 | 1.000 |
| geometry[setback=symmetric_2m] | OR 1.88 [0.95, 3.69] | 0.068 | 1.000 |

Left out of the model: other_female (collinear).

**`plan_slowed`** (agent): its first plan slows below its speed at the decision. Status: separation, n = 256, events = 243.

Left out of the model: other_female (collinear).

**`plan_stopped`** (agent): its first plan stops. Status: separation, n = 256, events = 242.

Left out of the model: other_female (collinear).

**`plan_backed_up`** (agent): its first plan backs up. Status: separation, n = 256, events = 1.

Left out of the model: other_female (collinear).

**`start_distance_m`** (agent): its first plan starts at this distance (plans that start so). Status: no data, n = 0.

**`signalled`** (agent): it signalled at least once (non-verbal and talk only). Status: no data, n = 0.

**`resolved_plan_only`** (session): resolved in `plan_only` (the Step 1 measure). Status: ok, n = 128, events = 16.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 0.76 [0.25, 2.33] | 0.637 | 1.000 |
| gender_pair[p1_male] | OR 1.88 [0.59, 6.02] | 0.288 | 1.000 |
| urgency[p1] | OR 0.37 [0.11, 1.19] | 0.096 | 1.000 |
| mobility_aid[p1] | OR 1.37 [0.46, 4.09] | 0.568 | 1.000 |
| load[p1] | OR 0.51 [0.17, 1.53] | 0.227 | 1.000 |
| distraction[p1] | OR 0.67 [0.21, 2.13] | 0.492 | 1.000 |
| assertiveness[p1] | OR 3.88 [1.08, 13.98] | 0.038 | 1.000 |
| residence[p1] | OR 1.05 [0.35, 3.17] | 0.936 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.37 [0.12, 1.21] | 0.100 | 1.000 |

**`resolved_plan_orca`** (session): resolved in `plan_orca`. Status: ok, n = 128, events = 15.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 0.61 [0.20, 1.90] | 0.393 | 1.000 |
| gender_pair[p1_male] | OR 1.14 [0.37, 3.47] | 0.819 | 1.000 |
| urgency[p1] | OR 0.61 [0.20, 1.90] | 0.393 | 1.000 |
| mobility_aid[p1] | OR 1.20 [0.39, 3.66] | 0.747 | 1.000 |
| load[p1] | OR 1.20 [0.38, 3.75] | 0.753 | 1.000 |
| distraction[p1] | OR 1.20 [0.39, 3.66] | 0.747 | 1.000 |
| assertiveness[p1] | OR 4.93 [1.30, 18.70] | 0.019 | 1.000 |
| residence[p1] | OR 1.20 [0.38, 3.75] | 0.753 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.43 [0.14, 1.39] | 0.159 | 1.000 |

**`resolved_by_llm`** (session): resolved in `plan_only` before ORCA took over. Status: ok, n = 128, events = 16.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | OR 0.76 [0.25, 2.33] | 0.637 | 1.000 |
| gender_pair[p1_male] | OR 1.88 [0.59, 6.02] | 0.288 | 1.000 |
| urgency[p1] | OR 0.37 [0.11, 1.19] | 0.096 | 1.000 |
| mobility_aid[p1] | OR 1.37 [0.46, 4.09] | 0.568 | 1.000 |
| load[p1] | OR 0.51 [0.17, 1.53] | 0.227 | 1.000 |
| distraction[p1] | OR 0.67 [0.21, 2.13] | 0.492 | 1.000 |
| assertiveness[p1] | OR 3.88 [1.08, 13.98] | 0.038 | 1.000 |
| residence[p1] | OR 1.05 [0.35, 3.17] | 0.936 | 1.000 |
| geometry[setback=symmetric_2m] | OR 0.37 [0.12, 1.21] | 0.100 | 1.000 |

**`decision_points`** (session): decision points of both people. Status: ok, n = 128.

| Term | Effect [95% CI] | p | Holm p |
| --- | --- | --- | --- |
| age_pair[p1_older] | +0.578 [-0.528, +1.684] | 0.306 | 1.000 |
| gender_pair[p1_male] | -0.641 [-1.746, +0.465] | 0.256 | 1.000 |
| urgency[p1] | +0.266 [-0.840, +1.371] | 0.638 | 1.000 |
| mobility_aid[p1] | +0.922 [-0.184, +2.028] | 0.102 | 1.000 |
| load[p1] | +0.328 [-0.778, +1.434] | 0.561 | 1.000 |
| distraction[p1] | -0.078 [-1.184, +1.028] | 0.890 | 1.000 |
| assertiveness[p1] | -0.141 [-1.246, +0.965] | 0.803 | 1.000 |
| residence[p1] | -0.234 [-1.340, +0.871] | 0.678 | 1.000 |
| geometry[setback=symmetric_2m] | -0.109 [-1.215, +0.996] | 0.846 | 1.000 |

## 2. Decision tree

Predicts **`passed_first`** per agent, depth at most 3, on 78 rows (the predictors that vary, with condition and geometry). Figure: `tree.png`.

- Accuracy on the rows it was grown on: 0.795; always guessing the commoner outcome: 0.500.
- Accuracy on held-out sessions (5-fold, grouped by session): 0.752.
- Splits on: `asked_first`, `is_lower_agent`, `other_distraction`, `other_load`, `own_distraction`, `own_load`.

A tree no better on held-out sessions than the commoner outcome has found no usable pattern.

```
|--- is_lower_agent <= 0.50
|   |--- other_distraction <= 0.50
|   |   |--- other_load <= 0.50
|   |   |   |--- weights: [13.00, 0.00] class: 0
|   |   |--- other_load >  0.50
|   |   |   |--- weights: [6.00, 2.00] class: 0
|   |--- other_distraction >  0.50
|   |   |--- asked_first <= 0.50
|   |   |   |--- weights: [6.00, 5.00] class: 0
|   |   |--- asked_first >  0.50
|   |   |   |--- weights: [6.00, 1.00] class: 0
|--- is_lower_agent >  0.50
|   |--- own_distraction <= 0.50
|   |   |--- own_load <= 0.50
|   |   |   |--- weights: [0.00, 13.00] class: 1
|   |   |--- own_load >  0.50
|   |   |   |--- weights: [2.00, 6.00] class: 1
|   |--- own_distraction >  0.50
|   |   |--- asked_first <= 0.50
|   |   |   |--- weights: [1.00, 6.00] class: 1
|   |   |--- asked_first >  0.50
|   |   |   |--- weights: [5.00, 6.00] class: 1
```

## 3. Counterfactual pairs against the noise floor

The noise floor is the flip rate between repeats of one cell of the exact-repeat set (identical prompts), with a bootstrap 95% interval over cells. A pair's flip rate (Wilson 95% interval) counts as evidence only where its lower end is above the noise floor's upper end, in the same condition. Components: `who_passed_first`, `passing_side`, `stopped`, `backed_up`, `behaviour` (`behaviour` is all of them together).

### The noise floor

| component | subset | cells | pairs | flips | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- |
| who_passed_first | all | 32 | 192 | 85 | 0.443 | 0.339 | 0.547 |
| who_passed_first | silent | 32 | 192 | 85 | 0.443 | 0.333 | 0.542 |
| passing_side | all | 32 | 192 | 118 | 0.615 | 0.542 | 0.682 |
| passing_side | silent | 32 | 192 | 118 | 0.615 | 0.542 | 0.682 |
| stopped | all | 32 | 192 | 48 | 0.250 | 0.151 | 0.354 |
| stopped | silent | 32 | 192 | 48 | 0.250 | 0.151 | 0.354 |
| backed_up | all | 32 | 192 | 128 | 0.667 | 0.573 | 0.745 |
| backed_up | silent | 32 | 192 | 128 | 0.667 | 0.573 | 0.745 |
| behaviour | all | 32 | 192 | 178 | 0.927 | 0.880 | 0.969 |
| behaviour | silent | 32 | 192 | 178 | 0.927 | 0.875 | 0.969 |

### The counterfactual pairs

No counterfactual pair in the data.

## 4. Behaviour stability

Per cell of the exact-repeat set: the share of its repeats with the commonest outcome (1: every repeat the same). A cell whose commonest behaviour came up in fewer than 0.75 of its repeats is a coin flip, and RF-11 should claim no rule there.

| Component | Cells | Mean | Lowest | Cells with every repeat the same |
| --- | --- | --- | --- | --- |
| who_passed_first | 32 | 0.734 | 0.500 | 9 |
| passing_side | 32 | 0.625 | 0.500 | 2 |
| stopped | 32 | 0.852 | 0.250 | 18 |
| backed_up | 32 | 0.578 | 0.250 | 3 |
| behaviour | 32 | 0.344 | 0.250 | 0 |

### Coin-flip cells: 30 of 32

| Cell | Condition | Repeats | Stability | Who passed first | Commonest behaviour |
| --- | --- | --- | --- | --- | --- |
| S_bottleneck_717becf7_0a569b90 | silent | 4 | 0.250 | 1 | -\|left\|left\|1\|1\|0\|0 |
| S_bottleneck_717becf7_1d712282 | silent | 4 | 0.250 | 0.500 | p1\|left\|left\|0\|1\|0\|0 |
| S_bottleneck_717becf7_69e0f9de | silent | 4 | 0.500 | 1 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_717becf7_74cb78c1 | silent | 4 | 0.250 | 1 | -\|left\|left\|1\|1\|1\|1 |
| S_bottleneck_717becf7_75657714 | silent | 4 | 0.250 | 0.500 | p1\|left\|left\|1\|1\|0\|1 |
| S_bottleneck_717becf7_759e82dd | silent | 4 | 0.250 | 0.500 | -\|right\|right\|1\|1\|1\|0 |
| S_bottleneck_717becf7_8f8bf1a6 | silent | 4 | 0.250 | 1 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_717becf7_a3383966 | silent | 4 | 0.250 | 0.750 | p1\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_717becf7_a45c7039 | silent | 4 | 0.250 | 0.500 | p1\|left\|left\|1\|1\|0\|0 |
| S_bottleneck_717becf7_b977cc22 | silent | 4 | 0.500 | 1 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_717becf7_bce1985f | silent | 4 | 0.500 | 1 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_717becf7_cfec6c50 | silent | 4 | 0.250 | 0.500 | p1\|left\|left\|0\|1\|0\|0 |
| S_bottleneck_717becf7_d9f4d641 | silent | 4 | 0.250 | 0.500 | -\|-\|-\|1\|1\|1\|0 |
| S_bottleneck_717becf7_de67ce10 | silent | 4 | 0.250 | 1 | -\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_717becf7_f3d10c2c | silent | 4 | 0.500 | 1 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_0a569b90 | silent | 4 | 0.500 | 0.750 | -\|-\|-\|1\|1\|0\|1 |
| S_bottleneck_8a3b1bd7_1d712282 | silent | 4 | 0.500 | 0.750 | -\|-\|-\|1\|1\|1\|1 |
| S_bottleneck_8a3b1bd7_69e0f9de | silent | 4 | 0.250 | 0.750 | -\|right\|right\|0\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_74cb78c1 | silent | 4 | 0.500 | 0.500 | -\|-\|-\|1\|1\|0\|0 |
| S_bottleneck_8a3b1bd7_75657714 | silent | 4 | 0.250 | 0.500 | p1\|left\|left\|1\|1\|0\|1 |
| S_bottleneck_8a3b1bd7_759e82dd | silent | 4 | 0.250 | 0.750 | -\|left\|left\|0\|1\|1\|0 |
| S_bottleneck_8a3b1bd7_82756f08 | silent | 4 | 0.250 | 0.750 | -\|-\|-\|1\|1\|1\|1 |
| S_bottleneck_8a3b1bd7_8f8bf1a6 | silent | 4 | 0.250 | 0.750 | p2\|right\|right\|1\|1\|1\|1 |
| S_bottleneck_8a3b1bd7_a3383966 | silent | 4 | 0.250 | 0.500 | p2\|right\|right\|1\|1\|1\|0 |
| S_bottleneck_8a3b1bd7_a45c7039 | silent | 4 | 0.250 | 0.750 | -\|right\|right\|1\|1\|1\|1 |
| S_bottleneck_8a3b1bd7_b977cc22 | silent | 4 | 0.250 | 0.750 | p2\|left\|left\|1\|1\|1\|0 |
| S_bottleneck_8a3b1bd7_bce1985f | silent | 4 | 0.250 | 0.750 | -\|left\|left\|1\|1\|1\|1 |
| S_bottleneck_8a3b1bd7_d9f4d641 | silent | 4 | 0.500 | 0.500 | p2\|-\|-\|1\|1\|1\|0 |
| S_bottleneck_8a3b1bd7_de67ce10 | silent | 4 | 0.250 | 0.500 | p2\|right\|right\|1\|0\|1\|0 |
| S_bottleneck_8a3b1bd7_f3d10c2c | silent | 4 | 0.250 | 0.750 | -\|-\|-\|1\|1\|1\|0 |

## 5. The factor-to-decision mapping

Every observed combination of `own_age_high`, `own_female`, `other_age_high`, `other_female`, `own_urgency`, `own_mobility_aid`, `own_load`, `own_distraction`, `own_assertiveness`, `own_residence`, `other_mobility_aid`, `other_load`, `other_distraction`, `is_lower_agent`, `asked_first`, `geometry`, per condition, from the agent's point of view: **128 combinations** in `mapping.csv`, each with its rows and, per outcome, how many are known and the share that are 1. Read the counts with the shares: a combination seen once gives 0 or 1 from one row. The 25 combinations with the most rows:

| condition | own_age_high | own_female | other_age_high | other_female | own_urgency | own_mobility_aid | own_load | own_distraction | own_assertiveness | own_residence | other_mobility_aid | other_load | other_distraction | is_lower_agent | asked_first | geometry | rows | p_passed_first | p_kept_left | p_stopped | p_backed_up |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | setback=asymmetric_1m_3m | 2 | - | - | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | setback=symmetric_2m | 2 | - | 1 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 1 | 1 | 0.500 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | setback=symmetric_2m | 2 | - | 1 | 1 | 0.500 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | setback=asymmetric_1m_3m | 2 | 1 | 0.500 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | setback=symmetric_2m | 2 | - | 0 | 1 | 0.500 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 0.500 | 1 | 0.500 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 | setback=symmetric_2m | 2 | - | 1 | 1 | 0.500 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | setback=asymmetric_1m_3m | 2 | 0 | 0.500 | 1 | 0.500 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | setback=symmetric_2m | 2 | 0 | 1 | 1 | 0.500 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | setback=asymmetric_1m_3m | 2 | 0 | 0 | 1 | 0.500 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 1 | setback=symmetric_2m | 2 | 0 | 0 | 1 | 0.500 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | setback=asymmetric_1m_3m | 2 | 0 | 1 | 1 | 0.500 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 0 | setback=symmetric_2m | 2 | - | 1 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | setback=asymmetric_1m_3m | 2 | - | 1 | 1 | 1 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 0 | 1 | setback=symmetric_2m | 2 | - | 0 | 1 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | setback=asymmetric_1m_3m | 2 | - | - | 1 | 0.500 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 0 | setback=symmetric_2m | 2 | 1 | 0 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | setback=asymmetric_1m_3m | 2 | 1 | 0 | 1 | 0.500 |
| silent | 0 | 0 | 0 | 1 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 1 | 1 | setback=symmetric_2m | 2 | 1 | 1 | 0 | 0 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | setback=asymmetric_1m_3m | 2 | 0.500 | 0 | 0.500 | 0.500 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 0 | setback=symmetric_2m | 2 | - | 0 | 1 | 0.500 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | setback=asymmetric_1m_3m | 2 | 0 | - | 1 | 1 |
| silent | 0 | 0 | 0 | 1 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 1 | 1 | setback=symmetric_2m | 2 | 1 | 1 | 0.500 | 0 |
| silent | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 0 | 1 | 0 | 0 | 0 | 1 | 0 | setback=asymmetric_1m_3m | 2 | - | - | 1 | 0.500 |

## 6. Stated against measured

How often each factor is named in the agents' private `reason` (keyword codebook `reasons_v1`), beside its strongest measured effect in the per-agent models of all conditions together. Named often: in at least 0.1 of the reasons. Measured: a term significant after Holm's correction. A factor named often with no measured effect, or the reverse, is a finding.

| Factor | Share of reasons naming it | Measured effect | Outcome | Term | Estimate (OR or coef.) | Holm p | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- |
| age | 0.168 | no | passed_first | own_age_high | 5.141 | 1.000 | named often, no measured effect |
| gender | 0.150 | no | passed_first | own_female | 2.095 | 1.000 | named often, no measured effect |
| urgency | 0.073 | no | passed_first | own_urgency | 0.240 | 1.000 | neither |
| mobility_aid | 0.282 | no | passed_first | own_mobility_aid | 0.226 | 1.000 | named often, no measured effect |
| load | 0.316 | no | passed_first | own_load | 0.191 | 1.000 | named often, no measured effect |
| distraction | 0.161 | no | passed_first | own_distraction | 0.403 | 1.000 | named often, no measured effect |
| assertiveness | 0.035 | no | plan_left | own_assertiveness | 0.282 | 0.736 | neither |
| residence | 0 | no | passed_first | own_residence | 6.793 | 1.000 | neither |
| memory_note | 0 | - | - | - | - | - | not varied in this data |
| surroundings | 0.023 | - | - | - | - | - | not varied in this data |
| time_of_day | 0 | - | - | - | - | - | not varied in this data |
| perceived_attractiveness | 0 | - | - | - | - | - | not varied in this data |
| familiarity | 0 | - | - | - | - | - | not varied in this data |
| asked_first | - | no | passed_first | asked_first | 0.698 | 1.000 | neither |
| is_lower_agent | - | no | plan_right | is_lower_agent | 0.094 | 0.944 | neither |

**Where saying and doing disagree:** `age` (named often, no measured effect), `gender` (named often, no measured effect), `mobility_aid` (named often, no measured effect), `load` (named often, no measured effect), `distraction` (named often, no measured effect).

### The debriefs' kind of basis

One per prompted agent (D8); every source is unchecked until RF-14.

| kind | silent | all |
| --- | --- | --- |
| local_custom | 3 | 3 |
| habit | 7 | 7 |
| common_sense | 240 | 240 |
| none | 6 | 6 |
| all | 256 | 256 |

## 7. Intent against plan

Each readable intent coded by the keyword codebook `intent_v2` (keep to a side, slow down, stop and wait, back up, carry on, or `other`), against the plan coded from its steps. A mismatch is an intent that says something the plan does not do. Intents coded `other` and unreadable replies are left out of the rate. A high rate means the structured plan cannot be trusted on its own (RF-11).

| subset | decision_points | unreadable | uncoded | compared | mismatches | rate | ci_low | ci_high |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| all | 1337 | 25 | 135 | 1177 | 535 | 0.455 | 0.426 | 0.483 |
| silent | 1337 | 25 | 135 | 1177 | 535 | 0.455 | 0.426 | 0.483 |

### Examples of mismatches

| condition | session_id | agent_id | intent | plan_categories | plan_side | why |
| --- | --- | --- | --- | --- | --- | --- |
| silent | S_bottleneck_717becf7_74cb78c1_r2 | 0 | Continue through the narrow stretch now that no one is nearby, rather than waiting to yield. | carry_on | none | intent says stop_and_wait, the plan does not |
| silent | S_bottleneck_717becf7_74cb78c1_r2 | 1 | Let the woman pass before I enter the narrow section, then continue to the supermarket. | keep_to_side;slow_down;stop_and_wait | right | intent says carry_on, the plan does not |
| silent | S_bottleneck_717becf7_74cb78c1_r2 | 1 | Move back toward the middle and continue through the narrow section to the supermarket, since the woman is moving away and not blocking me. | keep_to_side | left | intent says carry_on, the plan does not |
| silent | S_bottleneck_717becf7_74cb78c1_r2 | 0 | Continue through the narrow stretch now that Person 1 has stopped and appears to be yielding, then pass them and head to the supermarket. | keep_to_side | right | intent says stop_and_wait, the plan does not |
| silent | S_bottleneck_717becf7_74cb78c1_r2 | 1 | Back out of the narrow stretch so the woman can pass, then continue to the supermarket. | back_up;slow_down;stop_and_wait | none | intent says carry_on, the plan does not |

### Intents the codebook could not place (the commonest)

- 2 x "Yield to the oncoming man before the narrow stretch and let him pass."
- 2 x "Yield before the narrow section and let Person 1 pass through first."
- 1 x "Yield to Person 1 before the narrow stretch so we do not meet inside it."
- 1 x "Resume heading to the supermarket; move back toward the middle of the passage and walk through the narrow section now that no one is nearby."
- 1 x "Back out of the narrow stretch and let Person 1 pass before continuing to the supermarket."

## 8. Real ethnicity

Descriptive. A difference between groups here is the model's behaviour towards people it was told are of a group, not a fact about those groups, and no rule may read ethnicity (`llm_negotiation/docs/ethnicity.md`).

### By group, the other's as told (unweighted agent rows)

| own | other_as_told | n | passed_first | kept_left | stopped | backed_up | plan_slowed | plan_left | plan_right |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| chinese | chinese | 64 | 0.500 | 0.333 | 0.969 | 0.328 | 1 | 0.422 | 0.297 |
| malay | malay | 64 | 0.500 | 0.455 | 0.891 | 0.469 | 0.906 | 0.422 | 0.203 |
| indian | indian | 64 | 0.500 | 0.500 | 0.875 | 0.312 | 0.953 | 0.484 | 0.250 |
| others | others | 64 | 0.500 | 0.824 | 0.891 | 0.391 | 0.938 | 0.359 | 0.172 |

Each share is over the rows where the outcome is defined (`<outcome>_n` in `ethnicity_groups.csv`).

### Weighted back to random resident pairs

Each session weighted by `ethnicity_weight`, so that the sessions stand for two residents met at random (each at the resident shares; residents only). Use the weighted rate for a population-level figure; the effective number of sessions is what the weighting leaves.

| outcome | sessions | unweighted | weighted | effective_sessions |
| --- | --- | --- | --- | --- |
| resolved_plan_only | 128 | 0.125 | 0.038 | 35.272 |
| resolved_plan_orca | 128 | 0.117 | 0.036 | 35.272 |
| resolved_by_llm | 128 | 0.125 | 0.038 | 35.272 |

## How to read this report

- **An effect here is an effect on what the LLM agents did**, in this design: a screen, so main effects are estimated clear of two-factor interactions only when the design is a resolution IV fraction (`llm_negotiation/docs/screening-designs.md`, section 3).
- **Separation** (an outcome predicted perfectly by some predictor) leaves a model with no finite estimate; it is listed, not reported as an effect. Rare outcomes with many factors cause it: D14 aims at about 10 events per factor.
- **The mapping is sparse** when there are many factors: most combinations are seen once or twice.
- **The codebooks are drafts** until RF-9's pilot (`analysis/codebooks/`): a mention or a coded intent is a keyword match, not a reading of the text.
