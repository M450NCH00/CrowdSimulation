"""Issue #169 (RF-61): everyone in view described in full, out to 10 m (``llm_view_v2``).

The user's request of 2026-12-05. D2's "one short line from 5 to 10 m" had no source (D12's 5 m is Rio et al.
2018's range of a neighbour's influence, not of what is seen), and in round 1's head-on case every decision point
is 5.0 to 9.8 m away. ``llm_view_v2.yaml`` is ``llm_view_v1.yaml`` word for word except ``detail_range_m`` (10 m,
the seeing range), so nobody in view gets the short line. No template and no code changes; every earlier config
keeps ``llm_view_v1`` and renders and records exactly as before.
"""

from __future__ import annotations

import hashlib
import json
import re

from negsim.configutil import PACKAGE_ROOT, load_yaml, resolve_path
from negsim.resolution import execute as X
from negsim.resolution import experiment as E
from negsim.resolution import protocol as P
from negsim.resolution.perceive import LLM_VIEW_CONFIG, LLMViewSettings
from negsim.resolution.prompt import CoreTemplate
from negsim.resolution.view import DETAIL_FULL, DETAIL_SHORT
from test_encounter_protocol import HEAD_ON, session_on
from test_perceive import TAG

V1_PATH = PACKAGE_ROOT / "configs" / "resolution" / "llm_view_v1.yaml"
V2_PATH = PACKAGE_ROOT / "configs" / "resolution" / "llm_view_v2.yaml"
V1, V2 = LLMViewSettings.load(V1_PATH), LLMViewSettings.load(V2_PATH)
V12 = CoreTemplate.load("resolve_v12")
RF57 = "configs/resolution/rf57_round1_head_on_trait_words.yaml"
RF61 = "configs/resolution/rf61_round1_head_on_full_detail.yaml"
TURN = P.ProtocolSettings(execution=X.EXECUTION_KEEP_LINE_REPLAN, max_decision_points=6, exchange=P.EXCHANGE_TURN_TAKING)
A, B = HEAD_ON["agents"]  # head_on_02dfbadb: walking lines 20 cm apart


# --- the perception file ------------------------------------------------------------------------------


