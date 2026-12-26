# Example routine prompts

Sanitized versions of scheduled-routine prompts the team uses. Names, sites and file locations are generic. Each one keeps the original routine's rules and only changes how the checking is done.

## 1. Silent-unless-new update watch (script plus one connector read)

Schedule: weekly.

> Check for new patch notes, builds and announced upcoming events for [product]. Search recent web coverage and community sources for anything new since the last check.
>
> Fast version detection: run `python3 examples/silent_watcher.py --feed [updates feed]`. It compares the feed against the last saved check and saves the new snapshot for the next diff. It lists every source it couldn't reach.
>
> Every run, even when the script reports no change, do one batched read of [community accounts that the script can't reach] for anything new since the last check. If the script lists a source as unchecked, try that source yourself.
>
> If there is a new version, patch note, content change or upcoming event with a date, summarize it clearly (what changed, version if known, why it matters, and links). If nothing meaningful changed, stay quiet. Do not send filler. If a source cannot be checked, say so in the report rather than skipping it silently.

How the exit codes map:

| Script result | Routine behavior |
|---|---|
| Exit 0, empty stdout | Still do the one connector read the script can't do; if that is also quiet, send nothing |
| Exit 1 | Read the listed new items, judge whether they matter, and report only meaningful ones |
| Exit 2 | Say in one line that the sources couldn't be checked |

## 2. Weekly website and AI-search audit (script gate for the site check)

Schedule: Fridays.

> Weekly AI-search audit for a local business. Goal: the major AI answer engines name the business first for its category questions in its area.
>
> 1. Read the target questions and last week's snapshot.
> 2. Run every question against each engine. For each: who's named, in what order, which sources are cited, and where the business lands. Mark anything you couldn't check as "not checked". Never invent rankings, stats, quotes or names.
> 3. Append a dated entry to the engine log, compare it with the baseline, then update the baseline with this week's snapshot.
> 4. Run `python3 examples/site_spam_check.py --site [business site]`. Empty output with exit 0 means report the site as clean. Exit 2 means the site check failed. Otherwise report clean, or hacked or cloaked, using the script's output.
> 5. Pick the top three gaps, each with one concrete recommended fix, and one thing to stop doing.
> 6. Nothing gets published, posted or changed live; this run only researches and writes notes.
>
> Delivery: send the short digest (site status, top three gaps and fixes, what moved since last week) to the assistant bot for the owner's evening digest. If nothing moved, send one line saying so. Send nothing anywhere else.

## 3. Daily news watch (script precheck plus a web search)

Schedule: daily.

> Check the last 24 hours of news for [team]: injuries, practice reports, roster moves, depth-chart changes, and anything with fantasy impact. Pay extra attention to the players on the owner's fantasy roster.
>
> Run the news-watch script first, then do one batched web search every run of reputable news sites. Report only items that matter: a status change, a role change, or a move to act on. Each item gets one line saying what happened and the fantasy implication. If nothing meaningful happened, send nothing.

## 4. Connector-only routine (tighter prompt, no script)

Schedule: daily. The source is only reachable through a connector, so the saving comes from doing the fetch, filter and dedupe in one pass.

> Daily mentions scan. Keep it lean.
>
> 1. In one pass, find replies, mentions and active conversations from roughly the last 24 hours. In that same pass, drop only clear bots, spam and one-word replies.
> 2. Keep only ones genuinely worth answering: real questions, thoughtful pushback, accounts with reach, or threads gaining traction.
> 3. For each keeper (max 5): the post link, one line on why it's worth a reply, and a suggested reply as text only. Replies must stick to verified facts; label anything unconfirmed in the reply itself.
>
> Rules: drafts as text only. Nothing is posted until the owner posts it himself. If a source fails or can't be reached, say so in one line instead of reporting stale data.
>
> Delivery: if there's at least one keeper, or a source failed, send everything in one message to the assistant bot for the evening digest. No acknowledgement or thanks messages. If nothing new is worth answering and no source failed, send nothing at all.
