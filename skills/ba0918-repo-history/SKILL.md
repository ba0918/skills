---
name: ba0918-repo-history
description: "Read the git history of one repository over a period the user names, or its entire history, and write one self-contained HTML page that explains in time order what changed and why, split into chapters, with a commits-over-time chart, release markers, and a simple diagram of what the repository is. Writes that one file only when the user asks for such a page. Use when the user wants the history of a repository explained, a chronological summary of its git log, the story of how a project evolved, or an overview of a codebase they are new to through its changes. 日本語キーワード: リポジトリの歴史 変遷 git log 解説 時系列 年表 経緯 どう変わってきたか 全期間 プロジェクトの成り立ち 図解 HTML"
---

# Repository History

## Scope

Turns the history of one repository into one HTML page that explains, in time order, what
changed and why, and opens with a short illustrated explanation of what the repository is. It
reads the repository and writes that single file, only when the user asked for such a page. It
does not commit, push, publish, or upload the page; the page can carry subjects of unpushed
commits, so sharing it is the user's call.

It looks at one repository across all its authors. One person's commits across many
repositories over a period is the work of the skill `ba0918-activity-report`.

## Procedure

1. **Settle the inputs.** The repository defaults to the one in the working directory; ask if
   there is none. The period defaults to the entire history. The branch defaults to the default
   branch (`origin/HEAD`, otherwise the current one); use another only when the user names it.
   Take the reader from the user, defaulting to the user themselves, and write in the user's
   language. When the reader is not an engineer, add a short explanation of what a commit is
   near the top.
2. **Collect the history.** Run `git log <branch>` over the period with author name, author date,
   full message and `--numstat`, and `git tag --merged <branch>` with the date of the commit
   each tag points to. Unmerged branches are left out: they are not changes that went into the
   repository. Convert times to the user's time zone. Read every subject and body. Open the full
   diff only for notable commits (large ones, new features, removals, structural moves), since
   reading every diff of a long history costs far more than it adds.
3. **Understand the repository.** Read the README, the manifest files, the top-level directories
   and the entry points as of the last commit in the period (`git show <commit>:<path>`,
   `git ls-tree`), not the working tree, which may be newer or dirty.
4. **Split into chapters.** A chapter is a stretch where the work had one direction. Split at
   releases where tags exist, and also where the areas being changed shift or a long gap
   occurs; aim for roughly three to eight chapters, fewer for a short period. For each, write a
   title, a one-sentence lead, two to four bullets on what changed, how the shape of the
   repository changed, and the release it ended with if any.
5. **Quote reasons; do not invent them.** A reason appears only when a commit message or merge
   description states it, quoted or closely paraphrased, with the short SHA it came from. Where
   history gives no reason, say what changed and leave the reason out. A plausible reason with
   no source turns the page into fiction about someone else's decisions.
6. **Write the page.** Follow `assets/example.html` for its sections, layout, styling, charts,
   diagram and tone, replacing every piece of its data with the collected data. Section 1 is a
   plain-language explanation with an inline SVG diagram: at most about seven boxes for the main
   parts, solid arrows for what flows between them, colored with the page's CSS variables so it
   reads in both light and dark themes. Size each box for its longest label with room to spare
   and break a long label onto two lines, since the reader's font can be wider than the one the
   page was checked with. Mark releases on the chart from tags, not from commit subjects. Choose
   the chart's unit from how the commits spread, not from the length of the period: per month
   when they spread over many months, per day when they cluster on a few days (a three-month
   history with commits on ten days reads per day), so the bars show when the work happened.
   Count people by author name and never put email addresses on the page. Leave out trailer
   lines (`Signed-off-by:`, `Co-authored-by:`, session links and the like) and URLs found in
   commit bodies: they can point at private places and add nothing to the story. List every
   commit in its chapter's collapsed block; when a chapter has more than a few hundred, list
   its notable commits and print the `git log` range for the rest, so the page stays quick to
   open. The example is in English: write every label and sentence in the reader's language.
   Keep it a single file with no external requests.
7. **Save it** where the user says, or outside the repository otherwise.

## Evidence of completion

- The path of the written file.
- The branch, the period, and the total commit count, matching
  `git rev-list --count <branch>` over the same period.
- The number of chapters, the commit count of each, and their sum, equal to the total above.
- The tags found.
- A rendered view of the page where a browser or screenshot tool is available.