def test_llm_view_v1_is_unchanged_and_still_the_default():
    digest = hashlib.sha256(V1_PATH.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
    assert digest == "2efc2fda6187d3d3cf8d0a359d00c7d41a675fda012da68ae701bec7eaebdec2", digest
    assert LLM_VIEW_CONFIG == V1_PATH and V1.detail_range_m == 5.0 and V1.range_m == 10.0


def test_llm_view_v2_is_v1_except_the_detail_range():
    one, two = V1.as_dict(), V2.as_dict()
    assert two["detail_range_m"] == two["range_m"] == 10.0
    assert {k: v for k, v in two.items() if k != "detail_range_m"} == {k: v for k, v in one.items() if k != "detail_range_m"}
    # Line for line, below the header: only the detail_range_m line differs.
    body = lambda path: path.read_text(encoding="utf-8").split("schema_version: 1", 1)[1].splitlines()
    differ = [(a, b) for a, b in zip(body(V1_PATH), body(V2_PATH)) if a != b]
    assert len(body(V1_PATH)) == len(body(V2_PATH)) and len(differ) == 1
    assert differ[0][0].lstrip().startswith("detail_range_m: 5.0") and differ[0][1].lstrip().startswith("detail_range_m: 10.0")
    assert differ[0][1].rstrip().endswith("[design]")


def test_every_value_in_llm_view_v2_is_tagged():
    block = V2_PATH.read_text(encoding="utf-8").split("llm_view:", 1)[1]
    lines = [line for line in block.splitlines() if re.match(r"\s+\w+:\s*[^\s#]", line)]
    assert len(lines) == 11
    for line in lines:
        assert TAG.search(line), line


# --- in a session --------------------------------------------------------------------------------------


def sidestep(side, metres=0.4):
    """A sidestep followed by the plain step the model usually writes (memory: rehearse multi-step plans)."""
    return json.dumps({"intent": "Make room.", "steps": [
        {"start": "now", "speed_mps": 1.1, "sidestep": {"to": side, "metres": metres}},
        {"speed_mps": 1.1, "until": "other_passes"},
    ], "reason": "r"})


def run(view, a_side="right", b_side="left"):
    answers = {A: [sidestep(a_side)] * 6, B: [sidestep(b_side)] * 6}
    _, record, _ = session_on(HEAD_ON, "silent", answers, settings=TURN, core=V12, first_asked=A, view_settings=view)
    return record


def content(point):
    return point["prompt"]["messages"][-1]["content"]


def test_between_5_and_10_m_the_full_line_replaces_the_short_one():
    one, two = run(V1), run(V2)
    # The same replies give the same encounter: perception decides only what is written.
    assert [(p["agent_id"], p["time_s"]) for p in one["decision_points"]] == [(p["agent_id"], p["time_s"]) for p in two["decision_points"]]
    assert [p["prompt"]["messages"][0] for p in one["decision_points"]] == [p["prompt"]["messages"][0] for p in two["decision_points"]]
    far = 0
    for p, q in zip(one["decision_points"], two["decision_points"]):
        for a, b in zip(p["view"]["seen"], q["view"]["seen"]):
            assert {k: v for k, v in a.items() if k != "detail"} == {k: v for k, v in b.items() if k != "detail"}
            assert b["detail"] == DETAIL_FULL
            if a["distance_m"] > 5.0:
                far += 1
                assert a["detail"] == DETAIL_SHORT
        if p["view"]["seen"] and p["view"]["seen"][0]["distance_m"] > 5.0:
            # The full line's speed, closing and width, which the short line does not give.
            assert "They are walking at " not in content(p) and "They are walking at " in content(q)
            assert "Their body is " not in content(p) and "Their body is " in content(q)
            assert ": walking in the opposite direction" in content(p) and ": walking" not in content(q)
    assert far >= 2  # decision 1 and 2 of the first asked, at least


def test_within_5_m_nothing_changes():
    one, two = run(V1), run(V2)
    for p, q in zip(one["decision_points"], two["decision_points"]):
        if all(s["distance_m"] <= 5.0 for s in p["view"]["seen"]):
            assert content(p) == content(q)


# --- the config ------------------------------------------------------------------------------------------


def test_rf61_is_rf57_run_1_with_only_the_name_the_view_and_the_cap_changed():
    rf57, rf61 = E.ResolutionConfig.load(RF57), E.ResolutionConfig.load(RF61)
    assert rf61.experiment_name == "rf61_round1_head_on_full_detail" and rf61.conditions == ("silent",)
    assert rf61.llm_view == "configs/resolution/llm_view_v2.yaml" and rf57.llm_view == "configs/resolution/llm_view_v1.yaml"
    assert (rf61.design, rf61.protocol, rf61.resolution_gate, rf61.templates, rf61.factor_values, rf61.llm) == (
        rf57.design, rf57.protocol, rf57.resolution_gate, rf57.templates, rf57.factor_values, rf57.llm)
    assert rf61.templates["core"] == "resolve_v12" and rf61.templates["factors"] == "resolve_factors_v3"
    assert rf61.llm["client"] == "mock" and rf61.llm_settings().thinking is False
    assert {k: v for k, v in rf61.budget.items() if k != "cap_usd"} == {k: v for k, v in rf57.budget.items() if k != "cap_usd"}


def test_every_rf61_session_is_rf57_run_1s_with_the_same_people():
    rf57 = {s.session_id: s for s in E.plan(E.ResolutionConfig.load(RF57)).sessions}
    rf61 = {s.session_id: s for s in E.plan(E.ResolutionConfig.load(RF61)).sessions}
    assert len(rf61) == 272 and set(rf61) == set(rf57)
    for key, session in rf61.items():
        theirs = rf57[key]
        assert dict(session.personas) == dict(theirs.personas) and session.cell == theirs.cell and session.repeat == theirs.repeat
        assert session.ethnicity == theirs.ethnicity and session.visibility == theirs.visibility


def test_no_earlier_config_uses_llm_view_v2():
    for path in (PACKAGE_ROOT / "configs" / "resolution").glob("*.yaml"):
        if path.name in ("rf61_round1_head_on_full_detail.yaml", "rf62_round1_head_on_thinking.yaml",  # #171: RF-61, thinking on
                         "rf65_round1_head_on_stagger.yaml"):  # #178: RF-62, re-asks one at a time
            continue
        assert "llm_view_v2" not in str(load_yaml(path).get("llm_view") or ""), path.name


def test_the_cap_is_the_one_claude_md_records_for_issue_169():
    from negsim.configutil import REPO_ROOT

    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    assert "**Approved for issue #169 only, 2026-12-05:**" in recorded
    assert "**USD 0.60** on that experiment's own calls\n     (`experiment_name: rf61_round1_head_on_full_detail`" in recorded
    assert load_yaml(resolve_path(RF61))["budget"]["cap_usd"] == 0.60


# --- the analysis (negsim.human_targets.full_detail) -------------------------------------------------


def test_the_analysis_compares_rf57_run_1_with_rf61_on_round_1s_two_starts():
    from negsim.human_targets import full_detail as D

    rf57, rf61 = E.ResolutionConfig.load(RF57), E.ResolutionConfig.load(RF61)
    assert (D.BEFORE[1], D.AFTER[1]) == (rf57.experiment_name, rf61.experiment_name)
    assert sorted(case for _, case in D.STARTS) == sorted(g.split("@")[0] for g in rf61.design.as_dict()["geometries"])
    assert len({label for label, _ in D.STARTS}) == 2
