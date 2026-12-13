# RF-72: round 2's passage in the talk condition (thinking off)

Issue #195, track #55. Paid run approved by the user for this issue only, cap USD 0.60 (`CLAUDE.md`, pending item 1).
Run on Saturday 2026-12-12, off-peak all day: a pilot of 10 sessions (12:31 to 12:39 UTC), then the other 118 (12:40 to
about 14:25 UTC). Measured cost **USD 0.3414** over 1,869 calls (pilot 0.0283, the rest 0.3131), with no failed call and
nothing booked at an upper bound. The ledger records no fingerprint for these calls. Balance USD 4.16 before,
**USD 3.82** after. The process is in `WORK_LOG-195.md`. Tables: `analysis/gate.md`, `analysis/report.md`
(`python -m analysis`, RF-8), and `analysis/rf72_talk.md` (`analysis/rf72_talk.py`, paired with RF-70 by session).

## In short

- **Talk did not help the passage.** The gate fails: **7 of 32 first runs (0.22)**, the same as RF-70 (silent) and
  RF-68. Paired with RF-70's design sessions, 3 were lost and 3 gained (p 1). Over all 128 sessions, 30 resolved
  against RF-70's 34 (25 lost, 21 gained, p 0.66). Neither difference is significant.
- **They did talk, and often agreed in words.** Someone spoke in 115 of 128 sessions (531 messages). In 53 sessions one
  person's first message asked to go ("Excuse me, coming through") and the other's offered to give way ("Of course, go
  ahead, I'll make room").
- **The words were not carried out.** Of those 53 sessions only **14 resolved**. In 26 of them the one who said "go
  ahead" planned, at that same decision point, to move aside and keep walking, not to wait. In the other 27 the yielder
  did plan to wait, yet only 8 resolved (7 collisions, 7 near misses, 5 deadlocks).
- **Checked against positions (section 6), the waiting happens before the passage, not inside it.** I had guessed the
  yielders wait inside the 0.8 m stretch; the replays show the opposite. In all five round 2 runs (RF-68 to RF-72),
  almost every wait is just before the stretch (RF-72: 132 of 145; median 0.3 m before its end). What decides the
  outcome is whether the one who waits **steps out of the other's way**. Where exactly one person waited, before the
  stretch: if they got at least 0.6 m off the centre line, 22 of 55 resolved; if they stayed nearer, 1 of 22.
- **The one who asked usually went first**: 34 of the 53, against 4 where the yielder did. So talk settles who should go
  first; it does not make the other person stand clear of the way out.
- **No factor changes whether the pair resolves** after Holm's correction (RF-70's suitcase effect does not reach
  significance here). Two per-person effects do: someone described as holding their ground is far less likely to
  plan to slow down (OR 0.09, Holm p 0.004, 256 people), and a large suitcase moves the distance at which a step starts
  (+1.2 m), but that model rests on only 16 people and is not read.
- **Unreadable replies:** 13 of 256 first replies (0.05). Overall 194 of 1,309 decision points (0.15), up from RF-70's
  111 of 1,201; most (125) are a distance condition given when nobody is in view, RF-70's commonest reason too (57).

## 1. What was run

