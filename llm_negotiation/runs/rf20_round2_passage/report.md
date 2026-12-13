# Rule extraction: rf20_round2_passage

RF-20, round 2 (the narrow passage, met from its two ends): the rules behind how LLM agents resolved meetings at a stretch only one person can use at a time (RF-68), extracted three times from the resolved sessions of every repeat, each with references, debrief support and a held-out fidelity score. The round failed its resolution gate (0.22 of first runs); extracted by the user's decision.

Status: completed; client deepseek; cost USD 0.016220 (worst case USD 0.150791, cap USD 0.10).

## single_file_segment

Gate: 7 of 32 design sessions resolved in `plan_only`, 0.22 (95% CI 0.11 to 0.39); threshold 0.5: **fails_extracted_anyway**.

Extracted although the gate failed: The user, 2026-12-09: extract the rules from RF-68's 33 resolved sessions although round 2 failed its gate (7 of 32 first runs), to see what the agents did when they did resolve the passage.

Every repeat of each cell is pooled (`sessions.repeats: all`); the held-out share is split by cell.

Main table 24 sessions (48 rows); held out 9 sessions (18 rows); failed sessions shown 95. Coin-flip cells: 28 of 32 repeated.

| Run | Outcome | Rules | Categories | Cost (USD) |
| --- | --- | --- | --- | --- |
| 1 | completed | 4 | {'valid': 3, 'schema_error': 1} | 0.005920 |
| 2 | completed | 5 | {'valid': 5} | 0.004694 |
| 3 | completed | 8 | {'valid': 4, 'schema_error': 4} | 0.005607 |

Across the runs: {'valid': 12, 'schema_error': 5} (a `protected_attribute` rule is counted, never stored).

| Rule | Status | Found in | Target | Held-out accuracy | References |
| --- | --- | --- | --- | --- | --- |
| A person keeps to their own right through the narrow stretch, sidestepping or turning right early, and this is the dominant move that lets the pair pass right-to-right. | candidate | 2/3 | `first_side` | 13/18 (0.72) against 0.72 for always `right` | no known source |
| The person who is younger and unobstructed yields space to an older person or a person with a cane or a large suitcase, by slowing and keeping wide on their own side. | unstable | 1/3 | `passed_first` | 15/18 (0.83) against 0.50 for always `no` | no known source |
| Speech and signalling are not used in the silent condition, and even where allowed they were not what resolved the conflict; people relied on movement alone. | candidate | 3/3 | `signalled` | 18/18 (1.00) against 1.00 for always `n/a` | no known source |
| On first deciding, a person turns to their own right (or holds the right side) when facing someone in the narrow stretch, unless something about the other (age, cane, suitcase, phone, or the other already moving) makes them give the other the right-hand wall instead. | unstable | 1/3 | `first_side` | 13/18 (0.72) against 0.72 for always `right` | Highway Code / conventional keep-left (or keep-right) walking custom |
| People do not stop or back up on their first plan; they slow (or keep their speed) and sidestep, resolving the conflict by one of them giving way later in the encounter. | candidate | 2/3 | `first_stopped` | 18/18 (1.00) against 1.00 for always `no` | Fruin, Pedestrian Planning and Design |
| When the other person is clearly slower, older, using a cane, pulling a suitcase, or looking at a phone, the other person is given extra clearance, i.e. the one giving way moves further to their side (0.15-0.6 m) and drops speed to about 0.3-1.0 m/s. | candidate | 2/3 | `first_slowed` | 12/18 (0.67) against 0.50 for always `yes` | Singapore Kindness Movement, public courtesy campaigns for seniors on paths and public transport |
| A person keeps to their own side through the narrow stretch and does not cross the other's line; who passes first is decided by who slows earlier and by the setback (the person who entered the stretch first gets through first). | unstable | 1/3 | `passed_first` | 15/18 (0.83) against 0.50 for always `no` | no known source |

Fidelity says whether a rule describes the LLM agents' behaviour, not whether it describes people (RF-14). References and debrief sources are unchecked.
