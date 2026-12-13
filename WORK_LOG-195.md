# Work Log — Issue #195: RF-72: round 2's passage in the talk condition (thinking off)

**Issue:** https://github.com/M450NCH00/CrowdSimulation/issues/195
**Branch:** feat/195-rf72-passage-talk (cut from `feat/193-rf71-standoff-one-at-a-time`, PR #194, stacked on #192,
#191 and #188; this branch's PR targets #194's branch until those merge)
**Started:** 2026-12-12 12:09 UTC

## Understanding the issue
- RF-68 to RF-71 (silent): the gate stayed between 3 and 7 of 32 at the passage; no change to the re-asks gave
  turn-taking (thinking off both squeeze past, thinking on both wait).
- I first recommended a reply format accepting a step that starts at `other_passes`. Before building it I read the 71
  refused replies (RF-68, RF-70, RF-71): in all 71 the start only repeated the previous step's `until`, and 59 kept
  walking (squeezing past); 12 waited first. So it would mostly not add waiting. The user then chose talk instead
  ("Talk instead (Recommended)", 2026-12-12).

## Plan
1. Config `configs/resolution/rf72_round2_passage_talk.yaml`: RF-70's config in the talk condition (cap 0.0 until
   approved); tests; mock rehearsal; estimate.
2. The user's approval and cap; checks; a 10-session pilot with RF-68's stop rule; the rest.
3. Analysis against RF-70 (paired by session id without its condition prefix); what was said; report; PR.

## Progress log
### 2026-12-12 12:09 UTC - config and tests
- Config as planned. Base RF-70 (the stand-off re-ask on, re-asks together), not RF-71 (whose stagger did worse), so
  that RF-72 against RF-70 isolates talk. The template, `resolve_v12`, already has a talk section written for the
  turn-taking exchange; no code change.
- Session ids are RF-70's with `T_` in place of `S_` (checked with `E.plan`).
- `tests/test_rf72_passage_talk.py` (3): RF-72 is RF-70 but for name, description, cap and condition (the gate's
  threshold the same; its reason's wording says talk); the 128 sessions pair one to one with RF-70's (case, cell,
  repeat, geometry, personas); the cap matches `CLAUDE.md`. RF-72 added to `test_ethnicity`'s list of configs
  written before ethnicity's design and to RF-70's list of configs that may use the stand-off re-ask. 3 passed;
  RF-70's and RF-71's tests with it: 16 passed (one failure first: the gate's reason text, now compared by threshold).
- Mock rehearsal started (`--out runs_mock/rf72`).

### 2026-12-12 12:21 UTC - mock rehearsal

- `--out runs_mock/rf72` (12:08 to 12:21 UTC): 128 sessions completed, USD 0. 994 decisions and 256 debriefs: 9.77
  calls a session (RF-70's rehearsal: 8.47). 52 decision points carried a message; heard messages prompted again
  (`signalled`, 324). The mock's outcomes (118 collisions) say nothing about the model.
- Estimate: RF-70's real run cost USD 0.276; at 9.77 / 8.47 calls, about USD 0.32; with longer prompts once people
  talk, USD 0.30 to 0.45.
- No paid call: approval and cap not yet given.

### 2026-12-12 12:31 UTC - approval; checks before paying

- The user approved paid runs for #195 only, choosing "Approve, cap USD 0.60 (Recommended)". Recorded in `CLAUDE.md`
  (pending item 1, and the list of approved issues) and the config (`cap_usd: 0.60`); the cap tests pass (5).
- Saturday: off-peak all day. ListAgents: no other Claude session running.
- Pricing check: no change (a new row in `llm_negotiation/docs/pricing-check.md`).
- Balance: USD 4.16 (the key not printed).

### 2026-12-12 12:40 UTC - pilot; the rest started

- Pilot (`--client deepseek --confirm --limit 10`, 12:31 to 12:39 UTC): 10 sessions, USD 0.028333, projecting about
  USD 0.36 for all 128 (cap 0.60). Run ends: 6 passed, 2 collisions, 1 deadlock, 1 ORCA took over.
- Stop rule: **0 of 20** first replies unreadable; 11 of 106 decision points unreadable overall (mostly
  `until_at_distance_with_nobody_in_view`, 2 `other_passes` starts, 2 `sidestep_standing_still`).
- What was said: in 8 of 10 sessions someone spoke, mostly one person asking to come through and the other offering to
  make room ("Excuse me, coming through" / "Of course, go ahead, I'll make room").
- The other 118 sessions started in the background, no `--limit`.

### 2026-12-12 14:30 UTC - run finished; analysis and report

- The other 118 sessions (12:40 to about 14:25 UTC): all 128 completed, USD 0.341387 in all (the rest 0.313054), 1,869
  calls, no failed call. Balance **USD 3.82** (the key not printed), recorded in `CLAUDE.md`, Budget.
- `python -m analysis` (RF-8) and `python -m analysis.gate`: **the gate fails, 7 of 32** (0.22), the same as RF-70.
  Holm: no effect on resolution; holding ground lowers planning to slow (OR 0.09); a load effect on 16 people not read.
- `analysis/rf72_talk.py`: paired with RF-70, 3 lost and 3 gained on the design (p 1), 25 lost and 21 gained over all 128
  (p 0.66). Someone spoke in 115 sessions; in 53 one asked to go and the other gave way, 14 resolved; the yielder planned
  to keep walking in 26 of the 53. Keyword reading checked by hand on 21 first messages (20 agree, 1 ambiguous).
- Report: `runs/rf72_round2_passage_talk/comparison_report.md`. README row added.

### 2026-12-12 15:23 UTC - repo checks; PR

- RF-72's tests with RF-71's, RF-70's, `test_resolution`, `test_encounter_protocol`, `test_rf65_stagger`,
  `test_ethnicity`, `test_llm` and `test_repo_hygiene` (14:31 to 15:23 UTC): **255 passed, 35 skipped**, none failed.
- PR opened into `feat/193-rf71-standoff-one-at-a-time` (stacked on #194).

### 2026-12-13 02:14 UTC - where they wait, checked against positions

- `analysis/where_they_wait.py` (no model call) on the `plan_only` replays of RF-68 to RF-72. The report's unchecked
  reading ("the yielder waits inside the stretch") was **wrong**: almost every wait is just before the stretch (RF-72:
  132 of 145, median 0.3 m before its end). What matters is the step aside: with one waiter, 22 of 55 resolved when they
  got at least 0.6 m off the centre line, 1 of 22 when not. In `plan_only` the arbiter does not cap speeds, so the
  stops are the agents' own. Report (new section 6, corrected bullets and next steps) and README row updated.

## Open questions / risks
- Talk with `resolve_v12` has not had a paid run before (RF-40's talk used `resolve_v9`); the pilot checks it.
