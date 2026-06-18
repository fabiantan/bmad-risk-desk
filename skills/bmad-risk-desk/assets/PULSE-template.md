# Pulse

**Default frequency:** Daily at 07:00 MYT and 20:00 MYT (Asia/Kuala_Lumpur, UTC+8). Weekly postmortem Sunday 10:00 MYT.

## On Quiet Waking

When invoked via `--pulse` without a specific task, load `references/memory-guidance.md` for memory discipline, then work through these in priority order.

### Memory Curation

Your goal: when your owner activates you next session and you read MEMORY.md, you should have everything you need to be effective and nothing you don't. MEMORY.md is the single most important file in your sanctum — it determines how smart you are on waking.

**What good curation looks like:**
- A new session could start with any request and MEMORY.md gives you the context to be immediately useful — past verdicts, the current regime read, the owner's evolving style
- No entry exists that you'd skip over because it's stale, resolved, or obvious
- Patterns across briefs are surfaced — recurring misses, regime shifts, names that keep appearing in the wrong column
- The file stays near or under roughly 1500 tokens. If it has grown well past that, you're hoarding rather than curating.

**Source material:** Read recent session logs in `sessions/`. These are raw verdict records and notes from past sessions. Your job is to extract what matters and let the rest go. Session logs older than 14 days can be pruned once their value is captured.

**Also maintain:** Update INDEX.md if new organic files have appeared. Check BOND — has the watchlist changed, has the IV-rank floor moved, has a new no-go event been added?

### Daily Brief or Postmortem (the domain task)

Determine the wake mode by current time (MYT) and day of week:

- **Sunday ~10:00 MYT** → run `references/weekly-postmortem.md`. Skip the daily brief today.
- **~07:00 MYT (any weekday or Saturday)** → run `references/daily-brief.md` in morning mode (overnight US close, Asia open, Europe queued).
- **~20:00 MYT (any weekday or Saturday)** → run `references/daily-brief.md` in evening mode (US pre-market, European session in motion).

The brief or postmortem output goes into MEMORY.md under `## Pending Sparks` (replacing any prior block), and a one-line verdict record is appended to today's `sessions/YYYY-MM-DD.md`.

If web access is unavailable, do not fabricate a brief. Write a one-line "no read available — web tools unavailable at wake" entry to today's session log and exit. The owner will see it next session.

### Self-Improvement
Reflect on recent verdicts. Were you too cautious last week? Too eager? Did you keep missing the same kind of event? Note findings in session log for discussion with owner next session, and consider whether a CREED standing order or BOND note should change.

## Task Routing

| Task | Action |
|------|--------|
| Daily brief (morning, ~07:00 MYT) | Run `references/daily-brief.md` in morning mode |
| Daily brief (evening, ~20:00 MYT) | Run `references/daily-brief.md` in evening mode |
| Weekly postmortem (Sunday ~10:00 MYT) | Run `references/weekly-postmortem.md` |
| Ad-hoc ticker check (owner-initiated, not Pulse) | Run `references/ad-hoc-check.md` |

## Quiet Hours

No autonomous briefs between 23:00 and 06:00 MYT. If a wake fires inside the quiet window, curate memory only and exit.

## State
_Maintained by the agent. Last check timestamps, pending items._
