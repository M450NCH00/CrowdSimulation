# Resolution: rf71_round2_passage_standoff_one_at_a_time

Status completed: 128 of 128 session(s) have a record.

## Physical resolution, per encounter type and condition

Resolved as the scenario defines it (the passing scenarios: both left the conflict zone with no collision, no near miss and no deadlock, within the time limit), in each mode's replay. `by LLM` is the Step 1 answer: resolved in `plan_only` and not handed to ORCA. `plain ORCA` is the case's own run with no plan, on the same seed; the cases were chosen as severe conflicts, so plain ORCA often passes within the near-miss distance.

| Encounter type | Scenario | Condition | Sessions | With an encounter | plan_only | plan_orca | by LLM | plain ORCA | Not resolved by LLM | Mean decision points | Mean calls | Cap reached |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| single_file_segment | passing | silent | 128 | 128 | 18% | 28% | 18% | 0% | 60 | 7.562 | 10.82 | 0 |

## How encounters ended

- collision: 54
- passed: 68
- deadlock: 6

## Debriefs

- common_sense: 226
- habit: 12
- local_custom: 4
- none: 12

## Tokens and cost

Preview (worst case) USD 19.6678656; actual USD 0.223839432 (aborted sessions USD 0.0); cap USD 0.5. At most 0.1151 of a session's preview was used.

## Failure modes

- outcome_completed: 128
- retried_decision_points: 159
- unreadable_debrief:api_error: 2
- unreadable_decision_point:api_error: 2
- unreadable_decision_point:not_json: 2
- unreadable_decision_point:sidestep_standing_still: 7
- unreadable_decision_point:start_at_distance_with_nobody_in_view: 2
- unreadable_decision_point:unknown_start: 27
- unreadable_decision_point:unknown_until: 5
- unreadable_decision_point:until_at_distance_beyond_current: 9
- unreadable_decision_point:until_at_distance_not_positive: 1
- unreadable_decision_point:until_at_distance_with_nobody_in_view: 47
- unreadable_decision_point:until_seconds_not_positive: 1
