---
name: feynman-findings
description: The one way code review findings are written for this user, used by /judge-code and /review-code. Each finding is a concrete example first, then how bad it is, when it hits and what happens if we wait, then the fix and its effort, and the file name last. Also holds the four Feynman tests reviewers run on the code. Load it whenever you report review findings, audit results, or a list of problems.
---

# Feynman Findings

The user asked for this on 2026-11-13: "break down the issues into simple concrete examples... and what the fix you are suggesting... Too many words confuse me." A first version had "pro and con" lines; the user said they added nothing and asked instead for what shows "how severe the issue is" and whether "it needs to be tackled now or not". It draws on the installed `feynman-technique` and `feynman-principles` skills.

Feynman's order for explaining anything: **something you can do → what you would see → only then the name.** A finding follows the same order. The file and function name come last, because a name explains nothing.

## Part 1: the four tests reviewers run on the code

Give these to every reviewer, next to their other instructions (from `feynman-principles`, turned toward code):

1. **Say it plainly.** Can you say what the code does in everyday words, with no name doing the work? "It handles retries" fails. "When a search fails, it waits an hour and tries once more" passes. A step you can't say plainly is a step nobody checked.
2. **How would we know it's wrong?** For each behavior, what would we see if it broke: a log line, a row in a table, a number that stops moving? No answer means no test and no alarm. Flag it.
3. **Take it out.** Remove a piece in your head. If nothing changes, it's decoration: say so. If something breaks, follow it: what breaks next, and next?
4. **Look at the mess.** Run the bad days through the code: the provider is down, a deploy cuts it off halfway, two copies run at once, it's midnight, the list is empty, it runs twice. Clean-looking code hides its failures here.

## Part 2: how each finding is written

Lead with one verdict line. Then the findings, worst first, each one in this shape and nothing more:

```
### 1. <What goes wrong, in plain words>  · fix now | fix before <event> | can wait

**Example:** a real case, with real names and numbers from this codebase, in
3 to 5 short steps. End on what someone would actually see.

**How bad:** what breaks or is lost, how much (searches, rows, dollars, hours),
and whether it can be undone.
**When it hits:** what sets it off and how often: "first deploy", "every outage",
"only if two copies run at once".
**If we wait:** what happens if this ships unfixed, until the fix lands.

**Fix:** what changes (one or two lines).
**Effort:** rough time, and any risk or thing the fix gives up.

**Checked:** "I confirmed it in <file:line> / on live" or "reviewer's claim, not checked".
**Where:** `path/file.go:123`, `functionName`
```

The tag is the decision, worked out from the three middle lines:
- **fix now**: it breaks something at its first chance, or loses data that can't come back.
- **fix before <event>**: harmless today, but a named event sets it off (a deploy, an outage, turning a feature on).
- **can wait**: small, rare, or easy to undo, and waiting costs little.

After the top findings, list anything smaller as **"Small, can wait"**: one line each, a plain sentence plus the file name.

## Rules

- **Example first, always.** Use a real market, angle, file or number: "Swimming", "Pool Floats scored 2", "8 searches", "$0.0003". Never a placeholder like "item X".
- **One finding, one idea.** Two problems are two findings.
- **Every field is one or two lines.** If a field needs more, the finding isn't understood yet. Go back to the code before writing more.
- **Show at most 5 full findings.** The rest go under "Small, can wait".
- **No word before it's explained.** If a term has to stay (a table name, "released", "hold"), say what it is in the same sentence the first time.
- **Banned words**, because they carry nothing: basically, simply, just, obviously, clearly, trivially, robust, leverage, handle (as in "handles errors"). Say the action instead.
- **Severity comes from numbers, not adjectives.** "Every queued market stops" or "about $0.0003 a row" beats "critical" or "minor". If you don't know how often it happens, say so in "When it hits".
- **Effort is never "trivial".** Give a time ("about 20 minutes") and name any risk.
- **Say what you checked.** "I confirmed" only when you read the line or queried the data yourself. Otherwise "reviewer's claim, not checked".
- **Be honest about doubt.** "I don't know if this happens on live" is a complete and useful sentence.
- No em dashes or en dashes (the user's global rule).

## Self-check before sending

1. Read only the bold labels and the first line of each Example. Does that tell the story?
2. **Rephrase test:** cover every code name in a finding. Does it still make sense? If not, it's naming, not explaining.
3. **Look-at-the-water test:** if the user saw this happen on live, would the Example help them recognize it?
4. Could the user decide "now or later" from the tag plus How bad, When it hits and If we wait alone? If not, those lines are too vague.

## Example

```
### 1. A broken search can freeze the whole market-scraper  · fix before the next deploy

**Example:** A deploy cuts off a Swimming search for Pool Floats (scored 2).
It's saved as "released", meaning "stopped early, run it again".
Every turn picks Swimming first because it has a released search.
But Swimming only searches things scored 4 or 5, so Pool Floats never runs.
Result: every minute, Swimming again, nothing searched, the queue never moves.

**How bad:** all coverage stops, every market, until someone edits the row by hand.
**When it hits:** any deploy that cuts off a niche refine; live has 0 such rows today.
**If we wait:** fine until the first unlucky deploy, then silent: nothing errors.

**Fix:** run the released searches themselves, not "the market they came from".
**Effort:** about 30 minutes; Pool Floats gets searched once despite scoring 2 (about $0.01).

**Checked:** I read releasedRowsQuery; live has 0 released searches today.
**Where:** `searchPlanner/queries.go:6` releasedRowsQuery, `service.go` getNextMarket
```
