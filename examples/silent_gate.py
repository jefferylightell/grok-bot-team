#!/usr/bin/env python3
"""Silent Gate skeleton. Fill in fetch() and rules().

Exit-code contract:
  0  nothing changed (stdout empty)
  1  something changed (stdout holds only the new items, compact)
  2  fetch or parse failed (one error line; state untouched)
Quiet-run logs go to stderr.
"""
import json
import sys
import time
import pathlib

NAME = "example-routine"
STATE = pathlib.Path(f"state/{NAME}.json")


def fetch():  # plain code: API, RSS, file, page
    return []  # list of {"id": ..., "text": ...}


def rules(item):  # fixed rules only, no model
    return False


def main():
    STATE.parent.mkdir(parents=True, exist_ok=True)
    seen = set(json.loads(STATE.read_text())) if STATE.exists() else set()
    try:
        items = fetch()
    except Exception as e:
        print(f"FETCH_ERROR {NAME}: {e}")
        return 2
    new = [i for i in items if i["id"] not in seen]
    fired = [i for i in new if rules(i)]
    STATE.write_text(json.dumps(sorted(seen | {i["id"] for i in new})))
    if not fired:
        print(f"{NAME} | ok | no change | {time.strftime('%F %T')}", file=sys.stderr)
        return 0
    print(json.dumps({"escalate": True, "items": fired[:10]}))  # compact payload for the model
    return 1


if __name__ == "__main__":
    sys.exit(main())
