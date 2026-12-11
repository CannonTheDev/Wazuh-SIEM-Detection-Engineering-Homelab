# December 11 pfSense Suricata and Wazuh screenshots

[Pipeline configuration and validation](../../../docs/2026-12-11-pfsense-suricata-pipeline.md)

| Screenshot | Evidence |
| --- | --- |
| [1](01-rule-feed-options.png) | Available signature feeds |
| [2](02-global-and-notification-settings.png) | Global settings and notifications |
| [3](03-rule-update-settings.png) | Rule update settings |
| [4](04-et-open-download-confirmation.png) | Downloaded Emerging Threats Open ruleset |
| [5](05-wan-rule-categories-top.png) | WAN rule categories, top |
| [6](06-wan-rule-categories-middle.png) | WAN rule categories, middle |
| [7](07-wan-rule-categories-bottom.png) | WAN rule categories, bottom |
| [8](08-ja3-and-pgsql-startup-errors.png) | Original JA3 and PostgreSQL startup errors |
| [9](09-ja3-parser-before-change.png) | JA3/JA3S fingerprint setting before the fix |
| [10](10-pgsql-parser-before-change.png) | PostgreSQL parser setting before the fix |
| [11](11-startup-and-30485-rules-loaded.png) | Successful startup with 30,485 rules and no failures |
| [12](12-pfsense-icmp-alerts.png) | pfSense alert view for SID 1000001 |
| [13](13-wazuh-archive-ingestion.png) | Forwarded Suricata syslog in Wazuh archives |
| [14](14-wazuh-decoder-logtest.png) | Wazuh Logtest decoding fields |
| [15](15-wazuh-rule-100131-logtest.png) | Wazuh Logtest matching rule 100131 at level 3 |
| [16](16-wazuh-five-live-alerts.png) | Five live dashboard alerts for rule 100131 |
