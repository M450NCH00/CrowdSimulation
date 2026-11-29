"""Issue #161 (RF-57, run 2): run 1's silent sessions on head-on cases with a speed gap (1.48 against 1.10 m/s).

The user's decisions of 2026-11-29: head-on with a speed gap, of the measured mean plus and minus one standard
deviation. New files only: the case source, the case set ``rf57_speed_v1`` and the config; round 1's scenario
file and every earlier case and config are unchanged.
"""

from __future__ import annotations

import collections

from negsim.configutil import PACKAGE_ROOT, REPO_ROOT, load_yaml, resolve_path
from negsim.resolution import experiment as E
from negsim.rulegen.cases import CaseStore

RUN1 = "configs/resolution/rf57_round1_head_on_trait_words.yaml"
RUN2 = "configs/resolution/rf57_round1_head_on_speeds.yaml"
CASE_OF = {"head_on_de176842": "head_on_eeca610e", "head_on_02dfbadb": "head_on_b9b68d1f"}
STORE = CaseStore(PACKAGE_ROOT / "cases")


def _twin(session_id: str) -> str:
    for old, new in CASE_OF.items():
        session_id = session_id.replace(old, new)
    return session_id


# --- the cases ------------------------------------------------------------------------------------


def test_the_speed_cases_are_round_1s_geometries_with_agent_0_faster():
    for old, new in CASE_OF.items():
        before, after = STORE.get(old, 2), STORE.get(new, 1)
        assert after["case_format_version"] == 2 and after["observations"]["0"]["schema_version"] == 3
        assert after["scenario"]["file"] == before["scenario"]["file"] == "configs/scenarios/wide_corridor_head_on.yaml"
        assert after["scenario"]["geometry"] == before["scenario"]["geometry"]
        assert after["source"]["experiment"] == "rf57_source_head_on_speeds"
        assert {k: b["preferred_speed_mps"] for k, b in after["bodies"].items()} == {"0": 1.48, "1": 1.1}
        assert {k: b["preferred_speed_mps"] for k, b in before["bodies"].items()} == {"0": 1.3, "1": 1.3}
        assert {k: round(a["speed_mps"], 2) for k, a in after["snapshot"]["agent"].items()} == {"0": 1.48, "1": 1.1}
        assert after["formation"]["encounter_class"] == "head_on" and after["severity_tier"] == "T3"
        assert {k: b["radius_m"] for k, b in after["bodies"].items()} == {k: b["radius_m"] for k, b in before["bodies"].items()}


def test_the_case_set_is_recorded_and_round_1s_scenario_file_is_untouched():
    assert dict(STORE.case_set("rf57_speed_v1")) == {"head_on_b9b68d1f": 1, "head_on_eeca610e": 1}
    scenario = load_yaml(PACKAGE_ROOT / "configs" / "scenarios" / "wide_corridor_head_on.yaml")
    assert scenario["agent_types"]["pedestrian"]["preferred_speed"] == 1.3 and "overrides" not in scenario["agents"]
    source = load_yaml(PACKAGE_ROOT / "configs" / "cases" / "rf57_source_head_on_speeds.yaml")
    assert source["scenario"] == "configs/scenarios/wide_corridor_head_on.yaml"
    for layout in source["design"]["factors"]["layout"]:
        assert layout["scenario_overrides"]["agents"] == {"overrides": {0: {"preferred_speed": 1.48}, 1: {"preferred_speed": 1.10}}}


# --- the config -------------------------------------------------------------------------------------


def test_run_2_is_run_1_with_only_the_name_the_geometries_and_the_cap_changed():
    one, two = E.ResolutionConfig.load(RUN1), E.ResolutionConfig.load(RUN2)
    assert two.experiment_name == "rf57_round1_head_on_speeds" and two.conditions == ("silent",)
    assert two.design.geometries == ("head_on_eeca610e@1", "head_on_b9b68d1f@1")
    assert one.design.geometries == ("head_on_de176842@2", "head_on_02dfbadb@2")
    raw1, raw2 = load_yaml(resolve_path(RUN1)), load_yaml(resolve_path(RUN2))
    for key in set(raw1) | set(raw2):
        if key in ("experiment_name", "description", "design", "budget"):
            continue
        assert raw1[key] == raw2[key], key
    assert {k: v for k, v in raw1["design"].items() if k != "geometries"} == {k: v for k, v in raw2["design"].items() if k != "geometries"}
    assert {k: v for k, v in raw1["budget"].items() if k != "cap_usd"} == {k: v for k, v in raw2["budget"].items() if k != "cap_usd"}
    assert two.templates["factors"] == "resolve_factors_v3" and two.llm["client"] == "mock" and two.llm_settings().thinking is False


