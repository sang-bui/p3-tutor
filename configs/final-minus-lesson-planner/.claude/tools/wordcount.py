"""Count a lesson's visible words the way the bench does, and say whether the length fits.

Usage: python3 .claude/tools/wordcount.py <lesson.html> <requested minutes>

The bench counts the words in the page's visible text, folded solutions included, but not the contents of
script, style, template or title tags, divides by 150 to estimate reading minutes, and counts the length as
fitting when that estimate is between 0.6 and 1.5 times the requested minutes. This is only that estimate: it
cannot see how long an exercise takes, so the plan's minutes still decide the pacing.
"""

from __future__ import annotations

import sys
from html.parser import HTMLParser

SKIP = {"script", "style", "template", "title"}
BLOCK = {"footer", "main", "figcaption", "table", "dl", "header", "blockquote", "pre", "section", "h1", "aside", "td", "h2", "th", "li", "details", "nav", "dt", "div", "h3", "article", "p", "h5", "br", "summary", "ol", "figure", "ul", "tr", "hr", "h4", "dd", "h6"}
WORDS_PER_MINUTE = 150
LOW, HIGH = 0.6, 1.5


class Visible(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.skip: list[str] = []
        self.parts: list[str] = []

    def handle_starttag(self, tag, attrs):
        if tag in SKIP:
            self.skip.append(tag)
        if tag in BLOCK:
            self.parts.append("\n")

    def handle_endtag(self, tag):
        if self.skip and tag == self.skip[-1]:
            self.skip.pop()
        if tag in BLOCK:
            self.parts.append("\n")

    def handle_data(self, data):
        if not self.skip:
            self.parts.append(data)


def main(argv: list[str]) -> int:
    if len(argv) != 3:
        print(__doc__)
        return 1
    try:
        minutes = float(argv[2])
        with open(argv[1], encoding="utf-8") as handle:
            html = handle.read()
    except (OSError, ValueError) as err:
        print(f"wordcount: {err}")
        return 1
    parser = Visible()
    parser.feed(html)
    parser.close()
    words = sum(1 for token in "".join(parser.parts).split() if any(ch.isalnum() for ch in token))
    ratio = words / WORDS_PER_MINUTE / minutes
    low, high = int(LOW * WORDS_PER_MINUTE * minutes), int(HIGH * WORDS_PER_MINUTE * minutes)
    verdict = "fits" if LOW <= ratio <= HIGH else ("under the floor" if ratio < LOW else "over the ceiling")
    print(f"visible words: {words}; length ratio {ratio:.3f} ({verdict}); the range for {minutes:g} minutes is {low} to {high} words")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
