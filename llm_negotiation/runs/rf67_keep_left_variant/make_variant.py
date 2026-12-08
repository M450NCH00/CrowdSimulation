"""Issue #182 (RF-67): keep left without its speed, a hand-made variant of RF-64's translated rule.

Reads ``ext_head_on_4fbf705e5f`` v2 (RF-64's staging database), removes ``speed_mps`` from its one step,
and freezes the result as ``hand_head_on_keep_left_no_speed`` v1 in this folder's own staging database
(``rule_db_staging/``), through the project's ``StagingDatabase``. Nothing else of the rule changes, apart
from what makes it a new rule: its id, version 1, its description, provenance (``source_type: hand_written``,
pointing to the source file by path and SHA-256), and no ``screening`` (the source's screening was of the
source). The translated rule is not edited. Run it from ``llm_negotiation/``; running it again writes nothing.

    python runs/rf67_keep_left_variant/make_variant.py
"""

from __future__ import annotations

import copy
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]  # llm_negotiation/
sys.path.insert(0, str(ROOT))

import yaml  # noqa: E402

from negsim.rules.database import RuleDatabase, file_sha256  # noqa: E402
from negsim.rulegen.writer import StagingDatabase  # noqa: E402

SOURCE = ROOT / "runs/rf64_round1_head_on_thinking/rule_db_staging/extracted/rules/ext_head_on_4fbf705e5f.v2.yaml"
VARIANT_ID = "hand_head_on_keep_left_no_speed"
OUT = HERE / "rule_db_staging"


def variant(source: dict) -> dict:
    rule = copy.deepcopy(source)
    steps = rule["directive"]["both"]["steps"]
    assert len(steps) == 1 and "speed_mps" in steps[0], "the source rule is not the one this script was written for"
    del steps[0]["speed_mps"]
    rule.pop("screening", None)
    rule["rule_id"], rule["version"] = VARIANT_ID, 1
    rule["description"] = (f"{source['description']} Hand-made variant (issue #182, RF-67): RF-64's keep left with its "
                           "speed (1.15 m/s) removed, so walkers keep their own speed.")
    rule["provenance"] = {
        "source_type": "hand_written",
        "source_ref": (f"{source['rule_id']} v{source['version']} "
                       f"(runs/rf64_round1_head_on_thinking/rule_db_staging/extracted/rules/{SOURCE.name}, sha256 "
                       f"{file_sha256(SOURCE)}) with speed_mps removed from its one step"),
        "created_at": "2026-12-08",
        "author": "Claude Code (claude-opus-5-5), at the user's request of 2026-12-08 (issue #182)",
        "notes": ("Not extracted and not a model's output: a hand edit of an extracted rule, to test whether the speed it "
                  "sets makes it a trade-off (RF-66, issue #180). Everything but speed_mps is the source's. A candidate, "
                  "not checked against evidence about people."),
        "validation_evidence": copy.deepcopy(source["provenance"]["validation_evidence"]),
    }
    return rule


def main() -> int:
    source = yaml.safe_load(SOURCE.read_text(encoding="utf-8"))
    staging = StagingDatabase(OUT)
    staging.create()
    name, written = staging.write(variant(source), f"hand-made from {source['rule_id']} v{source['version']} without speed_mps (issue #182, RF-67)")
    RuleDatabase.load(OUT)  # it must load whole
    print(f"{'wrote' if written else 'unchanged'}: {OUT.relative_to(ROOT).as_posix()}/{name}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
