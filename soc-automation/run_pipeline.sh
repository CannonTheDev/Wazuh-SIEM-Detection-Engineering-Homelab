#!/bin/bash
# Reconstructed final snapshot/locking design; see README.md.
set -Eeuo pipefail
umask 077
export PATH=/usr/bin:/bin
BASE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
cd "$BASE"
mkdir -p reports
chmod 700 reports
exec 9>reports/.pipeline.lock
if ! /usr/bin/flock -n 9; then
    echo 'SOC AUTOMATION SKIPPED: another run holds the lock'
    exit 0
fi
RUN_ID="$(date -u +%Y%m%d_%H%M%S)_$$"
LOG="reports/automation_${RUN_ID}.log"
exec 3>&1
exec >>"$LOG" 2>&1
SNAPSHOT=""
cleanup() {
    result=$?
    trap - EXIT
    if [[ -n "$SNAPSHOT" ]]; then rm -f -- "$SNAPSHOT"; fi
    if (( result != 0 )); then
        echo "SOC AUTOMATION FAILED: exit $result"
        echo "SOC AUTOMATION FAILED: see $LOG" >&3
    fi
    exit "$result"
}
trap cleanup EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
echo "SOC AUTOMATION STARTED: $(date -u --iso-8601=seconds)"
SNAPSHOT="$(mktemp "$BASE/reports/.alerts.XXXXXXXX.jsonl")"
# Only this exact read is privileged. Shell redirection runs as the service user.
/usr/bin/sudo -n /usr/bin/cat /var/ossec/logs/alerts/alerts.json >"$SNAPSHOT"
# All stages consume the same private snapshot. Live-file rotation/partial final
# records are still possible; parser errors fail the run rather than hide loss.
/usr/bin/python3 alert_parser.py "$SNAPSHOT"
/usr/bin/python3 alert_triage.py "$SNAPSHOT"
/usr/bin/python3 ioc_extractor.py "$SNAPSHOT"
/usr/bin/python3 alert_priority.py "$SNAPSHOT"
/usr/bin/python3 alert_report.py "$SNAPSHOT" --output-prefix "reports/soc_report_${RUN_ID}"
# Reconstructed retention: only generated files, more than 30 full days old.
/usr/bin/find "$BASE/reports" -maxdepth 1 -type f \( -name 'soc_report_*.json' -o -name 'soc_report_*.csv' -o -name 'automation_*.log' \) -mtime +30 -delete
echo 'SOC AUTOMATION COMPLETED'
date -u
echo "SOC AUTOMATION COMPLETED: $RUN_ID" >&3
