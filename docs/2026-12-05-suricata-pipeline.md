# Suricata IDS and Wazuh: network detection and SOC automation

## Scope and provenance

This update preserves the existing endpoint detections, separate BlueSky investigation and SOC automation publication. Earlier automation exists in commit 0e827d06fc54a0332c40f24a331e046a5287a8e3 (December 5, 2026): five reconstructed Python scripts, a snapshot/locking Bash pipeline, sudoers and cron examples, and sanitized validation notes.

The source chat retrieval exposed only its final five turns, with no older cursor. The updated [scripts/ioc_extractor.py](../soc-automation/scripts/ioc_extractor.py) is the exact Python code block from the accessible chat, including its initial blank line. It is separate from the prior reconstructed module at soc-automation/ioc_extractor.py: that module is imported by the reconstructed report generator and has a different interface. Replacing it with this stdin-based script would break that integration. No claim is made that the earlier reconstruction produced the historical results below.

The original full pipeline runner and priority script are not present in this source excerpt. The recorded command was scripts/run_soc_automation.sh. The repository's run_pipeline.sh remains explicitly reconstructed. In particular, the reconstruction maps level 10 to P2, while the recorded live run classifies the five level-10 network alerts as P3. The complete original priority boundaries cannot be inferred from those counts.

## Setup record and configuration boundaries

The user reports Suricata **7.0.3**, ET Open rules, and troubleshooting capture from the incorrect **eth0** interface to **ens33**. The attached decoded events independently show ens33 and /var/log/suricata/eve.json. The source-chat summary reports **53,608 rules loaded**. A [recovered startup capture](../evidence/suricata/2026-12-05-ubuntu-wazuh/eve-output-check.png) shows output initialization and a local SID 1000001 check.

Preserve the installed package/version record, identify the actual interface with ip link, and verify the active service capture arguments and the matching interface in suricata.yaml. Do not assume editing one capture backend changes a service using another backend. HOME_NET must describe the authorized monitored network. The following documentation-only example replaces the real subnet:

```yaml
vars:
  address-groups:
    HOME_NET: "[192.0.2.0/24]"
```

192.0.2.0/24 is a documentation example, not the deployed network. Preserve the rest of the existing configuration. ET Open is the reported rule source; retain the generated rules and custom local rule file in the configured rule-files list. The original installation commands, complete YAML and update output were not recoverable, so no reconstructed command sequence is labeled as the original setup.

Wazuh EVE collection reference fragment (reconstructed from the observed file path and requested JSON collection; not recovered original XML), inserted inside the existing ossec_config:

```xml
<localfile>
  <log_format>json</log_format>
  <location>/var/log/suricata/eve.json</location>
</localfile>
```

## Detection inventory and exact-source gap

| Detection | Recorded purpose/status | Source boundary |
| --- | --- | --- |
| Suricata SID 1000001 | Basic ICMP detection; four alerts received, user-reported | Exact original rule text unavailable in the retrieved turns |
| Suricata SID 1000002 | SOC LAB - Potential ICMP Reconnaissance; five alerts | Attached decoded records confirm SID, signature, revision 1 and ICMP |
| Wazuh rule 100110 | Level 10, parent 86601, MITRE T1018 (Remote System Discovery) | Level, ID and MITRE confirmed in attached records; parent supplied by user; exact XML unavailable |

**Exact SID 1000001/1000002 rule text and original 100110 XML are pending source recovery.** No guessed rules are published as exact originals. The first attached alert has 11 packets to server; subsequent records have 12–15. This supports the observed positive sequence, but does not recover the rule's exact threshold syntax, window or tracking key.

## Sanitized validation evidence

These are selected text facts from the supplied transcript and attached decoded events, not newly executed lab tests. [Redacted screenshots](../evidence/suricata/2026-12-05-ubuntu-wazuh/) show service troubleshooting, EVE collection, and local alert validation.

| Check | Result | Evidence |
| --- | --- | --- |
| Basic ICMP alert delivery | Four alerts received | User report; original basic-alert records unavailable |
| Reconnaissance escalation | Five alerts, rule 100110, level 10, T1018 | Five decoded records in attachment |
| Capture and ingestion | ens33 → EVE JSON → Wazuh JSON decoder | Attached records |
| Network extraction | Source and destination each counted 5; ICMP 5; SID 1000002 5; signature 5; T1018 5 | Final pasted pipeline output |
| Endpoint technique extraction retained | T1055: 234; T1546.011: 3 | Final pasted pipeline output |
| Complete run | 14,582 total; 242 level 10+; zero invalid | Final pasted pipeline output |
| Priorities | 237 P2, 5 P3, 14,340 P4 | Final pasted pipeline output |
| Runtime | 19:00:12–19:00:15 UTC, December 5, 2026: 3 seconds | Transcript timestamps; one run, not a benchmark |
| Report generation | 242 high-severity alerts reported exported to CSV and JSON | Completion text; files themselves not inspected |

The priority counts sum to 14,582; 237 + 5 = 242. The reported report basenames are soc_report_20261205_190015.csv and soc_report_20261205_190015.json.

Selected event projection (identifying fields deliberately omitted):

| Wazuh timestamp (UTC) | Rule | Level | SID | Protocol | Packets to server |
| --- | --- | --- | --- | --- | --- |
| 2026-12-05 18:48:51.228 | 100110 | 10 | 1000002 | ICMP | 11 |
| 2026-12-05 18:48:51.711 | 100110 | 10 | 1000002 | ICMP | 12 |
| 2026-12-05 18:48:53.230 | 100110 | 10 | 1000002 | ICMP | 13 |
| 2026-12-05 18:48:53.712 | 100110 | 10 | 1000002 | ICMP | 14 |
| 2026-12-05 18:48:55.230 | 100110 | 10 | 1000002 | ICMP | 15 |

## Remaining checks and limits

- **Final CSV content check not verified.** The chat proposed grep -c '100110' reports/soc_report_20261205_190015.csv with expected output 5, but no execution result followed. A CSV-aware check of the rule-ID column should confirm exactly five matching records; substring grep alone is weaker evidence. JSON contents also were not independently inspected.
- **Negative threshold test not verified.** A controlled below-threshold test with a fresh observation window remains necessary; positive alerts alone do not establish suppression behavior.
- Network visibility is limited to traffic visible on the sensor interface. Network-wide coverage, traffic mirroring and detection of unrelated host-to-host traffic are not established.
- Existing alerts are processed repeatedly. There is no demonstrated cursor or deduplication; these counts are not counts of new incidents.
- Retention cleanup remains untested. See the prior automation documentation for reconstructed retention and cron.log growth.
- No automated remediation, blocking, host isolation or incident closure. These are controlled lab detections and investigation leads, not confirmed malicious activity.
- The exact recovered extractor silently skips JSONDecodeError and ValueError, lacks general schema validation, can fail on unexpected field types, and can count aliases more than once. Its output can contain sensitive values and must stay private.
- Local synthetic script checks do not validate live Suricata/Wazuh configuration, threshold behavior, production accuracy or the historical report files.

## Run the recovered extractor

From soc-automation, feed a private JSON-lines snapshot to the recovered script:

```bash
python3 scripts/ioc_extractor.py < /path/to/private-alert-snapshot.jsonl
```

Keep the output private. This script retains the level >=10 filter and adds src_ip, dest_ip, network protocol, Suricata SID and signature extraction. It does not change the prior reconstructed runner or report generator.
