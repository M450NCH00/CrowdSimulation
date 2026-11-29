# Resolution: rf57_round1_head_on_trait_words

Status completed: 272 of 272 session(s) have a record.

## Physical resolution, per encounter type and condition

Resolved as the scenario defines it (the passing scenarios: both left the conflict zone with no collision, no near miss and no deadlock, within the time limit), in each mode's replay. `by LLM` is the Step 1 answer: resolved in `plan_only` and not handed to ORCA. `plain ORCA` is the case's own run with no plan, on the same seed; the cases were chosen as severe conflicts, so plain ORCA often passes within the near-miss distance.

| Encounter type | Scenario | Condition | Sessions | With an encounter | plan_only | plan_orca | by LLM | plain ORCA | Not resolved by LLM | Mean decision points | Mean calls | Cap reached |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| head_on | passing | silent | 272 | 272 | 89% | 86% | 89% | 0% | 26 | 5.011 | 7.235 | 0 |

## How encounters ended

- passed: 246
- collision: 26

## Debriefs

- common_sense: 496
- habit: 25
- local_custom: 7
- none: 16

## Tokens and cost

Preview (worst case) USD 41.6022912; actual USD 0.320848437 (aborted sessions USD 0.0); cap USD 0.6. At most 0.1035 of a session's preview was used.

## Failure modes

- outcome_completed: 272
- retried_decision_points: 61
- unreadable_decision_point:not_json: 2
- unreadable_decision_point:unknown_start: 28
- unreadable_decision_point:unknown_until: 14
- unreadable_decision_point:until_at_distance_beyond_current: 1
