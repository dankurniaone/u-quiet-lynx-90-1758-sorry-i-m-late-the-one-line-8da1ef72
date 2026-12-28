import os

LINE = (
    "Sorry, boss, your 'quick call?' arrived while I was holding "
    "my resignation letter, and neither of us was ready to send first."
)


def write_entry():
    assert 1 <= len(LINE) <= 160
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(os.path.join(out_dir, "entry.txt"))
    for extra in ("/output/entry.txt", os.path.join("output", "entry.txt")):
        if extra not in targets:
            targets.append(extra)
    for path in targets:
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(LINE + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
    print(LINE)
