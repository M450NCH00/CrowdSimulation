# RF-21 (#77): round 3, someone behind says "excuse me"

Sessions: 192 (design, repeat 1: 48). Outcomes from the `plan_only` replay (the agents' own plans, ORCA not steering them apart). Resolved = the person behind got clear ahead (by the two radii) with no collision, near miss (< 0.1 m) or deadlock.

## 1. How each session ended (plan_only)

**all 192**

| Ending | Sessions |
| --- | --- |
| collision | 98 |
| never got past, time out | 49 |
| resolved | 32 |
| got past, near miss | 13 |

**design (gate's 48)**

| Ending | Sessions |
| --- | --- |
| collision | 25 |
| resolved | 10 |
| never got past, time out | 10 |
| got past, near miss | 3 |

**By condition (all 192)**

| condition   |   collision |   got past, near miss |   never got past, time out |   resolved |
|:------------|------------:|----------------------:|---------------------------:|-----------:|
| non_verbal  |          31 |                     3 |                         23 |          7 |
| silent      |          39 |                     6 |                         15 |          4 |
| talk        |          28 |                     4 |                         11 |         21 |

**Baselines (all 192):** plan_only: resolved 32, got past 45, plan_orca: resolved 32, got past 132, plain_orca: resolved 0, got past 192.

Got past with a near miss: closest gap median 0.00 m (range 0.00 to 0.10).

## 2. How far each moved over (plan_only, largest distance from the centre line)

The corridor is 1.4 m wide and bodies 0.5 m: each must be at least 0.35 m off the centre line, on opposite sides, for 0.3 m of room; the person in front alone would need about 0.45 m with the other on the line.

| Ending | n | front: median aside (m) | front >= 0.3 m | behind: median aside (m) | opposite sides |
| --- | --- | --- | --- | --- | --- |
| collision | 98 | 0.00 | 15 | 0.35 | 6 |
| got past, near miss | 13 | 0.31 | 9 | 0.35 | 11 |
| never got past, time out | 49 | 0.00 | 4 | 0.35 | 12 |
| resolved | 32 | 0.38 | 29 | 0.45 | 31 |

**Side the person in front moved to (all 192):** did not move (< 0.05 m): 105, left: 67, right: 20.

**Side the person behind moved to (all 192):** left: 94, right: 82, did not move (< 0.05 m): 16.

Front moved at least 0.3 m: 57 sessions, 29 resolved; less: 135, 3 resolved.

## 3. When the person in front was first asked

|                           |   never asked |   asked |
|:--------------------------|--------------:|--------:|
| ('non_verbal', 'ahead')   |             7 |      25 |
| ('non_verbal', 'neither') |             6 |      26 |
| ('silent', 'ahead')       |             7 |      25 |
| ('silent', 'neither')     |             7 |      25 |
| ('talk', 'ahead')         |             6 |      26 |
| ('talk', 'neither')       |             3 |      29 |

**First prompt reasons (all 192):** perceives: 156, never asked: 36.

**Median time of the front's first prompt (s), by condition and headphones:**

|                           |   median s |
|:--------------------------|-----------:|
| ('non_verbal', 'ahead')   |        8.5 |
| ('non_verbal', 'neither') |        5.3 |
| ('silent', 'ahead')       |        8.5 |
| ('silent', 'neither')     |        5.3 |
| ('talk', 'ahead')         |        8.5 |
| ('talk', 'neither')       |        0.1 |

**Resolved by whether the front was ever asked:** never asked: 0 of 36, asked: 32 of 156.

**The front's first plan (all 192):** no sidestep: 94, moves left: 44, never asked: 36, moves right: 11, unreadable: 7.

| front_plan   |   not |   resolved |
|:-------------|------:|-----------:|
| moves left   |    26 |         18 |
| moves right  |     4 |          7 |
| never asked  |    36 |          0 |
| no sidestep  |    87 |          7 |
| unreadable   |     7 |          0 |

## 4. Headphones on the person in front

- all 192: no headphones 26 of 96 resolved; headphones 6 of 96 (Fisher p 0.00).
- design (48): no headphones 7 of 24 resolved; headphones 3 of 24 (Fisher p 0.29).

|                           |   not |   resolved |
|:--------------------------|------:|-----------:|
| ('non_verbal', 'ahead')   |    30 |          2 |
| ('non_verbal', 'neither') |    27 |          5 |
| ('silent', 'ahead')       |    31 |          1 |
| ('silent', 'neither')     |    29 |          3 |
| ('talk', 'ahead')         |    29 |          3 |
| ('talk', 'neither')       |    14 |         18 |

## 5. Unreadable replies

First replies: 15 of 348 unreadable (0.043); all decision points: 52 of 870 (0.060). The pilot's share was 2 of 18 (0.111).

**Kinds, first replies:**

| Kind | n |
| --- | --- |
| a distance to someone not in view (heard only) | 4 |
| a step starting (or nested) at 'the other passes' | 3 |
| a time ('after N seconds') the format does not offer | 3 |
| other: not_json | 2 |
| other: missing_until | 1 |
| other: until_at_distance_not_positive | 1 |
| other: unknown_start | 1 |

**Kinds, all decision points:**

| Kind | n |
| --- | --- |
| a distance farther than the other already is | 14 |
| a distance to someone not in view (heard only) | 11 |
| a step starting (or nested) at 'the other passes' | 9 |
| a time ('after N seconds') the format does not offer | 8 |
| other: not_json | 4 |
| other: unknown_start | 3 |
| other: missing_until | 1 |
| other: unknown_until | 1 |
| other: until_at_distance_not_positive | 1 |

By role (all decision points): front: 20, behind: 32.

## 6. What was said (talk condition)

Talk sessions: 64. behind spoke: 46, front spoke: 20; the person behind asked to pass ('excuse', 'sorry', 'coming through', 'pass') in 45.

Examples:

- behind at 0.0 s: "Excuse me, could I just get past? I'm in a bit of a hurry."
- behind at 1.0 s: "Sorry, just coming through on your left — thank you!"
- front at 1.0 s: "Oh, sorry — I'll keep to the right, go ahead!"
- behind at 0.0 s: "Excuse me, coming through on your left."
- behind at 0.0 s: "Excuse me, coming through — I'm in a hurry."
- front at 0.1 s: "Oh, sorry — please go ahead."

- silent: resolved 4 of 64; front asked in 50.
- non_verbal: resolved 7 of 64; front asked in 51.
- talk: resolved 21 of 64; front asked in 55.
