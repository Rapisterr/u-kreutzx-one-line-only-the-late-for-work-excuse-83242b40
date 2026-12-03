import os
import sys

LINE = "Sorry I'm late\u2014a pigeon and I had a staredown, and I blinked first."


def main():
    if not (1 <= len(LINE) <= 120) or not LINE.strip():
        sys.exit("entry must be 1-120 non-whitespace characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
