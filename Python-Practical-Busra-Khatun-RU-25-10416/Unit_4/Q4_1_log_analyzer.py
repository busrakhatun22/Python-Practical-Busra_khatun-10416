# Name: Busra Khatun
# ERP Number: RU-25-10416
# Unit: 4
# Question Number: 4.1
# Multi-File Log Analyzer & Report Generator

from collections import Counter
from datetime import datetime
from pathlib import Path
import re

folder = Path(__file__).parent
log_file = folder / "server.log"
report_file = folder / "report.txt"
audit_file = folder / "audit.txt"

sample_lines = [
    "2026-12-01 09:00:00 INFO Server started successfully",
    "2026-12-01 09:05:00 INFO User login successful",
    "2026-12-01 09:10:00 WARNING High memory usage detected",
    "2026-12-01 09:15:00 ERROR Database connection failed",
    "2026-12-01 09:20:00 INFO Database connection restored",
    "2026-12-01 09:25:00 INFO User requested dashboard",
    "2026-12-01 09:30:00 WARNING Slow network response",
    "2026-12-01 09:35:00 INFO Report generated successfully",
    "2026-12-01 09:40:00 ERROR File not found",
    "2026-12-01 09:45:00 INFO File uploaded successfully",
    "2026-12-01 09:50:00 INFO User logout successful",
    "2026-12-01 09:55:00 WARNING Disk space is low",
    "2026-12-01 10:00:00 INFO Backup started",
    "2026-12-01 10:05:00 INFO Backup completed",
    "2026-12-01 10:10:00 ERROR Permission denied",
    "2026-12-01 10:15:00 INFO Service checked",
    "2026-12-01 10:20:00 WARNING CPU usage is high",
    "2026-12-01 10:25:00 INFO Service running normally",
    "2026-12-01 10:30:00 INFO New user registered",
    "2026-12-01 10:35:00 ERROR Request timed out"
]

# Write mode creates the sample log file.
with open(log_file, "w", encoding="utf-8") as file:
    file.write("\n".join(sample_lines) + "\n")

with open(log_file, "r", encoding="utf-8") as file:
    lines = file.readlines()

severity_count = {"INFO": 0, "WARNING": 0, "ERROR": 0}
all_words = []
for line in lines:
    match = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
    if match:
        severity_count[match.group(1)] += 1
    all_words.extend(re.findall(r"[A-Za-z]+", line.lower()))

top_words = Counter(all_words).most_common(5)
total_words = len(all_words)
total_characters = sum(len(line) for line in lines)

report = [
    "SERVER LOG ANALYSIS REPORT",
    "==========================",
    f"Total lines: {len(lines)}",
    f"Total words: {total_words}",
    f"Total characters: {total_characters}",
    "",
    "Severity counts:"
]
for severity, count in severity_count.items():
    report.append(f"{severity}: {count}")
report.extend(["", "Top 5 frequent words:"])
for word, count in top_words:
    report.append(f"{word}: {count}")

with open(report_file, "w", encoding="utf-8") as file:
    file.write("\n".join(report))

with open(audit_file, "a", encoding="utf-8") as file:
    file.write(f"Analysis executed at {datetime.now().isoformat(timespec='seconds')}\n")

print("\n".join(report))
print(f"\nCreated: {log_file.name}, {report_file.name}, {audit_file.name}")
