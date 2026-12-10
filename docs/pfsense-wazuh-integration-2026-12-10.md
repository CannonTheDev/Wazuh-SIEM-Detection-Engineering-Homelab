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
- Add earlier firewall hardening, NAT, syslog, packet-capture and ingestion screenshots; their image files were not available through the conversation export used for this update.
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

These screenshots document decoder/rule development and an offline positive test. They do not establish a passing negative test, live rule 100120 alert generation, or dashboard indexing. Earlier firewall/NAT/ingestion screenshots remain pending attachment recovery.
