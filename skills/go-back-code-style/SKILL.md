---
name: go-back-code-style
description: >-
  Use when writing, reviewing, renaming, or refactoring any Go in module
  go-back (~/code/golang): cmd, pkg, rest, lib, common. Also use when
  adding a file to a Go package, naming a function or variable, adding a
  slog call, writing a doc comment, or splitting a long function. The
  model to copy is pkg/del-sol/assetTracker/app/accounts. Apply without
  being asked.
---

# Go House Style

Every Go file in `~/code/golang` is module `go-back`. This is the standard for
all of it.

**The reference implementation is `pkg/del-sol/assetTracker/app/accounts`.**
Three files, short functions, `//` comments, one job each. Read it when a rule
here is unclear.

Cursor enforces the short form of this same standard in
`.cursor/rules/go-variable-naming.mdc` and `.cursor/rules/go-code-style.mdc`.
If they disagree with this file, this file wins.

Not the model to copy: **dromo**. It logs with bare `slog.Error` 1416 times and
has no request id on any line. Do not learn slog from dromo.

## Quick reference

| Thing | Rule |
|---|---|
| Function name | A verb from the list in "Get is the prefix": `getUserFromBadgeId`, `saveBrand`, `sendSnapshot` |
| Variable name | A noun: `account`, `query`, `index`, `group` |
| Single letter | Banned. Only exception: `c echo.Context` |
| Kept idioms | `err`, `ctx`, `t *testing.T` |
| Receiver | A word, and not the type's name: `func (feed *feedResult)` |
| Bool | Starts `is` or `has`: `isSignedIn`, `HasQuestion`. Never `ok` |
| Running count | Starts `total`: `totalLocked`, `TotalLocked` |
| Doc comment | One `//` line. Never `/* */` |
| Files in a package | `model.go`, `service.go`, `postgres.go`, `errors.go`, `queries.go` when the SQL is long. `utils.go` for small formatting and simple helpers. Otherwise add nouns |
| File name casing | camelCase: `heroImage.go`. Never `hero_image.go` |
| Logging | `logCtx *slog.Logger` is a parameter, second after `ctx`. Only the entry point calls `common.GetLoggerFromCtx(ctx)` |
| REST handler | Bind, auth, call one pkg function, map the error. Nothing else |
| JSON tag | Never renamed. The Go identifier changes, the wire does not |

## Naming

No single-letter names. The sole exception is `c echo.Context`.

Loop indexes are `index`, not `i`. Echo groups are `group`, not `g`.

The receiver is a word, and the type is more specific than the receiver, so the
two never share a name.

```go
// BAD
func (f *feed) sendCard(...)

// GOOD
func (feed *feedResult) sendCard(...)
```

Named bools start with `is` or `has`. Fields, params, locals, results. Not
`ok`, `fresh`, `open`, `Discovering`.

```go
// BAD
Discovering bool
ok := ...
if !prompt.Ask

// GOOD
IsDiscovering bool `json:"discovering"`
isSignedIn := ...
if !prompt.HasQuestion
```

Comma-ok from a map or channel is `isPresent` or `isOpen`, never `ok`.

`is`/`has` is only for bools. A string that gets tested for emptiness stays a
noun:

```go
// BAD  (the field is a string)
IsVerified string `json:"verified"`

// GOOD
Verified string `json:"verified"`
isVerified := request.Verified != ""
```

Running or withheld counts start with `total`: `totalLocked`, `totalCardsSent`,
``TotalLocked int `json:"lockedCount"` ``. Not `locked`, not `LockedCount`. A row
property like `CategoryCount.Count` is not an accumulator, so leave it.

**Rename Go, never the wire.** Struct tags and status strings are the client
contract. Renaming an identifier does not touch them.

```go
// BAD  (the app breaks)
IsDiscovering bool `json:"isDiscovering"`
return "isDiscovering"

// GOOD
IsDiscovering bool `json:"discovering"`
return "discovering"
```

## One job per function

A function that does five jobs is not finished. Split it until the caller reads
as a list of names. This is the shape of `accounts/service.go`, and every
exported function in it is about 12 lines:

```go
func GetById(ctx context.Context, logCtx *slog.Logger, accountId uuid.UUID) (Account, error) {
	fid := slog.String("fid", "pkg.del-sol.assetTracker.accounts.service.GetById")

	account, err := getAccountById(ctx, logCtx, accountId)
	if err != nil {
		logCtx.Error("getAccountById has failed", fid, "error", err.Error())
		return Account{}, err
	}

	return account, nil
}
```

