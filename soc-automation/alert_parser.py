#!/usr/bin/env python3
"""Reconstructed Wazuh JSON-lines reader; see README provenance."""
import argparse
import json
import sys
from collections import Counter


def read_alerts(path, stats=None):
    stats = stats if stats is not None else Counter()
    with open(path, encoding="utf-8") as source:
        for line in source:
            if not line.strip():
                continue
            try:
                alert = json.loads(line)
                if not isinstance(alert, dict):
                    raise ValueError("alert must be an object")
                rule = alert.get("rule")
                if not isinstance(rule, dict):
                    raise ValueError("rule must be an object")
                level = rule.get("level")
                if isinstance(level, bool) or not isinstance(level, int) or not 0 <= level <= 16:
                    raise ValueError("invalid rule level")
            except (ValueError, TypeError):
                stats["errors"] += 1
                continue
            stats["alerts"] += 1
            yield alert


def arguments(description):
    parser = argparse.ArgumentParser(description=description)
    parser.add_argument("input", help="Private Wazuh alerts JSON-lines snapshot")
    return parser


def finish(stats):
    print(json.dumps({"alerts": stats["alerts"], "parser_errors": stats["errors"]}), file=sys.stderr)
    return 1 if stats["errors"] else 0


def main():
    args = arguments(__doc__).parse_args()
    stats = Counter()
    levels = Counter(a["rule"]["level"] for a in read_alerts(args.input, stats))
    print(json.dumps({"levels": dict(sorted(levels.items()))}))
    return finish(stats)


if __name__ == "__main__":
    sys.exit(main())
