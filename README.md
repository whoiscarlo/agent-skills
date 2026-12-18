# Agent Skills

Forty-five skills for Claude. Twenty I built and use every day. Nine cover business: numbers, offers, funnels, copy, sales, brand voice, naming and writing. Eleven cover building products: UI design and UI review, usability, UX laws, landing pages, reverse engineering, flow charts, Go style and how review findings are written. The other twenty-five are skills by other authors that I use alongside mine, credited below with their sources and licences.

You almost never call a skill by name. Ask Claude a normal question and it loads the right skill by itself. The exceptions are `judge-code` and `ui-review`, which only run when you type `/judge-code` or `/ui-review`.

## Install

### Claude Code (terminal, desktop app, or IDE)

1. Download the repo and copy the skills into your skills folder:

   ```bash
   git clone https://github.com/whoiscarlo/agent-skills.git
   mkdir -p ~/.claude/skills && cp -R agent-skills/skills/* ~/.claude/skills/
   ```

2. Start a new Claude Code session. The skills load automatically.

Only want some of them? Copy just those folders, for example:

```bash
cp -R agent-skills/skills/refactoring-ui ~/.claude/skills/
```

If you already have a skill with the same folder name, the copy replaces it.

**To update later:** run `git pull` inside `agent-skills`, then run the copy command again.

### Claude.ai (web or desktop chat app)

1. Go to Settings, then Capabilities, and make sure Skills is turned on.
2. Download the zip for each skill you want from the [`claude-ai-uploads/`](claude-ai-uploads) folder.
3. Under Skills, click "Upload skill" and upload each zip, one at a time.
4. Start a new chat.

## Business skills

Built from study notes on Alex Hormozi's coaching calls and $100M books, Russell Brunson, Schwartz, Ogilvy, Sutherland, Zinsser, McEnerney, and a set of copywriting talks.

| Skill | Ask Claude things like |
|---|---|
| [business-diagnosis](skills/business-diagnosis/SKILL.md) | "Profit feels thin, should I cut ad spend?" "My leads are low quality." "How do I get from $400K to $2M?" |
| [offers](skills/offers/SKILL.md) | "Help me price and package this." "Design a lead magnet." "Why isn't this offer selling?" |
| [lead-gen-funnels](skills/lead-gen-funnels/SKILL.md) | "Build me a funnel for this offer." "Write a follow-up email sequence." |
| [conversion-copy](skills/conversion-copy/SKILL.md) | "Write a landing page." "Fix this headline." |
| [sales-psychology](skills/sales-psychology/SKILL.md) | "How do I handle 'it's too expensive'?" "How should I frame this price?" |
| [closing-deals](skills/closing-deals/SKILL.md) | "They can only pay $3K of my $5K price." "Half my booked calls don't show." "How do I sell to enterprise?" |
| [brand-voice](skills/brand-voice/SKILL.md) | "Write voice guidelines for my brand." "Rewrite this product page, it sounds generic." |
| [brand-naming](skills/brand-naming/SKILL.md) | "What should we call this product?" |
| [clear-writing](skills/clear-writing/SKILL.md) | "Write a proposal asking my boss for budget." "Tighten this memo." |

## Design and build skills

| Skill | What it does | Ask Claude things like |
|---|---|---|
| [refactoring-ui](skills/refactoring-ui/SKILL.md) | Hierarchy, spacing, type, color and shadow rules from the book *Refactoring UI* | "This page looks off, fix it." "Pick a color palette for this app." |
| [ui-visual-craft](skills/ui-visual-craft/SKILL.md) | Visual rules with real numbers: animation timing, line length, touch targets, cards | "Make this card layout feel polished." "How long should this animation be?" |
| [usability-principles](skills/usability-principles/SKILL.md) | Krug's *Don't Make Me Think* and Norman's *Design of Everyday Things* as rules | "Review this sign-up flow." "Plan a quick usability test." |
| [landing-conversion-ux](skills/landing-conversion-ux/SKILL.md) | Landing pages, forms, CTAs, trust signals, and testing changes honestly | "Why isn't this landing page converting?" "Shorten this form." |
| [reverse-engineering-formats](skills/reverse-engineering-formats/SKILL.md) | Decoding undocumented file formats and rebuilding closed app output | "Figure out this binary file format." "Write tests for my decoder." |
| [clean-room-agents](skills/clean-room-agents/SKILL.md) | Rules for AI agents rebuilding a closed app without copying its code | "Set up rules so my agents can clone this app's file format safely." |
| [ux-laws](skills/ux-laws/SKILL.md) | 26 laws of UX (Hick, Fitts, Jakob, Miller, Doherty, Gestalt and more) as build rules with numbers and a review check each | "Review this screen against the UX laws." "Why does this form feel slow?" |
| [excalidraw-flow-chart](skills/excalidraw-flow-chart/SKILL.md) | Turns a step-by-step flow (calls, decisions, loops, database writes) into an Obsidian Excalidraw drawing, with a checker so no line crosses a box. Needs Python 3. | "Draw this function's flow in Excalidraw." "Turn this text flow into a drawing." |
| [feynman-findings](skills/feynman-findings/SKILL.md) | How review findings are written: a concrete example first, then how bad it is, when it hits, the fix and its effort, and the file name last. Used by `judge-code`. | "Review this diff and list what's wrong." "Write up these audit results." |
| [ui-review](skills/ui-review/SKILL.md) | One read-only review of a page or screen: runs `impeccable` critique, the `ux-laws` checklist, `fixing-accessibility` and (for public pages) `fixing-metadata`, then merges them into one list, worst first. Run it with `/ui-review`. | "/ui-review src/app/pricing/page.tsx" |
| [go-back-code-style](skills/go-back-code-style/SKILL.md) | My house style for one private Go codebase (`go-back`): file layout, naming, logging and error kinds. Useful as a model for writing your own. | "Refactor this Go handler." "Name this function." |

