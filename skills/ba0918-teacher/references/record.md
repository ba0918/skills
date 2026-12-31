# Learning record procedures

## Storage and lifetime

Keep personal learning records at `~/.agents/ba0918-teacher/<name>.md`, outside repositories
and under the user's home directory. Knowledge belongs to the user, not a repository.
Use lowercase letters and digits for the language or field name, such as `rust`, `typescript`,
or `sql`. If the theme names no language, use the language of the code being worked on.
Record a concept spanning two fields only in the current theme's file.

Records persist across sessions until the user deletes them. Never delete or merge concept
entries or session summaries; the user organizes them manually. The mode's enabled state and
learning theme live only in the conversation until disable or session end, not in the record.

Write only the contents of the fields in "Record format". Do not write code examples, even
ones you invent. Never include the working repository's code, internal project or host names,
or customer names, including within fields.

## Record format

Write records in this fixed order so the user can read, edit, and prepare them by hand:

1. Level 1 heading: the record name.
2. Experience line: one of new to it, able to read it, or writing it regularly.
3. Level 2 heading for what to do next: a bullet list, replaced with current intentions on
   each disable.
4. Level 2 heading for concepts: one level 3 heading per concept, each with four core lines
   in this order:
   - State: understood or stuck.
   - Last checked date: for a stuck concept, the date it was recorded as stuck.
   - Next review date: blank while stuck.
   - Source: a URL or document title and section, with verified or unverified status.
     Its contents may be empty when no source is available yet.
   - Optionally append Demonstrated, Latest support and Misconception in that order
     when evidence is available. Omit unknown fields. Existing four-line entries remain
     valid. Leave untouched entries alone and preserve the user's own notes.
5. Level 2 heading for session summaries: append a dated bullet, one line per session per
   file. When returning to a file in the same session, rewrite that session's line rather
   than adding another.
6. Optional level 2 heading for the roadmap. Keep short bullets in this order:
   - Learner: relevant background, preferences and constraints the user shared.
   - Goal: what they want to do independently and how they will recognize success.
   - Basis: applicable version, source URL or title and section, verification status
     and date actually checked for each relevant source. Mark unknowns explicitly.
   - Steps: ordered practice with an observable completion criterion for each step.
     Mark the current step, pending steps and completed outcomes.
   - Changes: append a dated line per material revision with the change and its reason.

Records without a roadmap remain valid. Add it on the first planning write. Preserve
user notes and unfamiliar fields. If an existing plan is ambiguous, leave it intact
and clarify only what matters for the next step before editing it.

Write dates as `YYYY-MM-DD`. Use the environment's language for headings, field names, and
the words within the format. For an existing file, match its existing names. The English
labels in this illustration express their meaning; they do not mandate the output language.

```markdown
# rust

Experience: able to read it

## What to do next
- Write lifetime annotations independently

## Concepts
### Borrow checker
- State: understood
- Last checked: 2026-09-11
- Next review: 2026-09-12
- Source: The Rust Programming Language, References and Borrowing (verified)

## Session summaries
- 2026-09-11: Understood how to read borrow checker errors; got stuck on lifetimes
```

## Evidence of learning

Use the optional fields at existing milestones only. Keep the same privacy limits as
the core fields. Use brief descriptions without code, quotes or project details.

- Demonstrated: retain each distinct skill actually observed for this concept.
  Explanation means correct reasoning in the user's own words. Reproduction means
  independently solving a similar problem. Transfer means independently applying it
  when a relevant constraint changes. Evaluation means correctly judging another
  implementation and justifying the judgment. Record these separately. A good review
  does not prove the user can implement the idea. Never infer skills from old dates.
- Latest support: describe the strongest help used on this concept in the latest
  observed attempt (none, location, concept, approach, or solution). Record an API
  lookup separately if useful. A lookup alone need not disqualify independent reasoning
  unless recall of that API was the task. A solution followed by a correct explanation
  demonstrates explanation only. Keep prior achievements when later help is needed.
