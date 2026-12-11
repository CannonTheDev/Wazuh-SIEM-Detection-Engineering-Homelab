# Wazuh-SIEM-Detection-Engineering-Homelab
End-to-end cybersecurity detection engineering homelab using Wazuh SIEM, Active Directory, Windows event logs, custom detection rules, controlled validation, and false-positive tuning.

## Network security homelab screenshots

The screenshots below document pfSense deployment, firewall log ingestion into Wazuh, and two Suricata lab deployments. Network addresses, host identifiers and account details are masked where they appeared in the source captures.

| Evidence | What the screenshots show |
| --- | --- |
| [pfSense screenshots](evidence/pfsense-wazuh/) | [Initial VM installation](evidence/pfsense-wazuh/2026-12-05-installation/), [firewall deployment and WAN setup](evidence/pfsense-wazuh/2026-12-07-deployment/), and [Wazuh syslog ingestion, decoder results, dashboard alerts, and controlled rule tests](evidence/pfsense-wazuh/2026-12-10/). |
| [Suricata screenshots](evidence/suricata/) | [pfSense setup and live Wazuh validation](evidence/suricata/2026-12-11-pfsense-wazuh/) and [Ubuntu EVE JSON collection and validation](evidence/suricata/2026-12-05-ubuntu-wazuh/). |

![Wazuh dashboard showing pfSense firewall rule 100121 alerts](evidence/pfsense-wazuh/2026-12-10/51-rule-100121-dashboard.png)

![Suricata running on the pfSense WAN interface with blocking disabled](evidence/suricata/07-wan-ids-running.png)

The pfSense evidence includes live alerts for rules `100120` and `100121` and controlled Logtest results for correlation rule `100122`. Live validation of `100122` remains pending. See the [pfSense validation notes](docs/pfsense-correlation-validation-2026-12-10.md) and the [Ubuntu Suricata and Wazuh pipeline write-up](docs/2026-12-05-suricata-pipeline.md).

## December 11 detection pipeline closeout

On the pfSense WAN interface, Suricata in IDS mode inspected controlled ICMP echo requests. Wazuh received the forwarded syslog, extracted the Suricata fields, and indexed **five live level-3 alerts** for rule `100131`. After enabling JA3/JA3S fingerprinting and the PostgreSQL parser, the Suricata startup log recorded **30,485 rules loaded, zero failed and zero skipped**.

[Pipeline configuration and validation](docs/2026-12-11-pfsense-suricata-pipeline.md) · [Detection files](detection-rules/pfsense-suricata/) · [Screenshot index](evidence/suricata/2026-12-11-pfsense-wazuh/README.md)

![Wazuh Threat Hunting shows five live alerts for rule 100131](evidence/suricata/2026-12-11-pfsense-wazuh/16-wazuh-five-live-alerts.png)

## Physical endpoint phase complete

The controlled physical endpoint phase for **SOC-LAPTOP-01** is complete. Sysmon Event 1 supports **100104 at level 5** (PowerShell spawning CMD, tuned down from level 10) and **100105 at level 12** (the same process relationship with suspicious utility indicators). Both behaviors map to **T1059.001 — PowerShell** and **T1059.003 — Windows Command Shell**.

Reported dashboard evidence on **December 3, 2026** shows **two level-5 alerts and one level-12 alert**. Positive and negative testing are reported complete, with detailed negative-test evidence and exact deployed XML still outstanding. These are controlled homelab results; **incident dataset validation and production detection accuracy are not established**.

See the [physical endpoint closeout and evidence limitations](docs/physical-endpoint-soc-laptop-01.md).

## Separate BlueSky investigation — December 4, 2026

