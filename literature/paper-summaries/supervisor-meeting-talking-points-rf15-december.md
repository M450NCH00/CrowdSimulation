# FYP meeting — round 1 since November, and decisions needed (issue #70, RF-15, December 2026)

Speaking notes for the next meeting. They cover round 1 since the November meeting: the runs after RF-40 and
your November suggestions (RF-42 to RF-67). The full summary, with the file behind every number, is
`llm_negotiation/docs/round1-results-update.md`; draft report text is `llm_negotiation/docs/interim-report-draft.md`.
Anything marked *(my view)* is my own interpretation.

**Three things to say up front:**
- **The agents now resolve a head-on meeting nine times in ten** (232 of 256), up from about half in October.
  What did it: being asked again as the encounter unfolds, and being told that the other has moved over.
- **Your left/right point was the main cause of failure,** and the literature agrees: LLMs are known to convert
  another person's left and right badly. Thinking mode fixes it on paper but brings a new failure in the corridor.
- **The best rule so far is "keep left", with Singapore's convention as its reference,** but it harms in one narrow
  flow, so nothing is promoted yet. I need decisions from you (Part 4).

---

## Part 1 — Your November suggestions, and what came of them

| Your point | What I did | Result |
| --- | --- | --- |
| 1. Try a grid | A grid corridor, 0.4 m cells, 5 lanes (RF-50 to RF-52) | Resolves 0.87; but any fixed convention resolves everything there, so it is an easy world. Kept as a test bench |
| 2. Search left/right orientation | Literature (RF-43) | A known LLM weakness (at most 55.5% correct on the FoREST benchmark); the best-supported fix takes the conversion away from the model |
| 3. Absolute positioning | Walls named by colour (RF-48, RF-49, RF-52) | Removes the left/right errors, but both agents then favour the same wall |
| 4, 5. Words and a menu instead of angles | A menu of nine described actions (RF-47, RF-49) | Resolves less than free steps (0.53 against 0.64): "carry on" becomes a common first choice, and one small step is not enough |
| 6. Share of hallucinated decisions | Hand check of 150 decisions (RF-45) | About 1 in 11 (9.3%), mostly an invented sideways move of the other |
| 7. Behave like the person, not speak like them | Planned (RF-46) | Closed without a run: the set-up had moved on; can return in a later round's talk condition |
| 8. The YC "Agents in Games" study | Read (RF-44) | Agents choose from named actions and give targets in absolute coordinates; borrowed for the menu and the grid |
| Thinking mode on | RF-53, RF-62, RF-65 | Left/right right 187 of 200 (off: 114). In the corridor, agents keep left and cite Singapore, but resolve less (188 of 256) until asked one at a time (223) |

## Part 2 — What round 1 found since November

- **Step 1: yes, in pairs.** Single decision 0.36; asked again 0.64; told the other moved over 0.80; personality as
  trait words 0.89; full description out to 10 m 0.91. Signals and talk still do not help: speech carries greetings,
  and when a side is named the listener goes the wrong way more often than not.
- **Step 2: two simple conventions.** With thinking off, a sidestep to the right (it lost its condition in
  translation). With thinking on, **keep left, citing Singapore's convention**, the first rule with a reference.
  The extractor also kept "slow and step aside for someone with a cane, a suitcase or a phone", but missed the
  clearest pattern, that the faster walker goes first.
- **Step 3: closer to people.** Both conventions pass at a human distance (0.80 to 0.91 m against 0.93 ± 0.17). Keep
  left is partly supported for Singapore (a 2026 preprint, and studies from Japan) and turns earlier when walking
  faster, as people do. The right-hand sidestep does not (opposite on that target). Keep left came closest to
  promotion, then harmed in a 1.75 m corridor with 10 people each way (more near misses on 26 of 30 seeds), while
  helping with 20 each way.
- **Step 4: the persona's wording mattered.** "Tends to hold their ground" was quoted back and decided who went
  first (OR 8.4); as "confident and assertive" the effect shrank. With a speed gap, the faster walker goes first
  (173 of 177), as published studies find. Slowing now follows the situation (a cane, a suitcase, knowing the other,
  age, a hurry), and what the agents say drives them mostly matches what does.

## Part 3 — Decisions taken since November (for your information)

All on the user's own authority, recorded in `CLAUDE.md`, #55 and the docs named.
- **1 November** — the silent condition (asked again, no signals or talk) replaces independent; signals and talk
  become a turn-taking exchange; up to 6 decision points.
- **25 November** — the grid is an add-on that changes no existing code; the menu's amounts and the absolute frame
  (AS1 to AS9, `llm_negotiation/docs/action-space.md`). The decision-point mapping (RF-41) was dropped for the grid.
- **27 November** — the grid is a test bench ("Test bench now, RF-49 tests"): its results shape the continuous
  prompt, and no grid rule is carried over (`llm_negotiation/docs/action-space.md`).
- **28 November to 7 December** — each paid run approved with its own cap (thinking mode among them); the user
  topped up the balance twice.
- **8 December** — keep left is not promoted; the 10 + 10 narrow flow, a scenario I designed, counts toward the
  verdict, for now; RF-46 closed without a run.

## Part 4 — What I need from you

1. **Budget.** Spent so far: about USD 12.66 on the negotiation work (USD 6.03 of it thinking mode), USD 12.76 with
   Phase 1. Balance USD 9.05 (8 December). The overall cap (pending item 1) is still not approved; every run had
   its own cap. Can we set an overall cap for rounds 2 and 3?
2. **Which set-up goes forward to round 2?** *(My view:* thinking off, RF-61's set-up: it resolves most, and
   thinking on costs about ten times as much a session (USD 3.05 against 0.32 for the same 272 sessions) and adds a
   new failure.)
3. **Keep left.** Does a harm in one narrow flow of my design rule it out, or should a rule be promoted with a
   stated limit (for example, "not in single-file two-way flows")? This is the promotion table's first close case.
4. **Who goes first.** The persona's wording, not the model's idea of the person, drove it. Should round 2 check
   the other persona lines (urgency, the memory note) the same way, or accept the speed result and move on?
5. **Groups and crowds.** They were run only with October's set-up (and did worse than ORCA). Run them again with
   the current set-up before the interim report, or report them as they are?
6. **For the interim report (25 January):** round 1 only, with round 2 as planned work, or should round 2 (the
   narrow passage, where no current rule applies) be in it?
7. **The portable-rules question** (pending item 5) is still open.
