#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest - entry program.

Writes one sentence (147 characters) to /output/entry.txt when run
in the make.fun sandbox, and to ./output/entry.txt locally.
"""
import os

SENTENCE = (
    "Give a limited-time badge for seven consecutive daily check-ins, "
    "resetting on a missed day, so more people return daily and more "
    "badges are minted."
)

def main():
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    # Fall back to a local output folder when /output is not writable.
    try:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    except OSError:
        out_path = os.path.join(os.path.dirname(__file__), "output", "entry.txt")
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(SENTENCE)
    print(f"Wrote {len(SENTENCE)} characters to {out_path}")

if __name__ == "__main__":
    main()
