# pfSense firewall detection engineering — December 10, 2026

Wazuh 4.14.11 received pfSense syslog via UDP 514 through VMware NAT forwarding. A custom RFC5424 decoder extracted action, direction, interface, rule ID, protocol, source and destination addresses and ports. Rule 100120 (level 5) detected blocked traffic; rule 100121 (level 10) detected blocked TCP/443 traffic to the firewall management address. Both were verified in live alerts and the dashboard (21 hits for 100121 in the observed window).

## Correlation
Rule 100122 (level 12) correlates 100121 with frequency 10, timeframe 60, same_srcip and different_srcport. Initial Logtest: ten identical events escalated; five did not; five events each from two sources did not escalate; two batches of five separated by 65 seconds did not escalate. After tuning, ten identical source-port events remained level 10, while ten events with distinct source ports escalated to level 12. Source-port diversity is a heuristic, not connection deduplication or proof of malicious activity. Source separation and timeframe tests were performed before tuning.

## Deployment limitation
Live correlation validation deferred: the physical test computer is explicitly permitted HTTPS management access by the WAN firewall rule. Preserve that rule to avoid lockout. Live validation of 100122 remains pending.

## Evidence
Screenshots of decoder output, live dashboard, correlation tests, and firewall configuration were captured during the lab; image upload is separate.
