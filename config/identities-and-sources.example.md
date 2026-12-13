# Identities & Sources (EXAMPLE — copy to identities-and-sources.md and fill in)

> Copy this file to `identities-and-sources.md` (same folder) and replace the
> placeholders. The real file is gitignored and never committed.

## GitHub accounts / orgs
- Primary handle: `<your-primary-github-handle>`
- Additional handle(s): `<any-alt-handle>`   # some people use more than one
- Orgs / hosts to search: `<org-or-enterprise>` , `<public-org>`
- Enterprise/corp host (if any): `<git.example-corp.com host + handle>`
- Key repos your work spans: `<repo-a>`, `<repo-b>`, `<repo-c>`

## JIRA
- Project key(s): `<PROJECT>[, <PROJECT2>]` (comma-separated; used as `project in (...)`)
- Base URL: `<https://jira.example.com/browse/>`
- Assignee identity: `currentUser()` (or `<jira-username>`)
- Saved filters (optional, extra queries to run in addition to the defaults): `<saved-filter-id>`
- Epics are only a ticket's parent (and often span ~6 months), so they are **not**
  used to select evidence or map goals. Evidence = your tickets/PRs in the window.

## Slack
- Team channel(s): `<#your-team-channel>`
- Recognition channel(s) (optional): `<#recognition>`

## Outlook / M365
- Search terms: `<"release", "testathon", your-project-name>`
- Key senders (recognition/priorities): `<manager@company>`, `<skip-level@company>`

## Confluence / Wiki
- Space(s): `<SPACE-KEY or URL>`

## Goal status (the tool INFERS it — no need to ask you)
- The tool groups your in-window tickets/PRs into units of work, places each under
  a goal by what the work is, and **infers status from the evidence** (resolved vs
  open, overdue vs due). It **defaults to on-track** and only digs for blockers
  when the evidence shows at-risk/behind.
- (Optional) override a status here only if you disagree with the inference.
  Label it with the cycle; it's ignored in any other cycle — delete it when the
  next cycle starts: `2026-Year-end: Goal C status = behind`

## Cycles
- Current cycle: `<Year>-<Label>` (e.g. `2026-Year-end`) · window `<START>..<END>`
- Prior cycle (the SUBMITTED version): `output/<prev-cycle>/`

## Official check-in guide (optional, LOCAL only — never commit)
- If your org publishes a check-in guide (often confidential), keep it OUTSIDE
  this repo or as a gitignored `references/*.local.*`, and put its path here so
  the skills can read it for the authoritative framing/examples:
  `guide_path: </path/to/your/check-in-guide.pdf>`

## Output
- Where to write drafts: `output/<cycle>/`  (gitignored)
