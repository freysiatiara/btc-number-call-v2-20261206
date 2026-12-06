import os
import sys

ENTRY = "$45,500. An RSI of 15 after the flush to $40,833 cleared leveraged longs, so short-covering into the weekly close lifts BTC back to its 4 December close of $45,500."


def resolve_output_path():
    if os.environ.get("ENTRY_OUTPUT"):
        return os.environ["ENTRY_OUTPUT"]
    for var in ("OUTPUT_DIR", "MAKEFUN_OUTPUT_DIR"):
        base = os.environ.get(var)
        if base:
            return os.path.join(base, "entry.txt")
    return "/output/entry.txt"


def main():
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 280:
        print("entry must be 1-280 non-blank characters", file=sys.stderr)
        sys.exit(1)
    path = resolve_output_path()
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)
    print("wrote " + path)


if __name__ == "__main__":
    main()
