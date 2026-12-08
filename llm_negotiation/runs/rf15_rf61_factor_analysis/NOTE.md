# rf15_rf61_factor_analysis

RF-8's factor analysis (`python -m analysis`) of RF-61's 272 silent head-on sessions (`resolve_v12`,
`resolve_factors_v3`, `llm_view_v2`, thinking off), for RF-15's second version (issue #70, 2026-12-08). RF-61
is the thinking-off set-up with the highest resolved share so far (232 of 256 design sessions). No new code, no
model call. Run from the repository root:

    uv run --no-project --python 3.13 --with-requirements analysis/requirements.txt python -m analysis \
      llm_negotiation/runs/rf61_round1_head_on_full_detail/outcomes.csv \
      --intent-codebook intent_v2 --reasons-codebook reasons_v1 \
      --out llm_negotiation/runs/rf15_rf61_factor_analysis

The settings are RF-10's and RF-15's first version's (seed 63, Holm's correction over the whole report, the same
codebooks). RF-61's own folder is unchanged.

**`mapping_compact.csv`**: the same command with `--mapping-factors
own_age_high,own_urgency,other_mobility_aid,other_load,knows_other`, the five factors with an effect that survives
Holm's correction in `report.md`, section 1 (geometry left out, as it is not a factor of the person), chosen by
that rule before looking at the mapping, as in `../rf15_round1_keep_line_analysis/NOTE.md`. Every other output
of that run is identical to this folder's (checked with `cmp`; `report.md` differs only in section 5), so only
its mapping is kept. The full `mapping.csv` has 262 combinations, 252 of them seen in 2 rows.

`signalled` has no data: the silent condition has no signals or talk.
