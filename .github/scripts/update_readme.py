"""Keep the pull request and star counts in README.md current.

Reads the same figures ethanstoner.dev shows and rewrites only the numbers. If the figures look
wrong or the wording no longer matches, it stops with an error and leaves the README alone.
"""

import json
import re
import sys
import urllib.request
from pathlib import Path

SOURCE = "https://ethanstoner.dev/api/stars"
README = Path(__file__).resolve().parents[2] / "README.md"

HEADLINE = re.compile(
    r"\*\*[\d,]+\+? pull requests merged\*\* into [\d,]+\+? open-source projects"
    r" with [\d,]+K?\+ combined stars"
)
ROW = re.compile(
    r"^(\| \[[^\]]+\]\(https://github\.com/([^/]+/[^/]+)/pull/\d+\) \| )[\d.,]+k?( \|)", re.M
)


def short(n):
    return f"{n / 1000:.1f}k" if n >= 1000 else str(n)


def update(text, data):
    prs, projects, total = data["prCount"], data["repoCount"], data["total"]
    repos = data["repos"]
    if not (prs == len(data["merges"]) and projects == len(repos) and prs >= projects > 0):
        raise ValueError(f"incomplete figures: {prs} pull requests, {projects} projects")
    if total != sum(r["stars"] for r in repos.values()) or total < 1000:
        raise ValueError(f"star total does not add up: {total}")

    headline = (
        f"**{prs:,} pull requests merged** into {projects:,} open-source projects"
        f" with {total // 1000:,},000+ combined stars"
    )
    text, found = HEADLINE.subn(headline, text)
    if found != 1:
        raise ValueError(f"expected one headline line, found {found}")
    return ROW.sub(lambda m: m[1] + short(repos[m[2]]["stars"]) + m[3], text)


def main():
    request = urllib.request.Request(SOURCE, headers={"User-Agent": "profile-readme"})
    with urllib.request.urlopen(request, timeout=30) as response:
        data = json.load(response)
    before = README.read_bytes().decode("utf-8")
    after = update(before, data)
    if after != before:
        README.write_bytes(after.encode("utf-8"))
    print("updated" if after != before else "already current")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError) as error:
        sys.exit(f"README left alone: {error!r}")
