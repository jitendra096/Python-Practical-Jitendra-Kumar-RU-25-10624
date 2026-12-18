# Name: Himanshu Kumar
# Roll Number: RU-25-10585
# Unit: 4
# Question Number: 4.1 - Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
import os
import re

LOG_FILE = "server.log"
REPORT_FILE = "report.txt"
AUDIT_FILE = "audit.txt"

SAMPLE_LOGS = [
    "2026-12-10 08:00:01 INFO Server started successfully on port 8080",
    "2026-12-10 08:02:14 INFO Database connection pool initialized",
    "2026-12-10 08:05:33 WARNING High memory usage detected on node-1",
    "2026-12-10 08:06:10 INFO User login successful for user admin",
    "2026-12-10 08:09:42 ERROR Failed to connect to payment gateway timeout",
    "2026-12-10 08:11:05 INFO Retry scheduled for payment gateway",
    "2026-12-10 08:14:21 WARNING Slow query detected in orders table",
    "2026-12-10 08:15:40 INFO Cache warmed up successfully",
    "2026-12-10 08:18:19 ERROR Database deadlock detected on transaction 402",
    "2026-12-10 08:20:00 INFO Health check passed on node-1",
    "2026-12-10 08:22:45 WARNING Disk space at 82 percent on node-2",
    "2026-12-10 08:25:12 INFO User logout successful for user guest",
    "2026-12-10 08:28:30 ERROR Unhandled exception in report generator module",
    "2026-12-10 08:30:01 INFO Scheduled backup job started",
    "2026-12-10 08:33:15 INFO Scheduled backup job completed successfully",
    "2026-12-10 08:36:44 WARNING API rate limit approaching threshold",
    "2026-12-10 08:39:02 ERROR Timeout while fetching external webhook",
    "2026-12-10 08:42:18 INFO Health check passed on node-2",
    "2026-12-10 08:45:50 WARNING SSL certificate expires in 14 days",
    "2026-12-10 08:50:11 INFO Metrics flushed to monitoring server",
]


def ensure_sample_log():
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", encoding="utf-8") as f:
            for line in SAMPLE_LOGS:
                f.write(line + "\n")


def main():
    ensure_sample_log()

    severity_counts = Counter({"INFO": 0, "WARNING": 0, "ERROR": 0})
    word_counter = Counter()
    total_lines = 0
    total_words = 0
    total_chars = 0

    with open(LOG_FILE, "r", encoding="utf-8") as f:
        for line in f:
            total_lines += 1
            total_chars += len(line)
            words = line.split()
            total_words += len(words)

            for sev in severity_counts:
                if f" {sev} " in line:
                    severity_counts[sev] += 1

            # Extract message words (lowercase alphabetic) for frequency analysis
            msg_words = re.findall(r"[a-zA-Z]{3,}", line.lower())
            word_counter.update(msg_words)

    top_5_words = word_counter.most_common(5)

    report_lines = [
        "=" * 50,
        "  SERVER LOG ANALYSIS REPORT",
        "=" * 50,
        f"Source File     : {LOG_FILE}",
        f"Total Lines     : {total_lines}",
        f"Total Words     : {total_words}",
        f"Total Characters: {total_chars}",
        "",
        "Severity Breakdown:",
        f"  INFO    : {severity_counts['INFO']}",
        f"  WARNING : {severity_counts['WARNING']}",
        f"  ERROR   : {severity_counts['ERROR']}",
        "",
        "Top 5 Most Frequent Words:",
    ]
    for word, count in top_5_words:
        report_lines.append(f"  {word:<15}: {count}")

    report_text = "\n".join(report_lines) + "\n"

    # Write report (overwrite mode 'w')
    with open(REPORT_FILE, "w", encoding="utf-8") as rf:
        rf.write(report_text)

    # Append execution timestamp to audit log (append mode 'a')
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(AUDIT_FILE, "a", encoding="utf-8") as af:
        af.write(f"[{timestamp}] Analyzed {LOG_FILE} ({total_lines} lines) -> wrote {REPORT_FILE}\n")

    print(report_text)
    print(f"Report saved to '{REPORT_FILE}' and execution logged to '{AUDIT_FILE}'.")


if __name__ == "__main__":
    main()