Call one helper. Log if it failed. Return. That is the shape.

Rules that follow from it:

- A closure that is a step becomes a named function. `readTermNames(...)`, not
  `read := func(...)`.
- A `select` or `switch` case body with more than one call gets extracted.
  `streamBrand(...)`, not six statements inside `default:`.
- Setup arithmetic belongs in a constructor, `newFeedResult(...)`, not in the
  handler.
- Methods that do work are verbs: `sendSnapshot`, `sendHeartbeat`, `sendCard`.
  Not `snapshot`, `heartbeat`, `card`.
- A ticker named `heartbeat` next to a method `heartbeat()` is a collision. Name
  the ticker `heartbeatTicker`.

Length is not the test. `getHeldOrSessionAssets` in accounts is 171 lines and is
correct, because it is one query, one scan loop, one dedupe. Branching is the
test. If you cannot say what the function does in one verb phrase, split it.

## Test files: kept for the Peek pipeline, not left behind elsewhere

**Peek pipeline code keeps its tests** (owner, 2026-11-24). That is
`pkg/peek/pipeline`, `cmd/peek/pipeline` and the pipeline's tools such as
`cmd/peek/check-validator`. Add one small test when a change has logic (a
branch, a loop, a parser) that no test covers, and leave it in the repo. The
reason: a daily job now changes this code, and something has to catch a
mistake.

Everywhere else, do not leave `_test.go` files in this repo. Verify with
`go vet`, `go build`, or a throwaway program outside the repo. If a test file
was written to check something, delete it before finishing.

## Check a precondition once, then pass the value down

When several steps need the same checked input (a config secret, a parsed id),
check it once at the top of the exported function and pass the good value to
the helpers. A helper that can no longer fail returns no `error`.

```go
// BAD: every key lookup re-reads config and can fail
encryptKey, err := getAccountKey(accountId, encryptKeyLabel)
if err != nil { ... }
signKey, err := getAccountKey(accountId, signKeyLabel)
if err != nil { ... }

// GOOD: one check, then helpers that cannot fail
secret, err := getMaskedIdSecret()
if err != nil {
	return "", err
}
encryptKey := getAccountKey(secret, accountId, encryptKeyLabel)
signKey := getAccountKey(secret, accountId, signKeyLabel)
```

Check the precondition before parsing untrusted input, so a server
misconfiguration reports itself instead of hiding behind "invalid input".

## Files in a package

Start every package with the three the reference uses:

| File | Holds |
|---|---|
| `model.go` | Types and constants. No logic |
| `service.go` | The exported functions. Thin, one job each |
| `postgres.go` | SQL and scanning |

Need a fourth file? Name it after a **noun in the domain**: `heroImage.go`,
`socials.go`, `financials.go`.

**Match the casing the sibling files already use.** Most of the repo is
camelCase, so camelCase is the default, but a few directories are settled on
kebab-case and a new file there joins them rather than starting a second style.
`common/webserver/customMiddlewares` is kebab (`access-gate.go`,
`rate-limiter.go`), so a new middleware there is `request-logger.go`. Never
snake_case anywhere.

**`utils.go` holds small formatting and simple helpers**: turning a nil pointer
into `""`, making a number readable, trimming a decimal. Pure functions with no
domain or database knowledge go here even when only one file calls them. Logic
about the domain or the data stays in its own file.

Never create these:

- `ai_utils.go`, `helper.go`, `helpers.go`, `common.go`, `misc.go`, or a
  `utils.go` holding domain or database logic. A grab-bag name means the
  thing inside has no home yet. Find its home.
- `step1a_terms.go`, `step2b_fetch.go`. A step number is a position in a
  pipeline, not a subject. Name the subject.
- Any `snake_case.go`. The monorepo is camelCase, directories included. See
  the `naming-go-directories` skill.

When a package passes about ten files, it is two packages. `researcher` has 43
and it is the hardest package in the repo to find anything in.

## SQL constants: postgres.go or queries.go

All of a package's SQL lives in **one `const ( ... )` block**. Not one `const`
per query.

- **A few short queries:** the block sits at the top of `postgres.go`.
- **Many queries, or queries split into fragments:** the block moves to its own
  `queries.go`. `postgres.go` then holds only the functions that run queries and
  shape rows, plus constants they use that are not SQL (page sizes, limits).

