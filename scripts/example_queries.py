from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"
if str(SRC) not in sys.path:
    sys.path.insert(0, str(SRC))

from reddit_insights.client import build_search_url, default_pilot_plans


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate example read-only Reddit query plans for the pilot."
    )
    parser.add_argument("--json", action="store_true", help="emit JSON instead of text")
    args = parser.parse_args()

    plans = default_pilot_plans()
    rows = [
        {
            **plan.to_dict(),
            "url": build_search_url(plan),
        }
        for plan in plans
    ]

    if args.json:
        print(json.dumps(rows, indent=2))
        return 0

    print("Reddit Community Insights Pilot")
    print()
    for row in rows:
        print(f"- r/{row['subreddit']}")
        print(f"  query: {row['query']}")
        print(f"  url:   {row['url']}")
        print()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
