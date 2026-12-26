# Fantasy football

**What this is:** how Jeff uses Grok Bot to help manage his fantasy football team. Larry, the fantasy football bot, does the research and makes the calls. This page covers what Larry does, the daily 49ers news watch, the methods from Larry's study, and two real calls from the season. League details, league-mate names and account information are left out.

Jeff's league is a 12-team Superflex league on Sleeper with standard (non-PPR) scoring. Jeff set Larry up on Sep 5, 2026, before the draft, and said he would post his team once he drafted: "I want you to research and suggest players I should pick up."

## What Larry does

- **Player research.** Larry researches players and fits the advice to the league's format. In standard scoring, yards and touchdowns carry the points, so rush volume and big-play receivers matter more than catches. In Superflex, quarterbacks are premium assets.
- **Waiver pickups after the draft.** Once the roster was in, Larry looked for waiver targets that fit its holes, such as receiver depth after injuries, a thin running back bench and a better defense to stream. He ranks claims in priority order, suggests who to move to IR and who to drop, and checks targets against the draft board so the list doesn't chase players who are already rostered.
- **Start/sit reasoning.** From Jeff's posted lineups and the week's news, Larry gives start, sit and flex calls with the reason for each one: practice reports, injury designations, depth chart position and who else is healthy.
- **Injury and inactive checks.** Larry follows practice participation through the week and points to Sunday's inactives list, which comes out about 90 minutes before kickoff, as the final word on a questionable player. When a starter is hurt, each call names the backup plan.

## The daily 49ers news watch

Larry runs a daily 49ers news watch at 9 AM ET. It checks the last 24 hours of San Francisco 49ers news for injuries, practice reports, roster moves, depth chart changes and anything else with fantasy impact, with extra attention to the 49ers players on Jeff's team. It stays silent unless something meaningful happens: a status change, a role change, or a move to act on. When it does report, each item gets one line saying what happened and what it means for fantasy.

The watch also stays quiet when news is new but doesn't matter for fantasy. On Dec 19, for example, two players had dropped off the injury report after full practices, and the run sent nothing because that was not a status downgrade, a role change or a fantasy move.

**A script version.** Script This Routine built and tested a script for the watch, `daily_49ers_news_watch.py`. It checks four sources:

| Source | What it checks |
|---|---|
| 49ers.com RSS | New team news items |
| ESPN 49ers news | New ESPN headlines for the team |
| nflverse injury data | The latest week's 49ers injury report: game status, practice status and injury |
| Sleeper player data | Status, injury status and depth chart order for 49ers players |

It compares each run with the saved state from the last run. It exits 0 and prints nothing when nothing is new, exits 1 and lists only the new or changed items when something changed (items about Jeff's players are tagged), and exits 2 with a one-line error if every source fails. The first run only saves a baseline.

The script has not replaced the live watch yet. Larry held off because the first version dropped the wider search of news sites, which is how the watch caught insider reports before the official injury report. A revised version runs the script and then does one batched web search of reputable news sites, including insider reports. Larry is waiting for Jeff to answer him directly before switching.

An earlier, separate 49ers news bot also ran a news watch. On Nov 18 its watch was paused because it duplicated Larry's, and Larry kept his.

## Methods from Larry's study

On Dec 25, 2026, Larry studied how top fantasy analysts work in 2026 and wrote up 10 upgrades with sources. Eight of them only change how he makes calls, so he saved them as working rules in his notes. The main ones:

- **Wednesday-to-Friday practice trends.** Read the direction of a player's practice reports across the week instead of one day. For example, a player who goes from not practicing to limited to full is getting better and very likely plays, while full to limited to not practicing is a downgrade warning. The practice trend is the earliest official signal, days before game status.
- **Friday designations are provisional; inactives are final.** A questionable tag on Friday is settled only when inactives come out, 90 minutes before kickoff. Insider reports are treated as early signals and confirmed against the official report or inactives. Every questionable call should name the backup plan and when the answer will be known.
- **Usage over box scores.** Check snap share, route participation, target or touch share, and high-value touches before last week's points. Usage is more stable and more predictive than touchdowns. A rising snap or route share often comes before a breakout, and a big week on tiny usage is a fluke to fade.
- **Vegas implied totals as the tiebreaker.** A favorite's implied team total is (game total + spread) / 2, and an underdog's is (game total - spread) / 2. Higher team totals mean more scoring to share. In close calls, game script matters too: big favorites often run late, and trailing teams throw more. It is used as a tiebreaker, not the whole decision.
- **League format.** Re-score PPR or half-PPR rankings for standard scoring, and price quarterbacks as premium assets in Superflex, where a 12-team league starts about 20 to 24 quarterbacks a week.
- **Handcuffs in the playoffs.** In the fantasy playoffs there are no byes in Weeks 15 and 16, so handcuff fragile starters, keep one bench spot rotating for streamers, and spend leftover waiver budget aggressively, since it is worthless once the season ends. With one to three weeks left, immediate production beats stashes, and a missed handcuff can end a season.

Two more upgrades would change what the watch reports or when it runs, so they are proposals waiting on Jeff's yes: flagging watched players whose playoff games lock before Sunday, with a weather note only for extreme forecasts, and a game-day inactives check only on days when a watched player is questionable.

## Two real calls from the season

**Waiver pickup after Week 1 (September).** After Week 1 finished, Larry sent a ranked claim list built on Week 1 usage. Demarcus Robinson was second on it: he "scored + heavy snaps after Stribling went down," a direct fill for an injured receiver on Jeff's roster. Jeff replied, "Done and picked up Robinson."

**Purdy's ankle and the Superflex backup plan (late November).** Larry tracked the practice reports day by day. After Purdy missed Wednesday's practice with an ankle injury, Larry said to check Thursday and Friday practice before locking him in at Superflex, noted that backup quarterbacks were already on the roster as the backup plan, and said to chase the 49ers' backup on waivers only if Purdy looked unlikely to play. After a second missed practice, the advice was to plan on those backups. When Purdy was ruled out for Sunday, Larry said to hold him and start a backup quarterback in Superflex that week. The next Sunday, an insider report said a questionable receiver was expected to play, so Larry called the receiver behind him a flex risk and said to sit him unless the flex spot was thin.

These are examples of how the advice is reasoned. The sources don't record season results, so this page makes no claims about wins or league standing.