def test_every_run_2_session_is_run_1s_with_the_same_people():
    one = {s.session_id: s for s in E.plan(E.ResolutionConfig.load(RUN1)).sessions}
    two = {s.session_id: s for s in E.plan(E.ResolutionConfig.load(RUN2)).sessions}
    assert len(two) == 272 and {_twin(k) for k in one} == set(two)
    for key, session in one.items():
        twin = two[_twin(key)]
        assert dict(twin.personas) == dict(session.personas) and twin.cell == session.cell and twin.repeat == session.repeat
        assert twin.agents == session.agents


def test_whether_the_assertive_person_is_faster_is_counterbalanced():
    plan = E.plan(E.ResolutionConfig.load(RUN2))
    counts = collections.Counter()
    for s in plan.sessions:
        if "_x" in s.session_id:
            continue
        person1 = s.agents[0] if s.cell["mapping"] == "p1_lower" else s.agents[1]
        fast = plan.cases[s.case_id]["bodies"][str(person1)]["preferred_speed_mps"] == 1.48
        counts[(s.cell["assertiveness"], fast)] += 1
    assert counts == {("p1", True): 64, ("p1", False): 64, ("neither", True): 64, ("neither", False): 64}


def test_the_cap_is_the_one_claude_md_records_for_issue_161_run_2():
    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    assert "**Approved for issue #161 only, run 2, 2026-11-29:**" in recorded
    assert "**USD 0.60** on that experiment's own calls\n     (`experiment_name: rf57_round1_head_on_speeds`" in recorded
    assert load_yaml(resolve_path(RUN2))["budget"]["cap_usd"] == 0.60


def test_no_earlier_config_uses_the_speed_cases():
    for path in (PACKAGE_ROOT / "configs" / "resolution").glob("*.yaml"):
        if path.name == "rf57_round1_head_on_speeds.yaml":
            continue
        geometries = ((load_yaml(path).get("design") or {}).get("geometries") or []) if isinstance(load_yaml(path).get("design"), dict) else []
        assert not any(g.split("@")[0] in CASE_OF.values() for g in geometries), path.name


# --- the analysis (negsim.human_targets.speed_gap) --------------------------------------------------


def _row(p1="holds_ground", p2="gives_way", a1="0", a2="1", first="0", orca="0", resolved="True"):
    return {"p1_assertiveness": p1, "p2_assertiveness": p2, "p1_agent": a1, "p2_agent": a2,
            "who_passed_first_plan_only": first, "who_passed_first_plain_orca": orca, "resolved_plan_only": resolved}


def test_first_is_faster_and_assertive_side():
    from negsim.human_targets import speed_gap as S

    assert S.first_is_faster(_row(), 0) is True and S.first_is_faster(_row(first="1"), 0) is False
    assert S.first_is_faster(_row(first="together"), 0) is None and S.first_is_faster(_row(orca="1"), 0, "plain_orca") is False
    assert S.assertive_side(_row(), 0) == "faster" and S.assertive_side(_row(), 1) == "slower"
    assert S.assertive_side(_row(a1="1", a2="0"), 0) == "slower"
    assert S.assertive_side(_row(p2="holds_ground"), 0) is None and S.assertive_side(_row(p1="gives_way"), 0) is None


def test_the_analysis_maps_run_1s_cases_to_run_2s():
    from negsim.human_targets import speed_gap as S

    assert S.CASE_OF == CASE_OF and S.RUN1[1] == "rf57_round1_head_on_trait_words" and S.RUN2[1] == "rf57_round1_head_on_speeds"
