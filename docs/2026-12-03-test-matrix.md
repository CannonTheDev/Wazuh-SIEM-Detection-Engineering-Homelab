# Test matrix through December 3, 2026

## Physical endpoint closeout

SOC-LAPTOP-01 is complete for controlled testing. Reported December 3, 2026 dashboard evidence records two rule 100104 alerts at level 5 and one rule 100105 alert at level 12. Both detections use Sysmon Event 1 and map to T1059.001 and T1059.003. See the [phase closeout](physical-endpoint-soc-laptop-01.md) for evidence provenance and controlled-testing limitations. Negative testing is reported complete, but case-level supporting records remain unavailable. No incident dataset validation is claimed; BlueSky remains a separate investigation. The historical records below are preserved.


These are recorded lab results, not tests rerun during repository maintenance. Existing December 2 records are retained.

| Rule / check | Positive result | Negative / control result | Remaining verification |
| --- | --- | --- | --- |
| 100100, historical 60-second rule | Repeated failed logons produced level 10 | One or three failures, and five spread over 90 seconds, produced only built-in 60122 in recorded windows | Retest current 120-second configuration; historical 90-second control does not establish a negative result for the new window |
| 100101 | Controlled Invoke-Expression test recorded 4104 and indexed level-10 alert; December 3 summary reports validated | Exact benign input, window, and alert result unavailable in retrieved material | Capture matched and benign 4104 records against the exact current XML |
| 100102 | Before refinement, Domain Admins addition produced built-in 60159 level 12; final custom-rule positive test pending | Ordinary group addition produced 4728 and 60141 level 5 with no initial 100102 | Final positive and regression tests |
| 100103 | No completed validation available | No completed validation available | Confirm deployment and validate safely |
| 100104 | December 3 summary reports PowerShell-to-CMD detection validated and tuned from level 10 to 5 | Positive/negative testing reported by owner; case-level commands and outcomes unavailable | Preserve exact XML and paired source-event / alert records |
| 100105 | [Supplied Sysmon Event 1 alert](2026-12-03-rule-100105-evidence.md) confirms level 12 for PowerShell spawning CMD to echo a certutil keyword; this did not execute certutil.exe | No case-level negative-test evidence supplied | Obtain exact XML and negative-test ingestion / zero-hit evidence; broader utility behavior remains untested by this record |
| Second Windows endpoint / telemetry | Owner reports NAT forwarding, endpoint deployment, PowerShell 4104 and Sysmon Event 1 progress | Detailed per-endpoint control records unavailable | Add sanitized event/alert captures |
| BlueSky archive integrity | Conversation records matching original and Sandbox SHA256 and size | Network-adapter query returned no adapters per conversation | Extraction and forensic analysis pending |

Historical detailed results come from [audit-policy-and-validation.md](audit-policy-and-validation.md). For each future test record the rule revision, timestamp/time zone, input, source-event ingestion, matching alert ID/level, and expected versus observed result. A negative test needs proof of ingestion and the corresponding zero-hit rule query.
