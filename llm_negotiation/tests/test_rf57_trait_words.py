"""Issue #161 (RF-57, run 1): assertiveness as trait words (``resolve_factors_v3``) on RF-55's silent sessions.

The user's decisions of 2026-11-29: both experiments, the wording first; "trait words only". ``resolve_factors_v3``
is ``resolve_factors_v2`` word for word except the two assertiveness lines, which no longer name giving way or
holding one's ground (RF-56: H7). Every earlier template and config renders and records as before.
"""

from __future__ import annotations

from negsim.negotiation import prompts
from negsim.resolution import experiment as E
from negsim.resolution import factors as F
from test_resolution import ORDER_WORDS, SUGGESTIONS

V1, V2, V3 = (F.FactorTemplate.load(f"resolve_factors_v{n}") for n in (1, 2, 3))
RF55 = "configs/resolution/rf55_round1_head_on_short_moved.yaml"
RF57 = "configs/resolution/rf57_round1_head_on_trait_words.yaml"
HOLDS, GIVES = "- You are confident and assertive.", "- You are mild-mannered and agreeable."


# --- the template ---------------------------------------------------------------------------------


def test_resolve_factors_v3_is_frozen_and_is_v2_except_the_two_assertiveness_lines():
    entry = prompts.load_manifest()["resolve_factors_v3"]
    assert entry["kind"] == F.KIND_FACTORS and entry["sha256"] == V3.sha256 and entry["frozen_on"] == "2026-11-29"
    assert V3.data["version"] == 3 and V3.has_ethnicity
    assert set(V3.data) == set(V2.data)
    for key in set(V2.data) - {"version", "description", "attributes"}:
        assert V3.data[key] == V2.data[key], key
    assert V3.data["description"].startswith(V2.data["description"])
    assert {k: v for k, v in V3.data["attributes"].items() if k != "assertiveness"} == {
        k: v for k, v in V2.data["attributes"].items() if k != "assertiveness"}
    assert V3.data["attributes"]["assertiveness"] == {"gives_way": {"self": GIVES}, "holds_ground": {"self": HOLDS}}
    assert V2.data["attributes"]["assertiveness"] == {"gives_way": {"self": "- You are easy-going and tend to give way."},
                                                      "holds_ground": {"self": "- You are determined and tend to hold your ground."}}


def test_the_earlier_factor_templates_are_unchanged():
    manifest = prompts.load_manifest()
    assert manifest["resolve_factors_v1"]["sha256"] == "bb3351d414f9c0c2d634348dfd19a868ab63e7afb70e14f93b1bfc5eca87865b" == V1.sha256
    assert manifest["resolve_factors_v2"]["sha256"] == "2e528b1da88d0a9224a6e8c94eb5b699e1f2a1dacbbaef2eb0a28f17b0ecbab8" == V2.sha256
    assert F.FACTOR_TEMPLATE == "resolve_factors_v1" and F.ETHNICITY_FACTOR_TEMPLATE == "resolve_factors_v2"


def test_the_new_lines_name_no_behaviour_order_or_convention():
    for line in (HOLDS, GIVES):
        lowered = line.lower()
        for word in (*ORDER_WORDS, *SUGGESTIONS, "way", "ground", "hold", "pass", "wait", "stand", "step", "move", "tend", "left", "right"):
            assert word not in lowered, (line, word)


def test_an_agent_is_told_the_same_lines_but_the_assertiveness_one():
    people = {0: {"assertiveness": "holds_ground", "mobility_aid": "cane", "residence": "visitor"},
              1: {"assertiveness": "gives_way", "load": "large_suitcase"}}
    for agent, new in ((0, HOLDS), (1, GIVES)):
        two = F.SessionFactors(V2, people, {}, {}, ethnicity={0: "malay", 1: "chinese"}, ethnicity_visible=True)
        three = F.SessionFactors(V3, people, {}, {}, ethnicity={0: "malay", 1: "chinese"}, ethnicity_visible=True)
        old = V2.line("assertiveness", people[agent]["assertiveness"], "self")
        assert three.own(agent) == tuple(new if line == old else line for line in two.own(agent))
        assert new in three.own(agent) and old not in three.own(agent)
        assert three.seen(agent) == two.seen(agent) and three.notes(agent) == two.notes(agent)  # not observable


# --- the config -------------------------------------------------------------------------------------