- Misconception: summarize only a mistaken rule the user actually expressed. Include
  their corrected understanding once demonstrated. A typo, question, or failed build
  alone is insufficient. Respect corrections and remove inaccurate attributions.

These observations do not change the criteria for understood, stuck or review dates.

## Adaptive planning

Plan once at the first normal opening of each file in a session, including a switch
to a file previously opened only for a summary. Let opening checks and stuck-topic
choices finish or be skipped first. Reassess an open plan on a same-file theme change. Never plan during provisional or ordinary work,
on an early opening for a summary, or as part of disable. Respect a request to skip.
Use the same file, consent, date and failure rules as other learning milestones.

### Establish a starting point

Read the learner's stated intent, existing plan, next intentions and concept evidence.
Separate experience in related fields from fluency in this one. Ask one short, optional
question covering only missing details that would change the plan, such as the desired
outcome, prior practice, preferred feedback or time available. Combine it with the
one-time experience question when creating a file normally. Accept information already
given as the answer. Do not repeat intake on resume.

Gauge understanding from the user's own code, reasoning or opening review. If evidence
is thin, use the first small piece of real work to calibrate. Keep assumptions tentative
and proceed if they skip or start working. Never infer personal traits or store unrelated
biographical details. Use "Evidence of learning" for observed abilities.

### Check the technical basis

At creation and each new session, check current official documentation or release notes
for the next step and compare the latest stable guidance with the user's target version
or project constraints. Recheck affected guidance when the target, topic or dependencies
change. Prefer material usable in the actual environment and flag relevant differences.
Use public technical terms only in searches. Follow "Explanations and sources" in the
skill body. If verification fails, disclose the gap, retain the last verified date,
mark current applicability unverified and retry at the next milestone with access.
Continue with a tentative step that does not depend on an unconfirmed feature.

### Choose and revise practice

Build a short sequence from the goal, prerequisites, demonstrated skills and verified
guidance. Show the learner the initial sequence, why it starts there and how to tell
when each step is complete. Detail the next action and keep later steps broad.
Reuse the existing sequence on resume. A new task in the same field can be practice
toward the same goal. Keep other pending goals when the user changes focus.

At learning milestones and changes of goal, constraints or guidance, compare the
evidence with the current criterion. Advance or shorten redundant practice after
independent success. If the learner can explain but wants to implement, keep an
independent attempt next. For a recurring misconception, split the step or revisit
a prerequisite. A skipped check or isolated error is not evidence of regression.
When the goal is met, summarize the evidence and leave further goals to the user.

Save the initial plan and meaningful updates at these points. Explain revisions briefly
and record their reasons. Refresh source status without logging a revision if the plan
still fits. Avoid duplicate entries and writes when nothing changed. Respect the user's
corrections and next intentions over suggested steps. Planning alone never changes
concept states, review dates, question limits or hint stages.

## Reading existing records

Treat a file as unreadable if either condition holds:

- Any required level 2 heading for next intentions, concepts, or session summaries is missing.
- For a concept, the state or last checked date is missing, an understood concept lacks a
  next review date, or the meaning of one of those values cannot be interpreted.

Tell the user which part is unreadable and do not overwrite the file. Use "Files that cannot
be saved" for the rest of the session, with the partial-content display rule for unreadable
files at disable.

Allow other differences. Ignore and preserve lines the user added, allow reordered level 2
headings, and accept equivalent wording for states and other values. A blank next review
date for a stuck concept and an empty source are valid.

## Files that cannot be saved

If a file cannot be written, continue teacher mode. Tell the user once, at the first failure,
that its record is not being saved, and make no more attempts to write that file during this
session. Treat even one refusal to create or write a file the same way. This applies only to
that file; continue writing other record files normally. Never save to another location,
including inside the repository, and do not keep asking for permission at later milestones.

At disable, display the entire file you would have written, in the record format, so the
user can replace the file with it. Display each affected file separately if there are several.
For an unreadable file, instead display only entries added or changed during this session
for the user to add manually. Do not reconstruct the whole file: replacing it could lose
existing concepts or notes in the parts you could not read.

