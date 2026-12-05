# SOC-LAPTOP-01 — completed physical endpoint phase

## Completion and scope

The physical Windows endpoint SOC-LAPTOP-01 phase is complete for controlled homelab testing. Work includes Wazuh agent deployment, Sysmon installation, PowerShell logging, process-creation monitoring, custom rules 100104 and 100105, severity tuning, and reported positive and negative testing. This closeout documents existing results; no endpoint tests were rerun for this update.

## Detection behavior

| Rule | Behavior | Final level | Telemetry | MITRE ATT&CK |
| --- | --- | --- | --- | --- |
| 100104 | PowerShell spawning CMD | 5, reduced from 10 | Sysmon Event ID 1, process creation | T1059.001 — PowerShell; T1059.003 — Windows Command Shell |
| 100105 | PowerShell spawning CMD with suspicious utility indicators | 12 | Sysmon Event ID 1, process creation | T1059.001 — PowerShell; T1059.003 — Windows Command Shell |

The lower baseline severity reflects that PowerShell-to-CMD execution can be legitimate. Utility indicators receive higher priority but still require command-line and process context. PowerShell Event 4104 collection is also reported complete; these two process-creation detections use Sysmon Event 1.

Exact deployed XML remains unavailable in the repository. This behavior summary does not reconstruct rule conditions, keyword lists, or parent-rule relationships.

## December 3, 2026 dashboard evidence

The lab owner reports the following dashboard evidence for SOC-LAPTOP-01 on December 3, 2026:

| Rule | Alert level | Dashboard alert count |
| --- | --- | --- |
| 100104 | 5 | 2 |
| 100105 | 12 | 1 |

These are the reported counts for the observed dashboard view, not lifetime totals or accuracy measurements. The original dashboard screenshot, complete query, and time-window boundaries were not available for independent inspection during this update; no replacement screenshot is fabricated.

The existing [sanitized rule 100105 record](2026-12-03-rule-100105-evidence.md) separately supports a Sysmon Event 1 match at level 12. Its process timestamp is December 4, 2026 at 01:58:31.913 UTC, equivalent to December 3 at 19:58:31.913 CST. Its UTC index date therefore differs from the local dashboard date. The record's firedtimes value is not used to infer dashboard totals.

## Controlled testing and limitations

- Positive and negative testing are reported complete for the physical endpoint phase. Case-level negative-test commands, ingestion records, and zero-hit queries are not available in the retrieved evidence.
- The preserved 100105 positive test ran CMD to echo text containing certutil. It exercised a utility-keyword match; it did not execute certutil.exe or establish malicious activity.
- The dashboard counts support the reported alert and severity outcomes within the observed view. They do not measure detection coverage, false-positive rate, recall, or production effectiveness.
- Exact deployed XML and paired source-event/alert captures remain useful reproducibility artifacts. Completion of this phase does not close those evidence gaps.
- No incident dataset validation is claimed. Rules 100104 and 100105 have not been established here as validated against BlueSky or another incident dataset.

## Separate BlueSky investigation

BlueSky remains a separate incident-response workstream. Its [existing investigation report](2026-12-04-bluesky-investigation.md) is retained for historical continuity, and its findings and proposed rules do not constitute validation of this physical endpoint phase.

## Related records

- [December 3 progress](2026-12-03-lab-progress.md)
- [Test matrix and evidence gaps](2026-12-03-test-matrix.md)
- [Validation index](../VALIDATION.md)
