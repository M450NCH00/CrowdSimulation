# The resolution gate

Threshold, fixed in the config before the run: 0.50 of the design's sessions resolved in `plan_only`. Reason: Fixed before the run. Step 1 asks whether LLM agents can resolve the conflict on their own plans, so the gate is the plan_only rate (ORCA does not steer the pair apart), pooled over the design's sessions (16 cells x 4 repeats in each of the three conditions). 0.50 is the threshold of rounds 1 and 2, kept so the rounds compare; it is a judgement, not a sourced number.

Pooled `plan_only`: 10 of 48 (0.21). The encounter type **fails** the gate.

| Group | Resolved | Rate |
| --- | --- | --- |
| all (plan_only) | 10 / 48 | 0.21 (95% CI 0.12 to 0.34) |
| condition non_verbal | 1 / 16 | 0.06 (95% CI 0.01 to 0.28) |
| condition silent | 3 / 16 | 0.19 (95% CI 0.07 to 0.43) |
| condition talk | 6 / 16 | 0.38 (95% CI 0.18 to 0.61) |
| geometry layout=in_line_1_4m | 10 / 48 | 0.21 (95% CI 0.12 to 0.34) |
| baseline plan_orca | 11 / 48 | 0.23 (95% CI 0.13 to 0.37) |
| baseline plain_orca | 0 / 48 | 0.00 (95% CI 0.00 to 0.07) |
