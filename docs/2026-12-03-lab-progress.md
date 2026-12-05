# December 3, 2026 lab progress

## Physical endpoint closeout

SOC-LAPTOP-01 is complete for controlled testing. Reported December 3, 2026 dashboard evidence records two rule 100104 alerts at level 5 and one rule 100105 alert at level 12. Both detections use Sysmon Event 1 and map to T1059.001 and T1059.003. See the [phase closeout](physical-endpoint-soc-laptop-01.md) for evidence provenance and controlled-testing limitations. Negative testing is reported complete, but case-level supporting records remain unavailable. No incident dataset validation is claimed; BlueSky remains a separate investigation. The historical records below are preserved.


## Infrastructure and telemetry
The lab owner reports VMware NAT port forwarding and network troubleshooting completed, with a second Windows endpoint (a physical Windows 11 system) added alongside the Active Directory server. PowerShell Script Block Logging (Event 4104) and Sysmon process creation (Event 1) were brought into the detection workflow. Private hostnames, usernames, and IP addresses are omitted.

## Detection development
| Rule | Detection | Reported level | Status through December 3 |
| --- | --- | --- | --- |
| 100100 | Repeated failed authentication | 10 | Previously validated at 60 seconds; current 120-second window needs retesting |
| 100101 | Suspicious PowerShell | 10 | Reported validated |
| 100102 | Privileged group modification | 12 | Final validation pending |
| 100103 | Security log clearing | 12 | Validation pending; latest deployment state not independently verified |
| 100104 | PowerShell spawning CMD | 5 | Reported validated; severity reduced from 10 to 5 |
| 100105 | Suspicious utility indicators | 12 | Reported validated |

Positive and negative testing formed part of the work. See the [test matrix](2026-12-03-test-matrix.md) for the distinction between recorded historical results, summary-reported validation, and missing detailed evidence.

## Exact configuration gap
The retrieved conversation exposes only its latest five turns, with no older-history cursor. Its summary supplies rule purposes, levels, and statuses but not the latest XML. The repository's existing 100100–100103 files are preserved historical artifacts; 100100 still uses 60 seconds. They must not be represented as the latest deployed configuration. The exact latest local_rules.xml for 100100–100105 remains pending receipt from the manager or a full conversation export. No substitute rules have been invented.

## BlueSky investigation
Evidence acquisition and SHA256 comparison in an offline Windows Sandbox are recorded in the [evidence acquisition note](bluesky-evidence-acquisition.md). Extraction, event-log analysis, network analysis, and testing the custom rules against the dataset remain pending.

## Evidence provenance
This update records the lab owner's December 3 report and the available conversation summary. It is not a fresh execution of the lab tests. New public documentation uses generic system roles and contains no private network or account identifiers. No dataset, recovered scripts, or new raw screenshots are included.
