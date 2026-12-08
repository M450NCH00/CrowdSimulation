"""Re-asks one at a time: RF-62 (both re-asked at once) against RF-65 (one now, the other 1.0 s later), the same
sessions (issue #178).

    python -m negsim.human_targets.stagger                  # writes runs/rf65_round1_head_on_stagger/analysis/
    python -m negsim.human_targets.stagger --runs <folder>  # a folder holding both runs (e.g. a mock rehearsal)

Reads finished runs only; no model is called. RF-65 is RF-62's 272 silent sessions (thinking on, ``llm_view_v2``)
with one change: ``protocol.reask_one_at_a_time`` (protocol point 5b). The parts are ``full_detail``'s (resolved
paired and by start, asking again, who passes first by assertiveness, the human targets by RF-56's method), on
these two runs. How each pair started, whether they recovered and the dance are ``analysis.start_walls``'s, run on
the two run folders; the mirror rate is RF-63's dance check
(``runs/rf62_round1_head_on_thinking/analysis/rf63_dance_check.py``).
"""

from __future__ import annotations

from typing import Optional, Sequence

from . import full_detail as F
from . import report as R

BEFORE = ("rf62_together", "rf62_round1_head_on_thinking", "RF-62, re-asked together")
AFTER = ("rf65_one_at_a_time", "rf65_round1_head_on_stagger", "RF-65, re-asked one at a time")
STUDY = R.Study("rf65", "RF-62 and RF-65 against the human targets (issue #178, RF-65)", R.RUNS / AFTER[1] / "analysis", ("", ""))
TITLE = "# Re-asks one at a time: RF-62 against RF-65 (issue #178)"


def main(argv: Optional[Sequence[str]] = None) -> int:
    return F.main(argv, BEFORE, AFTER, STUDY, TITLE, "rf65_stagger", __doc__)


if __name__ == "__main__":
    raise SystemExit(main())
