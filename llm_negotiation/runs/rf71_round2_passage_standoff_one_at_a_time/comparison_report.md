# RF-71: round 2's passage with the stand-off re-ask and re-asks one at a time (thinking off)

Issue #193, track #55. Paid run approved by the user for this issue only, cap USD 0.50 (`CLAUDE.md`, pending item 1).
Run on Saturday 2026-12-12, off-peak all day: a pilot of 10 sessions (08:09 to 08:19 UTC), then the other 118 (08:20 to
10:00 UTC). Measured cost **USD 0.2428** (pilot 0.0190, the rest 0.2238, as the runner reported). The ledger holds
USD 0.2534 over 1,385 calls: 9 calls failed on a network error (`URLError`, Errno 11001, a name lookup failure on this
machine) and are booked at an upper-bound peak price, USD 0.0296 together. Every call that returned gave the fingerprint
`bc19ba97cbe016479903222bb1578db6` (RF-68's and RF-70's). Balance USD 4.39 before, **USD 4.16** after. The process is in
`WORK_LOG-193.md`. Tables: `analysis/gate.md`, `analysis/report.md` (`python -m analysis`, RF-8),
`analysis/compare_rf70_round2_passage_standoff_silent.md` and `analysis/compare_rf68_round2_passage_from_ends_silent.md`
(`python -m analysis.compare`, the 32 design sessions paired), and `analysis/rf71_one_at_a_time.md`
(`analysis/rf71_one_at_a_time.py`, all 128 sessions and the stand-offs).

## In short

- **Asking one at a time did not help; it made the passage slightly worse.** The gate fails: **5 of 32 first runs
  (0.16)**, against 7 of 32 in RF-70 and RF-68. Paired with RF-70's design sessions, 5 were lost and 3 gained
  (p 0.73). Over all 128 sessions, 23 resolved against RF-70's 34 and RF-68's 33 (paired with RF-70: 26 lost, 15
  gained, p 0.12). Neither difference is significant.
- **Fewer stand-offs, more collisions.** Run-level deadlocks fell again (21 in RF-68, 13 in RF-70, **6** here), but
  collisions rose (37, 45, **54**). The stand-off re-ask fired at 20 decision points in 7 sessions (RF-70: 92 in 28).
- **Where agents were staggered at a stand-off, the second did not simply follow the first.** Of 12 stand-offs, 2 had
  both go, 1 had one go and the other wait, 1 had both wait, 4 had an unreadable reply, and in 4 the other was not asked
  again. That is too few
  to say whether seeing the first one's move changes the second one's choice.
- **The collisions changed kind.** In RF-70, 32 of 45 collisions ended with both agents' last readable plans going
  through. Here 35 of 54 did, and **18** ended with one going and the other having decided to wait (RF-70: 8). One
  reading, not checked against positions: with the other's re-ask 1.0 s later, a decision to give way comes too late
  in a stretch this short. At about 1.3 m/s, 1.0 s is about 1.3 m of an 8.0 m approach.
- **No factor survives Holm's correction.** RF-70's suitcase effect does not reach significance here.
- **Unreadable replies:** 21 of 256 first replies (0.08); 15 of them are a step starting `other_passes`, which the
  reply format does not offer. The first prompt is the same in RF-70 and RF-71 (staggering only affects re-asks), so
  the rise from RF-70's 10 is chance between runs. Overall 103 of 968 decision points (0.11), 2 of them lost to the
  network error.

## 1. What was run

`configs/resolution/rf71_round2_passage_standoff_one_at_a_time.yaml`: RF-70's config (RF-68's passage cases
`rf68_passage_v2`, silent, thinking off, `keep_line_replan`, up to 6 decision points, the turn-taking exchange,
`resolve_v12`, `llm_view_v2`, `deepseek-flash`, the stand-off re-ask at 1.0 s; 128 sessions). Only the name, the cap,
`protocol.reask_one_at_a_time: true` and `protocol.reask_delay_s: 1.0` differ
(`tests/test_rf71_standoff_one_at_a_time.py` checks this). With both options on, when both people are due a re-ask
(a stand-off, or any other D5 reason), one of them, drawn per session, is asked first, and the other 1.0 s later, once
the first one's new plan has started (RF-65's options, issue #178).

