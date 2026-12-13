"""Issue #76 (RF-20): rule extraction from round 2 (the narrow passage, RF-68's run), which failed its gate.

The user decided on 2026-12-09 to extract from RF-68's 33 resolved sessions anyway. Two config options make that
possible, and both leave earlier configs exactly as they were: ``gate.extract_if_failed`` (the decision and its
reason) and ``sessions.repeats: all`` (every repeat pooled, the gate still on the first runs, the held-out quarter
drawn by cell).
"""

from __future__ import annotations

import copy

import pytest

from negsim.configutil import REPO_ROOT, ConfigError, load_yaml, resolve_path
from negsim.extraction import experiment as X
from negsim.extraction import table as T

RF20 = "configs/extraction/rf20_round2_passage.yaml"
RF63 = "configs/extraction/rf63_round1_head_on_thinking.yaml"


@pytest.fixture(scope="module")
def rf20_plan():
    return X.plan(X.ExtractionConfig.load(RF20))


def _raw(path: str) -> dict:
    return copy.deepcopy(load_yaml(resolve_path(path)))


def test_rf20_is_rf63s_method_on_rf68s_run():
    rf20, rf63 = X.ExtractionConfig.load(RF20), X.ExtractionConfig.load(RF63)
    assert list(rf20.sources) == ["runs/rf68_round2_passage_from_ends"]
    assert list(rf20.encounter_types) == ["single_file_segment"]
    for name in ("template", "held_out_share", "sample_size", "agreement_min", "min_runs", "gate_required"):
        assert getattr(rf20, name) == getattr(rf63, name), name
    assert dict(rf20.llm) == dict(rf63.llm)
    assert len(rf20.run_seeds) == 3 and set(rf20.run_seeds).isdisjoint(rf63.run_seeds)
    assert rf20.all_repeats and "The user, 2026-12-09" in rf20.gate_override


def test_earlier_configs_store_exactly_what_they_stored_before():
    for path in ("configs/extraction/round1_head_on.yaml", "configs/extraction/rf58_round1_head_on.yaml", RF63):
        config = X.ExtractionConfig.load(path)
        assert config.gate_override is None and not config.all_repeats
        stored = config.as_dict()
        assert "sessions" not in stored and stored["gate"] == {"require": True}


def test_the_gate_reads_the_first_runs_and_fails_but_the_type_is_extracted(rf20_plan):
    (passage,) = rf20_plan.types
    assert (passage.gate["resolved"], passage.gate["n"], passage.gate["threshold"]) == (7, 32, 0.5)
    assert passage.gate["status"] == X.STATUS_FAILS_EXTRACTED and not passage.gate["passes"]
    assert passage.gate["extract_if_failed"].startswith("The user, 2026-12-09")
    assert passage.skipped is None and len(passage.rendered) == 3
    tables = passage.tables
    assert (len(tables.main_sessions), len(tables.held_out_sessions), len(tables.failed_sessions)) == (24, 9, 95)


def test_the_held_out_quarter_is_whole_cells(rf20_plan):
    (passage,) = rf20_plan.types
    tables = passage.tables
    held_cells = {T.repeat_group(s.session_id) for s in tables.held_out_sessions}
    main_cells = {T.repeat_group(s.session_id) for s in tables.main_sessions}
    assert len(held_cells) == 5 and len(held_cells | main_cells) == 20
    assert held_cells.isdisjoint(main_cells)
    for rendered in passage.rendered:  # no held-out session is ever shown in full
        assert len(rendered.sampled) == 15
        assert set(rendered.sampled).isdisjoint(s.session_id for s in tables.held_out_sessions)
        assert {T.repeat_group(sid) for sid in rendered.sampled}.isdisjoint(held_cells)


def test_without_the_decision_a_failed_type_is_still_skipped():
    raw = _raw(RF20)
    del raw["gate"]["extract_if_failed"]
    (passage,) = X.plan(X.ExtractionConfig.from_raw(raw)).types
    assert passage.gate["status"] == "fails" and passage.skipped and "failed its resolution gate" in passage.skipped


def test_with_first_runs_only_the_seven_resolved_are_all_there_is():
    raw = _raw(RF20)
    del raw["sessions"]
    (passage,) = X.plan(X.ExtractionConfig.from_raw(raw)).types
    tables = passage.tables
    assert len(tables.main_sessions) + len(tables.held_out_sessions) == 7 and len(tables.failed_sessions) == 25


@pytest.mark.parametrize("gate, sessions", [
    ({"require": True, "extract_if_failed": "  "}, None),
    ({"require": True, "extract_if_failed": 1}, None),
    (None, {"repeats": "some"}),
    (None, {"every": "all"}),
])
def test_malformed_options_are_refused(gate, sessions):
    raw = _raw(RF20)
    if gate is not None:
        raw["gate"] = gate
    if sessions is not None:
        raw["sessions"] = sessions
    with pytest.raises(ConfigError):
        X.ExtractionConfig.from_raw(raw)


def test_a_split_by_cell_keeps_every_repeat_of_a_cell_together():
    class FakeSession:
        def __init__(self, session_id: str):
            self.session_id = session_id

    sessions = [FakeSession(f"S_c{c}_r{r}") for c in range(8) for r in (1, 2, 3)]
    main, held = T.held_out_split(sessions, 0.25, 1, by_cell=True)
    assert len(held) == 6 and len(main) == 18  # 2 of 8 cells, 3 repeats each
    assert {T.repeat_group(s.session_id) for s in held}.isdisjoint(T.repeat_group(s.session_id) for s in main)
    by_session, _ = T.held_out_split(sessions, 0.25, 1)
    assert len(by_session) == 18  # the old split, by session, is unchanged


def test_the_cap_is_the_one_claude_md_records_for_issue_76():
    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    assert "**Approved for issue #76 only, 2026-12-09:**" in recorded
    assert "a cap of **USD 0.10** on that experiment's own calls (`experiment_name: rf20_round2_passage`;" in recorded
    assert X.ExtractionConfig.load(RF20).budget["cap_usd"] == 0.10


def test_the_translation_config_is_rf64s_with_its_own_name_and_the_recorded_cap():
    rf64 = load_yaml(resolve_path("configs/translation/rf64_round1_head_on_thinking.yaml"))
    rf20 = load_yaml(resolve_path("configs/translation/rf20_round2_passage.yaml"))
    assert rf20["extraction"] == "runs/rf20_round2_passage" and rf20["statuses"] == ["candidate"]
    # its own experiment name, so that the extraction's spend is not counted against the translation's cap
    assert rf20["experiment_name"] == "rf20_round2_passage_translation"
    for key in ("template", "llm", "identity", "screening"):
        assert rf20[key] == rf64[key], key
    recorded = (REPO_ROOT / "CLAUDE.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    assert "**Approved for issue #76 only, translation, 2026-12-09:**" in recorded
    assert "a cap of **USD 0.05** on that experiment's own calls\n     (`experiment_name: rf20_round2_passage_translation`;" in recorded
    assert rf20["budget"]["cap_usd"] == 0.05
