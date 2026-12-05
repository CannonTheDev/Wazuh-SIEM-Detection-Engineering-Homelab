#!/usr/bin/env python3
"""Reconstructed structured indicator extraction; values are private leads."""
import json
import sys
from collections import Counter
from alert_parser import arguments, finish, read_alerts

FIELDS = {
    "srcip": "ips", "dstip": "ips", "sourceip": "ips", "destinationip": "ips",
    "srcuser": "users", "dstuser": "users", "user": "users", "targetusername": "users",
    "image": "processes", "parentimage": "processes", "processname": "processes",
    "hashes": "hashes", "sha256": "hashes", "sha1": "hashes", "md5": "hashes",
}


def indicators(alert):
    found = {category: set() for category in set(FIELDS.values())}

    def walk(value):
        if isinstance(value, dict):
            for key, item in value.items():
                category = FIELDS.get(key.lower())
                if category and isinstance(item, str) and item:
                    found[category].add(item)
                walk(item)
        elif isinstance(value, list):
            for item in value:
                walk(item)

    walk(alert.get("data", {}))
    return {key: sorted(values) for key, values in sorted(found.items())}


def main():
    args = arguments(__doc__).parse_args()
    stats = Counter()
    combined = {category: set() for category in set(FIELDS.values())}
    for alert in read_alerts(args.input, stats):
        for category, values in indicators(alert).items():
            combined[category].update(values)
    print(json.dumps({key: sorted(values) for key, values in sorted(combined.items())}))
    return finish(stats)


if __name__ == "__main__":
    sys.exit(main())
