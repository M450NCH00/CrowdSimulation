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
  did plan to wait, yet only 8 resolved (7 collisions, 7 near misses, 5 deadlocks). One reading, not checked against
  positions: the yielder steps aside and slows *inside* the passage, where a 0.8 m width leaves no room to pass.
- **The one who asked usually went first**: 34 of the 53, against 4 where the yielder did. So talk settles who should go
  first; it does not make the other person stop clear of the passage.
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
  the one who asks to go usually does go first. But "go ahead, I'll make room" is planned as making room beside the
  other, as in round 1's 1.8 m corridor, which does not exist in a 0.8 m passage. Half the yielders did not even plan
  to stop.
- **Across RF-68 to RF-72, no change in the protocol or the condition lifts the gate above 7 of 32**: thinking on
  (RF-69, 3), the stand-off re-ask (RF-70, 7), re-asks one at a time (RF-71, 5), and talk (RF-72, 7).
- **Possible next steps,** each a new decision for the user:
  1. Close round 2 here: silent or talking, LLM agents do not take turns at a narrow passage in this set-up, because
     their plans make room beside the other instead of waiting clear of the passage. That is an answer to Step 1.
  2. Test whether the reply format is the obstacle: a menu option "wait before the narrowing until the other has come
     out" (a new template version and a paid run, about USD 0.3).
  3. Talk with thinking on (about USD 4): RF-69's agents did plan to wait, so talk might decide which one.
- **Limits.** One run at temperature 1.0; between two runs of the same sessions about a quarter change outcome either
  way. The reading in section 4 (waiting inside the passage) is not checked against positions. The message classes come
  from a keyword reading checked by hand on 21 messages only.
