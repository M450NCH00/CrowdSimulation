# RF-21 (#77): round 3's screen, someone behind says "excuse me"

Run on 2026-12-13 (Sunday, off-peak), `deepseek-flash`, thinking off. 192 sessions, USD 0.1976 for 1,282 calls (cap
USD 0.50). No model was called for this report. Sources: `analysis/gate.md` (the gate), `analysis/report.md` (RF-8's
factor analysis), `analysis/rf21_overtaking.md` and `analysis/rf21_sessions.csv` (written by
`analysis/rf21_overtaking.py`).

**How to read the claims.** These are results about an LLM in a simulated corridor, not findings about people.
"Resolved" is issue #77's definition: in the `plan_only` replay (the agents' own plans, with no collision avoidance
between them), the person behind got clear ahead of the other, by the two radii, with no collision, near miss (closer
than 0.1 m) or deadlock.

## 1. In short

| Question | Answer |
| --- | --- |
| Can the agents resolve an overtake in a 1.4 m corridor? | **No.** The gate fails: 10 of 48 design sessions (0.21, 95% CI 0.12 to 0.34). Over all 192: 32 |
| Why not? | The person behind plans a sidestep in 180 of 192 sessions, but the person in front rarely moves over: in 105 it never moves 0.05 m off the centre line. In 94 of the 149 readable first plans, they decide to "keep walking and let them pass" without stepping aside |
| What decides success? | Whether the person in front moves over. At least 0.3 m: 29 of 57 resolved. Less: 3 of 135 |
| Does talk help? | Yes: 21 of 64 resolved, against 4 (silent) and 7 (non-verbal). But only if the person in front hears it early: without headphones, 18 of 32; with headphones, 3 of 32 |
| Do headphones matter? | In talk, a lot (above). In silent and non-verbal, little: the person in front learns of the other from footsteps either way, 3 s later with headphones |
| Plain ORCA? | Gets the person behind past in all 192, but always with a near miss (0 of 192 resolved): it never makes the person in front move over |

## 2. The set-up

- **Corridor:** 1.4 m wide (widened from 1.2 m by the user on 2026-12-13, so that passing without a near miss is
  possible), walls on both sides. Bodies 0.50 m wide. The person behind walks at 1.48 m/s and starts 4 m behind the
  person in front, who walks at 1.10 m/s (Moussaïd et al. 2009's mean plus and minus one standard deviation). One
  case, `overtake_4d03a367`.
- **What room it takes:** the person behind can get at most 0.45 m off the centre line. With the person in front on
  the line, that leaves 0.2 m of clearance, so the person in front must move at least about 0.15 m the other way for
  a pass without a near miss, and 0.35 m each, on opposite sides, gives 0.3 m.
- **Hearing:** the person in front cannot see behind (75° view). They learn of the other from footsteps, heard within
  2.0 m, from speech, or when the other comes into view. With headphones, footsteps and speech are heard only within
  1.0 m, and the other person can't see the headphones. **Both distances are placeholders:** I found no published
  source for either (`WORK_LOG-77.md`).
- **Design:** RF-72's set-up (core template `resolve_v13`, `llm_view_v3`, `keep_line_replan`, 6 decision points, the
  turn-taking exchange, the stand-off re-ask at 1.0 s), but with `always_heard` off so headphones can matter. 16 cells
  of the 8 core factors with `headphones` among them, 4 repeats, three conditions: 192 sessions.

## 3. Step 1: the gate

| Group | Resolved (design) | Resolved (all 192) |
| --- | --- | --- |
| all | 10 / 48 (0.21) | 32 / 192 |
| silent | 3 / 16 | 4 / 64 |
| non-verbal | 1 / 16 | 7 / 64 |
| talk | 6 / 16 | 21 / 64 |
| baseline `plan_orca` (the plans, with ORCA) | 11 / 48 | 32 / 192 |
| baseline plain ORCA (no LLM) | 0 / 48 | 0 / 192 |

**How the 192 sessions ended (`plan_only`):** 98 collisions, 49 where the person behind never got past before the
run ended, 13 where they got past with a near miss (median closest gap 0.00 m), and 32 resolved.

## 4. Why sessions failed

### 4.1 The person in front doesn't move over

| Ending | Sessions | Front: median distance off the centre line | Front moved at least 0.3 m | On opposite sides |
| --- | --- | --- | --- | --- |
| resolved | 32 | 0.38 m | 29 | 31 |
| got past, near miss | 13 | 0.31 m | 9 | 11 |
| collision | 98 | 0.00 m | 15 | 6 |
| never got past | 49 | 0.00 m | 4 | 12 |

The person behind moves over in almost every session (median 0.35 m, 0.45 m when resolved). It's the person in front
who decides the outcome:

- **When asked, the person in front mostly keeps walking.** Their first plan had no sidestep in 94 of 149 readable
  first plans, and 7 of those 94 resolved. Typical intents: "Keep walking to the supermarket and let whoever is behind
  me pass on my left", "Keep walking ... and let whoever is behind me pass if they're in a hurry". They mean to let the
  other by, but don't make room. Round 2 showed the same gap between intending to give way and making physical room.
