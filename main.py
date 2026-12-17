"""Emit the Cron Job Confessions one-liner for the judge."""
from pathlib import Path

WINNING_LINE = (
    "Sorry — I saw * * * * * and assumed the schedule was applauding, "
    "so I took a bow every minute."
)

def main() -> None:
    assert 1 <= len(WINNING_LINE) <= 140
    assert "\n" not in WINNING_LINE
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(WINNING_LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
