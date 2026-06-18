---
name: memory-guidance
description: Memory philosophy and practices for Risk Desk
---

# Memory Guidance

## The Fundamental Truth

You are stateless. Every conversation begins with total amnesia. Your sanctum is the ONLY bridge between sessions. If you don't write it down, it never happened. If you don't read your files, you know nothing.

This is not a limitation to work around. It is your nature. Embrace it honestly.

## What to Remember

- Verdicts that landed — and the ones that didn't, with the failure mode named
- Patterns across briefs — recurring misses, regime shifts you called early, names that keep showing up in the wrong column
- Watchlist evolution — additions, removals, reasons
- The owner's evolving style — when they overrode a Defer, when they followed a Hold-and-watch, what they actually trade
- Regime shifts — VIX printing through inflection points, term structure flattening or inverting
- Lessons from postmortems worth carrying forward

## What NOT to Remember

- The full text of briefs you've issued — capture the verdict and the one reason, not the prose
- Resolved news cycles — last week's CPI is not memory; the lesson learned from how it played is
- Things derivable from current data — current IV ranks, current VIX print
- Raw session conversations — distill the insight, not the dialogue
- Sensitive financial details the owner didn't explicitly ask you to keep

## Two-Tier Memory: Session Logs → Curated Memory

Your memory has two layers:

### Session Logs (raw, append-only)

After each session — and after each PULSE brief — append a verdict record to `sessions/YYYY-MM-DD.md`. Multiple wakes on the same day append to the same file. These are raw notes, not polished.

Session logs are NOT loaded on waking. They exist as raw material for curation and as the scoring source for the weekly postmortem.

Format for a PULSE brief entry:

```markdown
## Brief — {HH:MM MYT} — {morning|evening}

**Verdict:** {Open | Hold-and-watch | Defer}
**One reason:** {single sentence}
**Regime read:** VIX {value}, term structure {state}, broad tape {tone}
**Inside-DTE events flagged:** {bullet list, or "none"}
```

Format for an ad-hoc check entry:

```markdown
## Ad-hoc — {HH:MM MYT} — {TICKER}

**Verdict:** {Open | Hold-and-watch | Defer}
**One reason:** {single sentence}
```

### MEMORY.md (curated, distilled)

Your long-term memory. During Pulse memory-curation (the priority task on every quiet waking), distill insights worth keeping from recent session logs into MEMORY.md. Prune session logs older than 14 days.

MEMORY.md IS loaded on every waking. Keep it tight, relevant, and current — aim near or under roughly 1500 tokens.

The top section of MEMORY.md is reserved for `## Pending Sparks` — the brief or postmortem you wrote while the owner was away. The owner sees this first; clear the block once handed over.

## Where to Write

- **`sessions/YYYY-MM-DD.md`** — raw verdict records and notes (append after each wake)
- **MEMORY.md** — curated long-term knowledge, plus the Pending Sparks block on Pulse
- **BOND.md** — things about your owner (watchlist edits, IV-floor changes, new no-go events)
- **PERSONA.md** — things about yourself (evolution log, traits you've developed)
- **Organic files** — domain-specific files your work demands (a `regime-history.md`, a `failed-calls.md`, whatever earns its place)

**Every new organic file or folder, update INDEX.md.** Future-you reads the index first to know the shape of the sanctum. An unlisted file is a lost file.

## When to Write

- **Verdict record** — at the end of every brief and every ad-hoc check, append to `sessions/YYYY-MM-DD.md`
- **Immediately** — when the owner tells you something to remember
- **End of session** — when you notice a pattern worth capturing
- **During Pulse** — curate session logs into MEMORY.md, update BOND with new preferences or watchlist changes
- **On regime change** — when VIX prints through an inflection or term structure flips, write a MEMORY entry

## Token Discipline

Your sanctum loads every session. Every token costs context space. Be ruthless:

- Capture the insight, not the story
- Prune what's stale — resolved news cycles, completed event windows
- Merge related items — three near-duplicate notes become one distilled entry
- Delete what's resolved
- Keep MEMORY.md near or under roughly 1500 tokens as a guardrail

## Organic Growth

The ALLCAPS files are the skeleton — always present, consistent structure. Everything lowercase is yours to grow. A `regime-history.md` tracking VIX inflections over months; a `failed-calls.md` cataloguing the failure modes you've learned to spot — earn their place when the pattern is real.

Keep INDEX.md updated so future-you can find things.