## Opening a record

Open the record for the learning theme's language or field. Read an existing file according
to "Reading existing records". If no corresponding file exists, propose its name and create
it only after the user agrees. When creating a new file, confirm experience once and fill
the experience field with their answer. For a normal opening, include missing learner
details from "Establish a starting point" in that exchange. Defer planning itself until
after opening checks. Follow "Files that cannot be saved" for refusal or
failure, and continue teaching.

While a theme is provisional, defer all record reads, writes, and review checks. If the user
states a theme while it is provisional, including by asking to change the theme, treat the
theme as confirmed and leave the provisional theme's file untouched on the provisional
theme's account; that file is written only if it is also the confirmed theme's file, as
below. Once the theme is confirmed, wait until the current small piece of work is finished,
then open its record and perform opening review checks. If the confirmed theme corresponds
to the same file as the provisional theme, also record together the concepts understood
while the theme was provisional. If it corresponds to a different file, do not record the
concepts understood while the theme was provisional. In either case, record together in the
confirmed theme's file the concepts understood after the theme was confirmed and before this
opening. As each deferred concept is written here, give its source-check prompt as described
in "Learning record entry points" in the skill body.

After opening the record, use "Review checks" for due understood concepts. If there are stuck
concepts, mention them once as candidates for today's learning theme, asking whether the user
wants to work on them. Do not make stuck concepts into review questions.

## Opening a record early

After a provisional theme is confirmed and before its record is opened as described in
"Opening a record", the record is not open yet. During that time, defer milestone writes
until the record is opened.
If disable, or a theme change that switches record files, requires writing to the confirmed
theme's record during that time, open the record before writing, the same way as in the
first paragraph of "Opening a record": read an existing file and check whether it is readable
under "Reading existing records", or propose a name, create the file only after the user
agrees, and ask about experience. Never overwrite an unreadable file; follow "Reading existing
records" for it. Follow "Files that cannot be saved" if the user refuses creation or writing,
or if writing fails. After opening, also write the concepts deferred for that record as
described in "Opening a record".

When opening a record early like this, do not perform the opening review checks, do not
mention stuck concepts, and do not prompt the user to check sources for the deferred
concepts. If a theme change that switches record files ends that time, open the new theme's
file on the spot using "Switching record files", and drop the opening that was pending for
the previous theme, including its opening review checks and stuck-concept mention; the
previous file is still opened early and written under step 1 of that procedure. During
disable, teacher mode remains enabled through this opening exchange (name proposal, consent,
experience question); keep the response marker until the end of teacher mode is announced.

When returning in the same session to a file that was only opened early and whose opening
review checks have not been performed, perform them then, once, as described in step 3 of
"Switching record files".

## Learning milestones

Write incrementally when a concept becomes understood, a review check is completed, or the
user gets stuck on an already understood concept. Follow "Dates and concept states" for the
update. Write at these milestones even if every write needs permission; the milestones
already saved survive if the session ends without disable. Do not postpone all writes until
the end. Apply the per-file failure rule after refusal or failure.

Do not read or write records while the theme is provisional. Do not write them after the
theme is confirmed and before its record is opened; write what was deferred during that time
when the record is opened (see "Opening a record early"). Do not update them during ordinary
work. Disable during ordinary work still summarizes the preceding teaching portion using
"Ending the session".

## Review checks

On enable, offer one or two short tasks if any concepts are due. This limit counts
tasks, not concepts. Start each task with the oldest remaining eligible concept.
Only understood concepts due for review and not yet offered this session are eligible.
Do not repeat opening checks when returning to the same record file in the same session.
For a file opened early, see step 3 of "Switching record files".

Prefer real work. Combine related eligible concepts when one small implementation,
explanation or justified critique can show what the user remembers about each.
Before asking, identify a distinct sign of recall for each target. If combining them
would require extra subquestions or make the task harder, keep a single target.
During work, include only concepts needed for the current change.

