# pfSense Network Security Homelab — December 7, 2026

## Objective
Deploy a dedicated physical firewall platform for future network segmentation, firewall policy testing and Wazuh SIEM integration.

## Deployment and troubleshooting
- Booted the pfSense installer on a Dell laptop. Investigated installer I/O errors using disk enumeration, partition inspection (`gpart show`), installation log inspection and kernel messages. USB disconnect/reconnect was observed; root cause was not conclusively established.
- Identified a 1 TB Kioxia NVMe, a 512 GB Micron NVMe and a 30 GB installer USB. Selected only the 1 TB disk for installation, using GPT and single-disk ZFS stripe (no redundancy). The second disk was not selected.
- Installer reported post-installation setup complete; system booted into pfSense CE 2.9.2-RELEASE as displayed by the console.

## Network validation
- Detected Intel I219-LM Ethernet interface `em0`; assigned WAN with DHCP from existing home router.
- Verified IPv4 internet connectivity with three successful ICMP replies from 8.8.8.8, zero packet loss, average RTT 16.352 ms.
- `ifconfig em0` confirmed active Ethernet link at 100 Mbps full duplex.
- Accessed web management interface from existing home network and completed setup wizard (step 9 of 9).
- WAN uses private upstream addressing; RFC1918 blocking was unchecked and bogon blocking checked. DHCP retained. UTC and default NTP were recommended; final persisted values not independently verified.

## Architecture
Existing home router -> Dell pfSense WAN (em0). Only one detected Ethernet interface; no separate protected LAN currently configured. FortiGate 40F and TP-Link Omada ER605 v2.6 are available for future lab design, not yet integrated.

## Security and next steps
- Verify unique administrator password and firewall filtering status; restrict HTTPS management to trusted management clients, avoid public exposure.
- Verify software updates and back up configuration securely.
- Add compatible second NIC or design VLAN topology with appropriate equipment before enabling routed lab segmentation.
- Configure and validate pfSense syslog ingestion into Wazuh, then test firewall detections.
- Document evidence with sensitive identifiers redacted. No screenshots included in this commit; no claim of completed LAN segmentation or SIEM integration.
