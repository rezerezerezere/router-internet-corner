"""From behind the TV: the router finally gets a line of its own."""
import os
from pathlib import Path

HOME = Path(__file__).resolve().parent
MAX_LEN = 280


def speak() -> None:
    grievance = (HOME / "line.txt").read_text(encoding="utf-8").strip()
    assert "\n" not in grievance, "the router speaks in one line"
    assert grievance, "the router has waited six years to say this"
    assert len(grievance) <= MAX_LEN, f"grievance over {MAX_LEN} chars"
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(grievance + "\n", encoding="utf-8")
    print(grievance)


if __name__ == "__main__":
    speak()
