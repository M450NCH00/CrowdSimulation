# The resolution gate

Threshold, fixed in the config before the run: 0.50 of the design's sessions resolved in `plan_only`. Reason: Step 1 asks whether LLM agents can resolve the conflict on their own plans, so the gate is the plan_only rate (ORCA does not steer the pair apart), pooled over the design's 128 sessions (16 cells x 2 geometries x 4 repeats, silent). 0.50 is round 1's threshold, kept so the rounds compare; it is a judgement, not a sourced number. Plain ORCA resolves none of these sessions in the mock rehearsal (0 of 128; it deadlocks in the 64 with both walked in equally), so it is a strict baseline here.

Pooled `plan_only`: 0 of 32 (0.00). The encounter type **fails** the gate.

| Group | Resolved | Rate |
| --- | --- | --- |
| all (plan_only) | 0 / 32 | 0.00 (95% CI 0.00 to 0.11) |
| condition silent | 0 / 32 | 0.00 (95% CI 0.00 to 0.11) |
| geometry start=rest;travelled=asymmetric_30cm | 0 / 16 | 0.00 (95% CI 0.00 to 0.19) |
| geometry start=rest;travelled=symmetric_30cm | 0 / 16 | 0.00 (95% CI 0.00 to 0.19) |
| baseline plan_orca | 0 / 32 | 0.00 (95% CI 0.00 to 0.11) |
| baseline plain_orca | 0 / 32 | 0.00 (95% CI 0.00 to 0.11) |
