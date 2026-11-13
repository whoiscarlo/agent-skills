---
name: ui-review
description: Read-only UI review that runs impeccable critique, the ux-laws checklist, an accessibility audit and (for public pages) a metadata audit, then merges them into one deduplicated list, worst first. Changes nothing until the user picks fixes.
argument-hint: "<page, component file, route or URL> [--public | --app]"
user-invocable: true
disable-model-invocation: true
---

# /ui-review

One command for the four reviews that keep getting run together. They overlap
(contrast, target size, labels, states), so running them apart gives the same
problem three times. This runs them in a fixed order and merges the output.

**Read only.** Do not edit any project file during the review. The only files
written are the ones impeccable writes into `.impeccable/` for its own history.

## 0. Resolve the target

1. Turn the argument into a concrete source path or URL (prefer the source
   path; ports drift). If there is no argument, ask for one and stop.
2. Decide the surface type:
   - **public**: a marketing, landing, pricing, blog or shareable page;
     anything search engines index. Runs step 4.
   - **app**: a product screen behind login (dashboard, settings, editor,
     admin tool). Skips step 4.
   `--public` or `--app` overrides the guess. Say which one you picked in the
   report header.
3. Read the target file and the components it renders, once. Later steps reuse
   this reading.

## 1. Design critique (impeccable)

Run `/impeccable critique <target>` and follow its playbook
(`~/.claude/skills/impeccable/reference/critique.md`), including its two
isolated sub-agents and its degraded banner if it cannot use them.

One change for this command: **hold its closing question.** Keep its findings,
heuristic scores and strengths for the merge. The only question in the final
reply is the one at the end of step 5.

Rule of thumb: for **app** surfaces, judge against `interface-design`'s craft
rules (restraint, density, no glow, animation 200 ms or less). For **public**
surfaces, impeccable's own judgment stands, with animation up to 300 ms.

## 2. UX laws checklist

Run the "Quick review checklist" at the bottom of
`~/.claude/skills/ux-laws/SKILL.md` against the target, all 10 steps. Record
only failures, each with the law name and the element.

## 3. Accessibility audit

Run `fixing-accessibility` in file-review mode on the target and its child
components. Report mode only: quote the line, say why it matters, give the
fix. Do not apply it.

## 4. Metadata audit (public only)

Run `fixing-metadata` against the page's head, layout metadata and any shared
SEO component. Report only. Skip on app surfaces and say "skipped: app
surface" in the header.

## 5. Merge and report

Merge rules:

- **Same problem, same element, two skills:** one line, both skill names,
  the most specific fix.
- **Severity:** critical (blocks use, fails WCAG A, wrong indexing), high,
  medium, low. Sort worst first, then by how many skills flagged it.
- **Cap the visible list at 15 lines.** Put the rest under "More (N)" as a
  collapsed list.

Report shape:

```
UI review: <target>  (<public|app>, critique: <full|DEGRADED reason>)
Scores: impeccable heuristics avg <x>/4 · UX laws <passed>/10 · a11y <n> issues · metadata <n issues | skipped>

Strengths
- <2 or 3, from the critique>

Findings, worst first
1. [critical] <problem> at <file:line or element>. Fix: <fix>. (impeccable, a11y)
2. [high] ...

More (N)
- ...
```

End with exactly one question: which findings to fix (by number, "all
critical", or "none"). Fixes happen only after the answer, using the matching
skill (`/impeccable polish` or the narrow command, `fixing-accessibility`,
`fixing-metadata`).

## Writing rules

Plain English, short lines, no em dashes or en dashes, no "no-op".
