# Did round 2's agents back out of the narrow stretch?

From `backing_up.py` (no model call): RF-19 and RF-68 to RF-72's decision logs and `plan_only` replays, RF-69's reasoning (thinking on), and RF-49's corridor menu for comparison. A person *walked back* if they moved at least 0.2 m back along the corridor from the furthest point they had reached. The stretch is 0.8 m wide and 4.0 m long between corridors 1.75 m wide; bodies 0.5 m wide (0.7 m with a suitcase).

## 1. How often

| Run | Set-up | Plans that walk back (first plans) | Sessions with such a plan | Sessions where someone walked back | Of those, resolved | Nobody walked back: resolved |
| --- | --- | --- | --- | --- | --- | --- |
| RF-19 | face to face inside the stretch, silent | 0 of 194 (0 of 177) | 0 of 128 | 0 | 0 of 0 | 0 of 128 (0.00) |
| RF-68 | met from its ends, silent | 1 of 1015 (0 of 247) | 1 of 128 | 0 | 0 of 0 | 33 of 128 (0.26) |
| RF-69 | silent, thinking on | 147 of 1312 (0 of 252) | 68 of 128 | 67 | 5 of 67 (0.07) | 11 of 61 (0.18) |
| RF-70 | silent, stand-off re-ask | 1 of 1090 (0 of 246) | 1 of 128 | 1 | 0 of 1 (0.00) | 34 of 127 (0.27) |
| RF-71 | silent, one at a time | 5 of 865 (0 of 235) | 1 of 128 | 1 | 0 of 1 (0.00) | 23 of 127 (0.18) |
| RF-72 | talk | 0 of 1115 (0 of 243) | 0 of 128 | 1 | 0 of 1 (0.00) | 30 of 127 (0.24) |

No first plan in any run walks back. RF-19 is the layout where backing out is the only way through (both start inside the stretch, face to face), and no plan there walks back at all.

The outcome column `backed_up_*` overstates: it counts any movement against the path's heading, so a diagonal sidestep counts. By that column: RF-19 0, RF-68 0, RF-69 69, RF-70 2, RF-71 1, RF-72 1 sessions.

## 2. RF-69 (thinking on): how the sessions ended

| Who walked back | Sessions | Resolved | Collision | Deadlock | Near miss |
| --- | --- | --- | --- | --- | --- |
| one | 42 | 4 | 17 | 19 | 2 |
| both | 25 | 1 | 12 | 12 | 0 |
| nobody | 61 | 11 | 24 | 22 | 4 |

## 3. RF-69, one person walked back: what happened next

- Sessions: 42. Where the backer started walking back (metres past their own end of the stretch; positive is inside): median 0.21; inside the stretch in 30.
- Walked back: median 0.96 m (from 0.20 to 6.54); ended a median 0.75 m before the stretch.
- The other person was inside the stretch at that moment in 3.
- Afterwards the backer stood clear (at least 0.6 m off the centre line) in 5; the other person came into the stretch in 27.

| Backer afterwards | Other person | Sessions | Resolved | Collision | Deadlock | Near miss |
| --- | --- | --- | --- | --- | --- | --- |
| stood clear | came through | 5 | 3 | 2 | 0 | 0 |
| stayed on the centre line | came through | 22 | 1 | 14 | 5 | 2 |
| stayed on the centre line | never entered | 15 | 0 | 1 | 14 | 0 |

## 4. RF-69's plans that walk back

- 147 plans in 68 sessions. By decision point (1 is the first plan; up to 6): 2: 2, 3: 24, 4: 21, 5: 45, 6: 55.
- Distance asked for: median 1.00 m (from 0.20 to 4.50).
- The step after the back-up: stand still until the other passes 98, a sidestep 45, another step 4.
- Where a sidestep follows (45 plans), it asks for a median 0.45 m (from 0.15 to 1.00); 11 ask for at least 0.6 m. A back-up and a sidestep cannot share one step (the reply format refuses it), so it takes two.

## 5. RF-69's reasoning (thinking on)

- 795 of 1643 reasonings mention backing up or walking backwards (a word count: some describe the other person, not their own option).
- 56 of those say, within the next few words, that it is not needed. Examples:

  > …4m would leave .37 wall distance? Wait current right distance .77, minus .4 = .37, half .25 clearance .12 okay. But maybe too close. 0.3 is safe. Could I also step back a bit more? Already backed. Person approaching; 4.4m away, no need. Need "at your current speeds meet 5.4s" weird if s…
  > …at 2.0 takes 1s, then need traverse 4m before she reaches x=6 at 1.54s. Only 0.54s to cover 4m impossible. So cannot beat. Could wait? Yes. Could we yield by backing up? Not needed. Stop before entrance and step aside. Since narrow starts 2m ahead, maybe step aside in wide area, maybe ri…
  > …top/slow and keep right, let her pass. But if already too close to wall, maybe no need further sidestep. We can stand still until she passes. Could also start backing up? No need. Need decide if we should continue walking slowly until we reach narrow entrance then wait? If we stand now 7…
  > …left to clear? Wall left 0.63; if already moved 0.2, left clearance ~0.43. Body half 0.25 leaves 0.18 gap. Enough, but can move a bit more maybe. Alternative: step back? But no need. Need maybe monitor other person's slowed speed, now 1.0. They haven't stopped. If they slow, perhaps the…

## 6. For comparison: RF-49's corridor menu

RF-49 (round 1's head-on corridor, issue #138) offered a fixed "step back" (0.5 m at the backing speed, 0.92 m/s) beside the sidesteps. It was chosen in 0 of 6095 readable decisions. In a corridor two people can pass, so it was never needed.
