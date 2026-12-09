# pfSense firewall hardening and Wazuh integration — December 8, 2026

## Objective
Restrict firewall management access and integrate network security telemetry into the existing Wazuh SOC homelab.

## Management hardening
- HTTPS management on TCP 443.
- Disabled GUI login autocomplete and administrator IP roaming.
- Retained DNS rebinding and HTTP referer protections.
- Created a logged WAN HTTPS allow rule restricted to the trusted workstation's IPv4 address.
- Removed the automatic anti-lockout rule after establishing the restricted rule.
- Verified management access from the trusted workstation; an untrusted tablet's TCP SYN packets were logged by the default deny rule (tracker 1000000103). Earlier browser permission errors were not firewall evidence.
- SSH was shown disabled during review.

## Telemetry architecture
pfSense WAN → Windows VMware host UDP 514 → VMnet8 NAT port forwarding → Ubuntu Wazuh manager UDP 514.
Existing TCP 1514/1515 agent forwards retained. Windows inbound UDP 514 rule restricted to the firewall source. pfSense remote logging configured for system, firewall and general authentication events, using WAN source address. Internal addresses omitted for public documentation.

## Wazuh recovery and configuration
Indexer initially failed with a startup timeout; later status showed indexer, manager and dashboard active. Backed up ossec.conf to ossec.conf.bak-pfsense. Added a separate syslog remote listener on UDP 514 restricted to the firewall source, retaining secure TCP 1514. Configuration test returned exit code 0. Restarted manager and verified listener using ss. tcpdump confirmed incoming syslog datagrams. JSON archives subsequently showed live filterlog messages from the firewall.

## Decoder troubleshooting
Built-in decoder: 0455-pfsense_decoders.xml, parent pf, program_name filterlog. Original messages omitted hostname; pre-decoding interpreted filterlog[PID] as hostname and no decoder matched. In wazuh-logtest, inserting a hostname before filterlog[PID] produced correct program_name, decoder pf, action block, source/destination IP and ports, protocol, tracker and length. Rule 87701 (level 5, pfSense firewall drop event) matched. Example below uses documentation addresses.

```
Dec  9 03:31:31 pfsense-fw01 filterlog[40743]: 1,6,,1000000103,em0,match,block,in,4,0x0,,64,52284,0,DF,17,udp,63,192.0.2.74,192.0.2.255,36501,15600,43
```

## Validation status
- Restricted management and default-deny logging: verified.
- UDP transport and raw Wazuh archive ingestion: verified.
- Built-in decoder and rule match with corrected test header: verified in logtest.
- Live decoded alerts after header correction: pending confirmation.
- Dashboard search and custom detection tuning: pending.

## Operational considerations
UDP syslog is unauthenticated and unencrypted; keep it on a trusted lab network. Reserve management and forwarding addresses to avoid DHCP changes. Prefer a dedicated management interface in a future design. Monitor archive disk usage and retention. Broadcast UDP drops are routine noise, not evidence of an attack. No raw screenshots or private addresses included in this public write-up.
