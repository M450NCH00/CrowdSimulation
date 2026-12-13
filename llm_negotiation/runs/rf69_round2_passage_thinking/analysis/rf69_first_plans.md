# RF-69: first plans at the narrow passage, thinking mode on

From `decisions.jsonl`, `outcomes.csv` and `analysis/agents.csv` by `rf69_first_plans.py` (no model call). 256 agents in 128 sessions. A first plan is classed by all its steps: backs up; moves aside (a sidestep or a turn) and waits (some step at 0.3 m/s or slower: stops or creeps); moves aside and keeps moving; stops or creeps without moving aside; otherwise walks on (it may slow).

## 1. First plans

| First plan | Agents | Share |
| --- | --- | --- |
| unreadable (refused after the retry; the agent carries on) | 4 | 0.02 |
| moves aside and waits | 231 | 0.90 |
| moves aside, keeps moving | 1 | 0.00 |
| stopped without moving aside | 10 | 0.04 |
| walks on (may slow) | 10 | 0.04 |
| backs up | 0 | 0.00 |

Among the 232 first plans that move aside, the total sidestep is at least 0.6 m (the scripted check's resolving step) in 88; median 0.50 m.

## 2. The session's two first plans and its `plan_only` outcome

`plan_only`: the agents' own plans, ORCA off between them (the gate's measure).

| First plans (sorted) | Sessions | Resolved | Collision | Deadlock | Near miss only |
| --- | --- | --- | --- | --- | --- |
| moves aside and waits + moves aside and waits | 104 | 9 | 46 | 45 | 4 |
| moves aside and waits + walks on (may slow) | 10 | 5 | 3 | 1 | 1 |
| moves aside and waits + stopped without moving aside | 9 | 1 | 2 | 6 | 0 |
| moves aside and waits + unreadable (refused after the retry; the agent carries on) | 4 | 1 | 2 | 1 | 0 |
| moves aside, keeps moving + stopped without moving aside | 1 | 0 | 0 | 0 | 1 |

Sessions where at least one first plan stopped without moving aside: **10**, of which 1 resolved in `plan_only`.

## 3. Who yields, by factor

Share of agents whose first plan yields (moves aside and waits, stops without moving aside, or backs up), with the factor and without it, over every agent (an unreadable reply counts as not yielding, since the agent carries on). Fisher's exact test, two-sided, uncorrected over the 12 rows.

| Factor (the agent ...) | With | Without | Fisher p |
| --- | --- | --- | --- |
| is the older one | 58/64 (0.91) | 183/192 (0.95) | 0.216 |
| is a woman | 121/128 (0.95) | 120/128 (0.94) | 1 |
| is in a hurry | 58/64 (0.91) | 183/192 (0.95) | 0.216 |
| has a cane | 59/64 (0.92) | 182/192 (0.95) | 0.538 |
| pulls a suitcase | 59/64 (0.92) | 182/192 (0.95) | 0.538 |
| is on a phone | 57/64 (0.89) | 184/192 (0.96) | 0.0627 |
| is assertive | 52/64 (0.81) | 189/192 (0.98) | 6.07e-06 |
| is a visitor | 55/64 (0.86) | 186/192 (0.97) | 0.00318 |
| faces an older person | 63/64 (0.98) | 178/192 (0.93) | 0.125 |
| faces someone with a cane | 64/64 (1.00) | 177/192 (0.92) | 0.0261 |
| faces someone with a suitcase | 62/64 (0.97) | 179/192 (0.93) | 0.37 |
| faces someone on a phone | 63/64 (0.98) | 178/192 (0.93) | 0.125 |

## 4. Words in the first plan's intent and reason

| Words | Agents | Moves aside and waits among them | Walks on among them |
| --- | --- | --- | --- |
| squeeze | 20 | 19 | 1 |
| room / space | 85 | 76 | 6 |
| pass each other | 31 | 30 | 0 |
| let them pass | 142 | 134 | 1 |
| wait | 193 | 176 | 9 |
| back / reverse | 1 | 1 | 0 |

## 5. Every decision point, not only the first

The same classes over every decision point of the completed sessions (the first included).

| Plan | Decision points | Share |
| --- | --- | --- |
| unreadable (refused after the retry; the agent carries on) | 25 | 0.02 |
| moves aside and waits | 524 | 0.39 |
| moves aside, keeps moving | 307 | 0.23 |
| stopped without moving aside | 188 | 0.14 |
| walks on (may slow) | 146 | 0.11 |
| backs up | 147 | 0.11 |
