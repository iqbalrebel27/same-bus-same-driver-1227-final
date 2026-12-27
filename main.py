"""Same Bus, Same Driver — one-sentence entry.

Writes the single sentence to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to the current working directory). Stdlib only.
"""

import os
from pathlib import Path

LINE = "I'll make it this time, I tell myself, sprinting every morning as the same bus driver watches me in the mirror and pulls away."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd())
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