```go
// queries.go
const (
	cardColumnsQuery = `...`
	previewQuery     = `SELECT ` + cardColumnsQuery + `...`
)

// postgres.go
const (
	// PreviewSize is how many cards a category preview shows.
	PreviewSize = 6
)

func getPreviewRows(ctx context.Context, logCtx *slog.Logger, filter CardFilter) ([]brandCardRow, error) { ... }
```

**Every SQL constant's name ends in `Query`**, fragments included. The suffix
says "this is SQL"; the clause type (`Join`, `Columns`, `Filter`) does not go in
the name.

```go
// BAD
const cardColumns = `...`
const cardLogoJoin = `...`

// GOOD
const (
	// cardColumnsQuery is the SELECT list for one brand card.
	cardColumnsQuery = `...`

	// cardLogoQuery finds the brand's default avatar image.
	cardLogoQuery = `...`

	previewQuery = `SELECT ` + cardColumnsQuery + cardFromQuery + `...`
)
```

A long query is split into named fragments joined with `+`. Go joins constant
strings at compile time, so the result is still a constant and nothing is built
at runtime. Each fragment gets a one-line `//` comment above it.

## Grouped declarations in model.go

`model.go` holds types, **all in one `type ( ... )` block**, not a `type`
keyword per declaration. **Types get no comments.** The type and field names say
what they are. Add a comment only when something is genuinely confusing, and
put it next to that field, not above the type.
A constant goes next to the code that uses it: a page size used by the queries
lives in `postgres.go`, not here.

```go
type (
	BrandCard struct { ... }

	brandCardRow struct { ... }
)
```

## Export only what is called from outside

A capital letter is a promise that something outside the package needs this. It
is not the default.

`accounts` exports four functions from `service.go` and keeps everything in
`postgres.go` lowercase, so the exported list **is** the list of things a caller
may use. `countries` exported ten, of which two had a caller: the exported list
told a reader nothing, and two of the ten were dead code nobody had noticed.

Before leaving a package, check every exported name:

```sh
grep -rn "pkgname\.FuncName(" --include='*.go' pkg rest cmd lib common
```

- No caller anywhere, including the package's own tests: **delete it.**
- Callers only inside the package: **lowercase it.** In-package tests call it
  unqualified, so nothing breaks.
- Callers outside: it stays exported, and it must lead with a verb.

Unexporting is the cheap half of this. Deleting is the half that pays, because
dead exported code reads as API somebody might be relying on.

## Never pass a function as an argument

A function parameter means a reader chasing a value has to find who passed the
callback in before they can see what happens to it. Write a concrete function
per case instead, even when that repeats a loop.

```go
// BAD: three generics fed by twelve one-line extractors
func amountsOf(replies []financialsAnswer, get func(financialsAnswer) *float64) []*float64
func profitOf(answer financialsAnswer) *float64 { return answer.Profit }

profits := amountsOf(current, profitOf)

// GOOD: the field is named where it is read
func getProfits(replies []financialsAnswer) []*float64 {
	profits := make([]*float64, 0, len(replies))
	for _, reply := range replies {
		profits = append(profits, reply.Profit)
	}
	return profits
}

profits := getProfits(current)
```

Yes, that is more lines. Someone reading `finances.Profit` now lands on
`reply.Profit` instead of on a callback passed in from another function.

**The only exceptions are signatures the language or a library requires**:
`sort.Slice`, `sync.Once.Do`, `errgroup.Go`, `http.HandlerFunc`, `pgx` row
scanning, and `defer`. Anything else, write the concrete function.

Find them with:

```sh
grep -rnE '^func \w+\([^)]*func\(' --include='*.go' pkg rest cmd
```

## Get is the prefix for everything that hands a value back

`accounts` exports `GetOrCreateUser`, `GetByFirebaseID`, `GetById` and
`GetAccount`. **Every** function that fetches, reads, collects, computes or
assembles a value to return starts with `get`. Not `fetch`, `find`, `lookup`,
`load`, `pick`, `collect`, `resolve` or `build`.

| Was | Is |
|---|---|
| `LoadBrand` | `GetBrand` |
| `findCompanyFinancials` | `getCompanyFinancials` |
| `fetchPage` | `getPage` |
| `BuildNamingLadder` | `GetNamingLadder` |
| `pickCopyEditors` | `getCopyEditors` |
| `medianAmount` | `getMedianAmount` |

`load` does not earn an exception for coming from a database, and `fetch` does
not earn one for crossing the network. The caller asked for a value and got one.

Other verbs are for work that is **not** a read: `save…` writes, `ask…` calls a
model, `send…` writes to a client, a stream or another service, `upload…` puts a
file into storage such as R2 (`UploadImage`), `delete…` removes rows or files
(`deleteHeldCandidate`), `ensure…` makes something exist, `apply…` mutates its
argument, `run…` starts one whole job and sees it through.