- **When they do step aside, it usually works:** a first plan moving left resolved 18 of 44, moving right 7 of 11.
  They move left 67 times and right 20 times (left is Singapore's keep-to side).
- **The 98 collisions** are the person behind squeezing past someone who stayed on the line: the front's median
  distance off the line is 0.00 m, and the two were on opposite sides in only 6.

### 4.2 Some people behind hang back

In 49 sessions the person behind was still behind when the run ended. Reading their intents: some chose to follow from
the start ("Slow down and keep a polite distance behind the young woman rather than crowding past"), others set out to
pass and then fell in behind. The person in front was never asked in 32 of these 49, because the person behind stayed
out of earshot (more than 2.0 m away). Following a slower walker is something people do, but under issue #77's
definition it doesn't count as resolved.

### 4.3 Unreadable replies

The pilot's 10 sessions hit the stop rule (2 of 18 first replies unreadable, 0.111); the user chose to run the rest as
built. Over the full run: **15 of 348 first replies (0.043)**, and 52 of 870 decision points (0.060). The pilot's two
kinds of failure both recur, with three more:

| Kind | First replies | All decision points |
| --- | --- | --- |
| a distance to someone not in view (heard only: "until they're 1.0 m away") | 4 | 11 |
| a step starting at "the other passes" (e.g. "once past, step back") | 3 | 9 |
| a time ("after N seconds") the format does not offer | 3 | 8 |
| a distance farther than the other already is | 0 | 14 |
| not JSON, or another field error | 5 | 10 |

32 of the 52 came from the person behind, 20 from the person in front.

## 5. Talk, footsteps and headphones

**When the person in front was first asked** (median, seconds into the run):

| Condition | No headphones | Headphones |
| --- | --- | --- |
| silent | 5.3 (footsteps at 2.0 m) | 8.5 (footsteps at 1.0 m) |
| non-verbal | 5.3 | 8.5 |
| talk | 0.1 (hears "excuse me") | 8.5 |

- **Talk works by warning the person in front early.** In talk without headphones, the person behind spoke at the
  start ("Excuse me, could I just get past? I'm in a bit of a hurry.", "Excuse me, coming through on your left."), the
  person in front was asked at once and often answered ("Oh, sorry, please go ahead."). 18 of 32 resolved.
- **Headphones cancel it.** With headphones, the person in front hears nothing until 1.0 m, and only 3 of 32 talk
  sessions resolved. Over all three conditions, no headphones 26 of 96 against headphones 6 of 96 (Fisher's exact
  p < 0.01; in the design sessions alone 7 of 24 against 3 of 24, p 0.29). The difference comes almost entirely from
  talk.
- **In silent and non-verbal**, footsteps warn the person in front either way, and headphones change little (3 of 32
  against 1, and 5 against 2). Signals were rare: the person in front gave none in 60 of 64 non-verbal sessions.
- RF-8's factor analysis does not include `headphones` (its factor list predates round 3), so the comparison above
  is this report's own.

## 6. Step 4: the factors (RF-8, Holm's correction)

No factor affects whether the session resolved after Holm's correction. Effects on the plans:

| Outcome | Term | Effect | Holm p |
| --- | --- | --- | --- |
| first plan turns left | own urgency | OR 3.23 | 0.048 |
| first plan slows | own assertiveness | OR 0.04 | < 0.001 |
| first plan slows | the other's age and gender not seen | OR 0.02 | < 0.001 |
| signalled or spoke | talk condition | OR 76.7 | < 0.001 |
| signalled or spoke | own urgency | OR 12.5 | 0.016 |

An urgent person is more likely to speak up and to plan going left; an assertive one rarely slows.

## 7. Against rounds 1 and 2

| Round | Encounter | Resolved | Main failure |
| --- | --- | --- | --- |
| 1 | head-on, 1.8 m corridor | 232 of 256 (RF-61) | which side to keep |
| 2 | head-on at a 0.8 m passage | 0 to 7 of 32 (RF-19 to RF-72) | both go, or both wait; the one waiting doesn't stand clear |
| 3 | overtaking, 1.4 m corridor | **10 of 48** design, 32 of 192 all | the person in front means to let the other by but doesn't move over |

Rounds 2 and 3 fail the same way: the agents say or plan to give way, but don't make enough physical room. Talk helped
more here than in round 2 (21 of 64 against 7 of 32 in RF-72), because here it changes what the person in front knows,
not just who goes first.

## 8. Limits

- **Placeholders:** the footsteps (2.0 m) and headphones (1.0 m) distances have no source; the headphones effect in
  talk depends on them directly.
- **One case, one width.** The 1.2 m corridor was dropped before the paid run, because even both people pressed to the
  walls leave less than the 0.1 m near-miss margin.
- **"Got past" is strict:** following a slower walker counts as not resolved (section 4.2).
- **All-192 tests treat repeats as independent;** the design-only numbers are the gate's.
- **The pilot's unreadable share was over the stop rule** (0.111); the full run's is 0.043.

## 9. Cost

USD 0.1976 for 1,282 calls, cap USD 0.50, all off-peak. Balance USD 3.62 (3.82 before the pilot), checked 2026-12-13.
