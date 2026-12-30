"""Collect local Git statistics and bind them to an offline yearbook."""

import argparse
from collections import Counter
from datetime import datetime
import json
import os
from pathlib import Path
import re
import subprocess
from zoneinfo import ZoneInfo, ZoneInfoNotFoundError


EXTENSIONS = {
    ext: name for name, extensions in {
        "Rust": "rs", "Python": "py pyi", "PHP": "php", "TypeScript": "ts tsx mts cts",
        "JavaScript": "js jsx mjs cjs", "Go": "go", "C": "c", "C++": "cpp cc cxx hpp",
        "C#": "cs", "CSS": "css scss", "Java": "java", "Shell": "sh bash zsh",
        "Ruby": "rb", "HTML": "html htm", "Kotlin": "kt kts", "Swift": "swift",
        "Lua": "lua", "Vue": "vue", "SQL": "sql", "Dart": "dart", "Zig": "zig",
        "Scala": "scala", "Haskell": "hs", "Elixir": "ex exs", "PowerShell": "ps1",
    }.items() for ext in extensions.split()
}
SKIP = re.compile(r"(^|/)(node_modules|vendor|dist|build|target|generated|third_party|coverage)/"
                  r"|\.min\.|\.generated\.|\.d\.ts$")


def language(path):
    if not SKIP.search(path):
        return EXTENSIONS.get(Path(path).suffix.lower()[1:])


def git(repo, *args):
    result = subprocess.run(
        ["git", "-C", repo, "--no-pager", *args], capture_output=True,
        env={**os.environ, "GIT_NO_LAZY_FETCH": "1", "GIT_ALLOW_PROTOCOL": ""},
    )
    if result.returncode:
        raise ValueError(f"Git {args[0]} failed in {repo.name}; check local objects and HEAD")
    return result.stdout.decode("utf-8", "replace")


def commits(repo, year, zone, authors):
    # A NUL entry introduces each header; numstat paths may contain tabs or newlines.
    fields = iter(git(repo, "log", "--branches", "--remotes", "--tags", "HEAD",
                      "--no-ext-diff", "--no-textconv", "--no-renames", "--numstat", "-z",
                      f"--since-as-filter={year-1}-12-30T00:00:00Z",
                      f"--until={year+1}-01-02T00:00:00Z",
                      "--format=%x00%H%x00%ct%x00%an%x00%ae").split("\0"))
    if next(fields):
        raise ValueError("Unexpected git log record")
    for sha in fields:
        if not re.fullmatch("[0-9a-f]{40,64}", sha):
            raise ValueError("Unexpected git log record")
        date = datetime.fromtimestamp(int(next(fields)), zone).date()
        identities = {next(fields).casefold(), next(fields).casefold()}
        include = date.year == year and not identities.isdisjoint(authors)
        added = Counter()
        for entry in fields:
            if not entry:
                break
            if include:
                lines, _, path = entry.lstrip("\n").split("\t", 2)
                lang = language(path)
                if lang and lines.isdigit() and int(lines):
                    added[lang] += int(lines)
        if include:
            yield sha, date, added


def snapshot(repo):
    sizes = Counter()
    for line in git(repo, "ls-tree", "-rlz", "HEAD").split("\0"):
        if line:
            meta, path = line.split("\t", 1)
            size = meta.split()[-1]
            lang = language(path)
            if lang and size.isdigit():
                sizes[lang] += int(size)
    return sizes


def collect(args):
    zone = ZoneInfo(args.zone)
    authors = {s.casefold() for s in args.author if s.strip()}
    days, sizes = Counter(), Counter()
    quarters = [Counter() for _ in range(4)]
    seen, repos = set(), {}
    for repo in dict.fromkeys(p.resolve() for p in args.repos):
        if not (repo / ".git").exists():
            raise ValueError(f"Expected a local working tree: {repo.name}")
        dates = []
        for sha, date, added in commits(repo, args.year, zone, authors):
            if sha in seen:
                continue
            seen.add(sha)
            dates.append(date)
            days[date.isoformat()] += 1
            quarters[(date.month - 1) // 3].update(added)
        if dates:
            if repo.name in repos:
                raise ValueError(f"Ambiguous repository name: {repo.name}")
            monthly = Counter(d.month for d in dates)
            repos[repo.name] = dict(months=[monthly[i] for i in range(1, 13)],
                                    first=min(dates).isoformat(), last=max(dates).isoformat())
            sizes.update(snapshot(repo))
    if not days:
        raise ValueError("No matching commits; check year, authors and roots")
    return json.dumps(dict(year=args.year, zone=args.zone, days=days, repos=repos,
                           quarters=quarters, bytes=sizes), ensure_ascii=False, indent=2)


def require_text(value):
    if not isinstance(value, str) or not value.strip():
        raise ValueError("Expected nonempty editorial text")


def validate(notes, repos):
    for key in ("title", "activity", "languages", "scope"):
        require_text(notes[key])
    for key in ("chronicle", "features", "closing"):
        if not isinstance(notes[key], list) or (key != "features" and not notes[key]):
            raise ValueError(f"Check {key} articles")
        for story in notes[key]:
            require_text(story["title"])
            paragraphs(story)
            if key == "features":
                require_text(story["sources"])
    if not notes["projects"] or not notes["projects"].keys() <= repos.keys():
        raise ValueError("Select project names from the collected repositories")
    for project in notes["projects"].values():
        for key in ("overview", "review", "sources"):
            require_text(project[key])
        paragraphs(project)
    for source, target, kind, explanation, evidence in notes["links"]:
        if source not in repos or target not in repos or source == target or kind not in ("run", "config"):
            raise ValueError("Check relationship endpoints and kind")
        require_text(explanation)
        require_text(evidence)


def paragraphs(article):
    parts = article["paragraphs"]
    if not isinstance(parts, list) or not parts:
        raise ValueError("Expected a list of paragraphs")
    for text in parts:
        require_text(text)


def render(args):
    facts = json.loads(args.facts.read_text(encoding="utf-8"))
    notes = json.loads(args.notes.read_text(encoding="utf-8"))
    validate(notes, facts["repos"])
    template = Path(__file__).resolve().parent.parent / "assets" / "year.html"
    payload = json.dumps([facts, notes], ensure_ascii=False, allow_nan=False).replace("<", "\\u003c")
    return template.read_text(encoding="utf-8").replace("/*YEARBOOK*/", payload)


def main():
    parser = argparse.ArgumentParser()
    commands = parser.add_subparsers(required=True)
    gather = commands.add_parser("collect")
    gather.add_argument("year", type=int)
    gather.add_argument("zone")
    gather.add_argument("output", type=Path)
    gather.add_argument("repos", nargs="+", type=Path)
    gather.add_argument("--author", action="append", required=True)
    gather.set_defaults(action=collect)
    build = commands.add_parser("render")
    for field in ("facts", "notes", "output"):
        build.add_argument(field, type=Path)
    build.set_defaults(action=render)
    args = parser.parse_args()
    try:
        content = args.action(args)
        with open(args.output, "x", encoding="utf-8",
                  opener=lambda path, flags: os.open(path, flags, 0o600)) as out:
            out.write(content)
    except (OSError, ValueError, KeyError, TypeError, ZoneInfoNotFoundError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
