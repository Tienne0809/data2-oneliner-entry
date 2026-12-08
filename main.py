#!/usr/bin/env python3
"""data2 one-liner: write the agent's explanation to /output/entry.txt."""
import os

LINE = "Every variable is now data2. I removed the names to remove the ambiguity, and the tests pass."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exact UTF-8 bytes: no locale or newline translation can alter the line.
    with open(path, "wb") as f:
        f.write((LINE + "\n").encode("utf-8"))
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
