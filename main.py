"""Emit one debugging rule for developers and AI coding agents.

Trap targeted: the race that only appears under load. The default move,
adding more logging, usually changes the timing enough to hide it. This
rule inverts that instinct: deliberately widen the race window with a
sleep at the suspected point, so the heisenbug stops being intermittent
and becomes a failure that can be reproduced on demand.
"""

import os

RULE = (
    "If a bug only appears under load, do not add more logging; add a "
    "sleep at the suspected race to widen the window, and a heisenbug "
    "becomes a failure you can reproduce on demand."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        target = os.path.join(out_dir, "entry.txt")
        with open(target, "w", encoding="utf-8") as handle:
            handle.write(RULE)
    except OSError:
        # Stdout still carries the rule if the output folder is unwritable.
        pass
    print(RULE)


if __name__ == "__main__":
    main()
