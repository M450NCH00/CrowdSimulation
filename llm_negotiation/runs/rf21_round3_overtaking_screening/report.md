# Resolution: rf21_round3_overtaking_screening

Status completed: 192 of 192 session(s) have a record.

## Physical resolution, per encounter type and condition

Resolved as the scenario defines it (the passing scenarios: both left the conflict zone with no collision, no near miss and no deadlock, within the time limit), in each mode's replay. `by LLM` is the Step 1 answer: resolved in `plan_only` and not handed to ORCA. `plain ORCA` is the case's own run with no plan, on the same seed; the cases were chosen as severe conflicts, so plain ORCA often passes within the near-miss distance.

| Encounter type | Scenario | Condition | Sessions | With an encounter | plan_only | plan_orca | by LLM | plain ORCA | Not resolved by LLM | Mean decision points | Mean calls | Cap reached |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| overtaking | overtaking | non_verbal | 64 | 64 | 11% | 11% | 11% | 0% | 33 | 4.484 | 6.594 | 0 |
| overtaking | overtaking | silent | 64 | 64 | 6% | 6% | 6% | 0% | 39 | 4.391 | 6.516 | 0 |
| overtaking | overtaking | talk | 64 | 64 | 33% | 33% | 33% | 0% | 28 | 4.719 | 6.922 | 0 |

## How encounters ended

- passed: 89
- collision: 97
- no_conflict: 3
- orca_took_over: 3

## Debriefs

- common_sense: 270
- habit: 40
- local_custom: 8
- none: 25

## Tokens and cost

Preview (worst case) USD 33.3243648; actual USD 0.197583126 (aborted sessions USD 0.0); cap USD 0.5. At most 0.1173 of a session's preview was used.

## Failure modes

- outcome_completed: 192
- retried_decision_points: 69
- unreadable_decision_point:missing_until: 1
- unreadable_decision_point:not_json: 4
- unreadable_decision_point:start_at_distance_with_nobody_in_view: 3
- unreadable_decision_point:unknown_start: 10
- unreadable_decision_point:unknown_until: 11
- unreadable_decision_point:until_at_distance_beyond_current: 14
- unreadable_decision_point:until_at_distance_not_positive: 1
- unreadable_decision_point:until_at_distance_with_nobody_in_view: 8
