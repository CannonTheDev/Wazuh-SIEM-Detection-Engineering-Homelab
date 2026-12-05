#!/usr/bin/env python3
"""Reconstructed severity triage and existing MITRE metadata extraction."""
import json
import sys
from collections import Counter
from alert_parser import arguments, finish, read_alerts


def high_priority(alert):
    # Reconstructed threshold, not recovered original source.
    return alert["rule"]["level"] >= 10


def mitre_ids(alert):
    mitre = alert["rule"].get("mitre", {})
    values = mitre.get("id", []) if isinstance(mitre, dict) else []
    if isinstance(values, str):
        values = [values]
    return sorted({v for v in values if isinstance(v, str)}) if isinstance(values, list) else []


def main():
    args = arguments(__doc__).parse_args()
    stats, rules, techniques = Counter(), Counter(), Counter()
    total = 0
    for alert in read_alerts(args.input, stats):
        if high_priority(alert):
            total += 1
            rules[str(alert["rule"].get("id", "unknown"))] += 1
            techniques.update(mitre_ids(alert))
    print(json.dumps({"high_priority": total, "rules": rules, "mitre_ids": techniques}))
    return finish(stats)


if __name__ == "__main__":
    sys.exit(main())
