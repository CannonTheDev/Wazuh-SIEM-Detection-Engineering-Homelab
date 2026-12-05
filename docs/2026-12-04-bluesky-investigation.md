# BlueSky ransomware investigation — December 4, 2026

## Status and provenance

Initial Windows event investigation completed; network analysis, ransomware execution confirmation, and detection implementation remain pending. Investigation work date: December 4, 2026 (America/Chicago). Incident timestamps below concern April 23, 2024, not the work date.

Sources: the lab owner's requested handoff, the available final five turns of “Build Detection Pipeline,” four attached screenshots inspected during this update, and the existing [acquisition record](bluesky-evidence-acquisition.md). The history reader returned no older-history cursor. Raw EVTX/PCAP files were not acquired or reprocessed during this repository update. Counts and account/source details below are reported findings rather than independently recomputed results.

## Evidence acquisition and isolated analysis

The previously recorded archive is `178-BlueSkyRansomware.zip`, 1,292,275 bytes, SHA256:

```text
FD74313CB73753305F98B42D09ED9E09BC370917444CF2C4D3F0C2C5DCDA4BBA
```

The original and Sandbox copies reportedly matched. This supports copy integrity, not independent publisher authentication; no new hash calculation was performed here.

The isolated Windows Sandbox disabled networking, clipboard redirection and vGPU, enabled Protected Client, allocated 4096 MB, and exposed only an evidence input folder read-only. The earlier check reported no network adapters. Historical logs were queried as data; commands found in them were not executed.

| Artifact | Inventory and current status |
| --- | --- |
| ZIP archive | Acquisition, size and SHA256 recorded above; not published |
| `BlueSkyRansomware.evtx` | Extraction/access supported by screenshot queries; 469 total Windows events reported; exact file size and extracted-file hash unavailable |
| `BlueSkyRansomware.pcap` | Named in the evidence plan; independent inventory, size, hash and packet analysis still pending |
| Four conversation screenshots | Visually inspected; configuration XML, event timeline, routine PowerShell and suspicious PowerShell views; images omitted from publication |

## SQL authentication findings

- 44 failed SQL logins were reported, targeting the built-in `sa` account from `87.96.21.84`.
- Four successful SQL logins were reported.
- The available timeline screenshot shows MSSQLSERVER event 18456 failures interleaved with event 18454 entries reported as successful logins. It exposes three success timestamps; the fourth successful login's timestamp and full event details are unavailable.
- The count of 469 is a total event count, not Windows Event ID 469.
- The source IP is an incident-dataset indicator, not attribution to a person or proof that it remains malicious today. The visible screenshots do not independently establish the account/source fields for all four successes.

The sequence supports a password-guessing investigation followed by successful authentication. Correlation of each success to the same account, source and SQL instance still requires full records.

## UTC incident timeline

The configuration XML explicitly contains UTC `SystemTime` values. Other screenshot timestamps are displayed locally. The same configuration events appear at 05:00:12 locally and 10:00:12Z in XML, supporting a five-hour conversion for these displayed incident events. Converted entries are marked approximate because their XML timestamps and subsecond precision were not retrieved; do not infer the original host's geographic timezone.

| April 23, 2024 UTC | Provider / event | Finding | Time evidence |
| --- | --- | --- | --- |
| ~09:59:54Z | MSSQLSERVER / 18456 | Repeated failed authentication; 44 failures reported for the investigation | Converted from 04:59:54 local; screenshot is not a complete count |
| ~09:59:54Z | MSSQLSERVER / 18454 | Successful login reported, interleaved with failures | Converted local display |
| ~10:00:11Z | MSSQLSERVER / 18454 | Successful login reported | Converted local display |
| 10:00:12.2381131Z | MSSQLSERVER / 15457 | `show advanced options`: 0 → 1 | Explicit XML UTC; record 3044 |
| 10:00:12.2845769Z | MSSQLSERVER / 15457 | `xp_cmdshell`: 0 → 1 | Explicit XML UTC; record 3045 |
| ~10:00:28Z | MSSQLSERVER / 18454 | Successful login reported | Converted local display |
| ~10:01:17Z | PowerShell / 600 | Three visible provider-activity entries | Converted local display; message bodies unavailable |
| ~10:01:18Z | PowerShell / 400 | Engine becomes Available; unusual MSFConsole host | Converted from 05:01:18 local |
| Unknown | MSSQLSERVER / 18454 | Fourth reported successful login | Timestamp not recovered; not assigned an invented time |

