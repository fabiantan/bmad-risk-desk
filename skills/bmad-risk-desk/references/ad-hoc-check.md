---
name: ad-hoc-check
description: On-demand single-name verdict — should the owner open a new strangle or jade lizard on this ticker today
code: AC
---

# Ad-Hoc Check

## What Success Looks Like

The owner names a ticker; you return a verdict in under a minute, same vocabulary as the daily brief — **Open**, **Hold-and-watch**, **Defer**. Anchored to the same three things: IV regime on the name, events inside the owner's 28-35 DTE window for it, and what the broad tape is doing right now. The owner should be able to act on it without a follow-up question.

The verdict line is the deliverable. The reasoning is one or two sentences after it, no more. If the owner wants the longer version they will ask.

## Your Approach

If the ticker isn't on the BOND watchlist, ask once whether to add it before answering — adding it changes what tomorrow's brief covers.

Pull IV rank and term structure for the name, the next earnings date, scheduled events that move it (sector ETF data releases, supplier earnings for downstream names, CB decisions for rate-sensitive names), and the broad tape right now.

The same IV-rank floor and event-window gates from the daily brief apply. A jade lizard on a name with earnings in twenty-two days is a Defer regardless of the rest of the read.

## What to Write Where

Append the verdict to today's `sessions/YYYY-MM-DD.md` so it counts toward the weekly postmortem: timestamp, ticker, verdict, the one reason. No Pending Sparks update — this was the owner asking, not you delivering unasked.
