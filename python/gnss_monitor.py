
import csv
import os
from datetime import datetime, timezone

CSV_FILE = "data/gnss_log.csv"
REPORT_FILE = "logs/gnss_monitor_report.txt"

MIN_SATELLITES = 5
MAX_HDOP_WARNING = 5.0


# Read GNSS measurements
with open(CSV_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)
    records = list(reader)


if not records:
    print("No GNSS measurements available.")
    raise SystemExit


# Prepare report directory
os.makedirs("logs", exist_ok=True)


# Monitoring counters
low_satellite_count = 0
high_hdop_count = 0
fix_counts = {}

report = []

report.append("========== GNSS MONITOR REPORT ==========")
report.append(
    "Generated: "
    + datetime.now(timezone.utc).isoformat()
)
report.append("")


# Inspect every measurement
for row in records:

    satellites = int(row["satellites"])
    hdop = float(row["hdop"])
    fix_quality = int(row["fix_quality"])

    fix_counts[fix_quality] = (
        fix_counts.get(fix_quality, 0) + 1
    )

    warnings = []

    if satellites < MIN_SATELLITES:
        warnings.append("LOW SATELLITE COUNT")
        low_satellite_count += 1

    if hdop > MAX_HDOP_WARNING:
        warnings.append("HIGH HDOP")
        high_hdop_count += 1

    if warnings:
        report.append("WARNING: " + ", ".join(warnings))


# Inspect latest measurement
latest = records[-1]

latest_satellites = int(latest["satellites"])
latest_hdop = float(latest["hdop"])
latest_fix = int(latest["fix_quality"])


report.append("")
report.append("--- Latest GNSS Condition ---")
report.append(f"Satellites: {latest_satellites}")
report.append(f"HDOP: {latest_hdop}")
report.append(f"Fix quality: {latest_fix}")


fix_names = {
    1: "AUTONOMOUS GNSS",
    2: "DGPS",
    4: "RTK FIXED",
    5: "RTK FLOAT"
}

fix_status = fix_names.get(latest_fix, "OTHER")

report.append("Fix status: " + fix_status)


if latest_satellites < MIN_SATELLITES:
    report.append("Current warning: LOW SATELLITE COUNT")

if latest_hdop > MAX_HDOP_WARNING:
    report.append("Current warning: HIGH HDOP")

if (
    latest_satellites >= MIN_SATELLITES
    and latest_hdop <= MAX_HDOP_WARNING
):
    report.append("Current geometry condition: ACCEPTABLE")


# Monitoring summary
report.append("")
report.append("--- Monitoring Summary ---")
report.append(f"Total measurements: {len(records)}")
report.append(f"Low satellite warnings: {low_satellite_count}")
report.append(f"High HDOP warnings: {high_hdop_count}")

report.append("")
report.append("--- Fix Quality Counts ---")

for quality, count in sorted(fix_counts.items()):
    report.append(f"Quality {quality}: {count}")

report.append("")
report.append("=========================================")


# Display report
report_text = "\n".join(report)

print(report_text)


# Save report to file
with open(REPORT_FILE, "w") as file:
    file.write(report_text + "\n")

print("\nReport saved to:", REPORT_FILE)
