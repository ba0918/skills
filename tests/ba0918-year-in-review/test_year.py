import json
import os
from pathlib import Path
import subprocess
import sys


SKILL = Path(__file__).resolve().parents[2] / "skills/ba0918-year-in-review"


def run(*args):
    return subprocess.run([sys.executable, SKILL / "scripts/year.py", *args],
                          capture_output=True, text=True)


def git(repo, *args, date="2024-02-29T00:00:00Z", author="Dev"):
    env = dict(os.environ, GIT_COMMITTER_DATE=date, GIT_AUTHOR_DATE=date,
               GIT_AUTHOR_NAME=author, GIT_COMMITTER_NAME=author,
               GIT_AUTHOR_EMAIL="example@example.invalid",
               GIT_COMMITTER_EMAIL="example@example.invalid")
    subprocess.run(["git", "-C", repo, *args], check=True, env=env)


def collect(tmp_path):
    repo = tmp_path / "sample"
    repo.mkdir()
    git(repo, "init", "-b", "main")
    (repo / "a.py").write_text("x\n")
    git(repo, "add", ".")
    git(repo, "commit", "-m", "first", date="2023-12-31T15:00:00Z")
    git(repo, "checkout", "-b", "side")
    (repo / "b.rs").write_text("y\nz\n")
    git(repo, "add", ".")
    git(repo, "commit", "-m", "private subject")
    git(repo, "commit", "--allow-empty", "-m", "foreign", author="Developer")
    git(repo, "commit", "--allow-empty", "-m", "next", date="2024-12-31T15:00:00Z")
    git(repo, "checkout", "main")
    out = tmp_path / "facts.json"
    result = run("collect", "2024", "Asia/Tokyo", out, repo, repo, "--author", "dev")
    assert result.returncode == 0, result.stderr
    return out


def test_scope_calendar_and_language_units(tmp_path):
    facts = json.loads(collect(tmp_path).read_text())
    assert facts["days"] == {"2024-01-01": 1, "2024-02-29": 1}
    assert facts["repos"]["sample"]["months"] == [1, 1] + [0] * 10
    assert facts["quarters"] == [{"Python": 1, "Rust": 2}, {}, {}, {}]
    assert facts["bytes"] == {"Python": 2}


def test_offline_report_escapes_text_and_refuses_overwrite(tmp_path):
    facts = collect(tmp_path)
    notes = tmp_path / "notes.json"
    notes.write_text(json.dumps({
        "title": "</script><img onerror=bad>", "activity": "A", "languages": "B",
        "chronicle": [{"title": "Winter", "paragraphs": ["February"]}],
        "features": [], "links": [], "projects": {"sample": {
            "overview": "A tool", "paragraphs": ["A change"], "review": "An insight",
            "sources": "sample, February"}},
        "closing": [{"title": "Growth", "paragraphs": ["Evidence"]}], "scope": "Local"
    }))
    out = tmp_path / "report.html"
    result = run("render", facts, notes, out)
    assert result.returncode == 0, result.stderr
    html = out.read_text()
    assert "private subject" not in html
    assert "</script><img" not in html
    assert "An insight" in html and "2024" in html and "fetch(" not in html
    assert run("render", facts, notes, out).returncode != 0
    assert out.read_text() == html
