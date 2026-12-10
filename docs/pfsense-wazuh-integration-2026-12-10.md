# pfSense firewall telemetry integration

## Architecture
pfSense WAN → Windows VMware host UDP 514 → VMnet8 NAT forwarding → Ubuntu Wazuh manager UDP 514. Windows inbound firewall permits UDP 514 from pfSense only. Wazuh syslog listener restricts the allowed sender to pfSense. Existing TCP 1514/1515 agent forwarding retained.

## Management hardening
Configured HTTPS management allow rule restricted to trusted workstation IPv4; enabled logging and removed automatic anti-lockout rule after confirming access. A second client generated default-deny TCP SYN logs to HTTPS. WAN management is a lab-only design; prefer dedicated management network or VPN in production.

## Troubleshooting and validation
Indexer initially timed out; later status showed indexer, manager and dashboard active. Direct ICMP from pfSense to NAT guest failed; UDP forwarding subsequently verified with tcpdump. Wazuh archives confirmed raw firewall log ingestion. Built-in pf decoder failed on hostname-less legacy syslog and RFC5424 messages; adding hostname to a legacy sample triggered built-in rule 87701 in logtest. Developed custom pfsense-rfc5424 decoder for RFC5424 format; extracted action, direction, interface, tracker ID, protocol, source/destination IPs and ports. Authentication failure rule 2501 also observed in live alerts. Custom decoder file: /var/ossec/etc/decoders/pfsense_custom_decoders.xml (exact deployed XML not captured here).

## Validated custom rule
File: /var/ossec/etc/rules/pfsense_custom_rules.xml
```xml
<group name="local,pfsense,firewall,">
  <rule id="100120" level="5">
    <decoded_as>pfsense-rfc5424</decoded_as>
    <action>block</action>
    <description>pfSense: Blocked network traffic from $(srcip) to $(dstip):$(dstport)</description>
    <group>firewall_block,</group>
  </rule>
</group>
```
Decoder-only baseline matched. Anchored action condition did not match; plain block condition matched in Wazuh 4.14.11 logtest, with dynamic description populated and alert-to-be-generated output. Sample was an inbound blocked UDP broadcast to port 9999. This is an offline positive test, not proof of live alert indexing.

## Pending
- Negative test with action pass.
- Restart manager after validation and verify live rule 100120 alerts and dashboard indexing.
- Tune broadcast noise; review archive retention and disk usage.
- Add exact deployed decoder XML.

## Sanitized screenshot evidence

Ten original screenshot attachments recovered from **Build Detection Pipeline** are linked below in capture order. The source filenames use 2026-12-10; the chat session occurred on December 9 in America/Chicago. This document retains its existing filename.

Opaque gray pixel redactions permanently remove shell usernames/hostnames, source IP addresses, and full raw-event lines containing local identifiers. PNGs were re-encoded without original metadata; unredacted originals are not included. Rule IDs, decoder names, actions, severity, ports and the generic broadcast destination remain visible. No log text was generated or replaced. Configuration-check screenshots show captured output, not an independently recorded exit status.

### 1. decoder config check

Decoder configuration check; no visible error in the captured output.

![Decoder configuration check; no visible error in the captured output.](../evidence/pfsense-wazuh/2026-12-10/01-decoder-config-check.png)

### 2. partial decoder fields

Partial decoder extraction during troubleshooting; network fields were still missing.

![Partial decoder extraction during troubleshooting; network fields were still missing.](../evidence/pfsense-wazuh/2026-12-10/02-partial-decoder-fields.png)

### 3. combined decoder config check

Combined decoder configuration check; no visible error in the captured output.

![Combined decoder configuration check; no visible error in the captured output.](../evidence/pfsense-wazuh/2026-12-10/03-combined-decoder-config-check.png)

### 4. full decoder fields

Full decoder extraction: action, direction, interface, tracker, protocol, IP fields and ports.

![Full decoder extraction: action, direction, interface, tracker, protocol, IP fields and ports.](../evidence/pfsense-wazuh/2026-12-10/04-full-decoder-fields.png)

### 5. rule config check

Rule configuration check; no visible error in the captured output.

![Rule configuration check; no visible error in the captured output.](../evidence/pfsense-wazuh/2026-12-10/05-rule-config-check.png)

### 6. rule no phase three

Troubleshooting run with decoded fields but no Phase 3 match shown.

![Troubleshooting run with decoded fields but no Phase 3 match shown.](../evidence/pfsense-wazuh/2026-12-10/06-rule-no-phase-three.png)

