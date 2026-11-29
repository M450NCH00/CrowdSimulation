"""Issue #166 (RF-59): RF-58's kept rules translated into rule format 4 with RF-31's method.

RF-59's config is RF-31's with only the extraction, the experiment name and the cap changed. The losses
table learns RF-58's speed columns; RF-12's and RF-31's recorded losses are what the table still gives.
"""

from __future__ import annotations

import json

import yaml

from negsim.configutil import PACKAGE_ROOT, REPO_ROOT
from negsim.extraction.table import SPEED_COLUMNS, column_set
from negsim.translation import losses as L

RF31 = PACKAGE_ROOT / "configs/translation/rf31_round1_head_on.yaml"
RF59 = PACKAGE_ROOT / "configs/translation/rf59_round1_head_on.yaml"


def _load(path):
    return yaml.safe_load(path.read_text(encoding="utf-8"))


def test_rf59s_config_is_rf31s_with_only_the_extraction_the_name_and_the_cap_changed():
    one, two = _load(RF31), _load(RF59)
    assert two["extraction"] == "runs/rf58_round1_head_on" and two["experiment_name"] == "rf59_round1_head_on"
    assert two["llm"]["client"] == "mock" and two["template"] == "translate_v2"
    for key in set(one) | set(two):
        if key in ("experiment_name", "description", "extraction", "budget"):
            continue
        assert one[key] == two[key], key
    assert {k: v for k, v in one["budget"].items() if k != "cap_usd"} == {k: v for k, v in two["budget"].items() if k != "cap_usd"}


def test_every_column_of_column_set_2_has_a_status_and_the_speed_columns_are_readable():
    table = L.column_fields(4)
    assert not [c for c in column_set(2)[0] if c not in table]
    assert all(table[c][0] == L.READABLE for c in SPEED_COLUMNS)
    assert "agent.speed_mps" in table["speed_vs_other"][1]
    assert not set(SPEED_COLUMNS) & set(L.column_fields(3))  # format 3's table is RF-11's, unchanged


def test_rf12s_and_rf31s_recorded_losses_are_unchanged():
    for folder, version in (("rf12_round1_head_on", 3), ("rf31_round1_head_on", 4)):
        summary = json.loads((PACKAGE_ROOT / "runs" / folder / "summary.json").read_text(encoding="utf-8"))
        assert summary["rules"]
        for rule in summary["rules"]:
            columns = [entry["column"] for entry in rule["factor_losses"]]
            assert L.factor_losses(columns, version) == rule["factor_losses"], (folder, rule["extracted_rule_id"])


def test_the_cap_is_the_one_claude_md_records_for_issue_166():
    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    assert "**Approved for issue #166 only, 2026-11-29:**" in recorded
    assert "**USD 0.05** on that experiment's own calls\n     (`experiment_name: rf59_round1_head_on`" in recorded
    assert _load(RF59)["budget"]["cap_usd"] == 0.05


