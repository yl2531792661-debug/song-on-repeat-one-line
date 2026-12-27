"""The Song on Repeat in Your Head: One Line.

Angles drafted:
1. 'Mr. Brightside' for the ninth time today — I keep rewinding to 'coming out of my cage' like the cage is my inbox and I'm doing great.
2. 'Levitating' on loop since Tuesday; I know the exact breath before the chorus and I still act surprised every single time.
3. 'As It Was' again — fourth replay, and I'm harmonising with the 'you know it's not the same' bit like it owes me money.

Winner: Angle 1. A real, universally known song, a counted ninth replay, and the cage-as-inbox twist makes it personal.
"""

import os
from pathlib import Path

ENTRY = "'Mr. Brightside' for the ninth time today — I keep rewinding to 'coming out of my cage' like the cage is my inbox and I'm doing great."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1 to 200 characters"
    assert ENTRY.strip(), "entry must not be only white space"
    assert "Mr. Brightside" in ENTRY and "ninth time" in ENTRY, "line must keep the song and the ninth replay"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()

# Final note: ninth replay today, still rewinding to coming out of
# the cage like the cage is an inbox.
