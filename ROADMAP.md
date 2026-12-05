# Roadmap

- Recover and sanitize the deployed XML for rules 100100 and 100101. Capture decoded events for 4624, 4625, and 4104.
- Capture the 100100 positive alert and run both negative-control cases. Record false-positive tuning and validate against a representative dataset.
- Build and validate privileged group membership detection. Proposed rule `100102` covers events 4728, 4732, and 4756 with [T1098.007 – Additional Local or Domain Groups](https://attack.mitre.org/techniques/T1098/007/) as the proposed mapping.
- Build and validate Security log clearing detection. Event 1102 and [T1070.001 – Clear Windows Event Logs](https://attack.mitre.org/techniques/T1070/001/) are reference points for that milestone.


## BlueSky follow-up — December 4, 2026

- Complete [BlueSky investigation evidence gaps](docs/2026-12-04-bluesky-investigation.md), including full UTC records, PCAP analysis and ransomware execution verification.
- Implement and validate proposed rules 100106–100109; these remain unimplemented and untested.
