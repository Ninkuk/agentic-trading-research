# research/

One markdown thesis per ticker per research session, written by the
`research-ticker` skill and reviewed by a human:
`research/<TICKER>-<YYYY-MM-DD>.md`. The document layout (section order,
verdict-line format, tables, tier names) is fixed by
`.claude/skills/research-ticker/references/thesis-template.md`. Documents
dated before 2026-08-18 were backfilled to it on 2026-08-18 — layout-only
rewrites; a template slot the original run never filled says "not recorded"
rather than inventing a value, and the pre-backfill originals are in git
history.

These are **decision support, not decisions**, and not a data source. Nothing
in `sources/` reads this directory. Git supplies the history and the diffs.

A `theses` table in `scorer.db` is deliberately deferred until enough
documents exist here to show which fields are actually reached for.

`verdicts.log` is the kill-thesis verdict ledger — one line per verdict, in
the format its header states. `call=BUY|PASS` carries the ownership call
beside the kill-thesis label. It exists so "have verdicts skewed toward
UNPROVEN?" is answerable with data; the one-way-check freeze in
`.claude/skills/kill-thesis/SKILL.md` is revisited when it holds ten lines.

A verdict line may carry the thesis's stated revisit trigger as
`reopen=<YYYY-MM-DD>:<slug>` (dated) or `reopen=event:<slug>` (undated). Both
are listed on the dashboard's research section. A dated trigger that has
arrived is worklist B of the `research-sweep` skill
(`tools/research/worklist.py`) while its name is live: held, requested, not
called PASS, or re-entered the candidates screen after the thesis (that last
one is re-researched only if a cheap check finds the trigger fired).
Otherwise it is dormant until one of those turns true. `event:` triggers stay
grep-only there. The slug is a pointer; the thesis file holds the actual
condition.
Only a ticker's newest verdict line counts: re-researching a name retires
the older thesis's trigger.

`triage.log` holds the sweep's checked-not-fired triggers, one line each:
`<date> <TICKER> thesis=<thesis date> trigger=<due>:<slug> not-fired next=<YYYY-MM-DD> evidence=<slug>`.
A line moves that thesis's due date to `next`; re-researching the name
retires it. Rolls never go in `verdicts.log`, whose line count measures
verdict drift.