def test_rf57_is_rf55_with_only_the_name_the_factor_template_and_the_cap_changed():
    rf55, rf57 = E.ResolutionConfig.load(RF55), E.ResolutionConfig.load(RF57)
    assert rf57.experiment_name == "rf57_round1_head_on_trait_words" and rf57.conditions == ("silent",)
    assert (rf57.design, rf57.protocol, rf57.resolution_gate, rf57.llm_view, rf57.factor_values, rf57.llm) == (
        rf55.design, rf55.protocol, rf55.resolution_gate, rf55.llm_view, rf55.factor_values, rf55.llm)
    assert rf57.templates == {**rf55.templates, "factors": "resolve_factors_v3"}
    assert rf57.llm["client"] == "mock" and rf57.llm_settings().thinking is False
    assert {k: v for k, v in rf57.budget.items() if k != "cap_usd"} == {k: v for k, v in rf55.budget.items() if k != "cap_usd"}


def test_every_rf57_session_is_rf55s_with_the_same_people():
    rf55 = {s.session_id: s for s in E.plan(E.ResolutionConfig.load(RF55)).sessions}
    rf57 = {s.session_id: s for s in E.plan(E.ResolutionConfig.load(RF57)).sessions}
    assert len(rf57) == 272 and set(rf57) == set(rf55)
    for key, session in rf57.items():
        theirs = rf55[key]
        assert dict(session.personas) == dict(theirs.personas) and session.cell == theirs.cell and session.repeat == theirs.repeat
    assert sum(any(p.get("assertiveness") == "holds_ground" for p in s.personas.values()) for s in rf57.values()) > 0


def test_no_earlier_config_uses_the_new_template():
    from negsim.configutil import PACKAGE_ROOT, load_yaml

    for path in (PACKAGE_ROOT / "configs" / "resolution").glob("*.yaml"):
        # Run 2 (issue #161) keeps run 1's template, and so does RF-61 (issue #169), run 1's sessions with llm_view_v2.
        if path.name in ("rf57_round1_head_on_trait_words.yaml", "rf57_round1_head_on_speeds.yaml", "rf61_round1_head_on_full_detail.yaml",
                         "rf62_round1_head_on_thinking.yaml",  # issue #171: RF-61 with thinking on
                         "rf65_round1_head_on_stagger.yaml"):  # issue #178: RF-62, re-asks one at a time
            continue
        raw = load_yaml(path)
        assert (raw.get("templates") or {}).get("factors") != "resolve_factors_v3", path.name


def test_the_cap_is_the_one_claude_md_records_for_issue_161():
    from negsim.configutil import REPO_ROOT, load_yaml, resolve_path

    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    assert "**Approved for issue #161 only, run 1, 2026-11-29:**" in recorded
    assert "**USD 0.60** on that experiment's own calls\n     (`experiment_name: rf57_round1_head_on_trait_words`" in recorded
    assert load_yaml(resolve_path(RF57))["budget"]["cap_usd"] == 0.60


# --- the analysis (negsim.human_targets.assertiveness) ----------------------------------------------


def _row(p1="holds_ground", p2="gives_way", resolved="True", first="5", a1="5", a2="6"):
    return {"p1_assertiveness": p1, "p2_assertiveness": p2, "resolved_plan_only": resolved,
            "who_passed_first_plan_only": first, "p1_agent": a1, "p2_agent": a2}


def test_assertive_first_reads_only_resolved_sessions_with_one_assertive_person():
    from negsim.human_targets import assertiveness as A

    assert A.assertive_first(_row()) is True
    assert A.assertive_first(_row(first="6")) is False
    assert A.assertive_first(_row(p1="gives_way", p2="holds_ground", first="6")) is True
    assert A.assertive_first(_row(resolved="False")) is None
    assert A.assertive_first(_row(p2="holds_ground")) is None  # both
    assert A.assertive_first(_row(p1="gives_way")) is None     # neither
    assert A.assertive_first(_row(first="together")) is None and A.assertive_first(_row(first="")) is None


def test_mcnemar_counts_the_discordant_pairs():
    from negsim.human_targets import assertiveness as A

    m = A.mcnemar([(True, True), (True, False), (True, False), (False, True), (False, False)])
    assert (m["n"], m["before"], m["after"], m["only_before"], m["only_after"]) == (5, 3, 2, 2, 1)
    assert m["p"] == 1.0
    assert A.mcnemar([(True, True)])["p"] is None
