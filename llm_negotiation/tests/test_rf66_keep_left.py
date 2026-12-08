"""Issue #180 (RF-66): RF-64's keep left against harm, the human targets and the evidence.

The three configs are RF-60's with only the rules and arms changed, and the report's studies rf66 and
rf66_cane read their arms; RF-37's, RF-38's and RF-60's studies are as before.
"""

from __future__ import annotations

import yaml

from negsim.configutil import PACKAGE_ROOT
from negsim.human_targets import report as P

CFG = PACKAGE_ROOT / "configs" / "rule_set_evaluation"
PAIRS = {"rf66_round1_realistic.yaml": "rf60_round1_realistic.yaml", "rf66_head_on.yaml": "rf60_head_on.yaml",
         "rf66_flow_density.yaml": "rf60_flow_density.yaml"}
CHANGED = {"experiment_name", "description", "rules", "left_out", "arms"}


def _load(name):
    return yaml.safe_load((CFG / name).read_text(encoding="utf-8"))


def test_each_config_is_rf60s_with_only_the_rules_and_arms_changed():
    for new, old in PAIRS.items():
        one, two = _load(old), _load(new)
        for key in (set(one) | set(two)) - CHANGED:
            assert one[key] == two[key], (new, key)
        assert two["experiment_name"] == new.removesuffix(".yaml")


def test_the_three_configs_share_keep_left_and_rf59s_sidestep_as_translated():
    configs = [_load(name) for name in PAIRS]
    for key in ("rules", "left_out", "arms"):
        assert configs[0][key] == configs[1][key] == configs[2][key], key
    rules = configs[0]["rules"]
    assert rules == {
        "ext_head_on_4fbf705e5f": {"from": "runs/rf64_round1_head_on_thinking/rule_db_staging/extracted", "version": 2},
        "ext_head_on_47a47cc01b": {"from": "runs/rf59_round1_head_on/rule_db_staging/extracted", "version": 2},
    }  # no priority set: each rule is alone in its arm, and the rules stay as translated
    assert ["plain", *(arm["name"] for arm in configs[0]["arms"])] == list(P.RF66_ARMS)
    # RF-60's sidestep arm is the same arm
    rf60_arm = next(a for a in _load("rf60_head_on.yaml")["arms"] if a["name"] == "sidestep_right")
    rf66_arm = next(a for a in configs[0]["arms"] if a["name"] == "sidestep_right")
    assert rf60_arm["rules"] == rf66_arm["rules"]


def test_earlier_studies_are_unchanged_and_rf66s_read_rf62s_and_rf65s_agents():
    assert P.STUDIES["rf37"].arms == P.ARMS and P.STUDIES["rf38"].arms == P.ARMS
    assert P.STUDIES["rf60"].arms == P.RF60_ARMS and P.STUDIES["rf60_cane"].arms == P.RF60_ARMS
    assert P.STUDIES["rf60"].step1 == P.RF60_STEP1
    for key in ("rf66", "rf66_cane"):
        study = P.STUDIES[key]
        assert study.arms == P.RF66_ARMS
        assert [s[1] for s in study.step1] == ["rf62_round1_head_on_thinking", "rf65_round1_head_on_stagger"]
        assert all(s[2] == "silent" for s in study.step1)
    assert P.STUDIES["rf66_cane"].one_with == ("mobility_aid", "cane")
    assert P.STUDIES["rf66_cane"].head_on == ("rf66_head_on", "head_on_cane")
    assert P.STUDIES["rf66"].flows[1] == ("rf66_round1_realistic", "flow_realistic")
