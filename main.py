"""make.fun entry: the backup plan for when the Wi-Fi dies completely."""

import os

ENTRY = "When the Wi-Fi dies completely, we'll finally open the 2019 board game, lose the instructions, and argue in person like our ancestors, only with more snacks."

assert len(ENTRY) <= 200


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
