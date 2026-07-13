#!/usr/bin/env python3
"""
Appends a timestamped entry to today's memory log file.
Creates the file with a header if it doesn't exist yet.

Usage:
    python scripts/memory_log.py "Ran this week's batch: 5 topics researched,
    3 posted, 2 pending edit."
"""
import sys
import os
import datetime

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGS_DIR = os.path.join(REPO, "MEMORY", "logs")


def main():
    if len(sys.argv) < 2:
        print('Usage: python memory_log.py "entry text"')
        sys.exit(1)

    entry_text = " ".join(sys.argv[1:])
    now = datetime.datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M")
    log_path = os.path.join(LOGS_DIR, f"{date_str}.md")

    os.makedirs(LOGS_DIR, exist_ok=True)

    is_new = not os.path.exists(log_path)
    with open(log_path, "a", encoding="utf-8") as f:
        if is_new:
            f.write(f"# Log — {date_str}\n\n")
        f.write(f"- **{time_str}** — {entry_text}\n")

    print(f"Logged to {log_path}")


if __name__ == "__main__":
    main()
