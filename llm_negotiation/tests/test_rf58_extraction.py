"""Issue #164 (RF-58): rule extraction on the current set-up, from RF-57's two runs.

``extract_v2`` is ``extract_v1`` for the silent condition and deciding again, with column set 2 (each
person's walking speed). ``extract_v1`` and RF-11's config must behave exactly as before: its three
prompts still render exactly as RF-11's paid run recorded them.
"""

from __future__ import annotations

import json
from collections import Counter

import pytest
import yaml

from negsim.configutil import PACKAGE_ROOT, ConfigError
from negsim.extraction import experiment as X
from negsim.extraction import rules as R
from negsim.extraction import table as T
from negsim.extraction.prompt import ExtractTemplate

RF11 = "configs/extraction/round1_head_on.yaml"
RF58 = "configs/extraction/rf58_round1_head_on.yaml"


@pytest.fixture(scope="module")
def rf58_plan():
    return X.plan(X.ExtractionConfig.load(RF58))


# --- RF-11 unchanged ----------------------------------------------------------------------------------


def test_rf11s_prompts_render_exactly_as_its_paid_run_recorded_them():
    plan = X.plan(X.ExtractionConfig.load(RF11))
    (head_on,) = plan.types
    assert plan.template.column_set == 1 and head_on.tables.column_set == 1
    assert head_on.tables.columns == list(T.COLUMNS) and head_on.tables.readable == T.CONDITION_COLUMNS
    for k, rendered in enumerate(head_on.rendered, start=1):
        record = json.loads((PACKAGE_ROOT / f"runs/rf11_round1_head_on/head_on/runs/run_{k}.json").read_text(encoding="utf-8"))
        assert rendered.messages == record["messages"], k


def test_column_set_1_is_rf11s_and_a_rule_reading_speed_is_refused_there():
    assert T.column_set(1) == (T.COLUMNS, T.CONDITION_COLUMNS)
    assert not set(T.SPEED_COLUMNS) & set(T.COLUMNS)
    rule = {"target": "passed_first", "if": [{"when": {"speed_vs_other": "faster"}, "then": "yes"}], "default": "together"}
    with pytest.raises(ValueError, match="not a column a rule may read"):
        R.read_predict(rule)
    assert R.read_predict(rule, T.column_set(2)[1]).columns == ["speed_vs_other"]
    with pytest.raises(ConfigError):
        T.column_set(3)


# --- extract_v2 -------------------------------------------------------------------------------------


def test_extract_v2_is_extract_v1_with_only_the_set_up_paragraph_and_the_columns_changed():
    one, two = ExtractTemplate("extract_v1"), ExtractTemplate("extract_v2")
    assert two.column_set == 2 and one.column_set == 1 and two["version"] == 2
    for key in ("user", "reply_format", "retry", "coin_flips", "no_coin_flips", "session", "outcome", "person",
                "decision", "said", "signal", "reason", "unreadable", "debrief", "no_debrief"):
        assert one[key] == two[key], key
    first, second = one["system"].split("\n\n", 2), two["system"].split("\n\n", 2)
    assert first[0] == second[0] and first[2] == second[2] and first[1] != second[1]
    assert "silent condition" in second[1] and "independent" not in second[1] and "up to six times" in second[1]
    changed = {k for k in two["columns"] if one["columns"].get(k) != two["columns"][k]}
    assert changed == {"condition", "decision_points", "signalled", *T.SPEED_COLUMNS}
    assert set(two["columns"]) == set(T.column_set(2)[0])


def test_the_v2_prompt_shows_and_lets_rules_read_the_speed_columns(rf58_plan):
    (head_on,) = rf58_plan.types
    system, user = (m["content"] for m in head_on.rendered[0].messages)
    readable = system.split("A when may read only these columns: ", 1)[1].split(", and never", 1)[0].split(", ")
    assert readable == list(T.column_set(2)[1]) and "speed_vs_other" in readable
    assert not set(readable) & {"own_ethnicity", "other_ethnicity", "finds_other_attractive"} - set(T.column_set(2)[1])
    header = user.split("```csv\n", 1)[1].split("\n", 1)[0].split(",")
    assert header == list(T.column_set(2)[0])
    assert "- speed_vs_other: faster, slower or same" in user