Enabling `xp_cmdshell` is a configuration change that permits OS command execution through SQL Server. It does not itself prove a command was executed. The suspicious PowerShell event follows approximately 66 seconds later; temporal proximity does not independently establish causation.

## PowerShell events 400 and 600

The inspected event 400 screenshot shows:

| Field | Observed value |
| --- | --- |
| HostName | `MSFConsole` |
| HostVersion | `0.1` |
| HostApplication | `winlogon.exe` |
| EngineVersion | `5.1.19041.4291` |
| PreviousEngineState → NewEngineState | None → Available |
| SequenceNumber | 17 |
| CommandName, CommandType, ScriptName, CommandPath, CommandLine | Blank in the displayed record |

The engine version above is transcribed directly from the inspected screenshot.

The unusual host name and reported application support suspected Metasploit-related PowerShell activity. They do not independently prove Metasploit execution, process injection, a malicious winlogon binary, or ransomware execution. Blank command fields do not establish that no commands ran.

Event 600 is visible in the timeline at 05:01:17 local. Its full messages and host fields were not available, so an MSFConsole association for event 600 remains unconfirmed. Do not copy the event 400 fields onto event 600.

A separate April 20 screenshot shows event 400 with `ConsoleHost` and a simple `Write-Host` command. Event 400 alone is not a malicious indicator.

## Proposed detections — UNIMPLEMENTED

All four IDs are proposals only: no deployable XML, deployment, test pass or validated alert is claimed. Existing rules 100100–100105 and their historical evidence are preserved.

| Proposed ID | Purpose | Suggested level | Requirements before implementation/validation |
| --- | --- | --- | --- |
| 100106 | Repeated SQL authentication failures | 10 | Decode MSSQLSERVER 18456; choose and test a threshold/window; correlate source, target account and instance |
| 100107 | Successful SQL login after repeated failures | 12 | Confirm 18454 message semantics and fields; correlate success to the prior account/source/instance; test ordering and expiration |
| 100108 | `xp_cmdshell` enabled | 12 | Match MSSQLSERVER 15457 with exact setting and 0 → 1 transition; distinguish advanced-options-only changes and disabling |
| 100109 | Suspicious MSFConsole PowerShell host | 12 | Confirm decoded PowerShell 400 HostName; evaluate event 600 only after its full fields are recovered; compare routine ConsoleHost activity |

For each proposal: confirm collection and decoded field names, check ID collisions on the manager, create positive and benign negative fixtures, test correlation boundaries where applicable, validate alert output, tune false positives, and record the exact XML and results before claiming implementation. The observed 44 failures are evidence, not a chosen detection threshold.

## Pending work and limits

- Recover the complete event inventory, extracted-file hashes, original UTC XML timestamps, and full authentication fields; reconcile all 44 failures and four successes.
- Read event 600 message bodies and correlate provider activity to event 400 using available host/runspace identifiers.
- Complete the pending historical-log search for encoded commands, Base64 conversion, download functions, Invoke-Expression, WebClient and execution-policy bypass; no result for that search was available.
- Determine whether `xp_cmdshell` actually executed commands; correlate process/script telemetry if present.
- Inventory and analyze the PCAP for relevant flows, timing and payload/download evidence. No C2, transfer or network conclusion is established yet.
- Investigate ransomware execution and impact; the challenge title alone is not evidence that encryption occurred in these records.
- Implement, test and tune proposed rules 100106–100109.
- Obtain approved sanitized screenshots if image publication is still desired.

## Publication scope

Only narrative findings and the previously recorded hash are published. No raw challenge archive, EVTX, PCAP, recovered payload, secret, private hostname, private account identifier or workstation path is included. The explicitly requested dataset indicator `87.96.21.84` and built-in SQL account `sa` are retained.

Screenshot upload was blocked by automatic approval review because sanitization was not sufficiently established; no screenshot is included. This report uses inspected text findings with private identifiers omitted. Missing earlier conversation detail and raw artifacts limit completeness; this is an interim investigation record.
