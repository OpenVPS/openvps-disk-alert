#!/usr/bin/env python3
"""openvps-disk-alert: warn when disk usage passes a threshold. Pure Python 3.

Usage: python3 disk_alert.py [--warn PERCENT] [--webhook URL] [path ...]
Defaults: warn at 85 percent, path "/". Exit code 1 if any path is over the limit.
"""
import argparse
import json
import shutil
import sys
import urllib.request


def usage_percent(path):
    total, used, _free = shutil.disk_usage(path)
    return used * 100.0 / total if total else 0.0


def notify(url, text):
    data = json.dumps({"text": text}).encode()
    req = urllib.request.Request(url, data=data, headers={"Content-Type": "application/json"})
    try:
        urllib.request.urlopen(req, timeout=10).read()
    except Exception as e:
        print("webhook failed: %s" % type(e).__name__, file=sys.stderr)


def main():
    ap = argparse.ArgumentParser(description="Disk usage alert")
    ap.add_argument("paths", nargs="*", default=["/"])
    ap.add_argument("--warn", type=float, default=85.0, help="percent used that triggers a warning")
    ap.add_argument("--webhook", default="", help="optional URL that receives a JSON POST on warning")
    args = ap.parse_args()
    over = []
    for p in args.paths:
        try:
            pct = usage_percent(p)
        except OSError as e:
            print("FAIL %s %s" % (p, type(e).__name__))
            over.append("%s (unreadable)" % p)
            continue
        flag = "WARN" if pct >= args.warn else "OK  "
        print("%s %s %.1f%% used" % (flag, p, pct))
        if pct >= args.warn:
            over.append("%s %.1f%%" % (p, pct))
    if over and args.webhook:
        notify(args.webhook, "Disk alert: " + ", ".join(over))
    return 1 if over else 0


if __name__ == "__main__":
    sys.exit(main())
