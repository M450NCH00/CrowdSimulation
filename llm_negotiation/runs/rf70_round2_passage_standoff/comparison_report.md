# RF-70: round 2's passage with the stand-off re-ask (thinking off)

Issue #190, track #55. Paid run approved by the user for this issue only, cap USD 0.50 (`CLAUDE.md`, pending item 1).
Run on Saturday 2026-12-12, off-peak all day: a pilot of 10 sessions (05:08 to 05:15 UTC), then the other 118 (05:16 to
06:37 UTC). Spent **USD 0.2761** over 1,631 calls (`cost.json`; the ledger agrees). Every call was off-peak, finished
with `stop`, and returned the fingerprint `bc19ba97cbe016479903222bb1578db6` (RF-68's). Balance USD 4.66 before,
**USD 4.39** after. The process is in `WORK_LOG-190.md`. Tables: `analysis/gate.md`, `analysis/report.md`
(`python -m analysis`, RF-8), `analysis/compare_rf68_round2_passage_from_ends_silent.md` (`python -m analysis.compare`,
the 32 design sessions paired with RF-68) and `analysis/rf70_standoff.md` (`analysis/rf70_standoff.py`, all 128
sessions and the stand-off re-asks).

## In short

- **The stand-off re-ask works as built, but it does not raise the resolution rate.** The gate gives the same result as
  RF-68: **7 of 32 first runs (0.22)**, failing again. Of the design sessions, 4 were lost and 4 gained (p 1.0). Over
  all 128, 34 resolved against RF-68's 33.
- **It turns deadlocks into collisions.** Run-level deadlocks fell from 21 to 13, and collisions rose from 37 to 45. In
  `plan_only`, deadlocks went from 42 to 34 and collisions from 37 to 45.
- **Why: asked at the same moment, both agents choose to go.** The re-ask fired at 92 decision points in 28 sessions;
  90 of them had no other reason. In every one of those stand-offs, both agents were asked at once. In 28 of the 46
  stand-offs, both answered with a plan that walks on. In 16 more, one walked on and the other's reply was unreadable.
  In 1 or 2, one waited. With thinking on, both chose to wait (RF-69); asked again on the same state, both now go. It
  mirrors round 1's pavement dance (RF-62), where both changed side at once. There, asking them one at a time
  (RF-65) was the fix.
- **No deadlock now ends unasked:** 0 of 13 run-level deadlocks have only the first two decision points (RF-68: 0 of
  21; RF-69, thinking on: 12 of 48). The gap RF-69 found is closed in this set-up. Thinking off, RF-68 had none of
  these deadlocks to begin with.
- **RF-68's factor result holds:** when person 1 pulls a suitcase, fewer sessions resolve (OR 0.12, 95% CI 0.04 to
  0.35, Holm p 0.028). New: when person 1 is assertive, there are fewer decision points (coefficient -1.6, Holm p <
  0.001).
- **Unreadable replies:** 10 of 256 first replies (0.04), and 111 of 1,201 decision points (0.09). At a stand-off
  re-ask, 17 of 92 were unreadable, all for one reason: a step `until` N metres apart when nobody is in view (the
  agent standing aside has turned away from the other).

## 1. What was run

`configs/resolution/rf70_round2_passage_standoff.yaml`: RF-68's config (`rf68_passage_v2`, silent, thinking off,
`keep_line_replan`, up to 6 decision points, the turn-taking exchange, `resolve_v12`, `llm_view_v2`,
`deepseek-flash`; 8 core factors in 16 cells, 2 layouts, every cell 4 times: 128 sessions). Only the name, the cap and
`protocol.standoff_reask_s: 1.0` differ (`tests/test_rf70_standoff_reask.py` checks this). With the option on, once
every encounter member who has not arrived has been still for 1.0 s, each one is asked again, whatever is predicted.
This only happens if 1.0 s has also passed since that member's own last prompt (`docs/resolution.md`, D5's
amendment). The agent's prompt does not change.

## 2. The gate and the outcomes

| | RF-68 | RF-70 |
| --- | --- | --- |
| Gate: design sessions resolved in `plan_only` | 7 / 32 (0.22) | 7 / 32 (0.22) |
| All sessions resolved in `plan_only` | 33 / 128 | 34 / 128 |
| `plan_only` collisions / deadlocks / near misses | 37 / 42 / 16 | 45 / 34 / 15 |
| Run ends: passed / collision / deadlock | 70 / 37 / 21 | 70 / 45 / 13 |
| `plan_orca`, design sessions | (RF-68's report) | 11 / 32 |
| Decision points per session | 8.6 | 9.4 |

Paired over all 128 sessions: 16 resolved in both, 17 in RF-68 only, 18 in RF-70 only (McNemar p 1). With
temperature 1.0, about a quarter of the sessions change outcome between two runs either way.

## 3. The stand-off re-asks

| In the 28 sessions with a stand-off re-ask | RF-70 | RF-68, same sessions |
| --- | --- | --- |
| resolved | 7 | 5 |
| collision | 3 | 13 |
| deadlock | 14 | 6 |
| near miss | 4 | 4 |

These sessions are the ones that reached a stand-off in RF-70. In RF-68, the same sessions had more collisions and
fewer deadlocks. So reaching a stand-off depends on how the run went, and these columns do not compare like with like.
What the agents did when asked is clearer:

| Both agents' plans at one stand-off (46 stand-offs) | Count |
| --- | --- |
| both walk on (either straight, or moving aside and walking) | 28 |
| one walks on, the other's reply unreadable (it carries on waiting) | 16 |
| one stops, one walks on or is unreadable | 2 |

An example is `S_bottleneck_717becf7_8f8bf1a6_r1`. Both are still at 3.0 s, are asked together, and both plan to go
through ("keeping right" and "keeping to the middle of the gap"). At 4.0 s they are both still again and are asked
again. One reply is unreadable (a step `until` a distance with nobody in view), so that agent carries on its last plan.
The other "get[s] into the narrow stretch", and they pass at 8.8 s.

## 4. What this means, and what next

- **The protocol gap is fixed.** In the first set-up tried, with thinking off, the re-ask worked as designed: no
  stand-off ended unasked. The agents did not use the extra chance to take turns, though. Asked at the same moment on
  the same state, each one decides that the other is waiting and that it may go.
- **The obvious next step** is to combine the stand-off re-ask with RF-65's re-asks one at a time
  (`protocol.reask_one_at_a_time`, both already built and compatible). At a stand-off, one agent would be asked first,
  and the other 1.0 s later, once it can see the first one's move. Thinking on (RF-69's set-up) is where the
  stand-offs come from, and there both waited; thinking off, both go. Both runs point the same way: the agents
  mirror each other when asked together. That would be a new paid run, with the user's approval and a cap: about
  USD 0.3 thinking off, about USD 4 thinking on.
- **Limits.** This is one run at temperature 1.0, and the session-level changes go both ways (17 lost, 18 gained),
  so a difference of one session in the totals means nothing. The counts in section 3 come from a hand-written
  classification (`rf70_standoff.py`, RF-68's plan classes). The run-level end and `plan_only` count deadlocks
  differently (`plan_only` replays the plans without a run-level stop).
