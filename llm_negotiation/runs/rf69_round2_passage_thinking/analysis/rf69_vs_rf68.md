# RF-69 against RF-68: the passage from its ends, thinking mode on and off

From both runs' `outcomes.csv` and RF-69's sessions, by `rf69_vs_rf68.py` (no model call). Sessions completed in both: 128. The gate's 32 design sessions are in `compare_rf68_round2_passage_from_ends_silent.md`; this covers all 128.

## 1. `plan_only` outcome, all sessions

| Outcome | RF-68 (thinking off) | RF-69 (thinking on) |
| --- | --- | --- |
| resolved | 33 | 16 |
| collision | 37 | 53 |
| deadlock | 42 | 53 |
| near miss | 16 | 6 |

Paired over all sessions (resolved in `plan_only`):

| | resolved, thinking on | not resolved, thinking on |
| --- | --- | --- |
| resolved, thinking off | 2 | 31 |
| not resolved, thinking off | 14 | 81 |

McNemar's exact test (two-sided) on the 45 sessions that changed: p = 0.0161. The 128 sessions are 4 repeats of 32 cells, so they are not independent; the design-only test is in `compare_rf68_round2_passage_from_ends_silent.md`.

## 2. Who passed first, in the resolved sessions

Person 1 is the west walker; in the 1 m / 3 m layout person 1 starts 1 m from the stretch, person 2 3 m.

| Run | Layout | Resolved | Person 1 first | Person 2 first | Binomial p (even split) |
| --- | --- | --- | --- | --- | --- |
| RF-68 (thinking off) | setback=asymmetric_1m_3m | 17 | 16 | 1 | 0.000275 |
| RF-68 (thinking off) | setback=symmetric_2m | 16 | 11 | 5 | 0.21 |
| RF-69 (thinking on) | setback=asymmetric_1m_3m | 11 | 10 | 1 | 0.0117 |
| RF-69 (thinking on) | setback=symmetric_2m | 5 | 5 | 0 | 0.0625 |

## 3. What the first reasoning says (thinking on)

Over the 256 agents' first decision point. A row counts an agent whose reasoning matches any of its patterns (in the script); an agent can be in several rows. Keywords, not a coding: a match can be a thought the agent then rejects.

| Mentions | Agents | Share | Their first plan moves aside and waits |
| --- | --- | --- | --- |
| considers that the other may stop or wait too, or a deadlock | 53 | 0.21 | 40 |
| turns, or who goes first | 26 | 0.10 | 21 |
| lets the other go first | 248 | 0.97 | 224 |
| goes first itself | 1 | 0.00 | 0 |

First reasoning length: median 12,799 characters (range 423 to 40,747).

## 4. When both first plans moved aside and waited

Sessions: **104** of 128. Their `plan_only` outcome, and whether either agent considered that the other may stop or wait too (section 3's first row) in its first reasoning:

| Outcome | Sessions | Either considered the other may stop or wait too |
| --- | --- | --- |
| collision | 46 | 19 |
| deadlock | 45 | 12 |
| resolved | 9 | 4 |
| near miss | 4 | 1 |

Their later plans (every decision point after the first, both agents), by the session's outcome:

| Outcome | Later plans | Moves aside and waits | Stopped, not aside | Moves aside, keeps moving | Walks on | Backs up | Unreadable |
| --- | --- | --- | --- | --- | --- | --- | --- |
| collision | 455 | 142 | 64 | 134 | 52 | 52 | 11 |
| deadlock | 328 | 93 | 62 | 85 | 34 | 48 | 6 |
| resolved | 78 | 19 | 16 | 21 | 12 | 9 | 1 |
| near miss | 40 | 7 | 11 | 11 | 9 | 2 | 0 |

## 5. Replies cut off at the reply cap

`finish_reason` over every attempt of the completed sessions (decisions and debriefs): length: 5, stop: 1638. A reply cut off by `length` (16,000 tokens, reasoning included) is retried or refused like any unreadable reply.
