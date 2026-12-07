# Resolution: rf62_round1_head_on_thinking

Status completed: 272 of 272 session(s) have a record.

## Physical resolution, per encounter type and condition

Resolved as the scenario defines it (the passing scenarios: both left the conflict zone with no collision, no near miss and no deadlock, within the time limit), in each mode's replay. `by LLM` is the Step 1 answer: resolved in `plan_only` and not handed to ORCA. `plain ORCA` is the case's own run with no plan, on the same seed; the cases were chosen as severe conflicts, so plain ORCA often passes within the near-miss distance.

| Encounter type | Scenario | Condition | Sessions | With an encounter | plan_only | plan_orca | by LLM | plain ORCA | Not resolved by LLM | Mean decision points | Mean calls | Cap reached |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| head_on | passing | silent | 272 | 272 | 75% | 72% | 75% | 0% | 27 | 5.371 | 7.504 | 0 |

## How encounters ended

- passed: 245
- collision: 27

## Debriefs

- common_sense: 439
- habit: 28
- local_custom: 65
- none: 12

## Tokens and cost

Preview (worst case) USD 1225.3571712; actual USD 3.051394764 (aborted sessions USD 0.0); cap USD 3.5. At most 0.0448 of a session's preview was used.

## Failure modes

- outcome_completed: 272
- retried_decision_points: 35
- unreadable_decision_point:missing_until: 1
- unreadable_decision_point:not_json: 18
- unreadable_decision_point:unknown_until: 1
