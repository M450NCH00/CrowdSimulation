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

### 2026-12-13 02:49 UTC - decisions recorded; plan
