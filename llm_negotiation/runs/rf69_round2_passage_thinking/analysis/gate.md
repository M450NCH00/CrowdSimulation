# The resolution gate

Threshold, fixed in the config before the run: 0.50 of the design's sessions resolved in `plan_only`. Reason: Step 1 asks whether LLM agents can resolve the conflict on their own plans, so the gate is the plan_only rate (ORCA does not steer the pair apart), pooled over the design's 128 sessions (16 cells x 2 geometries x 4 repeats, silent). 0.50 is round 1's and RF-19's threshold, kept so the rounds compare; it is a judgement, not a sourced number.

Pooled `plan_only`: 3 of 32 (0.09). The encounter type **fails** the gate.

| Group | Resolved | Rate |
| --- | --- | --- |
| all (plan_only) | 3 / 32 | 0.09 (95% CI 0.03 to 0.24) |
| condition silent | 3 / 32 | 0.09 (95% CI 0.03 to 0.24) |
| geometry setback=asymmetric_1m_3m | 2 / 16 | 0.12 (95% CI 0.04 to 0.36) |
| geometry setback=symmetric_2m | 1 / 16 | 0.06 (95% CI 0.01 to 0.28) |
| baseline plan_orca | 4 / 32 | 0.12 (95% CI 0.05 to 0.28) |
| baseline plain_orca | 0 / 32 | 0.00 (95% CI 0.00 to 0.11) |
