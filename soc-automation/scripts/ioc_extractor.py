
import json
import sys
from collections import Counter

indicators = {
    "Source IPs": Counter(),
    "Destination IPs": Counter(),
    "Usernames": Counter(),
    "Processes": Counter(),
    "File hashes": Counter(),
    "MITRE techniques": Counter(),
    "Network protocols": Counter(),
    "Suricata signatures": Counter(),
    "Network detections": Counter()
}

def collect(category, value):
    if value and value != "-":
        indicators[category][str(value)] += 1

for line in sys.stdin:
    try:
        alert = json.loads(line)
        rule = alert.get("rule", {})

        if int(rule.get("level", 0)) < 10:
            continue

        data = alert.get("data", {})
        win = data.get("win", {})
        event = win.get("eventdata", {})

        # Source IP extraction
        collect("Source IPs", data.get("srcip"))
        collect("Source IPs", data.get("src_ip"))
        collect("Source IPs", event.get("sourceIp"))
        collect("Source IPs", event.get("ipAddress"))

        # Destination IP extraction
        collect("Destination IPs", data.get("dstip"))
        collect("Destination IPs", data.get("dest_ip"))
        collect("Destination IPs", event.get("destinationIp"))

        # Windows endpoint indicators
        collect("Usernames", event.get("targetUserName"))
        collect("Usernames", event.get("user"))

        collect("Processes", event.get("image"))
        collect("Processes", event.get("sourceImage"))
        collect("Processes", event.get("targetImage"))

        hashes = event.get("hashes", "")
        for item in hashes.split(","):
            collect("File hashes", item.strip())

        # MITRE ATT&CK techniques
        for technique in rule.get("mitre", {}).get("id", []):
            collect("MITRE techniques", technique)

        # Suricata network indicators
        if data.get("event_type") == "alert":
            network_alert = data.get("alert", {})

            collect("Network protocols", data.get("proto"))
            collect("Suricata signatures",
                    network_alert.get("signature_id"))
            collect("Network detections",
                    network_alert.get("signature"))

    except (json.JSONDecodeError, ValueError):
        continue

print("\n=== AUTOMATED IOC EXTRACTION ===")

for category, values in indicators.items():
    print(f"\n--- {category} ---")
    if not values:
        print("No indicators found")
    else:
        for value, count in values.most_common(10):
            print(f"{value}: {count} occurrences")
