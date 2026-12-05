# SOC alert automation

Reconstructed Python and Bash implementation of the completed Wazuh SOC automation work. Historical results: **10,981 alerts, 237 high priority, 0 parser errors, approximately 3 seconds**; the reported hourly run on **December 5, 2026 at 16:00 UTC** exported **237** and completed. See [evidence and its limits](evidence/validation.md).

## Provenance and labeled changes

The available source conversation returned only its final five turns and four image attachments, with no older cursor or original script bodies. Therefore these scripts implement the described behavior; they are **reconstructed, not verbatim recovered or confirmed identical to the deployed files**. Historical results must not be attributed to this code without rerunning it in the lab.

Reconstruction choices: high severity means level >=10; P1 is 13–16, P2 10–12, P3 7–9, P4 0–6; extraction uses explicit structured field names; report retention is more than 30 full days (`-mtime +30`). The original exact thresholds, field coverage and retention duration could not be recovered. Additional hardening in this version: schema validation with nonzero failure on malformed records, CSV formula protection, exclusive report creation, private permissions, temporary snapshot cleanup, unique report suffixes and minimal cron status output. These are labeled implementation changes, not historical claims.

## Files and data flow

| File | Purpose |
| --- | --- |
| alert_parser.py | Stream JSON-lines; count valid alerts, levels and parser errors |
| alert_triage.py | Summarize high-severity rule IDs and existing MITRE technique metadata |
| ioc_extractor.py | Extract structured IP, username, process and hash leads |
| alert_priority.py | Apply the reconstructed P1–P4 severity policy |
| alert_report.py | Export high-severity records to private JSON and CSV |
| run_pipeline.sh | Lock, snapshot, run five stages, retain reports and log completion |
| config/sudoers.example | One exact privileged read with a placeholder account |
| config/crontab.example | Hourly user-crontab entry |

Wazuh alerts.json → private snapshot → parser → triage → indicator extraction → prioritization → JSON/CSV reports. Every stage reads the same snapshot. MITRE values are copied from alert metadata, not inferred. Extracted indicators are investigation leads, not proof of compromise. Reports and execution logs can contain sensitive identifiers; they remain local and ignored by Git.

## Ubuntu setup

Requires Bash, Python 3 (standard library only), sudo, flock, find and GNU coreutils. Verify the absolute paths shown in the examples on the target host. Use a dedicated unprivileged local account, substituted everywhere for `SOC_USER`. Copy this directory to `/home/SOC_USER/SOC-Automation`, owned by that account. Do not run the entire pipeline as root.

As the dedicated account, prepare the directory before configuring cron:

```bash
cd /home/SOC_USER/SOC-Automation
chmod 700 .
mkdir -p reports
chmod 700 reports
chmod 700 run_pipeline.sh
chmod 600 *.py
```

An administrator should use `visudo -f /etc/sudoers.d/soc-automation` to install the substituted command-specific example, and validate it with `visudo -cf /etc/sudoers.d/soc-automation`. The file must be root-owned with mode 0440. The allowed source file and its parent directories must remain administrator-controlled. The account can read the complete alert file by design; do not broaden authorization to `ALL`, shells, Python or wildcard arguments.

Run `bash ./run_pipeline.sh` manually as the dedicated account. Inspect its private log and report counts. Confirm that `sudo -n /usr/bin/cat /var/ossec/logs/alerts/alerts.json > /dev/null` succeeds without interaction. If it fails, fix the exact sudo policy rather than placing a password in a script.

Use `crontab -e` for the same account and append the substituted line from `config/crontab.example`, preserving existing entries. The report directory must already exist because cron opens its redirect before starting Bash. Confirm `systemctl is-active cron`; after the next hour inspect `reports/cron.log`, the corresponding execution log, and JSON/CSV outputs. Cron uses the daemon's timezone; pipeline names and timestamps use UTC.

## Locking, retention and limits

- A nonblocking flock protects snapshot creation, all stages and cleanup; an overlapping run skips. The lock file is not deleted or included in retention.
- Snapshot reads are shared across stages, but copying an actively written Wazuh file is not a transactional filesystem snapshot. Rotation or a partial final line can produce an incomplete view or a failed parse. The script fails visibly on invalid records; it does not silently discard them as a successful report.
- Each run rereads the available alert file. There is no cursor, deduplication, durable queue or exactly-once processing. Repeated alerts and reports are expected, and rotated historical files are not processed.
- Report/log retention is configured but **retention cleanup was not tested**. It selects only named generated files at the report directory's top level. Review candidates without `-delete` before enabling in a real deployment.
- `cron.log` is excluded from retention and grows indefinitely. Log rotation is not configured in this version. Administrator-managed rotation remains follow-up work.
- A crash or power loss can leave a private temporary snapshot; EXIT cleanup cannot handle SIGKILL. Restrict and inspect the report directory.
- Reporting and aggregation use memory proportional to selected records or unique indicators. Large-file performance has not been measured for this reconstruction.
- JSON/CSV outputs are not a transactional pair if disk writes fail. Treat a run as complete only when its completion marker exists; a failed run can leave partial outputs.
- No automated remediation, host isolation, blocking or incident closure is implemented. Analyst review remains required.

## Publication boundaries

Only source, configuration examples, documentation and sanitized text evidence belong in Git. Do not add reports, snapshots, raw event data, personal usernames, hostnames, IPs or unsanitized screenshots. `.gitignore` is a safeguard, not a sanitizer; inspect staged changes before every publication. Existing repository content is preserved, and the separate BlueSky investigation is not used as automation test evidence.