**That is the whole list:** `get…` for a read, one of those eight for work, and
`is…` / `has…` / `does…` / `matches…` for a yes-or-no question. A function that
fits none of them is usually a read under another name, or two jobs in one. The
exceptions are a function a library calls with a fixed shape, such as a
`slices.SortFunc` comparator (`comparePostDates`) or a `String()` method, and
the two transaction wrappers `startTransaction` / `commitTransaction`, which
only open and close a pgx transaction and log a failure.

`run…` names the job by the package or program that does it, so the call site
says who is doing the work: `runIdentityScraper`, `runImageScraper`,
`runSocialsScraper` each call that scraper package and stamp its job done. A
lone `run` or a `run…` named after a vague noun (`runIdentity`, `runImages`) is
not enough: the reader cannot tell what runs. A `run…` may hand back what the
job cost or whether it finished; it is still a job, not a read, so it is not
`get…`.

`get…` also covers taking a row that the read itself changes, when what the
caller wants is the value: `GetNextBrandId` claims the next due brand and
returns its id (the claim is how the read stays safe across workers, not the
point of the call).

**Do not run this as a blind find-and-replace.** Four traps, all of which a
mechanical pass gets wrong:

1. **The prefix may be part of a word.** `readabilityProblems` is not
   `getabilityProblems`. Rename around the word: `getCopyProblems`.
2. **Bools stay predicates.** `readableWithoutLogin` returns a bool, so it is
   `isPublicProfile`, not `getReadableWithoutLogin`.
3. **Two functions can collide on one `get` name.** When they do, the inner or
   narrower one says where it reads from: `getHeroImages` (over the network) and
   `getHeroImagesFromPage` (out of one body).
4. **A method call is dotted.** A rename guarded with `(?<![\w.])` will skip
   `fetcher.FetchSite(...)` and leave the build broken. Rename the interface,
   the method, and the call sites together.

`scan…` stays for reading pgx rows into a struct, the same exception as
`db.QueryRow(...).Scan(...)`.

## Offer naming options, do not decide alone

When renaming anything beyond mechanical lowercasing, **present two or three
options with their trade-offs and let the human pick.** A name is a judgement
about the domain, and the person who owns the domain should make it.

Say what the name has to carry, show each option at a real call site, and note
what each one gives up. Apply only after the choice is made.

## One line, one step. A named variable always beats a compound expression

**An extra line is cheaper than a line a reader has to unpick.** When a value
comes out of one call and goes straight into another, give it a name.

```go
// BAD
companyName := getMostAgreed(getCompanyNames(replies)).Best
finances.Revenue = getMedianAmount(getRevenues(current))
return base.ResolveReference(parsed).String()

// GOOD
names := getCompanyNames(replies)
nameAgreement := getMostAgreed(names)
companyName := nameAgreement.Best

revenues := getRevenues(current)
finances.Revenue = getMedianAmount(revenues)

resolved := base.ResolveReference(parsed)
return resolved.String()
```

This is not only about reading. A named intermediate is a thing you can log,
inspect in a debugger, and put a breakpoint on. A nested call is a value that
never exists anywhere you can look at it.

The same applies inside a long argument list. Pull the computed arguments out
above the call so the call is a list of names:

```go
// BAD
_, err = db.Exec(ctx, query, brandId, string(stats.Platform),
	stats.TotalPosts, nullString(string(stats.MeasuredBy)))

// GOOD
platform := string(stats.Platform)
measuredBy := string(stats.MeasuredBy)

_, err = db.Exec(ctx, query, brandId, platform,
	stats.TotalPosts, nullString(measuredBy))
```

**The exceptions are established idioms**, kept because the repo and the
standard library already read this way: `db.QueryRow(...).Scan(...)`, which is
what accounts does; `sync.Once.Do(func(){...})`; `err.Error()`; and the short
`strings.`/`fmt.` helpers.

Find them with:

```sh
grep -rnE '\b[a-z]\w*\([^()]*\)\.\w+|\b[a-z]\w*\(\s*[a-z]\w*\(' --include='*.go' pkg rest
```

## Blank identifiers are a design report

`_` at a call site is the caller saying the signature is wrong for them. One is
fine. A pattern of them means the function returns more than anyone wants.

Count the call sites before defending a signature:

```sh
grep -rn "funcName(" --include='*.go' pkg rest cmd | grep -v "func funcName"
```

