# Validation and evidence

Latest: [December 3 test matrix](docs/2026-12-03-test-matrix.md). The records below are retained historical evidence. The older audit-policy notes contain additional 100100 negative-test observations; those results apply to the 60-second configuration, not the latest reported 120-second window.

| Case | Expected result | Recorded result |
| --- | --- | --- |
| 100100 positive | Generate enough controlled 4625 events to meet the deployed rule’s threshold and observe rule 100100. | Reported pass in the prior conversation. Original event and alert evidence unavailable. |
| 100100 negative | Test a successful logon and, in a separate clean window, failures below the deployed threshold. Verify ingestion and absence of rule 100100 for those windows. | No evidence available. |
| 100101 positive | Observe rule 100101 for a matching script block. | One dashboard hit confirmed from the screenshot. Triggering script block and decoded 4104 record unavailable. |
| 100101 negative | Run a benign script block that does not match the deployed rule. Confirm 4104 ingestion and absence of rule 100101 in the same window. | No evidence available. |

For future captures, record the active rule revision, time window, query, source event IDs, and alert count. For a negative case, retain evidence that the input reached Wazuh along with the zero-hit query for the target rule.

## Rule 100101 dashboard evidence

The Wazuh Threat Hunting dashboard shows one hit for rule `100101` on December 2, 2026. The result row shows severity level 10. The manager name, agent name, and account avatar are redacted.

![Wazuh Threat Hunting showing one level-10 alert for rule 100101](wazuh-rule-100101-alert.png)