## Skills by other authors

These are not mine. Each folder keeps its original licence file where the source repo has one. All credit goes to the authors; follow the source links for the latest versions.

### Customers, positioning and metrics

All five from [wondelai/skills](https://github.com/wondelai/skills), MIT. Some mention other wondelai skills (such as `hooked-ux`) that are not copied here.

| Skill | What it does | Ask Claude things like |
|---|---|---|
| [mom-test](skills/mom-test/SKILL.md) | Customer interviews that don't lead the person: ask about their life and what they did last time, not your idea | "Write questions for five customer interviews." "They said they'd buy it. Do I believe them?" |
| [jobs-to-be-done](skills/jobs-to-be-done/SKILL.md) | The job a customer hires your product to do, and why they switch to or away from it | "Why do customers pick a competitor?" "Why are people cancelling?" |
| [obviously-awesome](skills/obviously-awesome/SKILL.md) | Positioning: what customers would use instead, what only you have, who cares most, which category to sit in | "How should we position this?" "Prospects don't get what we do." |
| [lean-analytics](skills/lean-analytics/SKILL.md) | Which numbers to track for your business type and stage, and which ones only look good | "What metrics should we track?" "Is this dashboard showing anything real?" |
| [improve-retention](skills/improve-retention/SKILL.md) | Why users sign up and don't come back: activation, onboarding friction, prompts, tiny habits | "Users sign up and never return." "Where's our aha moment?" |

### Review, polish and fix

| Skill | What it does | Source | Licence |
|---|---|---|---|
| [impeccable](skills/impeccable/SKILL.md) | Design director with 24 commands: critique, audit, polish, bolder, quieter, adapt, typeset, animate and more. Downloads a checksum-verified helper program on first use and sends anonymous telemetry unless `DO_NOT_TRACK=1` is set. | [pbakaus/impeccable](https://github.com/pbakaus/impeccable) | Apache 2.0 |
| [fixing-accessibility](skills/fixing-accessibility/SKILL.md) | Audit and fix ARIA, keyboard, focus, contrast and form errors | [master5d/claude-design-skills](https://github.com/master5d/claude-design-skills), from [ibelick](https://github.com/ibelick) UI Skills | none stated |
| [fixing-metadata](skills/fixing-metadata/SKILL.md) | Titles, descriptions, Open Graph, favicons, JSON-LD | same as above | MIT (in its header) |
| [fixing-motion-performance](skills/fixing-motion-performance/SKILL.md) | Find and fix animation that stutters | same as above | none stated |

### Product screens and apps

| Skill | What it does | Source | Licence |
|---|---|---|---|
| [interface-design](skills/interface-design/SKILL.md) | Craft rules for dashboards, tools and settings pages; saves decisions to `.interface-design/system.md` | [Dammyjay93/interface-design](https://github.com/Dammyjay93/interface-design) | MIT |
| [mobile-app-ui-design](skills/mobile-app-ui-design/SKILL.md) | Five-step method for mobile screens with fixed type, colour and spacing rules | [ceorkm/mobile-app-ui-design](https://github.com/ceorkm/mobile-app-ui-design) | MIT per README, no licence file |
| [responsive-craft](skills/responsive-craft/SKILL.md) | Mobile-first layouts, `clamp()` and container queries, live multi-width preview | [kylezantos/responsive-craft](https://github.com/kylezantos/responsive-craft) | MIT per README, no licence file |
| [baseline-ui](skills/baseline-ui/SKILL.md) | Strict Tailwind rules: accessible primitives, short animations, no glow | [master5d/claude-design-skills](https://github.com/master5d/claude-design-skills), from ibelick UI Skills | none stated |
| [emil-design-eng](skills/emil-design-eng/SKILL.md) | Emil Kowalski's approach to animation, easing and polish | same repo, from [Emil Kowalski](https://emilkowal.ski) | none stated |

### Landing pages

| Skill | What it does | Source | Licence |
|---|---|---|---|
| [ui-ux-pro-max](skills/ui-ux-pro-max/SKILL.md) | Offline searchable database of styles, palettes, font pairs and UX rules that returns a whole design direction. Needs Python 3. | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT |
| [epic-design](skills/epic-design/SKILL.md) | Cinematic scroll pages: parallax depth, scroll text effects, GSAP | [alirezarezvani/claude-skills](https://github.com/alirezarezvani/claude-skills) | MIT |

### Brand and design systems

| Skill | What it does | Source | Licence |
|---|---|---|---|
| [hue](skills/hue/SKILL.md) | Turns a brand, URL or screenshot into its own design-language skill | [dominikmartn/hue](https://github.com/dominikmartn/hue) | MIT |
| [design-system](skills/design-system/SKILL.md) | Three-layer design tokens and component specs | [nextlevelbuilder/ui-ux-pro-max-skill](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | MIT |
| [brand](skills/brand/SKILL.md) | Brand voice, identity and consistency checks | same as above | MIT |
| [ui-styling](skills/ui-styling/SKILL.md) | shadcn/ui and Tailwind building, theming and dark mode | same as above | MIT |
| [banner-design](skills/banner-design/SKILL.md) | Social, ad and hero banners | same as above | MIT |
| [slides](skills/slides/SKILL.md) | HTML presentations with Chart.js | same as above | MIT |

### Code review and explaining

| Skill | What it does | Source | Licence |
|---|---|---|---|
| [judge-code](skills/judge-code/SKILL.md) | Very strict maintainability review: hunts for restructurings that delete complexity, files growing past 1,000 lines, and scattered special cases. Run it with `/judge-code`. | [cursor/plugins](https://github.com/cursor/plugins) (`thermo-nuclear-code-quality-review`) | none stated |
| [feynman-technique](skills/feynman-technique/SKILL.md) | Explain anything the way Feynman would: mechanism before name, one honest analogy, a ladder from beginner to specialist | [guicortei/feynman-technique](https://github.com/guicortei/feynman-technique) | MIT |
| [feynman-principles](skills/feynman-principles/SKILL.md) | Four tests for whether something is really understood: plain words, how it could be wrong, what breaks if a piece is removed, failure modes | [VittorioRossi/feynman-skills](https://github.com/VittorioRossi/feynman-skills) | none stated |

Changes from the sources:

- `offers`: built on the `offers` skill from [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills) (MIT, licence file kept). My former `offer-crafting` skill (Hormozi's *$100M Offers* and *$100M Money Models*, 2026 field research) is merged into its reference files. It mentions other marketingskills skills (such as `pricing`, `copywriting` and `launch`) that are not copied here.
- `judge-code`: renamed from `thermo-nuclear-code-quality-review`. Adds the four Feynman tests and writes findings in the `feynman-findings` shape; the ranking puts bugs first.

- `ui-ux-pro-max`: script paths point at `~/.claude/skills/ui-ux-pro-max/scripts/` instead of a plugin-only variable.
- `responsive-craft`: the preview server (`scripts/serve-static.js`) now listens on 127.0.0.1 only, sends no `Access-Control-Allow-Origin: *` header, refuses dotfiles such as `.env` and `.git`, and ignores the query string when finding the file (before this, the preview page always returned 404).

Nothing else was edited.

If you wrote one of these and want it removed or credited differently, open an issue.

## Other collections worth a look

Not copied here. Install them from their own repos so you get their updates.

| Collection | What's in it | Licence |
|---|---|---|
| [wondelai/skills](https://github.com/wondelai/skills) | About 50 skills built from well-known books (five are copied above): customer interviews (*The Mom Test*), jobs to be done, positioning (*Obviously Awesome*), startup metrics, retention, negotiation, clean code, system design. Its `refactoring-ui` has the same folder name as the one here, so installing both replaces one. | MIT |
| [mastepanoski/claude-skills](https://github.com/mastepanoski/claude-skills) | 14 audits: GDPR, WCAG, Nielsen heuristics, cognitive walkthrough, OWASP LLM Top 10, NIST AI RMF, ISO 42001. The GDPR audit reads your code, schemas and infrastructure files and cites the article for each finding. | MIT |
| [frhscopex/design-skill-os](https://github.com/frhscopex/design-skill-os) | One long design skill summarising ten graphic design books: typography, colour, logos, branding, layout. | MIT |

## Test that it works

Ask:

> I sell a $1,000 coaching program. 200 new clients a month, $700 ad cost per client, 5% buy my $5,000 upsell. Profit feels thin. What should I fix first?

A working install picks one number to fix, works out what it is worth per customer in dollars, and tells you what NOT to do yet. Without the skill you usually get a list of five ideas.

## Good to know

- Skills give Claude a method, not your facts. Give it your real numbers and your real customer reviews. The skills tell Claude to leave a placeholder rather than invent a result or a testimonial.
- The brand-voice skill uses a dog food brand called "Peek" as its worked example. It works for any brand.
- Each skill is one folder with a `SKILL.md` file. Open it to read exactly what Claude is told.
