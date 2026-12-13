# RF-70 against RF-68: the stand-off re-ask on the passage (thinking off)

From both runs' `outcomes.csv` and sessions, by `rf70_standoff.py` (no model call). Sessions completed in both: 128. The gate's 32 design sessions are in `compare_rf68_round2_passage_from_ends_silent.md`.

## 1. Outcomes, all sessions

| `plan_only` | RF-68 | RF-70 |
| --- | --- | --- |
| resolved | 33 | 34 |
| collision | 37 | 45 |
| deadlock | 42 | 34 |
| near miss | 16 | 15 |

| The run's end | RF-68 | RF-70 |
| --- | --- | --- |
| collision | 37 | 45 |
| deadlock | 21 | 13 |
| passed | 70 | 70 |

Paired, resolved in `plan_only`:

| | resolved in RF-70 | not resolved in RF-70 |
| --- | --- | --- |
| resolved in RF-68 | 16 | 17 |
| not resolved in RF-68 | 18 | 77 |

McNemar's exact test (two-sided) on the 35 sessions that changed: p = 1 (over 4 repeats of 32 cells, so not independent draws).

## 2. The stand-off re-ask

Decision points logging `standoff`: **92** in **28** sessions; 90 with no other reason (asked only because of it). Their sessions' `plan_only` outcome, and the same sessions in RF-68:

| Outcome | RF-70, sessions with a stand-off re-ask | RF-68, the same sessions |
| --- | --- | --- |
| resolved | 7 | 5 |
| collision | 3 | 13 |
| deadlock | 14 | 6 |
| near miss | 4 | 4 |

What the agents planned when asked at a stand-off (RF-68's first-plan classes):

| Plan | Decision points |
| --- | --- |
| walks on | 44 |
| moves aside, keeps moving | 29 |
| unreadable | 17 |
| stopped without moving aside | 2 |

## 3. Deadlocks nobody was asked about

Run-level deadlocks with no decision point after the first two (RF-69: 12 of 48).

| Run | Run-level deadlocks | With only the first two decision points |
| --- | --- | --- |
| RF-68 | 21 | 0 |
| RF-70 | 13 | 0 |

Decision points over all sessions: RF-68 1103, RF-70 1201 (8.6 and 9.4 a session).