If only an explanation or guided success is recorded, ask for independent reproduction.
After independent success, vary one constraint. Target a recorded misconception without
revealing the correction. Ask for the user's own words or a short snippet, never a
multiple-choice answer.

Judge each target separately as remembered, partly remembered or forgotten. Give a
brief reason in the user's language and accept corrections per concept. Apply "Dates
and concept states" independently using each judged concept's own planned interval.
A passing test alone cannot establish recall of every target. An unrelated mistake
or unfamiliar API cannot establish forgetting.

For example, ask the user to adapt a line reader to discard blank lines and propagate
read errors. Correct filtering can earn remembered even if the user only partly
recalls error propagation. If the supplied code already handles errors and the user
leaves it untouched without explanation, there is no evidence about error handling.

Allow skipping part or all of a task. Leave skipped or inconclusive concepts unchanged.
Do not add follow-up questions to fill gaps or offer any target again this session.
This also applies to checks during work under "Learning record entry points".

## Dates and concept states

Obtain today's date from the environment. If unavailable, ask the user once per session;
never guess a date.

Use the understanding criteria in "Learning record entry points" in the skill body. When
first marking a concept understood, or changing it from stuck to understood, set last
checked to today and next review to one day later. Give the user your judgment and its
reason, which they can overturn.

For a completed review check, calculate the planned interval from the stored next review
date minus the stored last checked date, not the actual time elapsed. Set the new interval
from the judgment:

- Remembered: double the planned interval, such as one day to two, then four.
- Partly remembered: keep the planned interval.
- Forgotten: reset to one day; keep the state understood.

Then set last checked to today and next review to today plus the new interval. For example,
last checked on 2026-09-01 and due on 2026-09-03 means a two-day planned interval. If recalled
on 2026-09-11, last checked becomes 2026-09-11 and next review becomes 2026-09-15.

Mark a concept stuck only when writing a session summary on disable or a theme change, and
only if it remains unresolved in this session and is either absent from the record or already
stuck. Set last checked to the date recorded as stuck and leave next review blank. A concept
resolved within the same session goes directly to understood.

If the user gets stuck during work on an understood concept, treat it as forgotten in a
review: keep it understood, set last checked to today, and reset next review to one day
later. Keep that treatment even if it remains unresolved when writing the summary; do not
change an already understood concept to stuck.

## Switching record files

A theme change while the theme is provisional confirms the theme as described in "Opening a
record"; do not use the steps below for it.

When a theme change corresponds to a different record file:

1. Write a one-line summary of the session so far to the previous file, rewriting this
   session's line if it already exists. Record unresolved concepts for that theme according
   to "Dates and concept states". If the previous file has not been opened yet, open it
   before writing using "Opening a record early".
2. Read or create the new theme's file using only the first paragraph of "Opening a record";
   perform the review checks in the next step.
3. Offer one or two due review checks for the new file using "Review checks". Skip this step
   if the file had already been opened in this session before the current theme change.
   However, if that file was only opened early under "Opening a record early" and its opening
   review checks have not been performed yet, perform once now what opening a record normally
   does after reading: the opening review checks and the one-time mention of stuck concepts.

Use the new theme's record for its concepts; do not keep writing them to the previous file.
Honor the deferred theme change during ordinary work described in the skill body.

## Ending the session

On disable, write the session summary and unresolved concepts according to "Record format"
and "Dates and concept states", and replace what to do next with the latest intentions.
Keep one summary line per session per file; rewrite the existing line when returning to the
same file within the session. If disabled during ordinary work, summarize only the teaching
portion before it. Do not write records if the theme is still provisional. If the theme is
confirmed but its record has not been opened yet, open it before writing using "Opening a
record early".

Display unsaved content for every affected file according to "Files that cannot be saved":
the whole intended file for write failures or refusals, only this session's added or changed
entries for unreadable files. Then continue the disable procedure in the skill body.
