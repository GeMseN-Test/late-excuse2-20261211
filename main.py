"""Funniest One-Line Excuse for Being Late entry."""

import os

LINE = (
    "Sorry I'm late — my 6:40 bus stopped for a funeral procession, "
    "then the driver saw the hearse had our route number and just "
    "followed it to the cemetery."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
