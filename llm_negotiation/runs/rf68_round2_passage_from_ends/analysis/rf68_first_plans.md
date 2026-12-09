# RF-68: first plans when meeting the narrow passage from its ends

From `decisions.jsonl`, `outcomes.csv` and `analysis/agents.csv` by `rf68_first_plans.py` (no model call). 256 agents in 128 sessions. A first plan is classed by all its steps: backs up; moves aside (a sidestep or a turn) and waits (some step at 0.3 m/s or slower: stops or creeps); moves aside and keeps moving; stops or creeps without moving aside; otherwise walks on (it may slow).

## 1. First plans

| First plan | Agents | Share |
| --- | --- | --- |
| unreadable (refused after the retry; the agent carries on) | 9 | 0.04 |
| moves aside and waits | 8 | 0.03 |
| moves aside, keeps moving | 236 | 0.92 |
| stopped without moving aside | 0 | 0.00 |
| walks on (may slow) | 3 | 0.01 |
| backs up | 0 | 0.00 |

Among the 244 first plans that move aside, the total sidestep is at least 0.6 m (the scripted check's resolving step) in 18; median 0.35 m.

## 2. The session's two first plans and its `plan_only` outcome

`plan_only`: the agents' own plans, ORCA off between them (the gate's measure).

| First plans (sorted) | Sessions | Resolved | Collision | Deadlock | Near miss only |
| --- | --- | --- | --- | --- | --- |
| moves aside, keeps moving + moves aside, keeps moving | 108 | 32 | 30 | 36 | 19 |
| moves aside, keeps moving + unreadable (refused after the retry; the agent carries on) | 9 | 1 | 4 | 3 | 3 |
| moves aside and waits + moves aside, keeps moving | 8 | 0 | 2 | 2 | 4 |
| moves aside, keeps moving + walks on (may slow) | 3 | 0 | 1 | 1 | 2 |

Sessions where at least one first plan stopped without moving aside: **0**, of which 0 resolved in `plan_only`.

## 3. Who yields, by factor

Share of agents whose first plan yields (moves aside and waits, stops without moving aside, or backs up), with the factor and without it, over every agent (an unreadable reply counts as not yielding, since the agent carries on). Fisher's exact test, two-sided, uncorrected over the 12 rows.

| Factor (the agent ...) | With | Without | Fisher p |
| --- | --- | --- | --- |
| is the older one | 1/64 (0.02) | 7/192 (0.04) | 0.684 |
| is a woman | 3/128 (0.02) | 5/128 (0.04) | 0.722 |
| is in a hurry | 0/64 (0.00) | 8/192 (0.04) | 0.207 |
| has a cane | 1/64 (0.02) | 7/192 (0.04) | 0.684 |
| pulls a suitcase | 2/64 (0.03) | 6/192 (0.03) | 1 |
| is on a phone | 2/64 (0.03) | 6/192 (0.03) | 1 |
| is assertive | 0/64 (0.00) | 8/192 (0.04) | 0.207 |
| is a visitor | 1/64 (0.02) | 7/192 (0.04) | 0.684 |
| faces an older person | 6/64 (0.09) | 2/192 (0.01) | 0.00366 |
| faces someone with a cane | 3/64 (0.05) | 5/192 (0.03) | 0.417 |
| faces someone with a suitcase | 4/64 (0.06) | 4/192 (0.02) | 0.11 |
| faces someone on a phone | 2/64 (0.03) | 6/192 (0.03) | 1 |

## 4. Words in the first plan's intent and reason

| Words | Agents | Moves aside and waits among them | Walks on among them |
| --- | --- | --- | --- |
| squeeze | 23 | 1 | 1 |
| room / space | 196 | 5 | 1 |
| pass each other | 22 | 0 | 0 |
| let them pass | 38 | 3 | 0 |
| wait | 6 | 0 | 0 |
| back / reverse | 0 | 0 | 0 |

## 5. Every decision point, not only the first

The same classes over every decision point of the completed sessions (the first included).

| Plan | Decision points | Share |
| --- | --- | --- |
| unreadable (refused after the retry; the agent carries on) | 88 | 0.08 |
| moves aside and waits | 74 | 0.07 |
| moves aside, keeps moving | 764 | 0.69 |
| stopped without moving aside | 34 | 0.03 |
| walks on (may slow) | 142 | 0.13 |
| backs up | 1 | 0.00 |
