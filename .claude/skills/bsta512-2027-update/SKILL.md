---
name: bsta512-2027-update
description: Update BSTA 512 course materials from the 2026 version to the 2027 version by applying Nicky's list of planned 2027 changes (e.g., three-level "communicating results" interpretations). Use whenever the user asks to update, refresh, convert, or "2027-ify" a lesson (.qmd slides, key_info, muddy points), homework, homework answer key, or project lab/rubric in this repo, or asks to apply a specific 2027 change to one or more files.
---

# BSTA 512: 2026 → 2027 course update

This skill holds the **list of changes Nicky wants for the 2027 offering** and a
standard way to apply them to any file in the course. Each change has its own
spec in `changes/`. The list grows over time: see "Adding a new change" below.

## The change list

| # | Change | Spec | Applies to |
|---|--------|------|-----------|
| 01 | Communicating results at three levels (statistical, PH/clinical colleague, lay person) | `changes/01_communicating_results.md` | lessons, key_info, homework, hw_answers, project labs & rubrics |

<!-- Add new rows here, numbered in order. Keep the "Applies to" column accurate:
     it decides which specs get read for a given file. -->

## Repo map (what kind of file is it?)

- `lessons/NN_Topic/NN_Topic.qmd`: reveal.js lecture slides (theme `lessons/simple_NW.scss`, which defines the `.definition`/`.def-title`/`.def-cont`, `.fact`, `.example`, `.proposition`, etc. callouts)
- `lessons/NN_Topic/*_key_info.qmd`: condensed summary of a lesson
- `lessons/NN_Topic/*_muddy_points.qmd`: answers to student muddy points (only touch if a change says so)
- `lessons/LNN_Discussion/`, `lessons/Review-slides_HW-Labs/`: in-class discussion / review slides
- `homework/HW_NN.qmd`: student-facing homework; `hw_answers/HW_NN_ans.qmd`: answer key
- `project/Lab_NN_instructions.qmd`, `Lab_NN_rubric.qmd`, `Lab_NN.qmd`, `Lab_NN_work.qmd`: project labs
- `_freeze/`, `docs/`, `*_files/`, `.aux/.log/.tex/.pdf`: generated output. **Never edit these.**

## Workflow

1. **Identify the target(s).** If the user names a lesson number or topic, find the
   matching files (`ls lessons/`, `homework/`, `hw_answers/`, `project/`). If the
   request is "lesson N", the main slide `.qmd` is the target; ask before also
   doing its key_info, homework, or answer key unless the user said "everything
   for lesson N".
2. **Pick the changes.** Use the "Applies to" column to choose which specs apply
   to this file type. If the user named one change, apply only that one.
3. **Read the specs, then the whole target file**, before editing. Note every spot
   each change touches (for change 01: every interpretation of an estimate, CI,
   test, prediction, or model fit).
4. **Check `progress.md`.** If a change is already marked done for this file,
   re-check the file instead of re-applying it, so content is not duplicated.
5. **Edit in place.** Keep Nicky's voice, existing callout classes, the slide
   structure, and inline R (`` `r ...` ``). Every number in new text comes from
   inline R or an existing chunk, never hard-coded. Don't restyle, reorder, or
   "improve" anything that no change asks for.
6. **Check it renders** if Quarto is available: `quarto render <file>` (it may be
   slow; one file at a time). If Quarto or R packages aren't installed, say so and
   instead re-read your edits for unbalanced `:::` fences, broken inline R, and
   unclosed math.
7. **Update `progress.md`**: one line per file × change, with the date.
8. **Report back** with: (a) per change, a short list of what was edited, with
   slide titles or section headers; (b) anything left for Nicky to decide (marked
   `<!-- NICKY: ... -->` in the file, so it's searchable).

## Rules that hold for every change

- Lessons and homework are taught in order. A change may say "introduce in
  lesson X, reinforce later": respect that, so early files carry the full
  explanation and later files use the lighter version.
- Homework and answer keys move together: if a homework question gains a new
  part, its answer key gains the matching answer in the same session.
- Student-facing homework never contains answers. Put full answers only in
  `hw_answers/`.
- If a change conflicts with something already in the file (e.g., an existing
  "three options" slide), merge rather than duplicate, and flag it in the report.

## Adding a new change

When Nicky describes another 2027 change:

1. Create `changes/NN_short_name.md` using `changes/_TEMPLATE.md`.
2. Add a row to the change table above.
3. Restate the spec back to Nicky in a few lines and confirm before applying it
   widely; pilot it on one file first.
