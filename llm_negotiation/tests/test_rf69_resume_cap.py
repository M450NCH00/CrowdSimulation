"""Issue #189 (RF-69): a resolution run resumes after its budget cap is changed, and records the change; any other
change to the config is still refused."""
from __future__ import annotations

import json

import pytest
import yaml

from negsim.configutil import PACKAGE_ROOT, ConfigError
from negsim.llm.mock import MockClient
from negsim.resolution import experiment as E
from test_encounter_protocol import GIT


def config(cap, description="t"):
    return E.ResolutionConfig.from_raw({
        "layer": "resolution", "experiment_name": "capped", "description": description,
        "cases": {"ids": ["head_on_02dfbadb@2"]}, "conditions": ["independent", "non_verbal", "talk"],
        "design": {"seed": 1, "factors": {"age_pair": ["same"], "gender_pair": ["p1_female"], "task": ["p1_urgent"],
                                          "demographics_visible": [True], "mapping": ["p1_lower"]}},
        "llm": {"client": "mock", "mock_policy": "resolution_rehearsal_v1"},
        "budget": {"cap_usd": cap},
    })


def run(cfg, out, limit=None):
    return E.run_resolution(cfg, client=MockClient(), client_name="mock", out_root=out, limit=limit,
                            report=lambda _: None, git=GIT)


def test_a_changed_cap_resumes_the_run_and_is_recorded(tmp_path):
    first = run(config(0.10), tmp_path, limit=1)
    assert len(first.executed) == 1
    again = run(config(0.25), tmp_path)
    assert len(again.skipped) == 1 and len(again.executed) == 2
    saved = json.loads((tmp_path / "capped" / "config.json").read_text(encoding="utf-8"))
    assert saved["experiment"]["budget"]["cap_usd"] == 0.25
    assert [(c["from"], c["to"]) for c in saved["cap_changed"]] == [(0.10, 0.25)]
    assert saved["cap_changed"][0]["git"] == GIT


def test_the_same_cap_records_no_change(tmp_path):
    run(config(0.10), tmp_path, limit=1)
    run(config(0.10), tmp_path, limit=1)
    saved = json.loads((tmp_path / "capped" / "config.json").read_text(encoding="utf-8"))
    assert "cap_changed" not in saved


def test_any_other_change_is_still_refused(tmp_path):
    run(config(0.10), tmp_path, limit=1)
    with pytest.raises(ConfigError, match="another config"):
        run(config(0.25, description="changed"), tmp_path)


def test_rf69s_config_is_rf68s_with_thinking_on_and_its_own_cap():
    folder = PACKAGE_ROOT / "configs" / "resolution"
    rf68 = yaml.safe_load((folder / "rf68_round2_passage_from_ends.yaml").read_text(encoding="utf-8"))
    rf69 = yaml.safe_load((folder / "rf69_round2_passage_thinking.yaml").read_text(encoding="utf-8"))
    assert rf69["llm"]["thinking"] == "enabled" and rf69["llm"]["max_tokens"] == 16000 and rf69["llm"]["timeout_s"] == 240
    assert rf68["llm"]["thinking"] == "disabled"
    assert rf69["budget"]["cap_usd"] == 6.00  # raised from 3.50 to 4.50 on 2026-12-10, to 6.00 on 2026-12-11
    for key in ("experiment_name", "description", "llm", "budget"):
        rf68.pop(key), rf69.pop(key)
    assert rf69 == rf68
    rest = {k: v for k, v in yaml.safe_load((folder / "rf69_round2_passage_thinking.yaml").read_text(encoding="utf-8"))["llm"].items()
            if k not in ("max_tokens", "thinking", "timeout_s")}
    assert rest == {k: v for k, v in yaml.safe_load((folder / "rf68_round2_passage_from_ends.yaml").read_text(encoding="utf-8"))["llm"].items()
                    if k not in ("max_tokens", "thinking", "timeout_s")}
