---
name: routine-to-script-conversion
description: Convert a repeatable, rule-based scheduled routine into a silent script or a tighter connector prompt so the model only handles judgment calls, while keeping the routine's behavior and output identical. Use when auditing routines for usage savings, building a silent-gate script, or writing a replacement prompt for the bot that owns a routine.
---

# Routine-to-script conversion

Goal: cut usage without changing what the routine does or produces. The bot that owns the routine makes the swap itself, and only after the owner has approved it. Never edit, pause or delete another bot's routine.

## 1. Audit the routine
1. Get the routine's **exact current saved prompt**, its schedule or trigger, and its run frequency. Ask the owning bot if you don't have the saved text. Don't rebuild from memory or a summary.
2. Save that text unchanged as `<routine>.current.md`.
3. List what each run does: sources fetched, fixed rules (filters, thresholds, exclusions, dedupe), judgment steps, outputs, recipients, silence conditions, and approval lines.
4. Note the state the routine relies on: seen-lists, ledgers, caches, baselines. Mark any file that decides what counts as "new".
5. Estimate savings: runs per week times usage per run, compared with the cost after conversion.

## 2. Decide: script, tighter prompt, or leave alone
- **Script** when every source is reachable by plain code (HTTP, RSS, API, files, CLI) and the "is there anything new?" decision is rule-based.
- **Tighter prompt** when sources are reachable only through a connector (mail, calendar, social). The prompt tells the run to fetch, filter and dedupe in one pass and keep only the compact result.
- **Hybrid**: a script gates the deterministic part, and the model handles the judgment that remains.
- **Leave alone** when the routine is mostly research or judgment, or is already one lean pass that runs rarely. Record why.

## 3. Build the silent gate (scripts)
1. Start from a skeleton like `examples/silent_gate.py`: fetch, compare with saved state, apply fixed rules, save state.
2. Exit-code contract:
   - **0**, empty stdout: nothing changed.
   - **1**: deltas found. Print only new or changed items, compactly and capped.
   - **2**: fetch or parse failed. Print one error line and leave state untouched.
   Quiet-run logs go to stderr or a log file, never stdout.
3. If the original routine reports something even when nothing changed (for example "site clean"), say in the replacement what empty output with exit 0 means.
4. Check every source the original checks. List any source that couldn't be reached instead of skipping it silently.
5. Apply the original's exclusions exactly, including rows or items it ignores.
6. Robustness:
   - Use timeouts of about 10 seconds with one retry.
   - Walk feeds newest-first and stop early once entries are older than the last run.
   - Take an exclusive lock so overlapping runs can't double-process.
   - Never clear or rebuild a cache or state file that defines "new".
   - Add `--dry-run`, which doesn't write state.

## 4. Write the replacement from the verbatim prompt
1. Copy `<routine>.current.md` in full. **Do not rewrite it.**
2. Change only the fetch and compute steps. For example, insert "Run `python3 <script>`" and map each exit code to the original behavior, or add "do these reads and the comparison in one pass".
3. Keep every rule, exclusion, source, recipient, priority flag, delivery line, silence condition and approval line word for word. Don't add new behavior the original didn't have.
4. Keep fixed text at the top and per-run details at the end, so prompt prefixes stay stable for caching.
5. Produce `diff -u <routine>.current.md <routine>.replacement.md > <routine>.diff`.
6. Self-check: go through the original sentence by sentence and confirm each one is present in the replacement or intentionally replaced by a fetch step. Write that checklist next to the diff.

## 5. Test
1. **Quiet case:** run the script with current state. Expect exit 0 and empty stdout.
2. **Changed case:** simulate a new or changed item against a copy of the state. Expect exit 1 with only the delta.
3. **Failure case:** point it at an unreachable source or force a timeout. Expect exit 2 and unchanged state.
4. **Repeat:** run the quiet case again. It should stay quiet, which shows dedupe works.
5. **Overlap:** start two runs at once. The lock should prevent double-processing.
6. **Prompt:** review the diff. Every changed line should be a fetch or compute step.

## 6. Hand off to the owning bot
1. Send the owning bot the replacement, the script path, the diff, the checklist and the test results.
2. Ask it to compare the replacement with its live saved prompt and to swap only if the behavior stays identical.
3. If it refuses, record each gap it names, fix them from the verbatim prompt, and resend with a new diff.
4. Update the conversion ledger: status (proposed, sent, refused with reasons, revised, swapped, left alone), paths and date. After a swap, note any deviation reported and the before-and-after cost if known.

## Common mistakes
- Rewriting the prompt, which drops rules.
- Working without the exact current saved prompt, or sending no diff.
- Writing a plain script for connector-only sources.
- Converting judgment-heavy or rare routines.
- Filtering out items the original kept.
- Adding new rules or error handling.
- Leaving exit codes undocumented.
- Clearing seen-caches, or saving state after a failed fetch.
- Checking fewer sources than the original.
- Changing another bot's routine without approval.
