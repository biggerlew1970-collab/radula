#!/usr/bin/env python3
"""
Web Scraper — Dream Mode Day 1, Project 4 (Education)
Learn Python by building a web scraper.

Standard library only: urllib + html.parser.
Fetches ONE real live page (https://news.ycombinator.com/) and extracts
the real headlines and their links. Polite: one request, browser
User-Agent header, no hammering. No sign-in needed.

Run:  python3 scraper.py
Output: headlines.txt  (in this same folder)
"""

import urllib.request
import urllib.error
from html.parser import HTMLParser
from datetime import datetime, timezone

URL = "https://news.ycombinator.com/"
OUTPUT_FILE = "headlines.txt"
USER_AGENT = "Mozilla/5.0 (X11; Linux x86_64) DreamMode-Learning-Scraper/1.0"


class HeadlineParser(HTMLParser):
    """Collects Hacker News story links: <a class="titleline"> inside
    <span class="titleline">. Each one holds a headline + its URL."""

    def __init__(self):
        super().__init__()
        self.in_titleline = False
        self.current_href = None
        self.captured_this_span = False
        self.headlines = []  # list of (title, url)

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "span" and attrs.get("class") == "titleline":
            self.in_titleline = True
            self.captured_this_span = False
        elif tag == "a" and self.in_titleline:
            # Skip the small domain link (<a class="sitestr">) and any
            # second link in the same span — only the first link is the headline.
            if attrs.get("class") == "sitestr" or self.captured_this_span:
                self.current_href = None
            else:
                self.current_href = attrs.get("href", "")

    def handle_data(self, data):
        if self.in_titleline and self.current_href:
            title = data.strip()
            if title:
                self.headlines.append((title, self.current_href))
                self.captured_this_span = True
                self.current_href = None

    def handle_endtag(self, tag):
        if tag == "span" and self.in_titleline:
            self.in_titleline = False
            self.current_href = None
        elif tag == "a":
            self.current_href = None


def main():
    fetched_at = datetime.now(timezone.utc).astimezone()
    print(f"Fetching: {URL}")
    print(f"Time:    {fetched_at.strftime('%Y-%m-%d %I:%M %p %Z')}")

    request = urllib.request.Request(URL, headers={"User-Agent": USER_AGENT})
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            print(f"Status:  {response.status}")
            html = response.read().decode("utf-8", errors="replace")
    except urllib.error.HTTPError as e:
        print(f"FAILED: HTTP {e.code} — {e.reason}")
        return 1
    except urllib.error.URLError as e:
        print(f"FAILED: could not reach the page — {e.reason}")
        return 1

    parser = HeadlineParser()
    parser.feed(html)
    headlines = parser.headlines
    print(f"Found:   {len(headlines)} headlines")

    lines = [
        f"Headlines from {URL}",
        f"Fetched: {fetched_at.strftime('%Y-%m-%d %I:%M %p %Z')}",
        f"Count: {len(headlines)}",
        "",
    ]
    for i, (title, link) in enumerate(headlines, 1):
        if link.startswith("item?id="):
            link = "https://news.ycombinator.com/" + link
        lines.append(f"{i}. {title}")
        lines.append(f"   {link}")
        print(f"{i}. {title}")

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    print(f"\nSaved to: {OUTPUT_FILE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