### 7. anchored action rule

Historical anchored-action rule configuration; this is not the final validated rule.

![Historical anchored-action rule configuration; this is not the final validated rule.](../evidence/pfsense-wazuh/2026-12-10/07-anchored-action-rule.png)

### 8. decoder only rule baseline

Decoder-only baseline: rule 100120, level 5, generic description and alert-to-be-generated.

![Decoder-only baseline: rule 100120, level 5, generic description and alert-to-be-generated.](../evidence/pfsense-wazuh/2026-12-10/08-decoder-only-rule-baseline.png)

### 9. action condition no match

Action-condition troubleshooting: decoding succeeded, but no Phase 3 match shown.

![Action-condition troubleshooting: decoding succeeded, but no Phase 3 match shown.](../evidence/pfsense-wazuh/2026-12-10/09-action-condition-no-match.png)

### 10. rule 100120 positive

Final positive offline test: rule 100120, level 5, blocked-traffic description and alert-to-be-generated.

![Final positive offline test: rule 100120, level 5, blocked-traffic description and alert-to-be-generated.](../evidence/pfsense-wazuh/2026-12-10/10-rule-100120-positive.png)

These screenshots document decoder/rule development and an offline positive test. They do not establish a passing negative test, live rule 100120 alert generation, or dashboard indexing. Earlier firewall/NAT/ingestion screenshots were subsequently recovered through the original web chat and are indexed below.

## Additional recovered evidence

The web chat made 34 additional unique screenshot attachments available, bringing this evidence set to 44 images. Duplicate copies of the original 10 were omitted. These include earlier setup and troubleshooting stages from the same pfSense/Wazuh workflow; they are not all captures from one day. Filenames 11–44 are evidence identifiers, not chronological timestamps.

Local addresses, hostnames, shell identities, network prefixes and sensitive raw-event sections are covered with opaque pixels. Some photographs are cropped to remove surrounding objects and unrelated browser chrome. Redactions are flattened into re-encoded PNGs without source metadata. No replacement log text or synthetic screenshots were generated. Some very dense screenshots have extensive redaction; captions describe their limited evidentiary value.