## 2. The gate and the outcomes

| | RF-68 | RF-70 | RF-71 |
| --- | --- | --- | --- |
| Gate: design sessions resolved in `plan_only` | 7 / 32 (0.22) | 7 / 32 (0.22) | **5 / 32 (0.16)** |
| All sessions resolved in `plan_only` | 33 / 128 | 34 / 128 | 23 / 128 |
| `plan_only` collisions / deadlocks / near misses | 37 / 42 / 16 | 45 / 34 / 15 | 54 / 34 / 17 |
| Run ends: passed / collision / deadlock | 70 / 37 / 21 | 70 / 45 / 13 | 68 / 54 / 6 |
| `plan_orca`, design sessions | (RF-68's report) | 11 / 32 | 7 / 32 |
| Decision points per session | 8.6 | 9.4 | 7.6 |
| Re-asks (after the first two) per session | | 7.4 | 5.6 |

In RF-70, 369 pairs of consecutive re-asks to the two people came at the same moment. In RF-71, none did; most came
1.0 s apart (240), as designed.

## 3. The stand-offs

| | RF-70 | RF-71 |
| --- | --- | --- |
| Decision points logging `standoff` | 92 | 20 |
| of them with no other reason | 90 | 13 |
| Sessions where it fired | 28 | 7 |

| First asked, then the other (within 1.5 s) | RF-70 | RF-71 |
| --- | --- | --- |
| goes, then goes | 28 | 2 |
| goes, then waits | 1 | 1 |
| one or both unreadable | 17 | 4 |
| the other not asked again | 0 | 4 |
| waits, then waits | 0 | 1 |
| **Stand-offs** | 46 | 12 |

"Goes" is a plan that walks on, or moves aside and keeps walking; "waits" stops, with or without moving aside, or backs
up (RF-68's first-plan classes). In RF-71, the second person is asked 1.0 s after the first, unless the encounter ends
first or the second has no decision point left: that is the "not asked again" row. In `plan_only`, the 7 sessions with a
stand-off ended in 6 deadlocks and 1 collision.

## 4. The collisions

| Collisions: both agents' last readable plans | RF-68 | RF-70 | RF-71 |
| --- | --- | --- | --- |
| both go | 26 | 32 | 35 |
| one goes, one waits | 9 | 8 | 18 |
| both wait | 2 | 5 | 1 |
| **collisions** | 37 | 45 | 54 |

The rise is in collisions where one person had decided to wait. In every collision, both agents had been re-asked at
least once.

## 5. What this means, and what next

- **Staggering re-asks does not supply turn-taking in the passage.** In round 1's wide corridor (RF-65), asking one at
  a time stopped the pavement dance, where both changed side at once. Here it does not help: fewer sessions resolve,
  and the stand-offs it was meant to break mostly do not form.
- **Neither of the protocol changes fixes round 2.** RF-70's stand-off re-ask closed a gap in the protocol, and RF-71's
  stagger removes the simultaneous answers, but the agents' plans still do not include waiting for the other to pass
  and then going (the plan the reply format refuses as `other_passes` is the closest). Across RF-68, RF-69, RF-70 and
  RF-71, the gate stays between 3 and 7 of 32.
- **Possible next steps,** each a new decision for the user, and the first two would need a paid run:
  1. Talk or gestures on the same cases: the turn-taking exchange already lets one person say "after you".
  2. A reply format that accepts a step starting when the other has passed (`other_passes`). That needs a new
     template version, since templates are frozen. It is the plan 15 of the 21 unreadable first replies tried to make.
  3. Close round 2 here and move on: the result that silent LLM agents do not take turns at a narrow passage, with
     thinking on or off and with either re-ask change, is itself an answer to Step 1.
- **Limits.** One run at temperature 1.0; between two runs of the same sessions, about a quarter change outcome
  either way, so the 11-session drop over all 128 is within what chance can give (p 0.12). The reading in section 4 (a
  late decision to give way) is not checked against the agents' positions. The counts in sections 3 and 4 come from a
  hand-written classification (`rf71_one_at_a_time.py`); the stand-off pairing reproduces RF-70's report (46
  stand-offs, 28 both going).
