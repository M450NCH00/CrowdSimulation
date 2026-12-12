# rf70_round2_passage_standoff against rf68_round2_passage_from_ends, condition silent

Sessions completed in both: 128 (only in the first: 0, only in the second: 0); of them, the design's: 32.

## Resolved in `plan_only` (the design's sessions; 95% Wilson intervals)

| Group | rf68_round2_passage_from_ends | rf70_round2_passage_standoff |
| --- | --- | --- |
| all | 7 / 32: 0.22 (0.11 to 0.39) | 7 / 32: 0.22 (0.11 to 0.39) |
| setback=asymmetric_1m_3m | 4 / 16: 0.25 (0.10 to 0.49) | 5 / 16: 0.31 (0.14 to 0.56) |
| setback=symmetric_2m | 3 / 16: 0.19 (0.07 to 0.43) | 2 / 16: 0.12 (0.04 to 0.36) |

## The same sessions, paired

| | resolved in the second | not resolved in the second |
| --- | --- | --- |
| resolved in the first | 3 | 4 |
| not resolved in the first | 4 | 21 |

McNemar's exact test (two-sided) on the 8 sessions that changed: p = 1.0000.

## How they stepped, when level (`analysis.lateral`)

| Run | `plan_only` outcome | Both to their own same side | Towards the same wall | One or both not aside |
| --- | --- | --- | --- | --- |
| rf68_round2_passage_from_ends | collision | 6 | 1 | 2 |
| rf68_round2_passage_from_ends | near_miss | 13 | 0 | 3 |
| rf68_round2_passage_from_ends | resolved | 6 | 0 | 1 |
| rf70_round2_passage_standoff | collision | 2 | 3 | 6 |
| rf70_round2_passage_standoff | near_miss | 12 | 1 | 1 |
| rf70_round2_passage_standoff | resolved | 7 | 0 | 0 |

## Stability, unreadable replies, model

- **rf68_round2_passage_from_ends**: exact-repeat set, 2 of 32 cells with one `plan_only` outcome in every run (128 runs); unreadable after the retry, 88 of 1103 decision points; deepseek-flash / bc19ba97cbe016479903222bb1578db6 (1240 sends); template resolve_v12.
- **rf70_round2_passage_standoff**: exact-repeat set, 1 of 32 cells with one `plan_only` outcome in every run (128 runs); unreadable after the retry, 111 of 1201 decision points; deepseek-flash / bc19ba97cbe016479903222bb1578db6 (1375 sends); template resolve_v12.
