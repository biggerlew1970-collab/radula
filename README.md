# Project 4 — Education: Web Scraper (Learn Python by Building a Web Scraper)

Dream Mode Day 1 — Tuesday, November 24, 2026.

## 1) Problem (1 line)
Learn Python by fetching a real live web page and pulling out its real headlines and links.

## 2) Plan / tools
- Python 3 standard library only — `urllib` to fetch the page, `html.parser` to read it. No pip installs, no outside packages.
- Live page: **https://news.ycombinator.com/** (Hacker News) — public, no sign-in, simple HTML, real headlines.
- Polite: one single request, with a browser User-Agent header. No hammering the site.

## 3) Design (short)
- `scraper.py` sends one GET request to Hacker News.
- A small `HeadlineParser` (built on `html.parser.HTMLParser`) looks for each `<span class="titleline">` and takes only its first link — the headline — skipping the small domain link next to it.
- It prints each headline, counts them, and saves them with their links to `headlines.txt`.

## 4) What was built
- `scraper.py` — the scraper (standard library only).
- `headlines.txt` — the real headlines and links pulled from the live page (checkable result).
- `README.md` — this file.

## 5) Test proof (actual command output)
Ran live from the terminal on **2026-11-24, 12:30 AM CST** (06:30 AM UTC). First run worked (HTTP 200); a second run after a small fix also worked. The fix: the first run also grabbed the small domain names next to each headline (60 items); the parser was fixed to take only the first link in each headline span, giving the clean 30 below.

```
$ python3 scraper.py
Fetching: https://news.ycombinator.com/
Time:    2026-11-24 06:30 AM UTC
Status:  200
Found:   30 headlines
1. Nvidia Reinstates Jensen Huang as CEO
2. Stalwart is now a drop-in replacement for Microsoft Exchange
3. Ladybird is now in alpha
4. Drone Maps of Salvage Yards
5. Modernizing iperf/iperf3 and introducing fireperf
6. Lowering Perplexity Without Scaling
7. GPUI is getting its own repository
8. Bored.com: Fun, interesting and cool websites to explore when bored
9. Making a dumb TV just smart enough
10. New York Bans Subscription and Post-Purchase Fees on Cars
11. "Dario is hyping the dangers so OSS models are illegal and he stays in control"
12. Per Arm's request, this site will be discontinued on 4 December 2026 :(
13. The search for a top dark matter candidate
14. Freeing the iPod Nano 5G
15. New material gets stronger the more it bends
16. Spacecraft reaches Mercury on second-ever mission to enter its orbit
17. Declare is a UI language for you and your AI
18. How photos were transmitted by wire in the 1930s (2024)
19. Latent Introspection: LLMs Can Detect Prior Concept Injections
20. Free alternative TV network built from the Internet Archive's forgotten videos
21. Online Backrooms
22. The Power of GraphQL, Without GraphQL
23. NariQ: BF16-level Qwen3.8-27B in a 10 GB file
24. Rune: Rust VM for Emacs
25. GLM-5.4: Toward generalized coding with our first loop transformer
26. Derivative Flipping
27. Kagi Mail (public beta)
28. C++26 is done (again): ISO C++ meeting trip report
29. Hacking radiators
30. Shirudo: OpenAI and Cisco's open-source runtime for shielding unpatched Linux

Saved to: headlines.txt
```

Result: **PASS** — HTTP 200, 30 real headlines extracted, saved to `headlines.txt`. Headlines change as the live page changes, so a later run will show different ones.

## 6) How to run it
```
cd ~/workspace/research_notes/dream-mode-builds/2026-11-24-day-1/04-web-scraper
python3 scraper.py
```
Needs Python 3 and internet. Nothing to install. Output appears on screen and is saved to `headlines.txt` in the same folder. Run it once at a time — be polite to the site.
