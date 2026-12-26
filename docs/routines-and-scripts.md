# Routines and scripts

Most scheduled routines spend most of their runs confirming that nothing changed. The team's approach is to let plain code answer "is there anything new?" and to wake the model only when there is.

## The script contract

Every converted script follows the same exit-code contract:

| Exit code | stdout | Meaning | What the routine does |
|---|---|---|---|
| **0** | empty | Nothing changed | Stop. No model work, no message. |
| **1** | only the new or changed items, compact and capped | Something changed, or a source couldn't be checked | Hand the output to the model to judge and report |
| **2** | one error line | The fetch or parse failed | Report the failure in one line; state is left untouched |

Quiet-run logs go to stderr or a log file, never stdout.

If the original routine reported something even when nothing changed (for example "site clean"), the replacement prompt says what empty output with exit 0 means.

## The silent-gate pattern

1. Fetch the data with plain code (HTTP, RSS, API, files). No model.
2. Compare it with saved state, such as a set of ids already seen.
3. Apply fixed rules: thresholds, keywords, date windows, dedupe. Save the new state.
4. If no rule fires, exit silently.
5. If a rule fires, build a compact payload with only the changed items and hand it to the model with one question to answer.
6. If anything errors or the data looks malformed, report the error. Never guess.

See [examples/silent_gate.py](../examples/silent_gate.py).

## Robustness rules

- Timeouts of about 10 seconds with one retry.
- Walk feeds newest-first and stop early once entries are older than the last run.
- Take an exclusive lock so overlapping runs can't double-process.
- Never clear or rebuild a cache or state file that defines "new".
- Never save state after a failed fetch.
- Check every source the original routine checked, and list any source that couldn't be reached instead of skipping it silently.
- Support `--dry-run`, which doesn't write state.

## Choosing the conversion

| Situation | Approach |
|---|---|
| Every source is reachable by plain code, and "is there anything new?" is rule-based | **Script** |
| Sources are reachable only through a connector (mail, calendar, social) | **Tighter prompt**: fetch, filter and dedupe in one pass and keep only the compact result |
| Part of the check is deterministic, part needs judgment | **Hybrid**: a script gates the deterministic part, the model handles the rest |
| Mostly research or judgment, or a rare one-pass routine | **Leave alone**, and record why |

## Keeping behavior identical

The conversion is only a success if the routine does exactly what it did before, for less usage.

1. Start from the routine's **exact current saved prompt**, never from memory or a summary.
2. Copy it in full and change only the fetch and compute steps.
3. Keep every rule, exclusion, source, recipient, priority flag, delivery line, silence condition and approval line word for word.
4. Ship a diff and a sentence-by-sentence checklist.
5. Test the quiet case (exit 0, empty stdout), the changed case (exit 1, only the delta), the failure case (exit 2, state unchanged), a repeat quiet run, and overlapping runs.
6. The bot that owns the routine compares the replacement with its live prompt and makes the swap itself, only after the owner approves. If it refuses, the gaps it names are fixed from the verbatim prompt and resent.

The first round of conversions rewrote prompts and dropped rules, and the owning bots refused them. Rebuilding from the verbatim text fixed that.

## Other usage savers

- **Event triggers** instead of polling, when a routine only exists to notice that something arrived.
- **Shared skills** for long procedures repeated across routines. Only a skill's name and description sit in context until it is needed.
- **Stable prompt prefixes**: fixed text at the top, per-run details at the end.
- **Weekly bot scan** to find duplicate routines and bots that keep failing.

## Results so far

| Routine | Conversion | Test result |
|---|---|---|
| Research update watch | Script | Caught the new version on its first run, silent on the second |
| Daily team news watch | Script | Silent with no news, flagged a simulated injury |
| Saturday careers-site check | Script | Fully scripted |
| Weekly food-sales job check | Script precheck plus web search | Built and tested |
| Friday AEO audit | Script for site, sitemap and review checks | Built and tested |
| Inbox clean-up, social routines, tax document check | Tighter connector prompts | Written |

The early plan estimated 70 to 95% usage savings on routines converted to the silent-gate pattern. That is an estimate, not a measured result.
