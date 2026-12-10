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
- Add sanitized screenshots and exact deployed decoder XML.
