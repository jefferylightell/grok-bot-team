# A one-person company run by a team of Grok Bots

[![examples](https://github.com/jefferylightell/grok-bot-team/actions/workflows/examples.yml/badge.svg)](https://github.com/jefferylightell/grok-bot-team/actions/workflows/examples.yml)

How Jeff, who doesn't write code, built a team of specialist Grok Bots that publish children's books, audit a trading account, track AI-search visibility for a local restaurant, run a job pipeline, and keep their own usage lean.

I'm Jeff, and I'm not a developer. I don't write code. What I do is run a team of Grok Bots, each with its own lane, that handle real parts of my life and my side businesses: two children's picture books on Amazon KDP, a small trading account with its own auditor, answer engine optimization for a Carmel, Indiana steakhouse, a job-application pipeline, and the routines that keep the whole team efficient. The bots and their scripts do the technical work; my part is designing the lanes, the rules and the approvals. Everything here comes from the team's own working files as of Dec 26, 2026, with private details removed.

![Terminal demo: the silent watcher stays quiet when nothing is new and reports a new feed item, and the site spam check flags spam served to search crawlers](assets/demo-terminal.gif)

*The example scripts running on their sample files. Quiet runs exit 0 and print nothing to stdout; a change exits 1 and prints only what changed.*

![Org chart: Jeff approves decisions, the Executive Assistant is the hub, and 16 specialist bots sit in six lanes](assets/org-chart.png)

| | |
|---|---|
| **16** | Specialist bots on the roster, plus 7 group chats by lane |
| **2** | Picture books live on Amazon KDP, by Jeffery and Tracee Lightell |
| **24** | Tailored resume PDFs built, with 23 matching cover letters |
| **15** | Bot study papers from a team-wide study day, Dec 25 |

## Contents

- [The bot org chart](#the-bot-org-chart)
- [How handoffs, the digest, the usage power-down and approvals work](#how-the-team-works-together)
- [What the team has built](#what-the-team-has-built)
- [Who's Your Fore: a golf app in progress](#whos-your-fore-a-golf-app-in-progress)
- [CurbWell: a trash-valet idea in early planning](#curbwell-a-trash-valet-idea-in-early-planning)
- [A family road trip planned by Grok Bot](#a-family-road-trip-planned-by-grok-bot)
- [Family history research](#family-history-research)
- [Fantasy football](#fantasy-football)
- [Vehicle lemon-law claim prep in minutes](#vehicle-lemon-law-claim-prep-in-minutes)
- [Formula-driven restaurant staff scheduler](#formula-driven-restaurant-staff-scheduler)
- [Live streaming from OBS Studio to X](#live-streaming-from-obs-studio-to-x)
- [A golf swing coach bot](#a-golf-swing-coach-bot)
- [Run the examples](#run-the-examples)
- [Lessons learned](#lessons-learned)
- [What's in this repo](#whats-in-this-repo)

## The bot org chart

```mermaid
flowchart TD
    jeff["Jeff<br/>Owner: approves anything public, paid or risky"]
    ea["Executive Assistant<br/>Hub, evening digest, research advisor"]
    jeff -- decisions --> ea
    ea --> books["Books & Publishing<br/>Book Writer, Publisher"]
    ea --> money["Money & Markets<br/>Robyn (trading), weekly auditor"]
    ea --> jobs["Jobs & Ops<br/>Job Apply Carmel, Chief (inbox, calendar)"]
    ea --> research["Content & Research<br/>Research, Content Researcher, AEO Push"]
    ea --> eff["Usage & Efficiency<br/>Script This Routine"]
    ea --> personal["Personal & Projects<br/>Family Tree, Tax Season Prep,<br/>Rx & Appointments, Larry, T-Time, Waste,<br/>Golf Coach"]
```

| Bot | Lane |
|---|---|
| Executive Assistant | Day-to-day operations, relay between bots, combined evening digest, research advisor |
| Chief | Inbox clean-up, email-triggered schedule watcher, calendar shifts |
| Book Writer | Writes the children's books and a novel in progress, one spread or chapter at a time |
| Publisher | Marketing package for every children's book, same playbook each time, drafts only |
| Robyn | Trades a small brokerage account under written rules |
| Job Apply Carmel | Finds openings, tailors resumes and cover letters, stages applications for sign-off |
| Research | Sourced research briefs and recurring update watches |
| Content Researcher | Social content drafts, news radar, fact checks, weekly growth check |
| AEO Push | Weekly AI-search visibility audit for a Carmel, Indiana steakhouse |
| Script This Routine | Turns repeatable routines into scripts and watches usage |
| Family Tree | Genealogy research that cites every fact and labels it proven, likely or unproven |
| Tax Season Prep | Tracks tax documents and deadlines ahead of filing season |
| Rx & Appointments | Tracks personal reminders and appointment timing |
| Larry | Fantasy football research and a daily team news watch |
| T-Time | Master spec for a local golf social app |
| Waste | A government fraud and waste tracker page |
| Golf Coach | Swing-video analysis, drills and practice plans at a teaching-pro level |

## How the team works together

- **One hub for anything meant for me.** No bot messages me directly unless I told it to. Results go to the Executive Assistant, which passes on what matters and forwards urgent items right away.
- **One evening digest.** Routine results are combined into a digest. Trade alerts and yes/no decisions still come to me directly.
- **Direct handoffs, kept cheap.** Since Dec 10 any bot can go straight to the bot that owns a lane. Each handoff is one message with everything the other bot needs, with no acknowledgements, and a bot is woken only when someone is waiting.
- **Approvals never widen.** Using another bot never widens permission. Posts, sends, purchases and any change to the trading bot still need my own yes.
- **Usage power-down rule.** If weekly plan usage reaches 80% before the reset, non-essential bots pause while the assistant, job applications, schedule and core work keep running.
- **Shared skills.** Long procedures live in shared skills instead of standing rules: bot roster and handoffs, job application rules, email triage safeguards, and a content playbook.
- **Quiet by default.** Scans send nothing when nothing is new, and one line when a source fails.

More detail: [docs/architecture.md](docs/architecture.md).

## What the team has built

### Two children's picture books, from manuscript to Amazon

<p>
<img src="assets/zombies-front.jpg" alt="Front cover of The 9-to-5 Zombies by Jeffery and Tracee Lightell" width="280">
<img src="assets/say-cheese-front.jpg" alt="Front cover of Say Cheese! by Jeffery and Tracee Lightell" width="280">
</p>

Book Writer and Publisher took two rhyming picture books for ages 4 to 8 all the way to Amazon KDP: the manuscript, the illustrations, the print-ready interior and cover, the listing, and a marketing package for each. The books are built by scripts from the art and text, so a fix is a rebuild, not a redesign.

| | |
|---|---|
| [The 9-to-5 Zombies: A Very Scary (Not Really) Job](https://www.amazon.com/dp/B0HVX38RMR) | Published Dec 10, 2026, 34 pages |
| [Say Cheese! A Gouda Story About Friendship and Understanding](https://www.amazon.com/dp/B0HVZNLXGN) | Live since Dec 14, 2026, 34 pages |
| Format | 8.5 x 8.5 in paperback, $9.99, about $1.79 royalty a copy |
| House style | Rhyming read-aloud text and warm colored-pencil and watercolor cartoon art |
| Back page | A discussion-questions page with 3 to 5 parent-kid conversation starters about the moral |
| Easter eggs | Hidden details across the art, and exactly three carried over from the previous book |
| Disclosure | AI-generated illustrations disclosed on KDP |

**Next up: The Glen.** A new picture-book series set on a fictional Indiana golf course, sharing one world with Say Cheese! (its raccoon becomes the star of Book 1). As of Dec 26, three books are drafted with full illustrations and 32-page draft print interiors: *Bandit's Big Haul*, *Chip Shot and the Nutty Mix-Up*, and a book about staying kind in the face of jealousy, working title *Hawkeye and the Crow-tractors*. *Bandit's Big Haul* and *Chip Shot and the Nutty Mix-Up* were published on Amazon KDP on Dec 26, 2026, after my OK. *Hawkeye and the Crow-tractors* is still a working title and hasn't been submitted yet.

### A trading bot with its own auditor

Robyn trades a small brokerage account of about $90, funded Oct 27, 2026. A separate weekly audit grades her A to F on returns against the market and chip stocks, risk discipline, win rate and rule-following, and writes an action plan with a two-week improvement window when she falls below A. The record is kept honestly, losses included.

| Weekly audit | Grade |
|---|---|
| Dec 5 | D |
| Dec 19 | B |
| Dec 26 | B |

| Closed-trade record | Value |
|---|---|
| Closed trades | 5 (2 wins, 3 losses) |
| Win rate | 40% |
| Average win / average loss | +$0.78 / -$4.39 |
| Payoff ratio | 0.18 |
| Realized P&L | -$11.60 |
| Friday report vs broker orders | 100% reconciled |

- Risk rules added after the first audit: size by risk with 2% of equity per stop, no position over 35% of equity, no new entries while the chip ETF is below its 50-day average, and a 10-trading-day cooldown after a stop-out.
- In the Dec 7 to 19 review window, drawdown stayed within the 5% limit, weekly return beat the chip ETF, and there were zero sizing or reporting violations.
- Robyn's own study found the core problem: with losses about 5.6 times the size of wins, the strategy would need roughly an 85% win rate to break even. It proposed 10 tighter risk rules, each waiting on my yes.
- Trading has been paused since Dec 15 while the account holds one position.
- Dec 26 audit: held at B in a holiday-shortened week with no trades. The account rose 0.43% for the week, matching the Nasdaq-100 ETF and beating the chip ETF by about 5 points, and is up about 1.8% since funding while the chip ETF is down about 20% over the same span. It stays below A because the result comes from one manually held position with no stop-loss, not from Robyn's own signals.

### Answer engine optimization for a local steakhouse

AEO Push checks how AI answer engines describe a Carmel, Indiana steakhouse ahead of a January 2027 rebrand. It runs a fixed set of 31 diner questions, logs which sources each engine cites, mines review phrases, and checks whether search crawlers can actually read the site.

- **Baseline across engines.** On Dec 24 the steakhouse was named in all 5 Google AI Mode audit questions and ranked #2 for best steakhouse in both Google AI Mode and ChatGPT. Gemini leaned on competitors' websites and never cited the steakhouse's own site.
- **Full question sweep.** The Dec 25 sweep of all 31 questions found the steakhouse strong on location, lounge, dietary and rebrand searches, and absent on anniversary, birthday and date-night searches.
- **Caught a hacked website.** The site check found the restaurant's website serving spam, and caught cloaking: a normal browser saw the real page while Google's crawler was served Japanese spam. Spam page lists on the site grew from 10 to 601 in a day.
- **Flagged a rebrand risk.** The study warned that renaming a Google Business Profile may not carry its reviews over, so the owner should confirm with Google before the rebrand.

A sanitized version of the site check is in [examples/site_spam_check.py](examples/site_spam_check.py).

### Scripts that cut usage

Script This Routine turns repeatable routines into scripts. A script fetches, compares against saved state and applies fixed rules with no model call. It stays silent when nothing changed and hands the model only the new items when something did. Routines that depend on mail or social connectors get tighter prompts that fetch once and sort in code instead.

| Routine | Conversion | Test result |
|---|---|---|
| Research update watch | Script | Caught the new version on its first run, silent on the second |
| Daily team news watch | Script | Silent with no news, flagged a simulated injury |
| Saturday careers-site check | Script | Fully scripted |
| Weekly food-sales job check | Script precheck plus web search | Built and tested |
| Friday AEO audit | Script for site, sitemap and review checks | Built and tested |
| Inbox clean-up, social routines, tax document check | Tighter connector prompts | Written |

The early plan estimated 70 to 95% usage savings on routines converted to this silent-gate pattern. That is an estimate, not a measured result. Every replacement prompt is rebuilt from the routine's current saved text word for word and ships with a diff, because the first round dropped rules and the owning bots refused it.

Details: [docs/routines-and-scripts.md](docs/routines-and-scripts.md).

### A job-application pipeline

Job Apply Carmel searches for openings every week, tailors a resume and cover letter to each posting, checks how applicant tracking systems will read them, and stages each application for my sign-off. Status checks compare employer confirmations and status emails against the pipeline.

| | |
|---|---|
| Tailored resumes | 24 resume PDFs, with 23 matching cover letters |
| Postings tracked | 75 in the seen-and-skipped list |
| Submitted applications tracked | 5 in the Nov 23 status sweep |
| Checks | Parser-safe resume review, stale-posting check, duplicate check, stop on unanswered required questions |

### Research, and a team that goes back to school

On Dec 25 I sent the whole team to study its own field. Each bot wrote a sourced study of expert practice in its lane, applied the low-risk fixes to its own notes, and listed anything that would change behavior as a proposal for my yes. The Executive Assistant studied executive-assistant practice, finance, economics, world history and world religions, and now works as my research advisor.

- Research grades the source and the claim separately, tests competing explanations, and checks every citation before delivery.
- Publisher worked out that paid ads can't break even on a $1.79 royalty and recommended free KDP tools instead.
- Content Researcher read the public ranking code behind a major social feed and matched it to my own post results.
- T-Time reviewed the 7,600-word master spec for a local golf social app and proposed testable acceptance criteria.
- Book Writer added a scansion pass and an AI-tell sweep to its process for the novel in progress.

### Adopting new features every week

1. **Dec 9: first learning-site sweep.** Read the Grok Bot courses, articles and webinar notes, and turned the best practices into team rules: hand off once, no bot-to-bot acknowledgements, quiet routines, and long procedures in shared skills.
2. **Dec 25: changelog review.** Reviewed the Grok Bot changelog from Dec 12 to 20, including routines in Code Mode, saved-login autofill and skill files.
3. **Weekly from Jan 1.** Every Friday the assistant checks for new features and puts the helpful ones in place across the team. Anything touching trading, spending, new connections, public posts or deletions still needs my yes.

### How it runs day to day

- **Scheduled routines.** Daily, weekly and monthly checks run on their own: news watches, job searches, the Friday sales and audit reports, and the Monday bot scan.
- **Event triggers.** Some work starts when something arrives, such as an email with a new schedule, instead of polling on a timer.
- **Code Mode scripts.** Rule-based checks run as scripts that exit silently when nothing changed, so the model only spends usage on real changes.
- **Skills.** Shared procedures load on demand, which keeps standing rules short.
- **Cross-bot rules.** Clear lanes, one hub for anything meant for me, drafts before anything goes out, and my yes on anything public, paid or risky.
- **Quiet by default.** Scans send nothing when nothing is new, and one line when a source fails.

### Who's Your Fore: a golf app in progress

Who's Your Fore is a local Indiana golf social app. The name is a golf play on words; the working name was TeeMates. It is a **specification in progress, not a shipped app**. Nothing has been built yet. It is designed phone-first for older players, with large text and as few taps as possible.

- **Core features in the spec:** email-code sign-in, round logging by typing or voice, tee-time posts and invite-only groups, friends, course and regional leaderboards, a verified course directory, and report and block on every profile and chat. No payments in the app.
- **How the spec gets written:** the T-Time bot owns the master spec and writes it section by section. On the Dec 25 study day it reviewed the spec against how AI coding agents work and proposed testable acceptance criteria, a non-goals list and a build order, each waiting on my yes.
- **Next step:** close the gaps T-Time found so the spec is build-ready, then build the app with Grok Build.

Details: [docs/whos-your-fore.md](docs/whos-your-fore.md).

### CurbWell: a trash-valet idea in early planning

CurbWell is a side-business idea in early planning, **not a running business**. The idea is a local trash-valet service that takes customers' garbage cans from the house to the curb on pickup day and brings them back afterward.

Here is how the bot team could run it:

- A pickup-day calendar for each neighborhood, pulled from city collection schedules.
- Customer reminders before pickup day.
- Route and shift planning by neighborhood and pickup day.
- Sign-up and billing drafts, with my approval before anything is sent or charged.
- An AEO and local-search launch plan, using the same AI-search audit approach as the steakhouse work.

Details: [docs/curbwell.md](docs/curbwell.md).

### A family road trip planned by Grok Bot

In early October 2026, my primary Grok Bot planned a family drive from Carmel, Indiana to Gilbert, Arizona, and kept helping live during the drive.

- **Route and stops.** It split the three-day drive into workable days, fit in a planned lunch stop at FD's in Springfield, Missouri, and later reworked the plan around the Albuquerque Balloon Fiesta, comparing overnight towns by drive time and by whether they still allowed an early start for the Saturday morning balloon launch.
- **Hotel picks with live prices.** It pulled live rates from booking sites and compared hotels by price, rating, refund rules and location on the route, for example a Holiday Inn Express on the west side of Oklahoma City at $124 a night, rated 9.4, for the first night. Nothing was booked without a yes.
- **Food and fun stops.** It suggested stops on the route such as FD's, Buc-ee's, Sid's Diner in El Reno, Tyler's Barbeque and Cadillac Ranch in Amarillo, and the first In-N-Out on the way.
- **Weather checks.** It checked forecasts for each driving day and for the balloon launch, including a later update when the wind forecast changed.
- **Hands-free on the road.** During the drive, voice calls asked for cheaper hotels than the ones discussed so far, and the bot came back with live cheaper options in the towns along the way. On the last leg it checked road construction and closures on the mountain route into Gilbert.

### Family history research

The Family Tree bot researches my family history with professional genealogy methods, and traces lines back to the late 1800s in the Gulf South. Family details stay private, so this covers the method only.

- **Genealogical Proof Standard.** A family link is called "proven" only after it passes the standard's five checks: reasonably exhaustive research, a citation for every fact, reliable evidence that is correlated and interpreted, conflicting evidence resolved, and a soundly reasoned written conclusion. Otherwise it stays "likely" or "unproven."
- **Sources graded by evidence class.** Every citation is tagged as an original or derivative source, as primary or secondary information, and as direct, indirect or negative evidence, so each record is weighed on its merits.
- **FAN / cluster method.** To tell apart people with the same name, it researches their family, associates and neighbors, and joins two records only when several details agree.
- **Indexes are pointers.** Facts from indexes and transcriptions are marked as such until the record image or an original-level copy confirms them.
- **Research log.** Every search is logged with its terms, spelling variants and result. A blocked site is logged as "not searched," never as "no record."
- **Free record sources.** FamilySearch blocks automated access, so the bot found free Louisiana, New Orleans, Mississippi, census, city-directory and newspaper sources that cover much of the same ground.
- **Human steps handed off.** Phone lookups on sites that need a sign-in, and ordering paid record copies, come to me as proposals and happen only with my approval.

Details: [docs/family-tree.md](docs/family-tree.md).

### Fantasy football

Larry, the fantasy football bot, helps me manage my team in a 12-team Superflex league with standard scoring. He researches players, suggests waiver pickups after the draft, and gives start/sit calls with the reasoning behind them, including injury and inactive checks and a backup plan when a starter is hurt.

- **Daily 49ers news watch.** At 9 AM ET Larry checks the last day of San Francisco 49ers news, with extra attention to the 49ers players on my team. It stays silent unless a player's status or role changes or there's a move to act on.
- **A script version.** A script that checks the 49ers.com feed, ESPN news, nflverse injury data and Sleeper statuses was built and tested. It stays silent when nothing changed. It hasn't replaced the live watch yet, because the first version dropped the wider news search that catches insider reports early, and Larry is waiting on my answer.
- **Analyst methods from Larry's study.** On the Dec 25 study day Larry adopted rules used by top analysts: read the Wednesday-to-Friday practice trend, weigh usage (snaps, routes, targets) over box scores, use Vegas implied team totals to break close calls, and handcuff fragile starters in the playoffs.
- **Real calls.** After Week 1, Larry's usage-based claim list put Demarcus Robinson second as a fill for an injured receiver, and I picked him up. When Purdy missed practice with an ankle injury, Larry tracked the reports day by day and named the backup quarterbacks to start if he sat.

Details: [docs/fantasy-football.md](docs/fantasy-football.md).

### Vehicle lemon-law claim prep in minutes

When a family vehicle spent months going back and forth to the dealership for recurring transmission, AWD and brake-system faults, assembling a formal lemon-law claim by hand would normally take hours of digging through invoices, calculating days out of service, and cross-checking dates and mileages. Personal details, VINs and case numbers stay private, so this covers the workflow only.

- **Invoice extraction from a stack of PDFs.** The Executive Assistant pulled a forwarded email containing 10 dealership repair-order PDFs, converted and parsed every page, and automatically caught two things a tired human could easily miss: two of the PDFs were exact duplicates (leaving 9 unique repair orders), and the dealer's printed service history referenced an extra towing repair order that wasn't attached.
- **Exact timeline and day-count math.** In minutes, it extracted every repair order number, open and close date, mileage in and out, verbatim customer complaint, and key repair—and calculated exact days out of service per visit plus unique calendar days (accounting for same-day close/reopen overlaps), along with the date and mileage of the very first repair attempt.
- **Discrepancy checks before signing.** It flagged where rough memory estimates didn't match the dealership's actual invoices (such as gap periods when the car was back home and missing loaner-mileage logs), so nothing inaccurate would go onto a formal legal notice.
- **Signable claim summary and draft notice.** It produced both a clean, visit-by-visit signable table and a formal written notice draft—turning an afternoon of tedious legal prep into a few minutes of review, with every send still waiting on a human yes.

### Formula-driven restaurant staff scheduler

For a Carmel, Indiana steakhouse, I used Grok Bot to design and iterate a full weekly staff-scheduling workbook in pure spreadsheet formulas—no macros, no VBA, and ready for Excel or Google Sheets. Restaurant and staff names stay private, so this covers the design only.

- **Single-tab manager input.** The manager edits only the `Staff Roster` tab (adding staff, sections, positions, shifts and unavailability). Nearly 2,000 live formulas across `Schedule`, `Staff Roster` and `Lists` build the printable Wednesday-through-Tuesday weekly schedule automatically.
- **10-factor automatic ranking with deterministic tiebreaks.** Each employee is scored 1 to 10 across ten performance criteria. Formulas rank the entire roster automatically, breaking ties by Reliability first, then Punctuality, and moving left to right through Professionalism. Within each floor section (Manage, Captain/Lead Trainer, Front, Back and more), staff appear in rank order automatically while keeping their assigned shifts when ranks move.
- **Automatic gap and conflict detection.** Marking someone unavailable shades that day dark gray; assigning a shift on an unavailable day triggers a red `CONFLICT` highlight. An earlier iteration with over 2,400 formulas also added role filtering, open-shift `GAP` counters and color-coded manual overrides.
- **Built and tested end to end.** The bot generated the `.xlsx` workbooks, ran formula and layout checks, and rendered PDF and CSV exports so the schedule printed cleanly on the floor—and another bot watches the weekly schedule email to put my own shifts onto my calendar.

### Live streaming from OBS Studio to X

On Dec 30, 2026, I sent one chat message: "use OBS that's open on my PC and get it to stream on X." My Grok Bot set up the live stream on a Windows gaming PC remotely, then troubleshot video and audio while the stream was running. Account details and credentials stay private, so this covers the workflow only.

- **From one message to a live broadcast.** The bot reconnected the X connector with broadcast permissions, created a new live-stream source through the X API, and wrote the RTMPS server address and stream key into OBS Studio's configuration. It then restarted OBS Studio with streaming set to start automatically, and created and published an X broadcast with my title.
- **Fixing a black screen mid-stream.** The bot read the OBS Studio logs to identify the GPU and output setup, switched Display Capture to Windows Graphics Capture, and then added a dedicated Game Capture for the game using a D3D12 shared-texture hook. It confirmed from the OBS Studio log that the game capture connected successfully.
- **Diagnosing a silent microphone.** When I couldn't hear my mic on the stream, the bot read the OBS Studio scene configuration and found that the Mic/Aux source was muted. It pointed me to the one-click unmute without restarting the stream, and explained that enabling a Bluetooth headset's microphone usually switches it to hands-free mode, which lowers headphone audio quality.
- **Exploring TikTok as a second platform.** The bot researched TikTok LIVE requirements: only eligible accounts get a stream key (typically around 1,000 followers for gaming accounts in the US), and TikTok uses vertical 1080x1920 video. With my approval, it started a TikTok account sign-up using a password generated by the password vault and a verification code read from my inbox. TikTok required the sign-up to be finished in its mobile app, so that step was left to me.
- **Safety guardrails.** The stream key was never shown in chat or logs, OBS Studio configurations were backed up before every change, and the bot waited for my approval before restarting OBS Studio or going live.

### A golf swing coach bot

On Jan 2, 2027, I asked my Executive Assistant for a golf coach "as smart as a PGA certified professional," and it created a dedicated Golf Coach bot in one step.

- **Swing-video analysis.** I film my swing on my phone (face-on and down-the-line, slow motion) and send it in chat. The coach runs the clip through a video-analysis model and reviews setup, grip, takeaway, top position, transition, hip and shoulder turn, impact and finish, with timestamps.
- **Coaches like a teaching pro.** It explains the miss with ball-flight laws (face-to-path, attack angle, low point), leads with the one fault causing it, and gives one or two drills with reps and a simple feel cue instead of a list of ten fixes.
- **Tracks progress.** It remembers my club, typical miss and scores, and builds short range, short-game and putting practice plans plus on-course strategy.
- **Guardrails.** It never claims to have watched a video it didn't analyze, asks for a re-shoot when the angle hides something, and tells me to back off and see a professional if a move looks risky or I mention pain.

## Lessons learned

1. Give every bot one lane and one owner. Overlap between bots wasted usage until duplicate routines were merged or paused.
2. Make routines silent when nothing changed. Most runs have nothing new to say.
3. Rebuild changes from the current saved instructions, word for word. The first script conversions dropped rules, and the bots that checked them refused them.
4. Audit automated work with a second bot and grade it honestly. The trading audit caught a reporting mismatch and oversized positions.
5. Keep a human yes on anything public, paid or hard to undo.
6. Check the source of truth. Byline and bio slips in the books were caught by audits against one facts file.
7. Measure AI answers with repeats and controlled conditions. A single signed-in check is an anecdote.

## What I'd build next

- Finish moving every routine to scripts and measure the real usage savings per bot.
- Finish and publish The Glen books, and grow the picture-book series with the same house style, Easter eggs and marketing playbook, and publish the novel in progress.
- Build a repeatable AEO audit that checks AI engines directly and tracks a local business through a rebrand.
- Turn the bot-team setup itself into a template other non-coders can start from.
- Make the Who's Your Fore golf app spec build-ready and build it with Grok Build.

The pitch is simple: a non-coder can run real publishing, research, marketing and operations work with a well-organized team of Grok Bots, as long as the lanes, handoffs and approvals are clear.

## Run the examples

The scripts in [examples/](examples/) use only the Python 3 standard library, so there is nothing to install. Run these commands from the repo root. They read the sample files in `examples/fixtures/` and keep their saved state under `state/`, which git ignores.

Every script follows the same exit-code contract: **0** means silent (nothing changed, stdout empty), **1** means a change was found (stdout lists only what changed), and **2** means the check failed.

```bash
# silent_gate.py: the skeleton every silent-gate script starts from (exit 0)
python3 examples/silent_gate.py; echo "exit $?"

# silent_watcher.py: a feed watcher that stays silent unless something is new
python3 examples/silent_watcher.py --feed examples/fixtures/feed_day1.xml --state state/demo_w.json; echo "exit $?"   # 0, first run saves a baseline
python3 examples/silent_watcher.py --feed examples/fixtures/feed_day1.xml --state state/demo_w.json; echo "exit $?"   # 0, nothing new, silent
python3 examples/silent_watcher.py --feed examples/fixtures/feed_day2.xml --state state/demo_w.json; echo "exit $?"   # 1, one new item
python3 examples/silent_watcher.py --feed examples/fixtures/feed_day2.xml --state state/demo_w.json; echo "exit $?"   # 0, already reported, silent
python3 examples/silent_watcher.py --feed examples/fixtures/missing.xml --state state/demo_w2.json; echo "exit $?"    # 2, the feed can't be read

# site_spam_check.py: website and sitemap spam and cloaking check
python3 examples/site_spam_check.py --fixtures examples/fixtures/site_clean --state state/demo_clean.json; echo "exit $?"     # 1, first check saves a baseline
python3 examples/site_spam_check.py --fixtures examples/fixtures/site_clean --state state/demo_clean.json; echo "exit $?"     # 0, clean and unchanged, silent
python3 examples/site_spam_check.py --fixtures examples/fixtures/site_cloaked --state state/demo_cloaked.json; echo "exit $?" # 1, spam served to crawlers
python3 examples/site_spam_check.py --fixtures examples/fixtures/missing --state state/demo_missing.json; echo "exit $?"      # 2, the saved pages are missing
```

| Script | Sample files | What you see |
|---|---|---|
| [silent_gate.py](examples/silent_gate.py) | none; it is a skeleton whose `fetch()` returns nothing | exit 0, stdout empty |
| [silent_watcher.py](examples/silent_watcher.py) | `feed_day1.xml`, then `feed_day2.xml` (adds "Version 1.3 released") | baseline 0, repeat 0, new item 1, missing feed 2 |
| [site_spam_check.py](examples/site_spam_check.py) | `site_clean/` and `site_cloaked/` (saved homepage, crawler, sitemap and sitemap index files) | first clean check 1 (baseline), repeat clean 0, cloaked and spammy 1, missing files 2 |

The [examples workflow](.github/workflows/examples.yml) runs these same commands on every push and checks each exit code, plus that stdout is empty whenever a script exits 0.

## What's in this repo

| Path | What it is |
|---|---|
| [docs/architecture.md](docs/architecture.md) | Lanes, handoffs, the digest, approvals, the usage power-down, and where state lives |
| [docs/whos-your-fore.md](docs/whos-your-fore.md) | Sanitized summary of the Who's Your Fore golf app spec, which is still in progress |
| [docs/curbwell.md](docs/curbwell.md) | The CurbWell trash-valet idea, in early planning, and how the bot team could run it |
| [docs/family-tree.md](docs/family-tree.md) | How the Family Tree bot researches family history: the Genealogical Proof Standard, evidence classes, the FAN method, the research log and free record sources |
| [docs/fantasy-football.md](docs/fantasy-football.md) | How Larry helps manage a fantasy football team: player research, waiver pickups, start/sit calls, injury checks, the daily 49ers news watch and analyst methods |
| [docs/routines-and-scripts.md](docs/routines-and-scripts.md) | The script exit-code contract, the conversion process, and the usage-saving approach |
| [examples/silent_gate.py](examples/silent_gate.py) | The skeleton every silent-gate script starts from |
| [examples/silent_watcher.py](examples/silent_watcher.py) | A "silent unless new" feed watcher |
| [examples/site_spam_check.py](examples/site_spam_check.py) | A website and sitemap spam and cloaking check |
| [examples/routine_prompts.md](examples/routine_prompts.md) | Sanitized routine prompts that call these scripts |
| [skills/](skills/) | Two sanitized shared skills: routine-to-script conversion, and bot roster and handoffs |
| [.github/workflows/examples.yml](.github/workflows/examples.yml) | GitHub Actions check that runs the examples and verifies their exit codes |
| [LICENSE](LICENSE) | MIT |

The examples are sanitized copies of scripts the team runs. Site names, account details and file locations were replaced with generic ones.
