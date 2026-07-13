#!/usr/bin/env python3
"""
Creates today's platform-policy-log file with the standard section headers,
pre-filled with the platforms this fork actually publishes to (read from
tracker.csv's posted_* columns). The agent fills in the actual findings
after running its web searches -- this script only handles the mechanical
scaffolding so the format stays consistent every week.

Usage:
    python scripts/scaffold_policy_check.py
"""
import os
import csv
import datetime

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOG_DIR = os.path.join(REPO, "08-monetization", "platform-policy-log")
TRACKER = os.path.join(REPO, "07-tracker", "tracker.csv")

PLATFORM_COLUMN_MAP = {
    "posted_youtube": "YouTube",
    "posted_tiktok": "TikTok",
    "posted_reels": "Instagram Reels",
    "posted_shorts": "YouTube Shorts",
}


def detect_active_platforms():
    active = set()
    if os.path.exists(TRACKER):
        with open(TRACKER, encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                for col, platform in PLATFORM_COLUMN_MAP.items():
                    if row.get(col, "").strip().lower() == "yes":
                        active.add(platform)
    if not active:
        active = {"YouTube", "TikTok", "Instagram Reels"}  # sane default
    return sorted(active)


def most_recent_log():
    if not os.path.isdir(LOG_DIR):
        return None
    files = sorted(f for f in os.listdir(LOG_DIR) if f.endswith(".md"))
    return files[-1] if files else None


def main():
    os.makedirs(LOG_DIR, exist_ok=True)
    today = datetime.date.today().isoformat()
    out_path = os.path.join(LOG_DIR, f"{today}.md")

    if os.path.exists(out_path):
        print(f"Already exists: {out_path}")
        return

    platforms = detect_active_platforms()
    prev = most_recent_log()

    lines = [f"# Platform Policy Check — {today}\n"]
    if prev:
        lines.append(f"Comparing against previous check: `{prev}`\n")
    else:
        lines.append("No previous check on file — this is the first one.\n")

    for p in platforms:
        lines.append(f"\n## {p}")
        lines.append("- Current policy summary: [agent fills in from live search]")
        lines.append("- What changed since last check: [agent fills in, or 'no material change found']")
        lines.append("- Action items for this week's batch: [agent fills in, or 'none']")

    lines.append("\n## Overall gate decision")
    lines.append("- [ ] Clear to proceed with this week's batch as planned")
    lines.append("- [ ] Proceed with changes noted above")
    lines.append("- [ ] Block — route affected topic(s) back to Topic Strategist")

    with open(out_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")

    print(f"Scaffolded {out_path} for platforms: {', '.join(platforms)}")
    print("Agent: fill in each section from live web search before the "
          "Orchestrator proceeds to Trend Scanner.")


if __name__ == "__main__":
    main()
