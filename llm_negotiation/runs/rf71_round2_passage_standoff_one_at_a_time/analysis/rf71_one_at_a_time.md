# RF-71 against RF-70 and RF-68: the stand-off re-ask with re-asks one at a time (thinking off)

From the three runs' `outcomes.csv` and sessions, by `rf71_one_at_a_time.py` (no model call). Sessions completed in all three: 128. The gate's 32 design sessions are in `compare_rf70_round2_passage_standoff_silent.md` and `compare_rf68_round2_passage_from_ends_silent.md`.

## 1. Outcomes, all sessions

| `plan_only` | RF-68 | RF-70 | RF-71 |
| --- | --- | --- | --- |
| resolved | 33 | 34 | 23 |
| collision | 37 | 45 | 54 |
| deadlock | 42 | 34 | 34 |
| near miss | 16 | 15 | 17 |

| The run's end | RF-68 | RF-70 | RF-71 |
| --- | --- | --- | --- |
| collision | 37 | 45 | 54 |
| deadlock | 21 | 13 | 6 |
| passed | 70 | 70 | 68 |

Paired, resolved in `plan_only`, RF-71 against RF-70:

| | resolved in RF-71 | not resolved in RF-71 |
| --- | --- | --- |
| resolved in RF-70 | 8 | 26 |
| not resolved in RF-70 | 15 | 79 |

McNemar's exact test (two-sided) on the 41 sessions that changed: p = 0.117 (over 4 repeats of 32 cells, so not independent draws).

Paired, resolved in `plan_only`, RF-71 against RF-68:

| | resolved in RF-71 | not resolved in RF-71 |
| --- | --- | --- |
| resolved in RF-68 | 10 | 23 |
| not resolved in RF-68 | 13 | 82 |

McNemar's exact test (two-sided) on the 36 sessions that changed: p = 0.132 (over 4 repeats of 32 cells, so not independent draws).

## 2. The stand-off re-ask

| | RF-70 | RF-71 |
| --- | --- | --- |
| decision points logging `standoff` | 92 | 20 |
| of them with no other reason | 90 | 13 |
| sessions where it fired | 28 | 7 |

The `plan_only` outcome of the sessions where it fired:

| Outcome | RF-70 | RF-71 |
| --- | --- | --- |
| resolved | 7 | 0 |
| collision | 3 | 1 |
| deadlock | 14 | 6 |
| near miss | 4 | 0 |

## 3. What the two people planned at a stand-off

A stand-off: the first decision point logging `standoff`, and the other person's next decision point within 1.5 s (at the same moment in RF-70; in RF-71 the second is asked 1 s after the first, having seen the first one's move). "Goes": walks on, or moves aside and keeps moving; "waits": stops, with or without moving aside, or backs up (RF-68's first-plan classes).

| First asked, then the other | RF-70 | RF-71 |
| --- | --- | --- |
| goes, then goes | 28 | 2 |
| goes, then not asked | 0 | 2 |
| goes, then unreadable | 4 | 1 |
| goes, then waits | 1 | 1 |
| unreadable, then goes | 12 | 0 |
| unreadable, then not asked | 0 | 1 |
| unreadable, then unreadable | 0 | 1 |
| unreadable, then waits | 0 | 1 |
| waits, then not asked | 0 | 1 |
| waits, then unreadable | 1 | 1 |
| waits, then waits | 0 | 1 |
| **stand-offs** | 46 | 12 |

Unreadable replies at a `standoff` decision point: RF-70 17, RF-71 6.

## 4. Deadlocks nobody was asked about

Run-level deadlocks with no decision point after the first two (RF-69: 12 of 48).

| Run | Run-level deadlocks | With only the first two decision points |
| --- | --- | --- |
| RF-68 | 21 | 0 |
| RF-70 | 13 | 0 |
| RF-71 | 6 | 0 |

Decision points over all sessions: RF-68 1103 (8.6 a session), RF-70 1201 (9.4 a session), RF-71 968 (7.6 a session).

Unreadable decision points over all sessions: RF-68 88, RF-70 111, RF-71 103.