BlueSky Windows-event analysis now documents 469 reported events, 44 SQL authentication failures targeting `sa` from `87.96.21.84`, four reported successful logins, configuration changes enabling `xp_cmdshell`, and suspicious MSFConsole PowerShell activity. The [December 4 investigation report](docs/2026-12-04-bluesky-investigation.md) separates inspected evidence, reported findings and remaining gaps, and includes the UTC timeline. Rules **100106–100109 remain proposed and unimplemented**; PCAP analysis and ransomware execution confirmation remain pending. No raw challenge files or new screenshots are published.

## Previous status — December 3, 2026

Second Windows endpoint deployment, VMware NAT forwarding, PowerShell 4104 and Sysmon Event 1 collection are reported complete. Rule 100104 was tuned from level 10 to 5; rule 100105 is reported validated at level 12. BlueSky evidence was acquired and its SHA256 compared successfully in an offline Windows Sandbox; extraction and analysis remain pending.

- [December 3 progress and rule status](docs/2026-12-03-lab-progress.md)
- [Current test matrix and evidence gaps](docs/2026-12-03-test-matrix.md)
- [BlueSky evidence acquisition and integrity](docs/bluesky-evidence-acquisition.md)

**Configuration status:** The existing rule XML below is historical. Exact latest `local_rules.xml` for 100100–100105 is awaiting the source file; it has not been reconstructed from summaries. The latest reported 100100 window is 120 seconds and needs retesting; its checked-in historical version uses 60 seconds. Earlier sections and December 2 records are preserved for context.

## Architecture

```mermaid
flowchart LR
    A["Windows Server 2022 / Active Directory"] --> B["Wazuh Windows agent"]
    B --> C["Wazuh manager on Ubuntu"]
    F["pfSense WAN / Suricata IDS"] -->|"Suricata alert syslog"| C
    G["Ubuntu Suricata sensor"] -->|"Local EVE JSON collection"| C
    C --> D["Wazuh indexer"]
    D --> E["Wazuh dashboard / Threat Hunting"]
```

The lab conversation reports Ubuntu networking, Wazuh installation, and Windows Server 2022 agent deployment as complete. The diagram shows the logical data flow. Lab deployment: Ubuntu Server 24.04.5 LTS, Wazuh 4.14.11, VMware NAT, 4 vCPU, 8 GB RAM and 100 GB disk. Private network identifiers omitted.

## Installation and Windows collection