- **Most callers discard most returns** → return one named value instead of
  several positional ones. `pickMostAgreed` returned `(best, agreed, confidence)`
  and four of five callers wrote `x, _, _ :=`. Returning an `agreement` with
  `Best`, `Total` and `Confidence` let each caller name the part it wanted, and
  removed every blank.
- **A return nobody uses in production** → delete it. If only a test reads it,
  it is not a return, it is a test fixture wearing one.
- **A slice returned only so the caller can call `len` on it** → return the
  count. Handing back the whole slice invites someone to use it for something
  else later.

**The expensive version of this bug is a recomputation.** When one function
discards half an answer and its caller recomputes that half, the same work runs
twice over the same data. `combineSocialAnswers` called `winningSocialHandle`,
which computed an agreement and threw the confidence away, then called
`pickMostAgreed` again on the same slice to get that confidence back. Neither
call looked wrong on its own. Follow the value, not the line.

## A package enforces its own rules

**A doc comment that tells callers what they must remember is a bug waiting to
be filed.** If the package knows the rule well enough to document it, it knows it
well enough to apply it.

`lib/ai/openAiClient.SendJsonRequestWithUsage` documented that JSON mode refuses
input which never contains the word "json". It had four callers. Two guarded the
rule, each in its own way, and two did not and worked only by luck. Moving the
guard inside the function fixed all four and deleted both hand-rolled defences.

When you see a doc comment of the form "the caller must…", "remember to…", or
"this will silently fail unless…", move the behaviour into the package.

## One owner for a shared choice

Model ids, API rules, retry budgets, batch sizes: whatever several packages must
agree on gets exactly one owner, and everyone else references it.

Spelling the same value in several places does not fail loudly. It drifts: one
site gets updated, the rest keep working with the old value, and nothing says so.
Peekable had three packages each declaring their own model roster, plus four
inline ids, two of which duplicated a const in the very package that declared it.

The check is a grep for the underlying value, not for the constant name. Names
hide duplicates; values do not:

```sh
grep -rn "deepseek\.Pro\|claude\.Sonnet5\|gemini\.Gemini31" --include='*.go' pkg rest cmd
```

**Two jobs that share a value get two names, not one.** The shared value is
today's coincidence; the jobs are the permanent thing. `GeminiExtractModel` and
`GeminiConfirmModel` are the same model id sitting on adjacent lines, named
apart so either can move without dragging the other. Collapsing them into one
name is naming by value, and it has to be undone the first time the two jobs
disagree.

## A name is a noun for the job, never an adjective for the work

An adjective describes a quality, so it cannot tell a reader when to reach for
the thing. `GeminiMechanicalModel` sat beside `JudgeModel` and `ResearchModel`
and broke the list: two jobs and one opinion about difficulty.

Watch for names lifted out of a nearby comment. "Extraction is mechanical" is a
*reason for choosing* a tier. It is not the name of the work, and promoting the
adjective into the identifier buries the job it was explaining.

| Adjective | Job |
|---|---|
| `GeminiMechanicalModel` | `GeminiExtractModel`, `GeminiConfirmModel` |
| `deepSeekFallback` | `deepSeekVocabularyModel` |
| `strongestFor(language)` | `GetTranslationLadder(language)` |

## Name the outcome, not the mechanism

The commonest bad name describes the trick inside the function, or a vendor's
rule, instead of what the caller gets. The reader then has to open the body to
find out what the call does, which is the thing a name exists to prevent.

Ask: **if I only saw this at the call site, would I know what came back?**

| Bad | Why it fails | Good |
|---|---|---|
| `ensureJsonMentioned(prompt)` | "mentioned" is OpenAI's internal rule; "JsonMentioned" is not a thing in the domain | `askForJson(prompt)` |
| `ask(ctx, logCtx, rung, system, prompt)` | a lone verb with five arguments does not say who is asked | `askVendor(...)` |
| `withJsonMentioned(prompt)` | `with…` names a transformation, not a result | `askForJson(prompt)` |

**Do not reach for `validate` to make a name sound careful.** `validate` promises
a check that reports. A function that rewrites its input and returns the new
value is not validating, and a name that promises a check while silently
rewriting is worse than a vague one. Match the verb to what actually happens:
`get…` for a read; `save…`, `ask…`, `send…`, `upload…`, `delete…`, `ensure…`,
`apply…` or `run…` for work; `is…` / `has…` for a check that answers.

## Variable names get the same audit as function names

