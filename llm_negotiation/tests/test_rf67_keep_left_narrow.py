"""Issue #182 (RF-67): keep left in a narrow two-way flow, and a hand-made variant without its speed.

The two configs are RF-66's with the variant added (and, for the realistic one, its scenarios replaced); the
variant is RF-64's translated rule with only ``speed_mps`` removed; the report's studies rf67 and rf67_cane read
the new arm; RF-37's to RF-66's studies are as before.
"""

from __future__ import annotations

import copy

import yaml

from negsim.configutil import PACKAGE_ROOT
from negsim.human_targets import report as P
from negsim.rules.database import RuleDatabase

CFG = PACKAGE_ROOT / "configs" / "rule_set_evaluation"
SOURCE = PACKAGE_ROOT / "runs/rf64_round1_head_on_thinking/rule_db_staging/extracted/rules/ext_head_on_4fbf705e5f.v2.yaml"
VARIANT_DB = PACKAGE_ROOT / "runs/rf67_keep_left_variant/rule_db_staging"
VARIANT = VARIANT_DB / "rules/hand_head_on_keep_left_no_speed.v1.yaml"
IDENTITY = {"rule_id", "version", "description", "provenance", "screening"}


def _load(name):
    return yaml.safe_load((CFG / name).read_text(encoding="utf-8"))


def test_the_variant_is_keep_left_with_only_its_speed_removed():
    source, variant = yaml.safe_load(SOURCE.read_text(encoding="utf-8")), yaml.safe_load(VARIANT.read_text(encoding="utf-8"))
    expected = copy.deepcopy(source)
    del expected["directive"]["both"]["steps"][0]["speed_mps"]
    for key in (set(expected) | set(variant)) - IDENTITY:
        assert expected.get(key) == variant.get(key), key
    assert "speed_mps" not in str(variant["directive"])
    assert variant["provenance"]["source_type"] == "hand_written"
    assert "ext_head_on_4fbf705e5f v2" in variant["provenance"]["source_ref"]
    assert "screening" not in variant
    RuleDatabase.load(VARIANT_DB)  # loads whole, strictly


def test_rf67_head_on_is_rf66s_with_the_variant_added():
    old, new = _load("rf66_head_on.yaml"), _load("rf67_head_on.yaml")
    for key in (set(old) | set(new)) - {"experiment_name", "description", "rules", "arms"}:
        assert old[key] == new[key], key
    assert {k: v for k, v in new["rules"].items() if k != "hand_head_on_keep_left_no_speed"} == old["rules"]
    assert [a for a in new["arms"] if a["name"] != "keep_left_no_speed"] == old["arms"]


def test_rf67_realistic_is_rf66s_with_the_variant_and_narrow_flows():
    old, new = _load("rf66_round1_realistic.yaml"), _load("rf67_realistic.yaml")
    for key in (set(old) | set(new)) - {"experiment_name", "description", "rules", "arms", "scenarios"}:
        assert old[key] == new[key], key
    assert new["rules"] == _load("rf67_head_on.yaml")["rules"] and new["arms"] == _load("rf67_head_on.yaml")["arms"]
    scenarios = {s["name"]: s for s in new["scenarios"]}
    old_scenarios = {s["name"]: s for s in old["scenarios"]}
    for name in ("bottleneck_realistic", "bottleneck_stress"):
        assert {k: v for k, v in scenarios[name].items() if k != "note"} == {k: v for k, v in old_scenarios[name].items() if k != "note"}
    for name in ("narrow_flow_10", "narrow_flow_20", "narrow_flow_20_stress"):
        width = scenarios[name]["scenario_overrides"]["geometry"]["width"]
        assert width <= 1.8  # keep left's condition: pair.min_corridor_width_m <= 1.8
        assert scenarios[name]["scenario"] == "configs/scenarios/bidirectional_flow.yaml"


def test_earlier_studies_are_unchanged_and_rf67s_read_the_variant():
    assert P.STUDIES["rf66"].arms == P.RF66_ARMS == ("plain", "keep_left", "sidestep_right", "reference_default")
    assert P.STUDIES["rf66"].head_on == ("rf66_head_on", "head_on")
    assert ["plain", *(arm["name"] for arm in _load("rf67_head_on.yaml")["arms"])] == list(P.RF67_ARMS)
    for key in ("rf67", "rf67_cane"):
        assert P.STUDIES[key].arms == P.RF67_ARMS
        assert P.STUDIES[key].step1 == P.RF66_STEP1
    assert P.STUDIES["rf67"].flows == (("rf67_realistic", "narrow_flow_10"), ("rf67_realistic", "narrow_flow_20"))
    assert P.STUDIES["rf67_cane"].one_with == ("mobility_aid", "cane")