1. Install the Wazuh server, indexer, and dashboard following the [Wazuh quickstart](https://documentation.wazuh.com/current/quickstart.html). Confirm that the dashboard is accessible and the central services are healthy.
2. In the dashboard, deploy a Windows agent using the manager address for your lab. Start the service and confirm the agent is **Active**. See [Wazuh Windows agent installation](https://documentation.wazuh.com/current/installation-guide/wazuh-agent/wazuh-agent-package-windows.html).
3. Enable Success and Failure for the Windows **Audit Logon** subcategory through the applicable audit policy. Enable **Turn on PowerShell Script Block Logging** under Computer Configuration → Administrative Templates → Windows Components → Windows PowerShell.
4. Review the agent’s `ossec.conf` under `C:\Program Files (x86)\ossec-agent\`. Within its existing `<ossec_config>` block, confirm the Security subscription and add the PowerShell channel if absent. Preserve any existing Security XPath filter and check that it allows both authentication event IDs. The following is a reference fragment.

```xml
<localfile>
  <location>Security</location>
  <log_format>eventchannel</log_format>
</localfile>
<localfile>
  <location>Microsoft-Windows-PowerShell/Operational</location>
  <log_format>eventchannel</log_format>
</localfile>
```

5. Restart the Wazuh agent from elevated PowerShell with `Restart-Service -Name wazuh`. Check the source events in Windows Event Viewer and look for their decoded equivalents in Wazuh.

| Event ID | Channel | Meaning and use |
| --- | --- | --- |
| 4624 | Security | Successful logon. Authentication context and a control case for failed-logon correlation. |
| 4625 | Security | Failed logon. Input for repeated failed-logon detection. |
| 4104 | Microsoft-Windows-PowerShell/Operational | Script block content. Input for suspicious PowerShell detection. |

The conversation reports Windows authentication ingestion and Script Block Logging as complete. The available screenshot shows a custom PowerShell alert summary. It contains no decoded event detail, so per-event ingestion for 4624, 4625, and 4104 still needs supporting records.

## Custom detections and ATT&CK mappings

| Rule | Purpose | MITRE ATT&CK | Evidence |
| --- | --- | --- | --- |
| `100100` | Detect repeated failed Windows logons from 4625 telemetry | [T1110 – Brute Force](https://attack.mitre.org/techniques/T1110/) | Prior conversation reports successful validation. Configured for five failures in 60 seconds against the same target account; positive and negative test results are documented in the validation notes. |
| `100101` | Detect suspicious PowerShell script execution using 4104 telemetry | [T1059.001 – PowerShell](https://attack.mitre.org/techniques/T1059/001/) | Dashboard screenshot reviewed. It shows one indexed level-10 alert for rule 100101 on December 2, 2026, with the description “Potential suspicious PowerShell script execution detected.” |

Custom XML is now included in the detection-rules directory. The rules are transcribed from the lab configuration; compare against the manager before deploying. The screenshot evidence above is transcribed with agent and manager identifiers omitted.

## Troubleshooting

- **Agent inactive** — check the Windows agent service, enrollment status, manager address, and connectivity to the configured manager ports.
- **4624 or 4625 missing** — verify effective Audit Logon policy, then confirm the event locally in the Security log. Review the agent’s Security subscription and any XPath exclusions.
- **4104 missing** — verify effective Script Block Logging policy and check the PowerShell Operational channel. Confirm the channel name and restart the agent after editing its configuration.
- **Event present but no custom alert** — inspect the manager’s custom rules, decoded field names, parent rule matches, and any frequency or timeframe settings. Use `/var/ossec/bin/wazuh-logtest` to inspect decoding and rule matching.
- **Manager alert present but absent in the dashboard** — check alert forwarding and indexer health, then confirm the dashboard’s time range, time zone, and active rule or agent filters.

See [Wazuh Windows event collection](https://documentation.wazuh.com/current/user-manual/capabilities/log-data-collection/configuration.html) and [Wazuh ruleset testing](https://documentation.wazuh.com/current/user-manual/ruleset/testing.html).


## Project records

- [Validation and evidence](VALIDATION.md)
- [Roadmap](ROADMAP.md)


## December 2 lab update

| Rule | Detection | Status |
|---|---|---|
| [100100](detection-rules/100100-brute-force.xml) | Brute force | Validated in controlled tests |
| [100101](detection-rules/100101-suspicious-powershell.xml) | PowerShell | Validated in controlled test |
| [100102](detection-rules/100102-privileged-group-addition.xml) | Privileged group addition (T1098.007) | Final positive test pending |
| [100103](detection-rules/100103-security-log-clearing-draft.xml) | Security log clearing (T1070.001) | Draft, not confirmed deployed |

- [December 2 progress](docs/2026-12-02-lab-progress.md)
- [Audit policy and validation matrix](docs/audit-policy-and-validation.md)

Next: validate final 100102 and 100103 safely, evaluate real incident datasets, and complete a SOC investigation report. Original screenshots are not included in this update.

## SOC automation — December 5, 2026

Added [five Python scripts, the snapshot/locking Bash pipeline and deployment examples](soc-automation/README.md). The code is explicitly reconstructed from the available conversation summary, with choices and changes labeled. Historical manual results were 10,981 alerts, 237 high priority, 0 parser errors and approximately 3 seconds. The scheduled 16:00 UTC run exported 237 and completed; see [sanitized evidence](soc-automation/evidence/validation.md) and [separate reconstruction checks](soc-automation/evidence/reconstruction-checks.md).

Repeated processing, untested retention, cron.log growth and no automated remediation remain documented limitations. Existing endpoint work and the separate BlueSky investigation are preserved.
