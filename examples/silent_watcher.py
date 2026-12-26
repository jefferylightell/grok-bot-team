#!/usr/bin/env python3
"""Silent-unless-new watcher for an RSS or Atom feed.

A scheduled routine runs this first. The model is only woken when the script
reports something new, so most runs cost no model usage at all.

Exit codes:
  0  no new items (stdout empty)
  1  new items found, or some sources could not be checked (printed compactly)
  2  every source failed (one error line; saved state untouched)

Examples:
  python3 silent_watcher.py --feed https://example.com/feed.xml
  python3 silent_watcher.py --feed fixtures/feed_day1.xml --state /tmp/w.json
  python3 silent_watcher.py --feed fixtures/feed_day2.xml --state /tmp/w.json --keyword launch
  python3 silent_watcher.py --feed fixtures/feed_day2.xml --dry-run
"""
import argparse
import fcntl
import gzip
import json
import os
import sys
import urllib.request
import xml.etree.ElementTree as ET

UA = "Mozilla/5.0 (compatible; silent-watcher/1.0)"
ATOM = "{http://www.w3.org/2005/Atom}"


def read_source(src: str, timeout: int = 10) -> bytes:
    if not src.startswith(("http://", "https://")):
        with open(src, "rb") as f:
            data = f.read()
    else:
        last = None
        for _ in range(2):  # one retry
            try:
                req = urllib.request.Request(src, headers={"User-Agent": UA})
                with urllib.request.urlopen(req, timeout=timeout) as r:
                    data = r.read()
                break
            except Exception as e:
                last = e
        else:
            raise RuntimeError(str(last))
    if data[:2] == b"\x1f\x8b":
        data = gzip.decompress(data)
    return data


def parse_feed(data: bytes) -> list:
    root = ET.fromstring(data)
    items = []
    for it in root.iter("item"):  # RSS
        link = (it.findtext("link") or "").strip()
        guid = (it.findtext("guid") or link).strip()
        items.append({"id": guid, "title": (it.findtext("title") or "").strip(),
                      "link": link, "date": (it.findtext("pubDate") or "").strip()})
    for it in root.iter(ATOM + "entry"):  # Atom
        link_el = it.find(ATOM + "link")
        link = link_el.get("href", "") if link_el is not None else ""
        guid = (it.findtext(ATOM + "id") or link).strip()
        items.append({"id": guid, "title": (it.findtext(ATOM + "title") or "").strip(),
                      "link": link, "date": (it.findtext(ATOM + "updated") or "").strip()})
    return items


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--feed", action="append", required=True, help="feed URL or local file (repeatable)")
    ap.add_argument("--state", default="state/silent_watcher.json")
    ap.add_argument("--keyword", action="append", default=[], help="only report new items containing this word (repeatable)")
    ap.add_argument("--max-items", type=int, default=10, help="cap on items printed")
    ap.add_argument("--dry-run", action="store_true", help="do not write state")
    args = ap.parse_args()

    os.makedirs(os.path.dirname(args.state) or ".", exist_ok=True)
    lock = open(args.state + ".lock", "w")
    fcntl.flock(lock, fcntl.LOCK_EX)  # overlapping runs can't double-report

    state = json.load(open(args.state)) if os.path.exists(args.state) else {}
    seen = set(state.get("seen", []))
    first_run = not state

    items, failed, checked = [], [], []
    for src in args.feed:
        try:
            items += parse_feed(read_source(src))
            checked.append(src)
        except Exception as e:
            failed.append(f"{src} ({e})")

    if not checked:
        print("FETCH_ERROR silent_watcher: every source failed: " + "; ".join(failed))
        return 2

    new = [i for i in items if i["id"] and i["id"] not in seen]
    # Dedupe within this run too.
    uniq, ids = [], set()
    for i in new:
        if i["id"] not in ids:
            ids.add(i["id"])
            uniq.append(i)
    new = uniq

    if args.keyword:
        kws = [k.lower() for k in args.keyword]
        report = [i for i in new if any(k in i["title"].lower() for k in kws)]
    else:
        report = new

    if not args.dry_run:
        # Record every new id as seen, including ones filtered out by keywords,
        # so they are not re-checked next run. Keep the list bounded.
        all_seen = list(seen | {i["id"] for i in items if i["id"]})
        with open(args.state, "w") as f:
            json.dump({"seen": all_seen[-5000:]}, f, indent=2)

    if first_run:
        print(f"silent_watcher | baseline saved | {len(items)} items recorded, nothing reported on the first run",
              file=sys.stderr)
        if not failed:
            return 0

    if not report and not failed:
        print(f"silent_watcher | ok | no change | {len(items)} items checked", file=sys.stderr)
        return 0

    print("SILENT_WATCHER")
    for i in report[: args.max_items]:
        date = f" ({i['date']})" if i["date"] else ""
        print(f"- {i['title']}{date}: {i['link']}")
    if len(report) > args.max_items:
        print(f"- ... and {len(report) - args.max_items} more new items")
    if failed:
        print("UNCHECKED: " + "; ".join(failed))
    return 1


if __name__ == "__main__":
    sys.exit(main())
