#!/usr/bin/env python3
"""Reconstructed P1-P4 policy; severity alone is not incident confirmation."""
import json
import sys
from collections import Counter
from alert_parser import arguments, finish, read_alerts


def priority(level):
    if level >= 13:
        return "P1 - Critical"
    if level >= 10:
        return "P2 - High"
    if level >= 7:
        return "P3 - Medium"
    return "P4 - Low"


def main():
    args = arguments(__doc__).parse_args()
    stats = Counter()
    counts = Counter(priority(a["rule"]["level"]) for a in read_alerts(args.input, stats))
    print(json.dumps(counts, sort_keys=True))
    return finish(stats)


if __name__ == "__main__":
    sys.exit(main())
