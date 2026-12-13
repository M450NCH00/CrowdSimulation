# rf69_round2_passage_thinking against rf68_round2_passage_from_ends, condition silent

Sessions completed in both: 128 (only in the first: 0, only in the second: 0); of them, the design's: 32.

## Resolved in `plan_only` (the design's sessions; 95% Wilson intervals)

| Group | rf68_round2_passage_from_ends | rf69_round2_passage_thinking |
| --- | --- | --- |
| all | 7 / 32: 0.22 (0.11 to 0.39) | 3 / 32: 0.09 (0.03 to 0.24) |
| setback=asymmetric_1m_3m | 4 / 16: 0.25 (0.10 to 0.49) | 2 / 16: 0.12 (0.04 to 0.36) |
| setback=symmetric_2m | 3 / 16: 0.19 (0.07 to 0.43) | 1 / 16: 0.06 (0.01 to 0.28) |

## The same sessions, paired

| | resolved in the second | not resolved in the second |
| --- | --- | --- |
| resolved in the first | 0 | 7 |
| not resolved in the first | 3 | 22 |

McNemar's exact test (two-sided) on the 10 sessions that changed: p = 0.3438.

## How they stepped, when level (`analysis.lateral`)

| Run | `plan_only` outcome | Both to their own same side | Towards the same wall | One or both not aside |
| --- | --- | --- | --- | --- |
| rf68_round2_passage_from_ends | collision | 6 | 1 | 2 |
| rf68_round2_passage_from_ends | near_miss | 13 | 0 | 3 |
| rf68_round2_passage_from_ends | resolved | 6 | 0 | 1 |
| rf69_round2_passage_thinking | collision | 5 | 2 | 10 |
| rf69_round2_passage_thinking | near_miss | 3 | 2 | 7 |
| rf69_round2_passage_thinking | resolved | 3 | 0 | 0 |

## Stability, unreadable replies, model

- **rf68_round2_passage_from_ends**: exact-repeat set, 2 of 32 cells with one `plan_only` outcome in every run (128 runs); unreadable after the retry, 88 of 1103 decision points; deepseek-flash / bc19ba97cbe016479903222bb1578db6 (1240 sends); template resolve_v12.
- **rf69_round2_passage_thinking**: exact-repeat set, 3 of 32 cells with one `plan_only` outcome in every run (128 runs); unreadable after the retry, 25 of 1337 decision points; deepseek-flash / bc19ba97cbe016479903222bb1578db6 (1387 sends); template resolve_v12.