Run over the locals and fields too, not only the function list. The same
failures show up:

| Bad | Why it fails | Good |
|---|---|---|
| `start`, `end` | start and end of what? | `firstBrace`, `lastBrace` |
| `languageOk` | reads as a bool, is a `map[string]bool` set | `knownLanguages` |
| `deepSeekFallback` | named for its position in a list while its siblings are named for their job | `deepSeekVocabularyModel` |

Position, ordering and role are what the surrounding code already says. A name
should say what the value **is**.

## Functions are verbs, including exported ones

A function name says what it does. A noun at a call site reads like a value, not
like work being done.

| Noun | Verb |
|---|---|
| `NameIn(code, lang)` | `getName(code, lang)` |
| `CodeForName(name)` | `getCodeByName(name)` |
| `InLanguage(lang)` | `getAllInLanguage(lang)` |
| `LanguageFor(lang)` | `getLanguage(lang)` |
| `feed.snapshot()` | `feed.sendSnapshot()` |

Predicates keep their `is` / `has` / `does` / `matches` prefix: `isCountry`,
`HasQuestion`. That is the one shape that is not a plain verb.

## Logging

**A function gets `logCtx` as a parameter. It never pulls it from `ctx`.**
`logCtx *slog.Logger` is the second parameter, right after `ctx`, on every
function that logs: pkg, lib, service, postgres, all of them. Only the entry
point calls `common.GetLoggerFromCtx(ctx)`, once, and passes the result down.

```go
// rest handler: the one place the logger comes out of the context
ctx := c.Request().Context()
logCtx := common.GetLoggerFromCtx(ctx)
account, err := accounts.GetOrCreateUser(ctx, logCtx, badgeId)

// pkg service: takes it, never fetches it
func GetOrCreateUser(ctx context.Context, logCtx *slog.Logger, badgeId string) (Account, error) {
	fid := slog.String("fid", "pkg.del-sol.assetTracker.accounts.service.GetOrCreateUser")

	account, err := getUserFromBadgeId(ctx, logCtx, badgeId)
	if err != nil {
		logCtx.Error("getUserFromBadgeId has failed", fid, "error", err.Error())
		return Account{}, err
	}

	return account, nil
}
```

**Why this one and not the others.** `common.CreateContextWithEcho` builds the
logger as `slog.With("sid", X-Request-ID)`. Every line logged through it carries
that request id, so one grep on `sid` returns the whole chain for a single
request: handler, service, postgres, the model call in `lib/ai`. That is how you
find where an error came from.

`slog.ErrorContext(ctx, ...)` does not give you that. Every handler in
`common/slogger/` takes the `ctx` argument and ignores it. None of them read a
value from it. So `ErrorContext` logs exactly what `slog.Error` logs, with no
request id, while looking like it does more.

Rules:

- `logCtx.Error` / `logCtx.Warn`, never bare `slog.Error`.
- The error goes in as `"error", err.Error()`, never `"error", err`.
- Always include `fid`. It is built from the file's own path, so it can be
  checked rather than trusted: the directories after the app name, then the
  file, then the enclosing function.

```go
// pkg/peekable/brand/examiner/postgres.go, in saveRun
"fid", "brand.examiner.postgres.saveRun"

// rest/peekable/web-server/search/routes.go, in searchForNiche
"fid", "web-server.search.routes.searchForNiche"

// lib/clientIP/clientIP.go, in hashWith
"fid", "lib.clientIP.hashWith"   // file segment dropped: it repeats the directory
```

  The `pkg.peekable.` / `rest.peekable.` / `cmd.peekable.` prefix is dropped: it
  appeared on every line in the tree and distinguished nothing. The file segment
  is dropped when it would repeat the package directory, so a fid never stutters
  as `clientIP.clientIP.hashWith`.

  **A fid goes stale silently.** Rename a function or move a package and the
  string still compiles, still logs, and now points at nothing. Peekable had 59
  naming packages that no longer existed and 72 naming renamed functions.
  Because the format is derived from the location, a script can rebuild every
  one and prove it: re-run it and nothing should change.
- **Every function that logs declares `fid := slog.String("fid", ...)` as its
  first line**, even when it logs only once. Never write the fid inline in the
  log call. One shape everywhere means every function's fid is in the same place.
  Exception: a cmd `main` creates the logger first (`ctx, logCtx :=
  common.CreateContextLogger()`), then declares `fid`; nothing can log before the
  logger exists.
