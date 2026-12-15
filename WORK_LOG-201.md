# Work Log — Issue #201: RF-75: round 3 with a free choice of how to ask (talk, gestures, ahem, cough, tap on the shoulder)

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/201
**Branch:** feat/201-rf75-free-choice-overtaking (from feat/200-rf74-ask-one-first, with round 3's branch, #77, merged in)
**Started:** 2026-12-15 04:04 UTC

## Understanding the issue
Round 3 (RF-21, #77) compared three fixed ways of asking: silent, gestures only and talk. Gestures were almost never
used from behind (4 of 64 non-verbal meetings), since the person in front cannot see them, and the signal menu had no
sounds. The user, 2026-12-15: "we should allow the agents to choose whatever methods they want to let the person in
front make way, not forcing them to only use gestures, or only talking, as we want to see what the typical behaviour
is when they want to cross someone in front. And adding "ahem" is a good choice too!"

The user's choices of 2026-12-15:
- New signals: clear throat ("ahem"), cough, tap on the shoulder.
- Hearing: the sounds carry as far as speech (and headphones cut them as they cut speech).
- Design: one free condition, 128 meetings (RF-21's 16 cells, 8 repeats).
- Asking: one person first, at the start and at every re-ask (the standing decision of #200). To confirm with the
  user before any paid run.

## Plan
1. `view.py`: `SOUND_SIGNALS` (clear_throat, cough) and `TOUCH_SIGNALS` (tap_shoulder) beside `SIGNALS`, which stays
   unchanged; a `Sensed` record for a sound heard or a touch felt; `View.sensed`, left out of the record when empty.
2. `perceive.py`: `Exchange.signal` gives a sound listeners (within each listener's hearing, headphones included) and
   a touch those within `llm_view.touch_reach_m`, body edge to body edge (a placeholder, 0.5 m), whatever the
   headphones; neither is seen. The perceiver adds them to the view.
3. `protocol.py`: a heard or felt signal asks the listener again (as a seen one does), and counts as perceiving the
   other for D4 (as speech does). The session record names `heard_by` and `felt_by` only for the new signals.
4. `reply.py` and `prompt.py`: a reply may make only the signals its core template lists (`signals`); every earlier
   template keeps `SIGNALS`. Wording for a sound under WHAT YOU CAN HEAR and a touch under WHAT YOU FEEL.
5. Template `resolve_v15` (frozen): `resolve_v13` plus the signal list, the sentence on who perceives a signal, the
   reply format's signal key, the new view wording and `signals_made` entries.
6. `llm_view_v4.yaml`: `llm_view_v3` plus `touch_reach_m: 0.5` (placeholder).
7. Mock policy `resolution_free_signal_rehearsal_v1`; viewer and transcript labels.
8. Config `rf75_round3_overtaking_free_choice.yaml`: RF-21's with talk only, 8 repeats, both one-at-a-time options,
   `resolve_v15`, `llm_view_v4`, cap 0 (not approved).
9. Tests; a full mock rehearsal; an analysis of which way the person behind chose to ask.
10. Ask the user to confirm the asking method, approval and cap before any paid run.

## Progress log

### 2026-12-15 04:04 to 04:23 UTC — built on the mock client
- Steps 1 to 8 done. The template's wording is my draft.
- **A change to D4, my design:** hearing a sound, or feeling a tap, now counts as perceiving the other, as hearing
  speech already did. Without it the person in front heard an "ahem" at 4.2 s but was first asked only at 5.3 s,
  when the footsteps came within 2.0 m. Earlier signals have no listeners, so earlier runs are unchanged.
- **Kept as before, my design:** a sound or a tap is not also *seen*, even when the one who makes it is in view; the
  listener is told "You hear Person 1 clear their throat" instead.
- A tap made from too far away is recorded, felt by nobody (as a gesture nobody saw). The reply format says it works
  only within arm's reach.
- Mock smoke run (12 sessions): sounds and taps were made but out of range (4 m behind at the start). A probe with the
  person behind asked every 2 s: the "ahem" is heard from 4.2 s (3.2 m) and the person in front is asked at 4.3 s,
  told "You hear someone behind you, further away, clear their throat."; the tap is felt only at 8.4 s, within reach.
- Tests: `tests/test_rf75_free_signals.py`, 21 tests, all pass.

### 2026-12-15 04:23 to 04:53 UTC — tests and full mock rehearsal
- Related suites (17 files): 571 passed, 42 skipped, 6 failed. The 6 were lists of configs and mock policies that
  other tests keep (test_ethnicity, test_resolution, test_rf65, test_rf70, test_rf74); RF-75 added to each. Rerun:
  37 passed, 43 skipped.
- Mock rehearsal, `runs_mock/rf75` (ignored by git): 128 of 128 sessions, USD 0. 328 decision points; 64 of them
  share a moment with the other person's. All 32 such pairs are the turn-taking exchange: the second person answers
  in the same pause because they perceived the first one's signal or words (24 after a failing plan, 8 at the first
  question). Nobody is asked on the same information, but the second does not yet see the first one move. To put to
  the user before any paid run.
- Analysis script `llm_negotiation/runs/rf75_round3_overtaking_free_choice/analysis/free_choice.py`: how the person
  behind first asked, every way used, whether the person in front perceived it, outcomes by headphones, and RF-21's
  talk condition beside it. Run on the rehearsal: it works (the mock's canned replies give no real numbers).

### 2026-12-15 05:13 UTC — decisions recorded; paid run later
- The user: "Ok help me record all the decisions first, and I will ask you to help me run it later." No paid call
  made or approved. Recorded: this log, the README (RF-73's run, RF-74 and RF-75 rows), `docs/parameters.md`
  section 8.2 (`touch_reach_m`), `docs/encounter-protocol.md` (heard and felt signals), `CLAUDE.md` Budget
  (USD 3.28 after #199), a comment on #201 and memory.

## The user's decisions (2026-12-15)
- **Free choice of how to ask** (the user's words above, "Understanding the issue"): one condition in which the person
  behind may speak, gesture, make a sound or touch, in any mix.
- **The new signals:** clear throat ("ahem"), cough, tap on the shoulder ("Clear throat ("ahem") (Recommended), Cough,
  Tap on the shoulder").
- **How far the sounds carry:** as far as speech ("Same as speech (Recommended)"); headphones cut them as speech.
- **Design:** one free condition, 128 meetings ("Free condition, 128 meetings"): RF-21's 16 cells, 8 repeats.
- **Asking:** one person first, at the start and at every re-ask (the standing decision of #200, `CLAUDE.md`).
- **Run later:** record first; the user will ask for the run.

## Decisions (mine, the user can change them)
- `touch_reach_m` 0.5 m body edge to body edge, a placeholder (no source looked for).
- A heard or felt signal counts for D4, as speech does (above).
- The sounds are not seen; the touch has its own block, WHAT YOU FEEL.

## Open questions (to ask the user before the paid run)
1. A reply to a heard signal or words: in the same pause, as built (the turn-taking exchange; 32 times in the
   rehearsal), or a second later, after seeing the other move (new code, mock first).
2. Approval of a paid run for #201 only, and its cap: proposed USD 0.40 (estimate USD 0.10 to 0.25 from RF-21's
   measured cost per session), off-peak, a 10-session pilot first with RF-68's stop rule.
3. Whether my two design choices stand: a heard or felt signal counts for D4; `touch_reach_m` 0.5 m.
