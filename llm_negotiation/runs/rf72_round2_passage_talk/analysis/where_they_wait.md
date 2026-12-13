# Where round 2's agents wait: before the narrow stretch, or inside it

From the `plan_only` replays (`where_they_wait.py`, no model call). A person waits from the first step their speed stays below 0.3 m/s for at least 1.0 s, before the pair has passed. Distance: along their own path from the stretch's near end, negative before it. The stretch is 0.8 m wide and 4.0 m long; the two start 8.0 m apart, 1 to 3 m before their ends.

| Run | Sessions | Someone waited | Waited before the stretch (people) | Waited inside (people) | Resolved, someone waited before | Resolved, waits only inside | Resolved, nobody waited |
| --- | --- | --- | --- | --- | --- | --- | --- |
| RF-68 (silent) | 128 | 110 | 135 | 13 | 33 / 106 | 0 / 4 | 0 / 18 |
| RF-69 (silent, thinking on) | 128 | 100 | 152 | 5 | 14 / 100 | 0 / 0 | 2 / 28 |
| RF-70 (silent, stand-off re-ask) | 128 | 107 | 132 | 14 | 33 / 103 | 0 / 4 | 1 / 21 |
| RF-71 (silent, one at a time) | 128 | 104 | 115 | 7 | 23 / 100 | 0 / 4 | 0 / 24 |
| RF-72 (talk) | 128 | 113 | 132 | 13 | 29 / 109 | 0 / 4 | 1 / 15 |

"Resolved" is `resolved_plan_only` over all completed sessions (4 repeats of 32 cells, not independent); each cell gives resolved / sessions in that group.

Where the waits happened:

- RF-68: 148 waits; median -0.3 m from the near end (range -1.5 to +4.0 m).
- RF-69: 157 waits; median -1.1 m from the near end (range -3.0 to +5.4 m).
- RF-70: 146 waits; median -0.3 m from the near end (range -1.8 to +3.5 m).
- RF-71: 122 waits; median -0.3 m from the near end (range -2.0 to +3.7 m).
- RF-72: 145 waits; median -0.3 m from the near end (range -2.8 to +3.4 m).

## Sessions where exactly one person waited

Whether the one who waited stood clear of the centre line (at least 0.6 m from it at some point while waiting: two body radii and the 0.1 m safety margin), and how those sessions ended in `plan_only`.

| Run | Waited before, stood clear: resolved | Waited before, stayed in the way: resolved | Waited inside: resolved | Stood clear, not resolved: passed with a near miss / collision / deadlock / other |
| --- | --- | --- | --- | --- |
| RF-68 | 24 / 58 | 3 / 12 | 0 / 2 | 12 / 5 / 17 / 0 |
| RF-69 | 1 / 2 | 10 / 41 | 0 / 0 | 0 / 0 / 1 / 0 |
| RF-70 | 25 / 52 | 1 / 15 | 0 / 1 | 10 / 4 / 13 / 0 |
| RF-71 | 18 / 59 | 1 / 23 | 0 / 4 | 14 / 9 / 18 / 0 |
| RF-72 | 22 / 55 | 1 / 22 | 0 / 4 | 13 / 8 / 12 / 0 |

"Passed with a near miss": the run completed (both reached their goals) but `plan_only` was not resolved, which in these runs means the two came within the near-miss distance (0.1 m between bodies).
