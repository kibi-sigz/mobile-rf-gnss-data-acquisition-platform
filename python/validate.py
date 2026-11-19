
import csv
import math
import os
from datetime import datetime, timezone

CSV_FILE = "data/gnss_log.csv"
REPORT_FILE = "logs/gnss_validation_report.txt"

REQUIRED_COLUMNS = [
    "utc_time",
    "latitude",
    "longitude",
    "fix_quality",
    "satellites",
    "hdop",
    "altitude_m"
]

# Check whether the CSV file exists
if not os.path.isfile(CSV_FILE):
    print("ERROR: GNSS CSV file not found.")
    raise SystemExit(1)

os.makedirs("logs", exist_ok=True)

valid_records = 0
invalid_records = 0
errors_found = []

# Record report generation time
generated_time = datetime.now(timezone.utc).isoformat()

# Open and inspect CSV file
with open(CSV_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)

    if not reader.fieldnames:
        print("ERROR: CSV file has no header.")
        raise SystemExit(1)

    missing_columns = [
        column for column in REQUIRED_COLUMNS
        if column not in reader.fieldnames
    ]

    if missing_columns:
        print("ERROR: Missing CSV columns:", missing_columns)
        raise SystemExit(1)

    for row_number, row in enumerate(reader, start=2):
        row_errors = []

        try:
            latitude = float(row["latitude"])
            longitude = float(row["longitude"])
            fix_quality = int(row["fix_quality"])
            satellites = int(row["satellites"])
            hdop = float(row["hdop"])
            altitude = float(row["altitude_m"])

            values = [
                latitude, longitude, hdop, altitude
            ]

            if not all(math.isfinite(value) for value in values):
                row_errors.append("Non-finite numeric value")
            else:
                if not -90 <= latitude <= 90:
                    row_errors.append("Invalid latitude")

                if not -180 <= longitude <= 180:
                    row_errors.append("Invalid longitude")

                if fix_quality < 0:
                    row_errors.append("Invalid fix quality")

                if satellites < 0:
                    row_errors.append("Invalid satellite count")

                if hdop < 0:
                    row_errors.append("Invalid HDOP")

        except (ValueError, TypeError):
            row_errors.append("Missing or non-numeric measurement")

        if row_errors:
            invalid_records += 1
            errors_found.append(
                f"Row {row_number}: {', '.join(row_errors)}"
            )
        else:
            valid_records += 1

# Prepare validation report
report = []

report.append("========== GNSS DATA VALIDATION ==========")
report.append(f"Generated: {generated_time}")
report.append("")
report.append(f"Valid records: {valid_records}")
report.append(f"Invalid records: {invalid_records}")
report.append(f"Total records: {valid_records + invalid_records}")

if invalid_records == 0:
    report.append("")
    report.append("RESULT: All records passed validation.")
else:
    report.append("")
    report.append("RESULT: Some records contain errors.")
    report.append("")
    report.append("--- Errors Found ---")
    report.extend(errors_found)

report.append("")
report.append("==========================================")

# Display report
report_text = "\n".join(report)
print(report_text)

# Save report
with open(REPORT_FILE, "w") as file:
    file.write(report_text + "\n")

print("\nReport saved to:", REPORT_FILE)
