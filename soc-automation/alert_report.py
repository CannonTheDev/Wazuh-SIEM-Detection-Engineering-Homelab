#!/usr/bin/env python3
"""Reconstructed private JSON/CSV report generator; never commit outputs."""
import csv
import json
import sys
from collections import Counter
from pathlib import Path
from alert_parser import arguments, finish, read_alerts
from alert_priority import priority
from alert_triage import high_priority, mitre_ids
from ioc_extractor import indicators


def csv_safe(value):
    text = str(value)
    return "'" + text if text.lstrip().startswith(("=", "+", "-", "@")) or text.startswith(("\t", "\r", "\n")) else text


def main():
    parser = arguments(__doc__)
    parser.add_argument("--output-prefix", required=True)
    args = parser.parse_args()
    stats = Counter()
    rows = []
    for alert in read_alerts(args.input, stats):
        if not high_priority(alert):
            continue
        agent = alert.get("agent", {})
        rows.append({
            "timestamp": alert.get("timestamp", ""),
            "endpoint": agent.get("name", "") if isinstance(agent, dict) else "",
            "rule_id": str(alert["rule"].get("id", "")),
            "severity": alert["rule"]["level"],
            "priority": priority(alert["rule"]["level"]),
            "description": alert["rule"].get("description", ""),
            "mitre_ids": mitre_ids(alert),
            "indicators": indicators(alert),
        })
    if finish(stats):
        return 1
    prefix = Path(args.output_prefix)
    fields = ["timestamp", "endpoint", "rule_id", "severity", "priority", "description", "mitre_ids", "indicators"]
    with open(str(prefix) + ".json", "x", encoding="utf-8") as output:
        json.dump(rows, output, indent=2)
        output.write("\n")
    with open(str(prefix) + ".csv", "x", encoding="utf-8", newline="") as output:
        writer = csv.DictWriter(output, fieldnames=fields)
        writer.writeheader()
        for row in rows:
            writer.writerow({k: csv_safe(json.dumps(v) if isinstance(v, (list, dict)) else v) for k, v in row.items()})
    print(f"High severity alerts exported: {len(rows)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
