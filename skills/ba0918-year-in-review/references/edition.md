# Editorial input

Write one JSON object. Replace every example value. Keys naming projects must match
`facts.repos` exactly. Text is literal, including Markdown and HTML. Keep source
references short, safe and traceable.

```json
{
  "lang": "en",
  "title": "The test runner found its first real customer",
  "headings": {
    "activity": "A busy autumn",
    "languages": "Where the new code went",
    "history": "From prototype to adoption",
    "network": "The tools behind the tools",
    "repos": "Selected projects",
    "closing": "What changed in my practice"
  },
  "activity": "Explain a verified peak in the monthly series.",
  "languages": "Interpret quarterly additions and distinguish current HEAD bytes.",
  "chronicle": [
    {"period": "JAN – MAR", "title": "First prototype", "paragraphs": ["A dated episode."], "sources": "runner · short SHA"}
  ],
  "links": [
    ["editor", "runner", "run", "The editor's CI runs the suite.", "editor · workflow file and revision"]
  ],
  "features": [
    {"title": "A test that needed a real window", "paragraphs": ["A consumer's problem.", "How the two projects evolved."], "flow": ["Open", "Resize", "Reload"], "sources": "Both repositories and revisions"}
  ],
  "projects": {
    "runner": {
      "overview": "A local runner for desktop UI tests.",
      "title": "Why retries hid a regression",
      "paragraphs": ["An incident.", "The chosen fix and its cost."],
      "flow": ["Fixture", "Worker", "Report"],
      "review": "An evidence-based assessment.",
      "sources": "runner · dated short SHAs"
    }
  },
  "briefs": {"editor": "What the project does and the year's milestone."},
  "closing": [
    {"title": "The year in retrospect", "paragraphs": ["Synthesis."]},
    {"title": "Growth", "paragraphs": ["An early example.", "A later decision."], "sources": "Evidence for comparison"}
  ],
  "scope": "Period, zone, author selection without identifiers, sources, missing data, counting method and language caveats."
}
```

- Localize `lang`, `headings` and all prose. The template retains short English
  navigation and chart labels. `lang`, `headings` and `briefs` are optional.
- `chronicle` and `closing` each need at least one article. Each article needs a
  title and a nonempty list of paragraphs. Features also need sources. `projects`
  needs at least one profile with overview, paragraphs, review and sources. Profiles
  may omit the title. Order projects deliberately; the full index sorts by count.
  An optional `flow` is a left-to-right sequence of two to four short labels.
- `links` is a list of five-element arrays. Use `run` for programmatic or CI calls
  and `config` for configured or procedural relationships. The diagram repeats a
  tool on both sides if it is both a caller and a dependency. Keep the most revealing
  edges; explain the scope of configuration-specific calls. Use `[]` for either
  `links` or `features` if unsupported. Both empty hides the section.
- Do not put drafts or research notes into extra fields. Check exact project names,
  dates, evidence and all numerical claims against the underlying facts.