| Screenshot | What it documents |
|---|---|
| [11-decoder-extension-test.png](../evidence/pfsense-wazuh/2026-12-10/11-decoder-extension-test.png) | Intermediate decoder test and configuration check; network extraction still incomplete. |
| [12-authentication-alerts.png](../evidence/pfsense-wazuh/2026-12-10/12-authentication-alerts.png) | Authentication-failure alerts (rule 2501); raw message details redacted. |
| [13-raw-firewall-ingestion.png](../evidence/pfsense-wazuh/2026-12-10/13-raw-firewall-ingestion.png) | Raw archived firewall events arriving at Wazuh; empty decoder results shown. |
| [14-archive-settings-before.png](../evidence/pfsense-wazuh/2026-12-10/14-archive-settings-before.png) | Archiving settings before JSON archiving was enabled. |
| [15-log-inspection-troubleshooting.png](../evidence/pfsense-wazuh/2026-12-10/15-log-inspection-troubleshooting.png) | Binary-file grep warning while inspecting Wazuh logs. |
| [16-remote-syslog-configured.png](../evidence/pfsense-wazuh/2026-12-10/16-remote-syslog-configured.png) | Remote syslog configured with WAN source and selected event categories. |
| [17-windows-syslog-firewall-rule.png](../evidence/pfsense-wazuh/2026-12-10/17-windows-syslog-firewall-rule.png) | Enabled inbound Windows firewall rule for pfSense syslog. |
| [18-nat-guest-ping-failure.png](../evidence/pfsense-wazuh/2026-12-10/18-nat-guest-ping-failure.png) | Ping to the NAT guest failed with 100% packet loss; not a syslog-delivery test. |
| [19-indexer-timeout.png](../evidence/pfsense-wazuh/2026-12-10/19-indexer-timeout.png) | Indexer startup timeout during troubleshooting. |
| [20-remote-syslog-before.png](../evidence/pfsense-wazuh/2026-12-10/20-remote-syslog-before.png) | Remote logging form before the destination and event categories were configured. |
| [21-trusted-management-rule.png](../evidence/pfsense-wazuh/2026-12-10/21-trusted-management-rule.png) | Trusted HTTPS management rule and WAN rule list after anti-lockout removal. |
| [22-mobile-local-permission-error.png](../evidence/pfsense-wazuh/2026-12-10/22-mobile-local-permission-error.png) | Mobile browser local-network-permission error; not proof of firewall enforcement. |
| [23-firewall-default-deny-logs.png](../evidence/pfsense-wazuh/2026-12-10/23-firewall-default-deny-logs.png) | Default-deny firewall log entries. |
| [24-https-filter-no-results.png](../evidence/pfsense-wazuh/2026-12-10/24-https-filter-no-results.png) | HTTPS log filter with no matching entries at that stage. |
| [25-firewall-udp-deny-logs.png](../evidence/pfsense-wazuh/2026-12-10/25-firewall-udp-deny-logs.png) | Additional blocked UDP firewall events. |
| [26-tablet-connection-timeout.png](../evidence/pfsense-wazuh/2026-12-10/26-tablet-connection-timeout.png) | Tablet connection timeout; interpret alongside the firewall logs. |
| [27-https-default-deny-logs.png](../evidence/pfsense-wazuh/2026-12-10/27-https-default-deny-logs.png) | Default-deny TCP SYN and UDP entries during HTTPS-access testing. |
| [28-dashboard-not-ready.png](../evidence/pfsense-wazuh/2026-12-10/28-dashboard-not-ready.png) | Wazuh dashboard not ready during startup troubleshooting. |
| [29-services-running.png](../evidence/pfsense-wazuh/2026-12-10/29-services-running.png) | Indexer, manager and dashboard service status after recovery. |
| [30-nat-forwarding-before.png](../evidence/pfsense-wazuh/2026-12-10/30-nat-forwarding-before.png) | VMware NAT forwarding before adding syslog (agent ports present). |
| [31-nat-syslog-forwarding.png](../evidence/pfsense-wazuh/2026-12-10/31-nat-syslog-forwarding.png) | VMware NAT forwarding including UDP 514 for syslog. |
| [32-manager-config-backup.png](../evidence/pfsense-wazuh/2026-12-10/32-manager-config-backup.png) | Wazuh configuration backup and existing agent listener inspection. |
| [33-syslog-listener-validation.png](../evidence/pfsense-wazuh/2026-12-10/33-syslog-listener-validation.png) | Manager validation, restart and UDP 514 listening socket. |
| [34-syslog-packet-capture.png](../evidence/pfsense-wazuh/2026-12-10/34-syslog-packet-capture.png) | Syslog packet capture reaching the guest; endpoint addresses redacted. |
| [35-syslog-listener-log.png](../evidence/pfsense-wazuh/2026-12-10/35-syslog-listener-log.png) | Wazuh log showing allowed syslog sender and UDP 514 listener. |
| [36-decoder-search-troubleshooting.png](../evidence/pfsense-wazuh/2026-12-10/36-decoder-search-troubleshooting.png) | Decoder search command troubleshooting. |
| [37-builtin-pfsense-decoder.png](../evidence/pfsense-wazuh/2026-12-10/37-builtin-pfsense-decoder.png) | Built-in pfSense decoder inspection, not the custom deployed decoder XML. |
| [38-raw-event-extraction.png](../evidence/pfsense-wazuh/2026-12-10/38-raw-event-extraction.png) | Raw-event extraction step; most content removed because it contains identifiers. |
| [39-legacy-decoder-no-match.png](../evidence/pfsense-wazuh/2026-12-10/39-legacy-decoder-no-match.png) | Legacy syslog test with no decoder match. |
| [40-builtin-rule-87701-test.png](../evidence/pfsense-wazuh/2026-12-10/40-builtin-rule-87701-test.png) | Corrected legacy syslog offline test triggering built-in rule 87701. |
| [41-rfc5424-decoder-mismatch.png](../evidence/pfsense-wazuh/2026-12-10/41-rfc5424-decoder-mismatch.png) | Archived RFC5424 message with empty decoder, before custom-decoder success. |
| [42-initial-decoder-config-check.png](../evidence/pfsense-wazuh/2026-12-10/42-initial-decoder-config-check.png) | Initial custom decoder configuration check. |
| [43-initial-decoder-fields.png](../evidence/pfsense-wazuh/2026-12-10/43-initial-decoder-fields.png) | Initial custom decoder field extraction. |
| [44-partial-network-field-test.png](../evidence/pfsense-wazuh/2026-12-10/44-partial-network-field-test.png) | Intermediate decoder test with network fields still missing. |

Live custom rule 100120 alert indexing and the negative `pass` test remain unverified. The recovered authentication alerts and built-in rule 87701 logtest do not close those checks.
