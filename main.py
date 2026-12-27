"""Sorry I'm late: one excuse for a late reply, 160 characters at most."""

import os
from pathlib import Path

LINE = (
    "Sorry, I read this in the shower and answered out loud. "
    "The shampoo heard everything and let me believe I'd replied."
)
LIMIT = 160


def targets():
    places = []
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        places.append(Path(configured))
    places.append(Path("/output"))
    places.append(Path.cwd() / "output")
    return places


def main():
    if not 1 <= len(LINE) <= LIMIT:
        raise SystemExit(f"line is {len(LINE)} characters, limit is {LIMIT}")
    written = []
    for place in targets():
        try:
            place.mkdir(parents=True, exist_ok=True)
            (place / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
            written.append(str(place / "entry.txt"))
        except OSError:
            continue
    if not written:
        raise SystemExit("could not write entry.txt anywhere")
    print(LINE)
    print(f"({len(LINE)} characters, wrote {', '.join(written)})")


if __name__ == "__main__":
    main()
