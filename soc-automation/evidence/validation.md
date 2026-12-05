# Sanitized validation evidence

## Historical manual validation

The user supplied these historical results: **10,981 alerts processed, 237 high-priority alerts, 0 parser errors, approximately 3 seconds**. The retrieved final conversation corroborates the alert counts and runtime. A complete manual-run capture containing the parser-error count was not available for direct inspection. These are lab observations, not a benchmark of the reconstructed code.

## Scheduled run — December 5, 2026

The final attached terminal screenshot was inspected during reconstruction. Selected lines transcribed below omit usernames, hostnames, endpoint identifiers and alert details. No original image or raw report is published.

```text
=== SOC REPORT GENERATED ===
High severity alerts exported: 237
JSON Report: reports/soc_report_20261205_160013.json
CSV Report: reports/soc_report_20261205_160013.csv
=== SOC AUTOMATION COMPLETED ===
Sat Dec 5 04:00:13 PM UTC 2026
```

The conversation identifies this as the hourly scheduled **16:00 UTC** run (10:00 AM CST), completed at **16:00:13 UTC**. The screenshot directly supports export count and completion time. It is not an independent scheduler audit, proof of retention cleanup, or a new run of the reconstructed implementation.

## Physical endpoint work

Existing repository documentation already covers rules 100104 (PowerShell spawning CMD, tuned to level 5) and 100105 (utility indicators, level 12), Sysmon Event 1 and mappings T1059.001/T1059.003. It is preserved without inventing missing XML. See [existing endpoint documentation](../../docs/physical-endpoint-soc-laptop-01.md) and [sanitized 100105 evidence](../../docs/2026-12-03-rule-100105-evidence.md). The benign 100105 test echoed a utility keyword; it did not execute that utility or establish malicious activity. Detailed negative-test evidence remains unavailable.

BlueSky is a separate investigation; no BlueSky validation or remediation is claimed for this automation.
