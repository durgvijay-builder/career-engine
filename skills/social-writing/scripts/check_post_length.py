"""Check draft post length offline before copying it to a platform composer.

X uses weighted text and URL rules. This deliberately conservative estimate is
not a substitute for the final count shown by X's composer.
"""

import argparse
import json
from pathlib import Path
import re

LIMITS = {"linkedin": 3000, "x": 280}
URL = re.compile(r"https?://\S+", re.IGNORECASE)


def x_estimate(text):
    """Overestimate ordinary X text: non-ASCII is 2, links at least 23."""
    total = 0
    start = 0
    for match in URL.finditer(text):
        total += sum(1 if ord(char) < 128 else 2 for char in text[start:match.start()])
        link = match.group()
        total += max(23, sum(1 if ord(char) < 128 else 2 for char in link))
        start = match.end()
    return total + sum(1 if ord(char) < 128 else 2 for char in text[start:])


def check(text, platform, max_words=None):
    if platform not in LIMITS:
        raise ValueError(f"Unsupported platform: {platform}")
    if max_words is not None and max_words < 1:
        raise ValueError("max_words must be positive")
    characters = (len(text.encode("utf-16-le")) // 2 if platform == "linkedin"
                  else x_estimate(text))
    words = len(text.split())
    return {"platform": platform, "characters": characters,
            "character_limit": LIMITS[platform], "words": words,
            "word_limit": max_words,
            "within_limit": characters <= LIMITS[platform]
            and (max_words is None or words <= max_words)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("platform", choices=sorted(LIMITS))
    parser.add_argument("file", type=Path, help="UTF-8 file containing one post or one X thread segment")
    parser.add_argument("--max-words", type=int, help="Optional user-requested word limit")
    args = parser.parse_args()
    result = check(args.file.read_text(encoding="utf-8"), args.platform, args.max_words)
    print(json.dumps(result, indent=2))
    raise SystemExit(0 if result["within_limit"] else 1)
