"""One sentence for the bug that only exists under load.

Logging a race usually perturbs its timing until it hides. The cheaper
experiment is the opposite: slow the suspected interleaving down on
purpose. A short sleep widens the window where the two sides can cross,
so an intermittent heisenbug turns into a failure that happens whenever
you ask for it — and a failure you can summon is a failure you can fix.
The concrete 100 ms matters: long enough to lose every race, short
enough to leave in while you verify the fix removes the symptom.
"""

import os
from pathlib import Path

ENTRY = (
    "When a bug only shows under load, don't add logs; add a 100 ms "
    "sleep at the suspected race, widening the window until the "
    "heisenbug fails on demand."
)


def emit() -> str:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    try:
        folder.mkdir(parents=True, exist_ok=True)
        (folder / "entry.txt").write_text(ENTRY, encoding="utf-8")
    except OSError:
        pass  # stdout below still carries the entry
    return ENTRY


if __name__ == "__main__":
    print(emit())
