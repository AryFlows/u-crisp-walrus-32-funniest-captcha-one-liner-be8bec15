import os
from pathlib import Path

OPENING = "Your cursor moved in a perfect straight line. Humans wobble. "
CLOSING = "Please wobble, then select the traffic lights."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(OPENING + CLOSING, encoding="utf-8")


if __name__ == "__main__":
    main()
