
import csv
import statistics
from collections import Counter

CSV_FILE = "data/gnss_log.csv"


# Read GNSS measurements
with open(CSV_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)
    records = list(reader)


# Check for available data
if not records:
    print("No GNSS data available.")
    raise SystemExit


# Extract measurements
satellites = [int(row["satellites"]) for row in records]
hdop = [float(row["hdop"]) for row in records]
fix_quality = [int(row["fix_quality"]) for row in records]


# Calculate statistics
total_records = len(records)
average_satellites = statistics.mean(satellites)
average_hdop = statistics.mean(hdop)

minimum_hdop = min(hdop)
maximum_hdop = max(hdop)


# Count fix quality occurrences
fix_counts = Counter(fix_quality)


# Classify HDOP quality
if average_hdop < 1:
    hdop_status = "Excellent"
elif average_hdop < 2:
    hdop_status = "Good"
elif average_hdop < 5:
    hdop_status = "Moderate"
elif average_hdop < 10:
    hdop_status = "Poor"
else:
    hdop_status = "Very Poor"


# Display report
print("\n========== GNSS QUALITY REPORT ==========")

print("\nDATASET")
print("Total measurements:", total_records)

print("\nSATELLITE PERFORMANCE")
print("Average satellites:", round(average_satellites, 2))

print("\nHDOP PERFORMANCE")
print("Average HDOP:", round(average_hdop, 2))
print("Minimum HDOP:", round(minimum_hdop, 2))
print("Maximum HDOP:", round(maximum_hdop, 2))
print("Overall geometry assessment:", hdop_status)

print("\nFIX QUALITY DISTRIBUTION")

for quality, count in sorted(fix_counts.items()):
    percentage = (count / total_records) * 100

    print(
        f"Quality {quality}: "
        f"{count} measurements "
        f"({percentage:.2f}%)"
    )

print("\n=========================================")
