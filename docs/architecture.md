# Architecture

How a team of 16 Grok Bots is organized, how work moves between them, and where the human stays in control.

## Design principles

1. **One lane per bot.** Each bot owns a clearly named area. When two bots did the same job, the duplicate was merged or paused, because overlap wasted usage.
2. **One hub for the owner.** Anything meant for Jeff goes through the Executive Assistant, unless Jeff told a specific bot to message him directly.
3. **Drafts before anything goes out.** Bots prepare drafts: book files, marketing packages, job applications, posts. Nothing is published, sent or submitted without Jeff's yes.
4. **Approvals never widen.** A bot asking another bot for help never gains permission the first bot didn't have.
5. **Quiet by default.** A routine that finds nothing new says nothing.

## Lanes

| Group | Bots | What they own |
|---|---|---|
| Hub | Executive Assistant | Day-to-day operations, relay, evening digest, research advisor |
| Books & Publishing | Book Writer, Publisher | Manuscripts, print-ready interiors and covers, listings, marketing packages |
| Money & Markets | Robyn, weekly auditor | A small brokerage account under written rules, and an independent weekly grade |
| Jobs & Ops | Job Apply Carmel, Chief | Job search and staged applications; inbox clean-up, schedule watcher, calendar |
| Content & Research | Research, Content Researcher, AEO Push | Sourced briefs, social content drafts, AI-search visibility audits |
| Usage & Efficiency | Script This Routine | Converting routines to scripts, usage watching |
| Personal & Projects | Family Tree, Tax Season Prep, Rx & Appointments, Larry, T-Time, Waste | Genealogy, tax document tracking, personal reminders, fantasy football, an app spec, a public-data tracker |

Seven group chats seat the bots by lane, with the Executive Assistant in each.

## Handoffs

```mermaid
sequenceDiagram
    participant A as Bot A (needs help)
    participant B as Bot B (owns the lane)
    participant EA as Executive Assistant
    participant J as Jeff
    A->>B: One message with everything B needs
    Note over A,B: No acknowledgement or thanks replies
    B->>EA: Result (non-urgent unless someone is waiting)
    EA->>J: Evening digest, or right away if urgent or a yes/no decision
    Note over B,J: Posts, sends, purchases and trading changes wait for Jeff's yes
```

Rules:

1. Hand off once, straight to the owning bot, with everything it needs in one message. No double hops.
2. Don't send acknowledgements, thanks or "got it" messages between bots. Reply only when asked something or asked to act.
3. Use non-waking messages for FYIs. Wake a bot only when someone is waiting.
4. Routine results go to the Executive Assistant for the evening digest. Only trade alerts and yes/no decisions go straight to Jeff, through the Executive Assistant.

## The evening digest

Routine bots report to the Executive Assistant, which combines their results into one evening digest for Jeff. That keeps Jeff from getting a stream of small updates. Items that need a decision, and trade alerts, are pulled out and sent promptly instead of waiting for the digest.

## Approvals

Jeff's yes is required before:

- anything is posted publicly or sent to another person
- anything is bought, or a paid plan is changed
- a new account or connector is connected
- the trading bot is changed or replaced
- a bot or routine is deleted

Everything else is prepared as a draft or a proposal.

## Usage power-down

If weekly plan usage reaches 80% before the weekly reset, non-essential bots pause. The Executive Assistant, the job-application bot, the schedule bot and other core work keep running, so applications, the shift schedule and core work continue through the reset.

The team also cuts usage at the source: silent scripts for rule-based checks, tighter prompts for connector-based routines, and shared skills that load on demand. See [routines-and-scripts.md](routines-and-scripts.md).

## Shared files and state

- **Static rules** (lanes, handoff rules, playbooks) live in shared skills, which load only when needed.
- **Dynamic state** (seen-lists, ledgers, baselines, logs, datasets) stays in files on the shared computer, so scripts can compare each run with the last one.
- **One source of truth per fact.** For example, the books' byline and house style are checked against one series facts file before any marketing package is handed off.

A Dec 25 audit of the shared folder found 38 files: 6 were static reference rules worth moving into skills, and 32 were dynamic state, logs or datasets that should stay on disk.

## Auditing automated work

The trading bot is graded weekly by a separate audit on returns against the market and chip stocks, risk discipline, win rate and rule-following. A grade below A comes with an action plan and a two-week improvement window. The audit reconciles the bot's Friday report against the broker's filled orders; the latest check matched 100%.
