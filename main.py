import os

ENTRY = "At 1:12 a.m. I stared at the blank wall for 9 full minutes and barked once. Whatever was there left. You're welcome. Double breakfast at 7, please."


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
