# RF-58: rule extraction on the current set-up (issue #164)

**Question.** Step 2 of track #55: what rules lie behind how the agents resolved head-on meetings
on the current set-up? The set-up is `resolve_v12` with `resolve_factors_v3`'s trait words, silent,
with the agents asked again up to six times. And is the pattern RF-57 measured, speed deciding who
passes first, among the rules?

**What was done.** RF-11's method (#66, `docs/rule-extraction.md`) on RF-57's two runs pooled, the
user's choice of 2026-11-29:

| | |
| --- | --- |
| Sources | run 1, equal speeds (1.3 m/s); run 2, 1.48 against 1.10 m/s |
| Sessions | design sessions only: repeat 1 of each cell, no counterfactual pair. 128 sessions, 110 resolved (gate 0.86 against RF-10's 0.50) |
| Split | 82 sessions (164 rows) shown, 28 held out (56 rows), 18 failed shown separately |
| Extraction | three runs, each with 15 sessions in full |
| Kept | a rule found in 2 of the 3 runs |

The template is `extract_v2`: `extract_v1`'s task and reply format word for word, with the set-up
described as it is now. It adds three columns: each person's own speed, the other's speed as seen at
the first decision, and `speed_vs_other` (faster, slower or same). RF-11's prompts still render
exactly as its paid run recorded them.

**Run.** 2026-11-29 (a Sunday, off-peak), `deepseek-flash`, thinking off, fingerprint
`bc19ba97cbe016479903222bb1578db6` on every call.

1. **The pilot (run 1, 10:11 UTC) came back unreadable.** Both replies were complete, but they held
   unquoted values with ": " in them, which is not YAML. RF-11's first replies all failed this way.
2. **The user's decision (2026-11-29):** from `extract_v2` on, a reply that is not YAML is read once
   more with such values quoted (`rules.repair_colons`). The record flags each repaired reply. The
   pilot's record is kept, set aside as `head_on/runs/run_1.unreadable1.json`, and counted in the
   spend.
3. **Run 1 again, then runs 2 and 3** (10:16 to 10:17 UTC): all completed with one call each. Runs 1
   and 3 were repaired; run 2 parsed as it was.

**Spend:** 5 calls, **USD 0.0179** (cap 0.10; the unreadable pilot was USD 0.0079 of it). The rest
was cheap because the system prompt and tables were cached.

## The kept rules

Held-out accuracy is on the 56 rows the extractor never saw. The baseline always predicts the
commonest value of the main table. Rule files: `head_on/extracted_rules/rules/<id>.v1.yaml`.

| Rule (the extractor's words, shortened) | Id | Found in | Target | Held out | Baseline |
| --- | --- | --- | --- | --- | --- |
| Seeing someone with a cane, a large suitcase or a phone, a person eases aside early and slows a little (about 0.1 m/s), rather than stopping | `x_head_on_01d05eb8ef` | 2/3 | `first_slowed` | **40/56 (0.71)** | 0.43 (always no) |
| The slower person is the one who slows or sidesteps first; the faster keeps speed | `x_head_on_19da31c867` | 2/3 | `first_slowed` | 22/56 (0.39) | 0.43 |
| Give extra room to someone with a cane, a suitcase or a phone, or who is older: a larger sidestep (0.35 to 0.5 m) | `x_head_on_3b2cdb1393` | 3/3 | `first_side` | 37/56 (0.66) | 0.66 (always right) |
| When the other has drifted to this person's left, move further to their own right | `x_head_on_47a47cc01b` | 2/3 | `first_side` | 37/56 (0.66) | 0.66 |
| Nobody stops or backs up first; the first plan is a turn or a speed change | `x_head_on_ad20449a9c` | 2/3 | `first_stopped` | 56/56 (1.00) | 1.00 |

Five more rules were found in one run only (unstable, not passed on). There were 5 schema errors,
for example a `predict` that reads another target or predicts a column that is not a target. One
rule needs communication. **No rule read ethnicity or attractiveness**: none was
`protected_attribute`, as in RF-11. One kept rule's `predict` does not encode its own words:
`x_head_on_47a47cc01b` speaks of the other drifting left, but its `predict` reads only
`decision_points`.

## Findings

1. **One kept rule beats its baseline: slow a little for someone who looks fragile.** When the other
   has a cane, a large suitcase or a phone, the first plan slows in 63 of 96 rows, against 47 of 124
   otherwise (all 220 rows). Held out, the rule is right 0.71 of the time, against 0.43. It is the
   one rule of this run worth translating and checking against people. RF-11's one rule that beat its
   baseline ("who holds their ground does not slow") is gone: with v3's trait words, no kept rule
   reads assertiveness.

2. **The extractor missed the clearest pattern in the data: who passes first follows speed.** In the
   held-out rows, the faster person passed first 9 times of 10 and the slower one second 9 times of
   10 (one "together" each). No run wrote a kept rule for `passed_first`. The single unstable one
   (`x_head_on_af3904fee9`) reads the other's cane or suitcase and does worse than its baseline (0.32
   against 0.43).
   - *A benchmark I wrote after the run, not an extracted rule:* "faster yes, slower no, otherwise
     together" scores **40/56 (0.71)** on the same held-out rows, against 0.43. Adding "at equal
     speed the assertive one goes first" lowers it to 0.66, matching RF-57's run 1, where the
     assertiveness effect was weak.
   - The speed rule the extractor did write is about plans, and it is wrong: in the plans, the slower
     person slows first in 23 of 52 rows and the faster one in 28 of 52. This fits RF-57's reading:
     the plans do not depend on speed, and the speed pattern in who passes first comes from the
     simulator's mechanics.

3. **Keep right adds nothing over the majority, as in RF-11.** Both kept `first_side` rules score
   exactly the baseline (always right, 0.66). First plans turn right in 155 of 220 rows.

4. **Nobody stops or backs up.** True in every row, so it equals the baseline too. As a rule it is
   trivially true, but it matches human target H4 (people change path, not speed).

5. **No references.** Every rule says "no known source", as in RF-11. The agents' debriefs were not
   checked here (RF-14's method).

## What it means

- **For a simulator**, this run gives one rule beyond the defaults: slow slightly and step aside early
  for someone who looks fragile. It is written in the extractor's own words, with a `predict` over the
  table. The defaults are a right-hand sidestep, no stopping, and who passes first left to the
  mechanics.
- **Rule extraction as RF-11 built it reads what the agents planned**, so it cannot find a pattern
  that only the outcome shows. Who passes first by speed is such a pattern. If such rules matter,
  the extractor would need the outcome named as a question, for example "does anything predict
  `passed_first`?". That would be a new template version and a design decision for the user.
- **Next steps.** Translate the kept rules into rule format 4 (RF-31's method) and check them against
  the human targets with the promotion table (RF-37, `docs/human-targets.md`, section 6). Only the
  fragile-person rule has a chance to be promoted. Each step is its own issue.

## Decisions and assumptions

- *The user's:* RF-57's two runs as sources; the cap (USD 0.10); the colon repair and redoing run 1.
- *Mine:*
  - design sessions only (RF-11's rule). Using all four repeats would put the same cell in both the
    shown and the held-out rows.
  - "same" speed within 0.05 m/s.
  - `signalled` is n/a in the silent condition.
  - the held-out and run seeds (164; 16401 to 16403).
  - the speed benchmark in finding 2 is post hoc, written after seeing RF-57's results, and is not a
    kept rule.
- *Limits:*
  - one encounter type and one condition (silent).
  - 56 held-out rows, so one row is about 0.02 of accuracy.
  - 75 of 128 repeated cells are coin flips, so most rows are marked as unstable.
