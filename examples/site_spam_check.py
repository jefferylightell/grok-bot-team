#!/usr/bin/env python3
"""Website and sitemap spam / cloaking check (sanitized from a weekly AI-search audit).

Fetches a site's homepage as a normal browser and as Google's crawler, a second
page as the crawler, the sitemap and the sitemap index. It flags:
  - pages served with lang="ja", a burst of Japanese/Chinese characters, or fake
    Product schema (a common spam-injection pattern)
  - cloaking: the browser and the crawler get different results
  - spam URLs in the sitemap (/item/ paths or long numeric slugs)
  - an unusually large number of child sitemaps

Exit codes:
  0  site clean and nothing changed since the last run (stdout empty).
     Empty output with exit 0 means "report the site as clean".
  1  site looks hacked or cloaked, a checked signal changed, or a source
     could not be checked (printed compactly)
  2  the homepage check failed (state untouched)

Examples:
  python3 site_spam_check.py --site https://example.com
  python3 site_spam_check.py --fixtures fixtures/site_clean --state /tmp/s.json
  python3 site_spam_check.py --fixtures fixtures/site_cloaked --state /tmp/s.json
"""
import argparse
import gzip
import json
import os
import re
import subprocess
import sys
import time

UA_BROWSER = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124.0.0.0 Safari/537.36"
UA_GOOGLEBOT = "Mozilla/5.0 (compatible; Googlebot/2.1; +http://www.google.com/bot.html)"
CJK_RE = re.compile(r"[\u3040-\u30ff\u4e00-\u9fff]")


def fetch_url(url: str, ua: str, timeout: int = 10) -> str:
    proc = subprocess.run(
        ["curl", "-sS", "-L", "--compressed", "--max-time", str(timeout), "-A", ua,
         "-w", "\nHTTPSTATUS:%{http_code}", url],
        capture_output=True,
    )
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.decode("utf-8", "replace").strip() or f"curl exit {proc.returncode}")
    raw = proc.stdout
    marker = b"\nHTTPSTATUS:"
    idx = raw.rfind(marker)
    status = int(raw[idx + len(marker):].decode() or "0") if idx >= 0 else 0
    body = raw[:idx] if idx >= 0 else raw
    if body[:2] == b"\x1f\x8b":
        body = gzip.decompress(body)
    text = body.decode("utf-8", "replace")
    if status >= 400:
        raise RuntimeError(f"HTTP {status}")
    if "captcha" in text[:500].lower() or status == 202:
        raise RuntimeError(f"captcha or challenge page (HTTP {status})")
    return text


def fetch_retry(url: str, ua: str, tries: int = 2) -> str:
    last = None
    for i in range(tries):
        try:
            return fetch_url(url, ua)
        except Exception as e:
            last = e
            if i + 1 < tries:
                time.sleep(1.5)
    raise last


def read_fixture(folder: str, name: str) -> str:
    path = os.path.join(folder, name)
    if not os.path.exists(path):
        raise RuntimeError(f"fixture missing: {name}")
    with open(path, encoding="utf-8") as f:
        return f.read()


def inspect_html(html: str) -> dict:
    lang_ja = bool(re.search(r'<html[^>]+lang=["\']ja', html, re.I))
    cjk_count = len(CJK_RE.findall(html[:20000]))
    fake_product = bool(re.search(r'"@type"\s*:\s*"Product"', html, re.I))
    hacked = lang_ja or cjk_count > 15 or fake_product
    return {"hacked": hacked, "lang_ja": lang_ja, "cjk_chars": cjk_count, "fake_product_schema": fake_product}


def inspect_sitemap(xml_text: str) -> dict:
    locs = re.findall(r"<loc>(.*?)</loc>", xml_text, re.I)
    spam = [u for u in locs if "/item/" in u or re.search(r"/\d{7,}", u)]
    return {"total_urls": len(locs), "spam_urls": len(spam)}


