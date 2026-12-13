# Work log: issue #77 (RF-21), round 3: someone behind says "excuse me"

Branch `feat/77-rf21-round3-overtaking`, from `main` after round 2's PRs were merged (2026-12-13). Track #55.

## Decisions

The user closed round 2 on 2026-12-13 and asked to start round 3 ("Yes do that", to: merge round 2's PRs, write round 2
up, close RF-13, and start building round 3 on the mock client). Accepted in that answer, as I proposed them:
- **Conditions:** silent, non-verbal and talk (RF-40's), so how much talk helps is the finding.
- **Set-up:** round 2's (`resolve_v12` family, `llm_view_v2`, `keep_line_replan`, up to 6 decision points, the
  turn-taking exchange, `deepseek-flash`), thinking off.
- **Headphones unseen** by the person behind: a hearing change only, so no per-person line is needed in the prompt.
- **Measure how far people step aside**, not only whether they do (round 2's lesson).

Chosen by the user on 2026-12-13 (AskUserQuestion, all four recommended options):
- **Corridor width 1.2 m only** [design]: passing needs the person in front to move almost to one wall (two bodies of
  0.5 m and the 0.1 m margin need 1.1 m). One geometry, as the lean screen asks.
- **Footsteps heard from behind within 2.0 m** [placeholder]: no published distance found; to look for a source
  before the paid run. Off by default, so earlier configs do not change.
- **Headphones cut hearing to 1.0 m** [placeholder], for speech and footsteps: `heard_close_m`, the distance people
  choose to talk at (Pearsons et al. 1977).
- **A new step condition "until they have moved aside"** for the person behind, in a new template version.
  "I have passed them" and "they have passed me" are covered by the existing `other_passes`.

`reason_given` (the person behind has an urgent errand or none) is the existing core factor `urgency` on person 0.

## Plan

1. New avoidance scenario `corridor_overtaking` (a new file; one line in the registry and in `rulegen/cases.py`).
2. Scenario config, source runs (plain ORCA) and the case set.
3. A resolution plug-in `overtaking` (new module, one line in the plug-in registry) with its own frozen template and
   the event `they_have_moved_aside`.
4. Footsteps and headphones: hearing footsteps from behind (a new `llm_view_v3`, off unless set) and a per-person
   hearing range for the person in front.
5. A core template version that offers the new step condition.
6. The screening config (8 factors in 16 cells, 1 geometry, the exact-repeat set, the gate fixed before the run), tests
   that earlier configs behave as before, and a mock rehearsal of every trigger path, headphones on and off, every event.
7. Pilot and screening are paid: each needs the user's approval and cap in `CLAUDE.md` first.

## Log

### 2026-12-13 02:43 UTC - decisions recorded; plan

### 2026-12-13 02:53 UTC - stage 1: the corridor, the cases and the plug-in

- New avoidance scenario `corridor_overtaking` (`negsim/scenarios/corridor_overtaking.py`): issue #26's overtaking with
  two walls; one line each in `scenarios/registry.py` and `rulegen/cases.py` (short name `overtake`).
- `configs/scenarios/corridor_overtaking_v1.yaml`: 1.2 m wide, headway 4.0 m, 40 m, speeds 1.48 and 1.10 m/s
  (overtaking.yaml's). Plain ORCA source runs (`configs/cases/rf21_source_corridor_overtaking.yaml`, 2 repeats): both
  completed, the faster past at 13.2 s, with a near miss (min separation about 0). Case set `rf21_overtaking_v1`: one
  case, `overtake_30b75d35`.
- New scenario template `scenario_overtaking_v1` (frozen in the manifest): passing's place lines; events `other_passes`
  (reworded: "until one of you has passed the other"), `other_stops`, and the new `they_have_moved_aside`. The core
  template does not change: the reply format lists the scenario's events.
- New plug-in `overtaking` (`negsim/resolution/scenarios/overtaking.py`, one line in the plug-in registry), a
  `PassingScenario` with `they_have_moved_aside` (room beside the partner for this agent's body and the 0.1 m margin,
  measured square to the partner's direction to the nearest wall) and outcome columns `max_aside_m_<agent>`.
- **Design choice:** round 3 needs `protocol.always_heard: false`. Round 1 and 2 (from RF-40) let everyone in the
  encounter hear a message whatever the distance; here hearing range is the point (headphones), so it is off.
- Mock smoke test (48 sessions, the three conditions, `runs_mock/rf21_smoke`): every session completed. As expected
  before footsteps exist, the person in front is never asked in silent or non-verbal.

### 2026-12-13 02:55 UTC - stage 2 planned: footsteps and headphones

What the code has and lacks (read before building):
- The person in front is already asked only once D4 holds for them (sees the other, or hears them speak to them);
  hearing speech already has a range (`llm_view.hearing_range_m`, 3.2 m), and `surroundings` already sets it for a
  whole session (`factors.hearing_range_m`). Footsteps do not exist, and hearing is the same for everyone.
- **Headphones cannot be a core factor** without a new version of every factor template (they must list exactly the
  core attributes) and of the persona schema. Scenario factors exist in scenario templates (`factor_lines`) but no
  design passes their levels to a session. So headphones need their own small wiring.

Plan for stage 2 (each off by default, so earlier configs behave as before):
1. `LLMViewSettings`: optional `footsteps_range_m` and `headphones_hearing_m`, left out of `as_dict` when unset (so
   earlier runs' recorded settings are unchanged). New `configs/resolution/llm_view_v3.yaml`: `llm_view_v2` plus
   `footsteps_range_m: 2.0` [placeholder] and `headphones_hearing_m: 1.0` [placeholder].
2. Per-listener hearing: the exchange takes a hearing range per person (the headphones wearer's
   `headphones_hearing_m`), for speech and footsteps.
3. Footsteps in D4: the other is within the listener's footsteps range (the smaller of `footsteps_range_m` and their
   hearing) and walking; first prompts only.
4. Footsteps in the description: a new core template version `resolve_v13` (resolve_v12 word for word plus one line,
   "You hear footsteps {direction}, {band}."); a config with footsteps on and an older core template is refused.
5. A design factor `headphones` (levels `neither`, `p1`: the one in front wears them), unseen, read by the session to
   set that person's hearing; recorded in the session's factors.
6. Tests: earlier configs plan and run as before; footsteps trigger the person in front at 2.0 m, at 1.0 m with
   headphones, never beyond; speech is not heard beyond 1.0 m with headphones; `they_have_moved_aside` and
   `max_aside_m` on hand-made states. Then the screening config and the mock rehearsal.