def test_the_prompt_does_not_tell_the_extractor_that_speed_matters():
    system = ExtractTemplate("extract_v2")["system"]
    assert "faster" not in system and "slower" not in system and "passes first" not in system


# --- the speed columns and the silent condition -----------------------------------------------------------


def _record(own, other, label=1):
    seen = [] if other is None else [{"label": label, "distance_m": 9.8, "speed_mps": other}]
    return {"decision_points": [{"agent_id": 0, "partner_id": 1, "view": {
        "me": {"speed_mps": own}, "seen": seen, "labels": {"label_of_agent": {"1": 1}}}}]}


@pytest.mark.parametrize("own, other, versus", [
    (1.480013, 1.09997, "faster"), (1.10, 1.48, "slower"), (1.30, 1.3049, "same"), (1.30, 1.36, "slower"), (1.3, None, "not_seen"),
])
def test_speed_vs_other_as_told_at_the_first_decision(own, other, versus):
    columns = T.speed_columns(_record(own, other), 0)
    assert columns["speed_vs_other"] == versus
    assert columns["own_speed_mps"] == f"{own:.2f}"
    assert columns["other_speed_mps"] == ("not_seen" if other is None else f"{other:.2f}")


def test_rf57s_rows_have_the_speeds_each_run_set_and_signalled_is_na_in_silent(rf58_plan):
    (head_on,) = rf58_plan.types
    rows = head_on.tables.main + head_on.tables.held_out
    speeds = Counter((r["own_speed_mps"], r["other_speed_mps"], r["speed_vs_other"]) for r in rows)
    assert set(speeds) == {("1.30", "1.30", "same"), ("1.48", "1.10", "faster"), ("1.10", "1.48", "slower")}
    assert speeds[("1.48", "1.10", "faster")] == speeds[("1.10", "1.48", "slower")]
    assert {r["condition"] for r in rows} == {"silent"} and {r["signalled"] for r in rows} == {"n/a"} and {r["spoke"] for r in rows} == {"n/a"}


# --- the config ----------------------------------------------------------------------------------------


def test_rf58s_config_is_rf11s_method_on_rf57s_two_runs(rf58_plan):
    one, two = X.ExtractionConfig.load(RF11), X.ExtractionConfig.load(RF58)
    assert list(two.sources) == ["runs/rf57_round1_head_on_trait_words", "runs/rf57_round1_head_on_speeds"]
    assert two.template == "extract_v2" and two.llm["client"] == "mock" and two.llm["max_tokens"] == 8000
    for name in ("held_out_share", "sample_size", "agreement_min", "min_runs", "gate_required"):
        assert getattr(one, name) == getattr(two, name), name
    assert len(two.run_seeds) == 3
    (head_on,) = rf58_plan.types
    assert head_on.gate["status"] == "passes" and (head_on.gate["resolved"], head_on.gate["n"]) == (110, 128)
    assert (len(head_on.tables.main_sessions), len(head_on.tables.held_out_sessions), len(head_on.tables.failed_sessions)) == (82, 28, 18)


def test_the_cap_is_the_one_claude_md_records_for_issue_164():
    from negsim.configutil import REPO_ROOT

    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    assert "**Approved for issue #164 only, 2026-11-29:**" in recorded
    assert "**USD 0.10** on that\n     experiment's own calls\n     (`experiment_name: rf58_round1_head_on`" in recorded
    assert X.ExtractionConfig.load(RF58).budget["cap_usd"] == 0.10


def test_no_earlier_extraction_config_uses_extract_v2():
    for path in (PACKAGE_ROOT / "configs" / "extraction").glob("*.yaml"):
        if path.name == "rf58_round1_head_on.yaml":
            continue
        assert yaml.safe_load(path.read_text(encoding="utf-8")).get("template", "extract_v1") == "extract_v1", path.name
