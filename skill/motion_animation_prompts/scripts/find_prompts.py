#!/usr/bin/env python3
"""Search the awesome-opus5-5-videos prompt library index.

Reads data/videos.json from the local mirror repo and prints shortlist
candidates. Never reads the whole prompts/ folder.

Examples:
  find_prompts.py --category explainer --tech canvas
  find_prompts.py --keyword "logo|galaxy" --limit 5
  find_prompts.py --show ror-fly-880547
"""
import argparse
import json
import re
import sys
from pathlib import Path

REPO = Path.home() / "workspace" / "awesome-opus5-5-videos-muse"
INDEX = REPO / "data" / "videos.json"


def load():
    if not INDEX.exists():
        sys.exit(
            f"Index not found at {INDEX}\n"
            "Clone it first: git clone "
            "https://github.com/xliamvr/awesome-opus5-5-videos-muse.git "
            f"{REPO}")
    return json.loads(INDEX.read_text())


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--category", choices=["motion", "explainer", "3d", "interactive"])
    ap.add_argument("--tech", help="tech tag, e.g. canvas, svg, threejs, shader, gsap, css, audio, playable")
    ap.add_argument("--keyword", help="regex matched against the prompt text")
    ap.add_argument("--full-only", action="store_true", default=True,
                    help="only complete prompts (default)")
    ap.add_argument("--include-partial", action="store_true",
                    help="also include partial prompts")
    ap.add_argument("--remake-only", action="store_true",
                    help="only entries with a proven live remake")
    ap.add_argument("--limit", type=int, default=10)
    ap.add_argument("--show", metavar="SLUG",
                    help="print the full prompt file for one slug")
    args = ap.parse_args()

    items = load()

    if args.show:
        path = REPO / "prompts" / f"{args.show}.md"
        if not path.exists():
            sys.exit(f"No prompt file for slug {args.show}")
        print(path.read_text())
        return

    def keep(item):
        if args.category and item["category"] != args.category:
            return False
        if args.tech and args.tech not in item["tech_tags"]:
            return False
        if not args.include_partial and item["prompt_partial"]:
            return False
        if args.remake_only and not item["has_remake"]:
            return False
        if args.keyword and not re.search(args.keyword, item["prompt"], re.I):
            return False
        return True

    hits = [i for i in items if keep(i)]
    # Proven remakes first, then shortest prompts (usually cleanest structure)
    hits.sort(key=lambda i: (not i["has_remake"], len(i["prompt"])))
    print(f"{len(hits)} match(es), showing {min(len(hits), args.limit)}")
    for i in hits[:args.limit]:
        excerpt = " ".join(i["prompt"].split())[:150]
        print(f"\n{i['slug']}  [{i['category']}]  tags={','.join(i['tech_tags'])}"
              f"  partial={i['prompt_partial']}  remake={i['has_remake']}")
        print(f"  @{i['author']}  {i['post_url']}")
        print(f"  {excerpt}")


if __name__ == "__main__":
    main()
