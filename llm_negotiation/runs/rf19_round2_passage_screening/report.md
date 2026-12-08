# Resolution: rf19_round2_passage_screening

Status completed: 128 of 128 session(s) have a record.

## Physical resolution, per encounter type and condition

Resolved as the scenario defines it (the passing scenarios: both left the conflict zone with no collision, no near miss and no deadlock, within the time limit), in each mode's replay. `by LLM` is the Step 1 answer: resolved in `plan_only` and not handed to ORCA. `plain ORCA` is the case's own run with no plan, on the same seed; the cases were chosen as severe conflicts, so plain ORCA often passes within the near-miss distance.

| Encounter type | Scenario | Condition | Sessions | With an encounter | plan_only | plan_orca | by LLM | plain ORCA | Not resolved by LLM | Mean decision points | Mean calls | Cap reached |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| single_file_segment | passing | silent | 128 | 128 | 0% | 0% | 0% | 0% | 128 | 2.164 | 4.398 | 0 |

## How encounters ended

- collision: 128

## Debriefs

- common_sense: 169
- habit: 1
- local_custom: 1
- none: 6

## Tokens and cost

Preview (worst case) USD 19.8355968; actual USD 0.085927362 (aborted sessions USD 0.0); cap USD 0.5. At most 0.0953 of a session's preview was used.

## Failure modes

- outcome_completed: 128
- retried_decision_points: 109
- unreadable_decision_point:not_json: 3
- unreadable_decision_point:sidestep_standing_still: 26
- unreadable_decision_point:unknown_start: 9
- unreadable_decision_point:unknown_until: 1
- unreadable_decision_point:until_at_distance_beyond_current: 43
- unreadable_decision_point:until_at_distance_not_positive: 1
