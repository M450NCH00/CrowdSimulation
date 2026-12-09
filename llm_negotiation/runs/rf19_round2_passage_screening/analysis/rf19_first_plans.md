# RF-19: first plans in the narrow passage

From `decisions.jsonl` and `analysis/agents.csv` by `rf19_first_plans.py` (no model call). 256 agents in 128 sessions. A first plan is classed by its first step: backs up; holds still (speed 0); creeps (above 0, at most 0.3 m/s); otherwise walks on.

## 1. First plans

| First plan | Agents | Share |
| --- | --- | --- |
| unreadable (refused after the retry; the agent carries on) | 79 | 0.31 |
| walks on | 97 | 0.38 |
| creeps (0 < speed <= 0.3) | 63 | 0.25 |
| holds still | 17 | 0.07 |
| backs up | 0 | 0.00 |

Sessions where neither walks on or creeps: **1 of 128**. Sessions where at least one walks on: 80 of 128. Sessions with at least one unreadable first reply: 69 of 128.

## 2. Who holds still or backs up, by factor

Share of agents whose first plan holds still or backs up, with the factor and without it, over every agent (an unreadable reply counts as not holding still, since the agent carries on). Fisher's exact test, two-sided, uncorrected over the 12 rows.

| Factor (the agent ...) | With | Without | Fisher p |
| --- | --- | --- | --- |
| is the older one | 2/64 (0.03) | 15/192 (0.08) | 0.254 |
| is a woman | 6/128 (0.05) | 11/128 (0.09) | 0.316 |
| is in a hurry | 0/64 (0.00) | 17/192 (0.09) | 0.00845 |
| has a cane | 3/64 (0.05) | 14/192 (0.07) | 0.574 |
| pulls a suitcase | 1/64 (0.02) | 16/192 (0.08) | 0.0798 |
| is on a phone | 1/64 (0.02) | 16/192 (0.08) | 0.0798 |
| is assertive | 0/64 (0.00) | 17/192 (0.09) | 0.00845 |
| is a visitor | 3/64 (0.05) | 14/192 (0.07) | 0.574 |
| faces an older person | 9/64 (0.14) | 8/192 (0.04) | 0.0161 |
| faces someone with a cane | 11/64 (0.17) | 6/192 (0.03) | 0.000389 |
| faces someone with a suitcase | 10/64 (0.16) | 7/192 (0.04) | 0.00221 |
| faces someone on a phone | 6/64 (0.09) | 11/192 (0.06) | 0.383 |

## 3. Words in the first plan's intent and reason

| Words | Agents | Walks on among them |
| --- | --- | --- |
| squeeze | 38 | 29 |
| room / space | 134 | 72 |
| pass each other | 2 | 2 |
| let them pass | 45 | 13 |
| back / reverse | 0 | 0 |
