# pfSense Suricata IDS and Wazuh validation

On December 11, 2026, a five-packet ICMP echo test produced five live Wazuh alerts for rule `100131` at level 3. This deployment used Suricata 8.0.7 on the pfSense WAN interface in IDS mode with blocking disabled, and Wazuh 4.14.11 on Ubuntu.

```mermaid
flowchart LR
    A["Windows test host"] -->|"ICMP echo requests"| B["pfSense WAN and Suricata IDS"]
    B -->|"Forwarded alert syslog"| C["Wazuh manager"]
    C -->|"Decode and apply rules"| D["Wazuh indexer"]
    D --> E["Threat Hunting dashboard"]
```

## Setup and troubleshooting

1. The pfSense Package Manager showed package 7.0.10 and a Suricata 8.0.7 dependency. The WAN instance was enabled in IDS mode. The setup displayed a warning about checksum, TCP segmentation and large receive offloading.
2. Emerging Threats Open was selected and downloaded. Initial rule loading logged an error for a signature requiring JA3 and parsing errors for PostgreSQL signatures.
3. In WAN App Parsers, JA3/JA3S Fingerprint was enabled and PostgreSQL Parser was set to `yes`. The next startup reported **30,485 rules loaded, 0 failed and 0 skipped**. The log also showed syslog and `eve.json` outputs initializing. The parser-setting screenshots record the settings before the changes.
4. The local ICMP signature matched echo requests from the designated Windows test source to the pfSense lab address. The pfSense alert view showed SID `1000001`. Wazuh archived the forwarded syslog events in `/var/ossec/logs/archives/archives.json`.
5. The custom decoder extracted the signature ID, message, classification, priority, protocol and endpoints. Wazuh `wazuh-logtest` showed a level-3 match for rule `100131`. Then the live test filtered Threat Hunting by `rule.id:100131`; five level-3 results appeared.

## Detection files

| File | Purpose |
| --- | --- |
| [Suricata local signature](../detection-rules/pfsense-suricata/local-icmp.rules) | SID `1000001`, revision 1, matching ICMP type 8 for the configured pair of endpoints. The example uses documentation addresses. |
| [Wazuh decoder XML](../detection-rules/pfsense-suricata/suricata_custom_decoders.xml) | Matches the observed pfSense Suricata syslog format and extracts the fields used for alerting. |
| [Wazuh detection XML](../detection-rules/pfsense-suricata/suricata_rules.xml) | Rule `100130` is the level-5 parent for decoded Suricata alerts. Rule `100131` is the level-3 child for the controlled SID. |
| [Sanitized syslog sample](../detection-rules/pfsense-suricata/sample-syslog.txt) | One representative line with documentation addresses and hostname for `wazuh-logtest`. |

The XML is transcribed from the configuration in the lab walkthrough and the rule groups shown in Logtest. For a repeat test, substitute the lab endpoints in the signature, use an unused SID and rule IDs if they conflict with your deployment, and test the syslog sample before sending five echo requests from the designated host. Validate both the rule match and the indexed alert count.

## Evidence and scope

- [Startup after parser changes](../evidence/suricata/2026-12-11-pfsense-wazuh/11-startup-and-30485-rules-loaded.png) shows the loaded rule count and output initialization.
- [pfSense alert view](../evidence/suricata/2026-12-11-pfsense-wazuh/12-pfsense-icmp-alerts.png) and [Wazuh archives](../evidence/suricata/2026-12-11-pfsense-wazuh/13-wazuh-archive-ingestion.png) show alert generation and forwarding.
- [Decoder Logtest](../evidence/suricata/2026-12-11-pfsense-wazuh/14-wazuh-decoder-logtest.png) and [rule Logtest](../evidence/suricata/2026-12-11-pfsense-wazuh/15-wazuh-rule-100131-logtest.png) show decoded fields and the final rule match.
- [Live Threat Hunting results](../evidence/suricata/2026-12-11-pfsense-wazuh/16-wazuh-five-live-alerts.png) show all five alerts. See the [full screenshot index](../evidence/suricata/2026-12-11-pfsense-wazuh/README.md) for setup and troubleshooting images.

The ICMP signature is a lab health check. Authorized pings between the configured endpoints will also match, which is why the child rule is level 3. Validation covers one controlled signature and the observed syslog format. It leaves coverage across other signature categories, syslog variants and production traffic unmeasured. The earlier [pfSense firewall correlation rule `100122`](pfsense-correlation-validation-2026-12-10.md) was validated in Logtest, with live correlation still pending. The [December 5 Ubuntu deployment](2026-12-05-suricata-pipeline.md) used local EVE JSON collection and has independent [evidence](../evidence/suricata/2026-12-05-ubuntu-wazuh/).
