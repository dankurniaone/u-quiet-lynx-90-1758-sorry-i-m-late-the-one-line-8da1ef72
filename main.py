import os

LINE = "Sorry, I sent 'on my way' to your mum by mistake again, actually went, and got tea and questions about us."


def write_line(folder):
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


def output_folders():
    folders = [os.environ.get("MAKEFUN_OUTPUT_DIR"), "/output", "output"]
    seen = []
    for folder in folders:
        if folder and folder not in seen:
            seen.append(folder)
    return seen


def main():
    for folder in output_folders():
        try:
            write_line(folder)
        except OSError:
            pass
    print(LINE)


if __name__ == "__main__":
    main()
