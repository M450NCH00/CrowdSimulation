"""Thinking mode on: RF-61 (thinking off) against RF-62 (thinking on), the same sessions (issue #171).

    python -m negsim.human_targets.thinking                  # writes runs/rf62_round1_head_on_thinking/analysis/
    python -m negsim.human_targets.thinking --runs runs_mock  # the same on a mock rehearsal

Reads finished runs only; no model is called. RF-62 is RF-61's 272 silent sessions (``llm_view_v2``) with one
change: DeepSeek's thinking mode on (``max_tokens`` 16000, ``timeout_s`` 240 so the reasoning fits). The parts
are ``full_detail``'s (resolved paired and by start, asking again, who passes first by assertiveness, the human
targets by RF-56's method), on these two runs. How each pair started and whether they recovered is
``analysis.start_walls``'s, run on the two run folders.
"""

from __future__ import annotations

from typing import Optional, Sequence

from . import full_detail as F
from . import report as R

BEFORE = ("rf61_think_off", "rf61_round1_head_on_full_detail", "RF-61, thinking off")
AFTER = ("rf62_think_on", "rf62_round1_head_on_thinking", "RF-62, thinking on")
STUDY = R.Study("rf62", "RF-61 and RF-62 against the human targets (issue #171, RF-62)", R.RUNS / AFTER[1] / "analysis", ("", ""))
TITLE = "# Thinking mode on: RF-61 against RF-62 (issue #171)"


def main(argv: Optional[Sequence[str]] = None) -> int:
    return F.main(argv, BEFORE, AFTER, STUDY, TITLE, "rf62_thinking", __doc__)


if __name__ == "__main__":
    raise SystemExit(main())
