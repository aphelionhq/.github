#!/usr/bin/env python3
"""Write the notes of a GitHub release in the shared format (GOVERNANCE.md, Releases).

Usage: scripts/release-notes.py <repo> <tag> <notes.md> [--check]
The title and the changelog link are added here. --check prints the result and changes nothing.
"""
import json
import re
import subprocess
import sys

ORG = "aphelionhq"


def gh(*args, **kwargs):
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True, **kwargs).stdout


def problems(notes):
    headings = re.findall(r"^#+ .*$", notes, re.M)
    if headings not in (["## Highlights"], ["## Highlights", "## Upgrade"]) or not notes.startswith("## Highlights\n"):
        yield f"headings must be '## Highlights', then '## Upgrade' when needed, not {headings}"
    highlights = notes.split("## Upgrade")[0]
    bullets = re.findall(r"^- .*$", highlights, re.M)
    if not 1 <= len(bullets) <= 6:
        yield f"{len(bullets)} highlights, write 1 to 6"
    for bullet in bullets:
        if not re.match(r"- \*\*[^*]+\*\* ?\S", bullet):
            yield f"start with the area in bold: {bullet[:60]}"
    for bad in ("\u2014", "Full Changelog", "Full changelog", "What's Changed"):
        if bad in notes:
            yield f"remove {bad!r}"


def previous(repo, tag):
    number = lambda name: tuple(map(int, name[1:].split(".")))
    pages = json.loads(gh("api", "--paginate", "--slurp", f"repos/{ORG}/{repo}/releases?per_page=100"))
    tags = [r["tag_name"] for page in pages for r in page if re.fullmatch(r"v\d+\.\d+\.\d+", r["tag_name"])]
    older = [name for name in tags if number(name) < number(tag)]
    return max(older, key=number, default=None)


def main():
    check = "--check" in sys.argv
    args = [arg for arg in sys.argv[1:] if arg != "--check"]
    if len(args) != 3:
        sys.exit(__doc__)
    repo, tag, path = args
    notes = open(path, encoding="utf-8").read().strip()
    if found := list(problems(notes)):
        sys.exit(f"{repo} {tag}:\n  " + "\n  ".join(found))
    before = previous(repo, tag)
    url = f"https://github.com/{ORG}/{repo}"
    link = f"[Full changelog since {before}]({url}/compare/{before}...{tag})" if before else f"[Full changelog]({url}/commits/{tag})"
    body = f"{notes}\n\n{link}\n"
    title = f"{repo.capitalize()} {tag}"
    if check:
        print(f"# {title}\n\n{body}")
    else:
        gh("release", "edit", tag, "-R", f"{ORG}/{repo}", "--title", title, "--notes-file", "-", input=body)
        print(f"{title}: {url}/releases/tag/{tag}")


main()
