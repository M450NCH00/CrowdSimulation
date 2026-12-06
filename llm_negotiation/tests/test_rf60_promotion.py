"""Issue #168 (RF-60): RF-59's rules against harm, the human targets and the evidence.

The three configs are RF-33's, RF-37's and RF-38's with only the rules and arms changed, and the report's
studies rf60 and rf60_cane read their arms; RF-37's and RF-38's studies are as before.
"""

from __future__ import annotations

import yaml

from negsim.configutil import PACKAGE_ROOT
from negsim.human_targets import report as P

CFG = PACKAGE_ROOT / "configs" / "rule_set_evaluation"
PAIRS = {"rf60_round1_realistic.yaml": "rf18_round1_realistic.yaml", "rf60_head_on.yaml": "rf37_head_on.yaml",
         "rf60_flow_density.yaml": "rf37_flow_density.yaml"}
CHANGED = {"experiment_name", "description", "rules", "left_out", "arms"}


def _load(name):
    return yaml.safe_load((CFG / name).read_text(encoding="utf-8"))


def test_each_config_is_its_sources_with_only_the_rules_and_arms_changed():
    for new, old in PAIRS.items():
        one, two = _load(old), _load(new)
        for key in (set(one) | set(two)) - CHANGED - {"scenarios"}:
            assert one[key] == two[key], (new, key)
        scenarios = two["scenarios"]
        if new == "rf60_head_on.yaml":  # RF-38's cane pairs appended, as RF-38 wrote them
            assert scenarios[-1] == _load("rf38_cane_head_on.yaml")["scenarios"][0]
            scenarios = scenarios[:-1]
        assert scenarios == one["scenarios"], new


def test_the_three_configs_share_rf59s_rules_and_arms_and_the_narrower_rule_wins():
    configs = [_load(name) for name in PAIRS]
    for key in ("rules", "left_out", "arms"):
        assert configs[0][key] == configs[1][key] == configs[2][key], key
    rules = configs[0]["rules"]
    assert set(rules) == {"ext_head_on_47a47cc01b", "ext_head_on_01d05eb8ef"}
    assert all(r["from"] == "runs/rf59_round1_head_on/rule_db_staging/extracted" and r["version"] == 2 for r in rules.values())
    assert rules["ext_head_on_01d05eb8ef"]["priority"] == 600 and "priority" not in rules["ext_head_on_47a47cc01b"]
    assert ["plain", *(arm["name"] for arm in configs[0]["arms"])] == list(P.RF60_ARMS)


def test_rf37s_and_rf38s_studies_are_unchanged_and_rf60s_read_rf57s_agents():
    assert P.STUDIES["rf37"].arms == P.ARMS == ("plain", "passed_screening", "cane_rule_alone", "all_runnable", "reference_default")
    assert P.STUDIES["rf37"].step1 == P.STEP1 and P.STUDIES["rf38"].arms == P.ARMS and P.STUDIES["rf38"].step1 == P.STEP1
    for key in ("rf60", "rf60_cane"):
        study = P.STUDIES[key]
        assert study.arms == P.RF60_ARMS and [s[1] for s in study.step1] == ["rf57_round1_head_on_trait_words", "rf57_round1_head_on_speeds"]
    assert P.STUDIES["rf60_cane"].one_with == ("mobility_aid", "cane") and P.STUDIES["rf60_cane"].head_on == ("rf60_head_on", "head_on_cane")
    assert P.STUDIES["rf60"].flows[1] == ("rf60_round1_realistic", "flow_realistic")
