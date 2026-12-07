"""Issue #176 (RF-64): RF-63's kept rules (keep left, from RF-62's run with thinking on) translated into
rule format 4 with RF-59's method.

RF-64's config is RF-59's with only the extraction, the experiment name, the description and the cap
changed; the cap is the one CLAUDE.md records for the issue.
"""

from __future__ import annotations

import yaml

from negsim.configutil import PACKAGE_ROOT, REPO_ROOT

RF59 = PACKAGE_ROOT / "configs/translation/rf59_round1_head_on.yaml"
RF64 = PACKAGE_ROOT / "configs/translation/rf64_round1_head_on_thinking.yaml"


def _load(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def test_rf64s_config_is_rf59s_with_only_the_extraction_the_name_and_the_cap_changed():
    one, two = _load(RF59), _load(RF64)
    assert two["extraction"] == "runs/rf63_round1_head_on_thinking"
    assert two["experiment_name"] == "rf64_round1_head_on_thinking"
    assert two["llm"]["client"] == "mock" and two["template"] == "translate_v2"
    for key in set(one) | set(two):
        if key in ("experiment_name", "description", "extraction", "budget"):
            continue
        assert one[key] == two[key], key
    assert {k: v for k, v in one["budget"].items() if k != "cap_usd"} == {k: v for k, v in two["budget"].items() if k != "cap_usd"}


def test_the_source_has_rf63s_three_candidates_with_keep_left_among_them():
    rules = PACKAGE_ROOT / "runs/rf63_round1_head_on_thinking/head_on/extracted_rules/rules"
    candidates = sorted(p.name.split(".")[0] for p in rules.glob("*.yaml")
                        if _load(p)["status"] == "candidate")
    assert candidates == ["x_head_on_4fbf705e5f", "x_head_on_ae7801a1cf", "x_head_on_b0351cd81f"]
    keep_left = _load(rules / "x_head_on_4fbf705e5f.v1.yaml")
    assert keep_left["predict"]["target"] == "first_side" and keep_left["predict"]["default"] == "left"


def test_the_cap_matches_claude_md():
    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    cap = _load(RF64)["budget"]["cap_usd"]
    if "**Approved for issue #176 only" not in recorded:
        assert cap == 0.0  # no paid call before the approval is recorded
    else:
        assert f"**USD {cap:.2f}** on that experiment's own calls" in recorded
        assert "`experiment_name: rf64_round1_head_on_thinking`" in recorded