def inspect_index(xml_text: str) -> dict:
    children = len(re.findall(r"<sitemap>", xml_text, re.I))
    if children == 0:
        children = len(re.findall(r"<loc>", xml_text, re.I))
    return {"child_sitemaps": children}


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--site", default="https://example.com", help="site base URL")
    ap.add_argument("--second-page", default="/menu/", help="second page to fetch as the crawler")
    ap.add_argument("--fixtures", help="read saved pages from this folder instead of the web")
    ap.add_argument("--state", default="state/site_spam_check.json")
    ap.add_argument("--child-sitemap-limit", type=int, default=10)
    ap.add_argument("--dry-run", action="store_true", help="do not write state")
    args = ap.parse_args()

    base = args.site.rstrip("/")
    if args.fixtures:
        get = lambda name, url, ua: read_fixture(args.fixtures, name)
    else:
        get = lambda name, url, ua: fetch_retry(url, ua)

    try:
        browser = inspect_html(get("home_browser.html", base + "/", UA_BROWSER))
    except Exception as e:
        print(f"FETCH_ERROR site_spam_check: homepage browser fetch failed ({e})")
        return 2

    deviations = []

    def attempt(label, name, url, ua, fn, empty):
        try:
            return fn(get(name, url, ua))
        except Exception as e:
            deviations.append(f"{label} failed ({e})")
            return empty

    gbot = attempt("crawler homepage fetch", "home_googlebot.html", base + "/", UA_GOOGLEBOT,
                   inspect_html, {"hacked": None})
    second = attempt("crawler second-page fetch", "second_googlebot.html", base + args.second_page, UA_GOOGLEBOT,
                     inspect_html, {"hacked": None})
    smap = attempt("sitemap fetch", "sitemap.xml", base + "/sitemap.xml", UA_GOOGLEBOT,
                   inspect_sitemap, {"total_urls": None, "spam_urls": None})
    index = attempt("sitemap index fetch", "sitemap_index.xml", base + "/sitemap_index.xml", UA_GOOGLEBOT,
                    inspect_index, {"child_sitemaps": None})

    site_hacked = bool(
        browser["hacked"]
        or gbot.get("hacked")
        or second.get("hacked")
        or (smap.get("spam_urls") or 0) > 0
        or (index.get("child_sitemaps") or 0) > args.child_sitemap_limit
    )
    cloaked = gbot.get("hacked") is not None and browser["hacked"] != gbot["hacked"]

    cur = {
        "site_hacked": site_hacked,
        "cloaked": cloaked,
        "browser_hacked": browser["hacked"],
        "googlebot_hacked": gbot.get("hacked"),
        "second_page_googlebot_hacked": second.get("hacked"),
        "sitemap_spam_urls": smap.get("spam_urls"),
        "child_sitemaps": index.get("child_sitemaps"),
    }
    old = json.load(open(args.state)) if os.path.exists(args.state) else None
    if not args.dry_run:
        os.makedirs(os.path.dirname(args.state) or ".", exist_ok=True)
        with open(args.state, "w") as f:
            json.dump(cur, f, indent=2)

    if not site_hacked and old == cur and not deviations:
        print("site_spam_check | ok | clean, no change", file=sys.stderr)
        return 0

    print("SITE_SPAM_CHECK")
    if deviations:
        print("DEVIATION: " + "; ".join(deviations))
    print(f"- site_status: {'HACKED_OR_SPAM' if site_hacked else 'CLEAN'} "
          f"(browser_hacked={browser['hacked']}, googlebot_hacked={gbot.get('hacked')}, "
          f"second_page_googlebot_hacked={second.get('hacked')}, cloaked={cloaked})")
    print(f"- sitemap: total_urls={smap.get('total_urls')}, spam_urls={smap.get('spam_urls')}")
    print(f"- sitemap_index: child_sitemaps={index.get('child_sitemaps')}")
    if old is not None and old != cur:
        changed = [k for k in cur if old.get(k) != cur[k]]
        print("- changed_since_last_run: " + ", ".join(changed))
    return 1


if __name__ == "__main__":
    sys.exit(main())