`configs/resolution/rf72_round2_passage_talk.yaml`: RF-70's config (RF-68's passage cases `rf68_passage_v2`, thinking
off, `keep_line_replan`, up to 6 decision points, the turn-taking exchange, `resolve_v12`, `llm_view_v2`,
`deepseek-flash`, the stand-off re-ask at 1.0 s; 128 sessions). Only the name, the cap and the condition differ: `talk`
instead of `silent` (`tests/test_rf72_passage_talk.py` checks this, and that every session pairs with one of RF-70's).
In the talk condition each reply may carry a message; under the turn-taking exchange the simulation pauses, and what one
person says is heard in full before the other is asked.

## 2. The gate and the outcomes

| | RF-68 (silent) | RF-70 (silent) | RF-72 (talk) |
| --- | --- | --- | --- |
| Gate: design sessions resolved in `plan_only` | 7 / 32 (0.22) | 7 / 32 (0.22) | **7 / 32 (0.22)** |
| All sessions resolved in `plan_only` | 33 / 128 | 34 / 128 | 30 / 128 |
| `plan_only` collisions / deadlocks / near misses | 37 / 42 / 16 | 45 / 34 / 15 | 44 / 32 / 22 |
| Run ends: passed / collision / deadlock / ORCA took over | 70 / 37 / 21 / 0 | 70 / 45 / 13 / 0 | 67 / 44 / 15 / 2 |
| `plan_orca`, design sessions | (RF-68's report) | 11 / 32 | 7 / 32 |
| Decision points per session | 8.6 | 9.4 | 10.2 |
| Decision points logging `standoff` (sessions) | | 92 (28) | 66 (22) |

By geometry, the asymmetric start (1 m and 3 m from the stretch) resolved 5 of 16 and the symmetric one (2 m each) 2 of
16. Who passed first follows who is nearer, as in RF-68 to RF-71: agent 0 in 62 sessions, agent 1 in 9, nobody in 57.

## 3. What was said

Each person's first message, read by keywords (`rf72_talk.py`: "go ahead", "after you", "I'll give you room" and the
like count as giving way; "coming through", "let me pass", "can I squeeze past" and the like as asking to go):

| First message | People |
| --- | --- |
| gives way | 87 |
| asks to go | 76 |
| neither (a greeting, a thank-you, "shall we pass carefully?") | 60 |
| both | 2 |

| The pair's first messages | Sessions |
| --- | --- |
| one asks to go, the other gives way | 53 |
| one gives way, the other neither | 24 |
| nobody spoke | 13 |
| both neither | 12 |
| one asks to go, the other neither | 10 |
| both ask to go | 5 |
| both give way | 4 |
| other | 7 |

Checked by hand on 21 first messages drawn at random: the keyword reading matched mine in 20; the other ("Terima kasih,
nak. Jalan terus.", Malay for "Thank you. Go straight on.") was read as neither, and could be either.

## 4. When they agreed in words

The 53 sessions where one asked to go and the other offered to give way, by each person's plan at the decision point of
their first message ("waits": stops, with or without moving aside, or backs up; "goes": walks on, or moves aside and
keeps walking; RF-68's classes):

| The yielder's plan | The asker's plan | Sessions | Resolved |
| --- | --- | --- | --- |
| goes | goes | 26 | 6 |
| waits | goes | 27 | 8 |
| **all** | | **53** | **14** |

| Who passed first (`plan_only`) | Sessions | Resolved |
| --- | --- | --- |
| the one who asked | 34 | 12 |
| nobody | 15 | 0 |
| the one who gave way | 4 | 2 |

Over every session, each pair's plans at their first decision point after someone had spoken: both go in 70, one goes
and one waits in 31, both wait in 4, one unreadable in 10.

A typical failure (session `T_bottleneck_8a3b1bd7_d9f4d641_r3`, a collision): "Excuse me, sorry, just coming through."
answered 1 s later by "No problem, go ahead.", with the second person's plan a 0.3 m sidestep at 0.4 m/s, then on at
0.5 m/s "until the other passes"; the first stepped 0.5 m aside and kept walking at 0.7 m/s.

## 5. What this means, and what next

- **The model can say the right thing; its plans do not follow.** The talk is what people say at a narrow passage, and
  the one who asks to go usually does go first. But half the yielders did not plan to stop, and those who did usually
  stopped at the mouth of the passage, too near the line the other walks out along.
- **Waiting before the narrowing is not what is missing.** The agents already stop before the stretch in every run.
  What fails is the step aside: a 0.3 to 0.5 m sidestep from the centre leaves them in the way, although the corridor at
  each end is 1.75 m wide. Even standing clear is not enough on its own: of the 33 such sessions in RF-72 that did not
  resolve, 13 passed with a near miss (closer than 0.1 m), 8 collided and 12 ended stuck.
- **Across RF-68 to RF-72, no change in the protocol or the condition lifts the gate above 7 of 32**: thinking on
  (RF-69, 3), the stand-off re-ask (RF-70, 7), re-asks one at a time (RF-71, 5), and talk (RF-72, 7).
- **Possible next steps,** each a new decision for the user:
  1. Close round 2 here: silent or talking, LLM agents do not take turns at a narrow passage in this set-up. One of
     them usually waits before the passage, but stands in the way of the one coming out. That is an answer to Step 1.
  2. A menu option "wait before the narrowing until the other has come out" would add little as worded, since they
     already wait there. One that also says "stand aside, clear of the way out" (or a sidestep amount that reaches the
     wall) would test whether the step aside is the obstacle: a new template version and a paid run, about USD 0.3.
  3. Talk with thinking on (about USD 4): RF-69's agents did plan to wait, but in RF-69 the lone waiters stood clear
     in only 2 of 43 sessions, so talk would decide who waits without fixing where.
- **Limits.** One run at temperature 1.0; between two runs of the same sessions about a quarter change outcome either
  way. The message classes come from a keyword reading checked by hand on 21 messages only. Section 6's 0.6 m line is
  a geometric choice (two body radii and the 0.1 m margin), not a measured threshold.

## 6. Where they wait (checked against positions)

From the `plan_only` replays of RF-68 to RF-72 (`analysis/where_they_wait.py`, written to `analysis/where_they_wait.md`;
no model call). A person waits from the first step their speed stays below 0.3 m/s for at least 1.0 s before the pair
has passed; where they are then is measured along their own path from the stretch's near end. In `plan_only` the
simulation's single-file arbiter does not cap speeds (`negsim/resolution/execute.py`), so the stops are the agents' own.

| Run | Sessions where someone waited | Waits before the stretch | Waits inside it | Median position |
| --- | --- | --- | --- | --- |
| RF-68 (silent) | 110 | 135 | 13 | 0.3 m before |
| RF-69 (silent, thinking on) | 100 | 152 | 5 | 1.1 m before |
| RF-70 (silent, stand-off re-ask) | 107 | 132 | 14 | 0.3 m before |
| RF-71 (silent, one at a time) | 104 | 115 | 7 | 0.3 m before |
| RF-72 (talk) | 113 | 132 | 13 | 0.3 m before |

Sessions where exactly one person waited, by whether they got at least 0.6 m off the centre line while waiting:

| Run | Waited before, stood clear: resolved | Waited before, in the way: resolved | Waited inside: resolved |
| --- | --- | --- | --- |
| RF-68 | 24 / 58 | 3 / 12 | 0 / 2 |
| RF-69 | 1 / 2 | 10 / 41 | 0 / 0 |
| RF-70 | 25 / 52 | 1 / 15 | 0 / 1 |
| RF-71 | 18 / 59 | 1 / 23 | 0 / 4 |
| RF-72 | 22 / 55 | 1 / 22 | 0 / 4 |

RF-69 differs (10 of 41 resolved with the waiter in the way). Its waiters stopped further back (median 1.1 m before the
stretch), which may leave the one coming out room to get round them; that is not checked.
