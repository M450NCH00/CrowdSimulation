# The resolution gate

Threshold, fixed in the config before the run: 0.50 of the design's sessions resolved in `plan_only`. Reason: Step 1 asks whether LLM agents can resolve the conflict on their own plans, so the gate is the plan_only rate (ORCA does not steer the pair apart), pooled over the design's 128 sessions (16 cells x 2 geometries x 4 repeats, silent). 0.50 is round 1's and RF-19's threshold, kept so the rounds compare; it is a judgement, not a sourced number.

Pooled `plan_only`: 7 of 32 (0.22). The encounter type **fails** the gate.

| Group | Resolved | Rate |
| --- | --- | --- |
| all (plan_only) | 7 / 32 | 0.22 (95% CI 0.11 to 0.39) |
| condition silent | 7 / 32 | 0.22 (95% CI 0.11 to 0.39) |
| geometry setback=asymmetric_1m_3m | 4 / 16 | 0.25 (95% CI 0.10 to 0.49) |
| geometry setback=symmetric_2m | 3 / 16 | 0.19 (95% CI 0.07 to 0.43) |
| baseline plan_orca | 10 / 32 | 0.31 (95% CI 0.18 to 0.49) |
| baseline plain_orca | 0 / 32 | 0.00 (95% CI 0.00 to 0.11) |
