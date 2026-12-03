# December 2, 2026 SOC homelab progress

## Windows telemetry and PowerShell

- Configured the Advanced Audit Policy GPO for Windows Security auditing. A Security event 4728 reached Wazuh and matched built-in rule `60159`, confirming the live collection and built-in rule path for the tested event.
- Validated custom PowerShell rule `100101`. The existing project evidence records one indexed level-10 alert on December 2 for suspicious PowerShell script execution. The detection uses PowerShell Script Block Logging telemetry (event 4104).
- The 4728 negative control produced the expected result: the baseline event was visible through built-in rule `60159`, while no custom privileged-group alert was reported for the negative control. The disposable test account was cleaned up.

## Custom rule specifications

| Rule | Parent rules | Match criteria | Severity and ATT&CK | Validation |
| --- | --- | --- | --- | --- |
| `100102` | `60154`, `60159`, `60167` | Group-member addition event IDs `4728`, `4732`, or `4756`, with privileged target-group SID filtering | Level 12, `T1098.007` | Final rule syntax passed. A live positive alert on the final custom rule remains pending. |
| `100103` | `60117` | Security log cleared, Windows event `1102` | Level 12, `T1070.001` | Proposed. Deployment and alert validation remain unconfirmed. |

The rule table captures the December 2 specifications. Verbatim custom XML and the exact privileged SID filter were unavailable in the reviewed material.

## Replay and service health

- The generic JSON replay followed a different decoder path from a live Windows EventChannel record. That replay could help inspect the input but could not establish that the Windows parent chain or final rule `100102` would match in production ingestion.
- The Wazuh manager, indexer, and dashboard services were reported active. Earlier inventory warnings remain unresolved.
- The remaining functional check for `100102` is to correlate a live privileged-group addition, its matching Windows event and target-group SID, and the resulting indexed rule `100102` alert. The built-in `60159` match establishes the baseline used in that comparison.

Evidence is summarized in text. Host, domain, account, and lab-specific SID values are omitted.
