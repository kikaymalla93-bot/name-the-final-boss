"""Name the Final Boss entry.

Writes one original final boss name to /output/entry.txt.
"""

from pathlib import Path

BOSS_NAME = "The Final Threnody"

MAX_CHARS = 60


def main() -> None:
    name = BOSS_NAME
    if len(name) > MAX_CHARS:
        name = name[:MAX_CHARS].rstrip()
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(name + "\n", encoding="utf-8")
    print(name)


if __name__ == "__main__":
    main()
