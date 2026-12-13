# RF-72 (talk) against RF-70 (silent): round 2's passage, thinking off

From both runs' `outcomes.csv` and sessions, by `rf72_talk.py` (no model call). Sessions paired by id without the condition's prefix; completed in both: 128, of them the design's (repeat 1): 32.

## 1. Outcomes

| `plan_only` | RF-70, design | RF-72, design | RF-70, all | RF-72, all |
| --- | --- | --- | --- | --- |
| resolved | 7 | 7 | 34 | 30 |
| collision | 11 | 11 | 45 | 44 |
| deadlock | 10 | 12 | 34 | 32 |
| near miss | 4 | 2 | 15 | 22 |

| The run's end | RF-70 | RF-72 |
| --- | --- | --- |
| collision | 45 | 44 |
| deadlock | 13 | 15 |
| orca_took_over | 0 | 2 |
| passed | 70 | 67 |

Paired, resolved in `plan_only`, the 32 design sessions (the gate's):

| | resolved in RF-72 | not resolved in RF-72 |
| --- | --- | --- |
| resolved in RF-70 | 4 | 3 |
| not resolved in RF-70 | 3 | 22 |

McNemar's exact test (two-sided) on the 6 sessions that changed: p = 1.

Paired, resolved in `plan_only`, all 128 sessions (4 repeats of 32 cells, not independent):

| | resolved in RF-72 | not resolved in RF-72 |
| --- | --- | --- |
| resolved in RF-70 | 9 | 25 |
| not resolved in RF-70 | 21 | 73 |

McNemar's exact test (two-sided) on the 46 sessions that changed: p = 0.659.

## 2. What was said

Sessions where someone spoke: **115 of 128**; messages: 531; decision points: 1309.

Each person's first message, by a keyword reading (`rf72_talk.py`, YIELDS and ASKS):

| First message offers | People |
| --- | --- |
| gives way | 87 |
| asks to go | 76 |
| neither | 60 |
| both | 2 |

| The pair's first messages | Sessions |
| --- | --- |
| asks to go + gives way | 53 |
| gives way + neither | 24 |
| nobody spoke | 13 |
| neither + neither | 12 |
| asks to go + neither | 10 |
| asks to go + asks to go | 5 |
| gives way + gives way | 4 |
| gives way | 2 |
| asks to go | 2 |
| asks to go + both | 1 |
| both + neither | 1 |
| neither | 1 |

## 3. Who passed first, against what was said

In sessions where exactly one person asked to go first and the other offered to give way (first messages):

| Who passed first (`plan_only`) | Sessions | of them resolved |
| --- | --- | --- |
| the one who asked | 34 | 12 |
| nobody passed | 15 | 0 |
| the one who gave way | 4 | 2 |
| **sessions** | 53 | 14 |

RF-70, who passed first over all 128 sessions (`plan_only`, agent id): 0: 59, 1: 11, nobody: 58.

RF-72, who passed first over all 128 sessions (`plan_only`, agent id): 0: 62, 1: 9, nobody: 57.

## 4. Plans after the first exchange

Each person's plan at their first decision point after someone has spoken (RF-68's plan classes), and the pair's:

| The pair's plans | Sessions |
| --- | --- |
| goes + goes | 70 |
| goes + waits | 31 |
| goes + unreadable | 9 |
| waits + waits | 4 |
| unreadable + waits | 1 |

| | RF-70 | RF-72 |
| --- | --- | --- |
| decision points logging `standoff` | 92 | 66 |
| sessions where it fired | 28 | 22 |
| decision points (a session) | 1201 (9.4) | 1309 (10.2) |
| unreadable decision points | 111 | 194 |
| unreadable first replies (of 256) | 10 | 13 |
