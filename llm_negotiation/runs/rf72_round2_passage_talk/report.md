# Resolution: rf72_round2_passage_talk

Status completed: 128 of 128 session(s) have a record.

## Physical resolution, per encounter type and condition

Resolved as the scenario defines it (the passing scenarios: both left the conflict zone with no collision, no near miss and no deadlock, within the time limit), in each mode's replay. `by LLM` is the Step 1 answer: resolved in `plan_only` and not handed to ORCA. `plain ORCA` is the case's own run with no plan, on the same seed; the cases were chosen as severe conflicts, so plain ORCA often passes within the near-miss distance.

| Encounter type | Scenario | Condition | Sessions | With an encounter | plan_only | plan_orca | by LLM | plain ORCA | Not resolved by LLM | Mean decision points | Mean calls | Cap reached |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| single_file_segment | passing | talk | 128 | 128 | 23% | 28% | 23% | 0% | 61 | 10.227 | 14.602 | 0 |

## How encounters ended

- passed: 67
- collision: 44
- deadlock: 15
- orca_took_over: 2

## Debriefs

- common_sense: 236
- habit: 10
- local_custom: 5
- none: 5

## Tokens and cost

Preview (worst case) USD 26.7941376; actual USD 0.341387196 (aborted sessions USD 0.0); cap USD 0.6. At most 0.1468 of a session's preview was used.

## Failure modes

- outcome_completed: 128
- retried_decision_points: 304
- unreadable_decision_point:not_json: 1
- unreadable_decision_point:sidestep_standing_still: 22
- unreadable_decision_point:start_at_distance_with_nobody_in_view: 4
- unreadable_decision_point:unknown_start: 25
- unreadable_decision_point:unknown_until: 8
- unreadable_decision_point:until_at_distance_beyond_current: 5
- unreadable_decision_point:until_at_distance_not_positive: 4
- unreadable_decision_point:until_at_distance_with_nobody_in_view: 125