- **A function that can fail logs its failures, even without a `ctx`.** A pure
  function that does no I/O (parsing, verifying a cursor) takes `logCtx` as its
  **first** parameter (`func getCursorPosition(logCtx *slog.Logger, accountId uuid.UUID, ...)`)
  and logs each failure branch. Checks that aren't calls get a plain description
  (`"cursor is for other account or list"`) with the ids that explain it. A
  normal-but-notable outcome (empty cursor, start at the top) gets an `Info` line.
  An ordinary user outcome (an expired cursor) isn't logged. Only constructors,
  tiny formatting helpers in `utils.go`, and the logging handler itself stay
  without a logger.
  **Why:** when a function collapses different failures into one error on purpose
  (bad signature, wrong account, wrong list all return `ErrCursorInvalid`, so the
  sender learns nothing), it is the only place that still knows the real reason.
  The caller can't log what it can't see, so the function logs it, with the ids
  that say who caused it. Failures a real user never causes (tampered cursors,
  another account's ids) are security signals: log them so the error store can
  count them and flag who's doing it.
- **Log every error where it's handled, at every level.** When a call returns
  an error, the caller logs `"<call> has failed"` with its own `fid` before
  returning or continuing, private helpers included. A failure deep in the stack
  then leaves one line per level, which is the trail you follow.
- **Helpers return errors; the caller decides.** A helper never swallows an
  error and never decides on its own that a failure is fine. It returns the
  error; the caller logs it and chooses to stop or carry on.
- **Never combine an error check with a found check.** `if err != nil || !isFound`
  followed by `err.Error()` panics on the normal not-found path, because `err` is
  nil there. Check them separately:

```go
// BAD: panics when nothing is found
row, isFound, err := getSpellingPhrase(ctx, logCtx, phrase, singularPhrase)
if err != nil || !isFound {
	logCtx.Error("getSpellingPhrase has failed", fid, "error", err.Error())
	return NicheMatch{}, false, err
}

// GOOD: an error is logged; not-found is a normal outcome and is not
row, isFound, err := getSpellingPhrase(ctx, logCtx, phrase, singularPhrase)
if err != nil {
	logCtx.Error("getSpellingPhrase has failed", fid, "phrase", phrase, "error", err.Error())
	return NicheMatch{}, false, err
}
if !isFound {
	return NicheMatch{}, false, nil
}
```
- The message names the call that failed: `"<call> has failed"`, written
  exactly as the call appears in the code, so the log points straight at the
  line. `"postgresDB.Query has failed"`, `"scanBrandCardRow has failed"`. For
  `rows.Err()` after a scan loop: `"rows has an error"`. Not a prose sentence
  like `"could not run the preview query"`.
- Every function that can log takes `logCtx *slog.Logger` as its second
  parameter, after `ctx`. That is already the shape of `gemini.Search`,
  `claude.SendMessage`, `r2.PrepareImage`. The signature then shows which
  functions log, and a caller can hand in a logger with extra fields attached.
- `common.GetLoggerFromCtx(ctx)` appears only at an entry point: a REST
  handler, a cron or cmd `main`, the top of a background goroutine.

**The entry point has to put a logger in the context**, or every line falls back
to the default logger and carries no id:

| Entry point | Call |
|---|---|
| A web server | Register `common.RequestLoggerMiddleware` once, after `middleware.RequestID` |
| A cmd or cron job | `ctx, logCtx := common.CreateContextLogger()` at the top of `main` |
| A cmd with a run timeout | `base, logCtx := common.CreateContextLogger()`, then `context.WithTimeout(base, ...)` |

Register the middleware rather than calling `CreateContextWithEcho` in every
handler. A new route cannot then forget it, and handlers have no single shape to
edit anyway: some read the context into a variable, some pass it inline.

In a cmd that replaces the default logger (`slog.SetDefault`, the Sentry
writer), build the run logger **after** that call. It is derived from the default
one, so building it first binds it to the handler being replaced.

Background work keeps the id for free. `context.WithoutCancel` and
`common.DetachWithTimeout` both preserve context values, so a goroutine that
outlives its request still logs under that request's id. `context.TODO()` and a
fresh `context.Background()` do not: they start a new chain with no logger.

A function with no `ctx` that can fail still takes `logCtx` (as its first
parameter) and logs its failures; see the rule above. Constructors and tiny
`utils.go` helpers stay without one.

## Errors and logging in pkg/peek: three kinds of outcome

| Kind | Examples | Log | Where |
|---|---|---|---|
| 1. Normal outcome | not found, empty or too-long phrase, expired cursor, no brands yet | nothing, or `Info` if worth seeing | none |
| 2. Bad request (a real person using the app can't cause it) | another account's masked id, category from another niche, edited cursor, too many tags, unsupported country | `Warn`, **once, where it's detected**, with `accountId` and what was sent | the source only |
| 3. Real failure (our side broke) | database, Gemini, Slack, missing secret, JSON that won't encode | `Error`, `"<call> has failed"` | every level |

**Always return the error.** Logging never decides whether an error goes up; the handler always gets it.

Kinds 1 and 2 are marked with the shared package `go-back/common/outcome`, by wrapping one of its errors (400, 401, 404, 409, 410, 413, 429, 507):

```go
// browseCategory/errors.go
ErrCursorInvalid = fmt.Errorf("cursor is invalid: %w", outcome.ErrBadRequest) // 400
ErrCursorExpired = fmt.Errorf("cursor has expired: %w", outcome.ErrGone)       // 410
// outcome.ErrNotFound (404), outcome.ErrConflict (409)
```

Kind 3 errors (`ErrSecretMissing`, database errors) are not wrapped. Every caller uses one check:

```go
result, err := getThing(ctx, logCtx, ...)
if err != nil {
	if !outcome.IsExpected(err) {
		logCtx.Error("getThing has failed", fid, "error", err.Error())
	}
	return Result{}, err
}
```

Never write a package's own `isRequestError` or a chain of `errors.Is(err, ErrA) || errors.Is(err, ErrB)`; mark the error once and use `outcome.IsExpected`. The REST handlers map status codes from the same four markers.

## Comments

**Fewer comments, and shorter ones.** `//` only. Never `/* */`.

**No comment above a function.** The name says what it does. When writing
functions for the user, leave the doc comment off entirely, even a one-liner.
Types in `model.go` get none either, unless something is genuinely
confusing. Constants and SQL fragments keep their one-line comment.

A doc comment above any other declaration is one line saying what the thing is. If the
reason is long, it goes next to the line it explains, inside the function, where
someone reading that line will actually see it.

```go
// BAD
/*
LeanModels is the search-flow roster: the three cheapest vendors that still
give agreement-based confidence. Claude and Kimi are the premium seats, and
a search-triggered enrichment fires them 30+ times per run. 2026-09-13's
bills (five Google threshold charges and an Anthropic top-up in one day) were
mostly this. Deep on-demand research keeps the full five; a searcher's first
look does not need it.
*/
var LeanModels = []AiModel{ModelGemini, ModelOpenAI, ModelDeepSeek}

// GOOD
// LeanModels is the cheap roster the search flow uses. The full five is for
// on-demand research only.
var LeanModels = []AiModel{ModelGemini, ModelOpenAI, ModelDeepSeek}
```

What to cut: dated incident history, billing anecdotes, restating the code in
prose, and anything that reads as a story about how the code got here. Git has
that. A comment earns its line by saying something the code cannot.

Plain language. No metaphors that are not already in the domain. No rails, no
aisles, no shelves.

Predicates read `isX`, `doesX`, `matchesX`. Never `passesX`.

## REST stays thin

A handler binds, checks auth, calls one `pkg/` function, and maps the error to a
status. Business logic and SQL live in `pkg/`.

`respond.Fail` writes the response and returns `nil`. So a helper must never
`return respond.Fail(...)` when its caller tests `if err != nil`. The caller
reads `nil` as success and carries on with an empty result. Helpers return real
errors. The handler is the only place that writes.

## Payloads

Structs, not `map[string]any`, for any shape that goes over the wire.

One type per question, shared across transports. `POST /search` and
`GET /search/stream` both send `audienceChoice.Prompt`. Do not copy that type
into the REST package: renaming a field then retags the JSON in one copy and
leaves the other sending the old key.

## Stream writes

A broken pipe does not heal. Record the first write error and stop at the top of
the next loop. Do not keep hydrating results for a client that left.

## Red flags

Any of these means stop and fix it before moving on:

- A single-letter variable that is not `c echo.Context`
- `ok :=`
- `/*` starting a comment
- A new file named `helper.go`, `constants.go`, or with an underscore
- Domain or database logic in `utils.go`
- `slog.Error(` or `slog.ErrorContext(` in a package that could use `logCtx`
- A log line with no `fid`
- `common.GetLoggerFromCtx(ctx)` inside a pkg or lib function instead of a `logCtx` parameter
- A function you cannot name with one verb
- A closure holding a step of a pipeline
- A JSON tag changed in the same commit as a Go rename
- A doc comment longer than three lines
