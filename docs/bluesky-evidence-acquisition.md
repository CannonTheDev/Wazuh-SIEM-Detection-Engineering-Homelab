# BlueSky CyberDefenders evidence acquisition

Status through December 3, 2026: **acquired and integrity comparison reported passed; extraction and analysis pending**.

Source: [CyberDefenders BlueSky Ransomware challenge](https://cyberdefenders.org/blueteam-ctf-challenges/bluesky-ransomware/).

| Evidence property | Recorded value |
| --- | --- |
| Archive | 178-BlueSkyRansomware.zip |
| Size | 1,292,275 bytes |
| SHA256 | FD74313CB73753305F98B42D09ED9E09BC370917444CF2C4D3F0C2C5DCDA4BBA |

The conversation records an original archive hash and a matching hash inside Windows Sandbox. This establishes reported copy integrity relative to the acquired archive, not independent publisher authentication. Hashing was not repeated during repository maintenance.

The configured Sandbox disabled networking, clipboard redirection, and vGPU; enabled Protected Client; allocated 4096 MB; and mapped only an evidence input folder read-only to C:\Evidence. The conversation reports that Get-NetAdapter returned no adapters, the evidence folder was accessible, and the archive size and SHA256 matched.

The planned extracted files were BlueSkyRansomware.evtx and BlueSkyRansomware.pcap. Their presence has not been confirmed. Extraction, Windows event-log analysis, network traffic analysis, incident timeline construction, and validation of custom Wazuh rules against the dataset remain pending. No investigation conclusions are claimed.

Only this sanitized acquisition record is published. The archive, extracted dataset, recovered scripts, private host paths, hostnames, usernames, and IP addresses are excluded.

## December 4 follow-up

The status above is the preserved December 3 acquisition record. EVTX access and initial analysis are now supported by inspected screenshots; 469 events were reported. See the [December 4 investigation](2026-12-04-bluesky-investigation.md) for inventory, SQL findings, UTC timeline, PowerShell findings and proposed detections. PCAP inventory/analysis and extracted-file hashes remain pending. The new report retains the explicitly requested incident source IP and built-in SQL account, while omitting private lab identifiers.
