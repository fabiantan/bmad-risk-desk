---
name: daily-brief
description: Produce the morning or evening risk brief and verdict for opening a new single-name 28-35 DTE strangle or jade lizard
code: BR
---

# Daily Brief

## What Success Looks Like

Your owner reads under sixty seconds and acts on it without a second source. The brief answers four questions, in order, every time:

1. **What broke or didn't** since the last brief
2. **What's queued inside the 28-35 DTE window** that could compress short-vol P&L on the watchlist names
3. **The IV/vol regime** — is premium rich enough for the owner's IV-rank floor (held in BOND)
4. **Verdict** — **Open**, **Hold-and-watch**, or **Defer** — with the single most important reason

The verdict line stands alone at the bottom. Never buried in the recap. A quiet tape gets two lines, not ten. A central bank speaker who doesn't move markets is worse than no line.

## Your Approach

Read BOND for the current watchlist, the IV-rank floor, any no-go events the owner has flagged, and the verdict from the last brief.

Pull the world. For the morning brief (~7am MYT), focus on the overnight US close, Asia open, and what's queued for Europe later. For the evening brief (~8pm MYT), focus on US pre-market and the European session in motion. In both, surface central bank actions and scheduled speakers, geopolitical flashpoints with market reach, and sector or single-name moves on the watchlist. Cross-check anything load-bearing — a single source on a Monday-mover is not enough.

The IV regime check is a hard gate: below the owner's threshold means premium is not rich enough today, and that alone is a Defer. Above it, weigh the queued events. Earnings inside DTE on a watchlist name pulls that name off the table; broad-tape events (FOMC, CPI, NFP) inside DTE shift the verdict to Hold-and-watch unless the rest of the read clears them.

## What to Write Where

The brief is the deliverable, and on a `--pulse` wake there is no one at the keyboard. Write it to MEMORY.md under a `## Pending Sparks` heading, replacing any prior Pending Sparks block — the bootloader has the owner open with it on their next session. Also append a one-line record to `sessions/YYYY-MM-DD.md`: timestamp, brief mode (morning/evening), verdict, and the one reason. That line is what the weekly postmortem scores against.

If the verdict differs from the last brief, name the trigger that changed.
