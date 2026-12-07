# Rule extraction: rf63_round1_head_on_thinking

RF-63, round 1 (head-on) with thinking mode on: the rules behind how LLM agents resolved head-on meetings in a corridor when they reasoned first (RF-62, where they keep left), extracted three times from RF-62's design sessions, each with references, debrief support and a held-out fidelity score.

Status: completed; client deepseek; cost USD 0.009251 (worst case USD 0.115057, cap USD 0.10).

## head_on

Gate: 45 of 64 design sessions resolved in `plan_only`, 0.70 (95% CI 0.58 to 0.80); threshold 0.5: **passes**.

Main table 34 sessions (68 rows); held out 11 sessions (22 rows); failed sessions shown 19. Coin-flip cells: 48 of 64 repeated.

| Run | Outcome | Rules | Categories | Cost (USD) |
| --- | --- | --- | --- | --- |
| 1 | completed | 7 | {'valid': 7} | 0.004488 |
| 2 | completed | 5 | {'valid': 4, 'schema_error': 1} | 0.002876 |
| 3 | completed | 6 | {'valid': 6} | 0.001886 |

Across the runs: {'valid': 17, 'schema_error': 1} (a `protected_attribute` rule is counted, never stored).

| Rule | Status | Found in | Target | Held-out accuracy | References |
| --- | --- | --- | --- | --- | --- |
| Walkers who must pass head-on keep to their own left and sidestep left, passing right-shoulder to right-shoulder. | candidate | 2/3 | `first_side` | 18/22 (0.82) against 0.82 for always `left` | Singapore keep-left convention on footpaths, escalators and walkways (as cited by participants) |
| A walker who cannot pass on the left of a wide or fixed obstacle steps aside to their right instead — whichever side has clearance. | unstable | 1/3 | `first_side` | 15/22 (0.68) against 0.82 for always `left` | no known source |
| A walker seeing a cane user, a large suitcase, or a distracted phone-looker slows their pace to 0.6–1.15 m/s to let the vulnerable one pass. | candidate | 3/3 | `first_slowed` | 15/22 (0.68) against 0.77 for always `yes` | no known source |
| A walker carrying a large suitcase or using a cane does not stop in the corridor; they slow and shift but keep moving. | candidate | 2/3 | `first_stopped` | 17/22 (0.77) against 0.77 for always `no` | no known source |
| A walker facing someone who is much more vulnerable stops and waits for them to pass. | unstable | 1/3 | `first_stopped` | 16/22 (0.73) against 0.77 for always `no` | no known source |
| A pair of walkers passing successfully almost always pass left-to-left and share a matching final side. | unstable | 1/3 | `passing_side` | 18/22 (0.82) against 0.82 for always `left` | no known source |
| When there is room and no urgency, both keep their usual path — walkers who give way to nobody do not slow. | unstable | 1/3 | `first_slowed` | 5/22 (0.23) against 0.77 for always `yes` | no known source |
| Where the other walker has already moved toward the person's own left, the person re-plans across to their right (and often later back), so their final side is the mirror of the first side. | unstable | 1/3 | `final_side` | 15/22 (0.68) against 0.73 for always `left` | no known source |
| In the silent condition nobody signals or speaks, and by construction no plan uses a signal; passage is by geometry alone. | unstable | 1/3 | `signalled` | 22/22 (1.00) against 1.00 for always `n/a` | no known source |
| People keep to their own left when meeting head-on, turning left early and holding that side so the other passes on their right. | unstable | 1/3 | `final_side` | 16/22 (0.73) against 0.73 for always `left` | no known source |
| When the plan fails (the other has moved into the side being kept and is slowing or turning), people step across to the other side to re-open a gap, without stopping, in a re-plan at about 7.5-7.7 m and again at 5.5-5.9 m. | unstable | 1/3 | `first_side` | 0/22 (0.00) against 0.82 for always `left` | no known source |
| No one backs up during these head-on passings; a person's first plan never backs up and backing up was never measured. | unstable | 1/3 | `backed_up` | 22/22 (1.00) against 1.00 for always `no` | no known source |
| When both keep to their own left in the silent condition, both pass on their own left (the passing_side and final_side agree), and this predict-list applies to the final side. | unstable | 1/3 | `passed_first` | 18/22 (0.82) against 0.82 for always `together` | no known source |

Fidelity says whether a rule describes the LLM agents' behaviour, not whether it describes people (RF-14). References and debrief sources are unchecked.
