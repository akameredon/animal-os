#!/usr/bin/env python3
"""
Finds daily memory logs older than 35 days that haven't been rolled into a
monthly summary yet, and concatenates them into a staging file. An agent
then reads that staging file and writes the actual monthly summary --
compression requires judgment, this script only does the mechanical gathering.

Usage:
    python scripts/memory_compact.py
"""
import os
import re
import datetime

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGS_DIR = os.path.join(REPO, "MEMORY", "logs")
MONTHLY_DIR = os.path.join(REPO, "MEMORY", "summaries", "monthly")
STAGING_DIR = os.path.join(REPO, "MEMORY", "memory-compaction")

CUTOFF_DAYS = 35


def month_key(date_str):
    return date_str[:7]  # "YYYY-MM"


def main():
    if not os.path.isdir(LOGS_DIR):
        print("No logs directory yet -- nothing to compact.")
        return

    today = datetime.date.today()
    log_files = sorted(f for f in os.listdir(LOGS_DIR) if re.match(r"\d{4}-\d{2}-\d{2}\.md$", f))

    by_month = {}
    for fname in log_files:
        date_str = fname.replace(".md", "")
        file_date = datetime.date.fromisoformat(date_str)
        age_days = (today - file_date).days
        if age_days < CUTOFF_DAYS:
            continue
        mk = month_key(date_str)
        existing_summary = os.path.join(MONTHLY_DIR, f"{mk}.md")
        if os.path.exists(existing_summary):
            continue  # already summarized
        by_month.setdefault(mk, []).append(fname)

    if not by_month:
        print("Nothing ready for compaction (need logs older than "
              f"{CUTOFF_DAYS} days without an existing monthly summary).")
        return

    os.makedirs(STAGING_DIR, exist_ok=True)
    for mk, files in by_month.items():
        staging_path = os.path.join(STAGING_DIR, f"{mk}-staging.md")
        with open(staging_path, "w", encoding="utf-8") as out:
            out.write(f"# Staging: raw logs for {mk} -- summarize into "
                      f"summaries/monthly/{mk}.md then delete this file\n\n")
            for fname in sorted(files):
                out.write(open(os.path.join(LOGS_DIR, fname), encoding="utf-8").read())
                out.write("\n---\n\n")
        print(f"Staged {len(files)} daily logs for {mk} -> {staging_path}")

    print("\nNext step (agent, not script): read each staging file and "
          "write the compressed summary to MEMORY/summaries/monthly/[month].md")


if __name__ == "__main__":
    main()
