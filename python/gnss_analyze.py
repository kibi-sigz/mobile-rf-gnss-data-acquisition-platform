
import csv
import statistics
import math

CSV_FILE = "data/gnss_log.csv"

# Read GNSS data from CSV
with open(CSV_FILE, "r", newline="") as file:
    reader = csv.DictReader(file)
    records = list(reader)

# Check whether measurements exist
if not records:
    print("No GNSS records found.")
    raise SystemExit

# Extract and convert measurements
satellites = [int(row["satellites"]) for row in records]
hdop_values = [float(row["hdop"]) for row in records]
fix_qualities = [int(row["fix_quality"]) for row in records]
altitudes = [float(row["altitude_m"]) for row in records]

latitudes = [float(row["latitude"]) for row in records]
longitudes = [float(row["longitude"]) for row in records]

# Calculate satellite statistics
average_satellites = statistics.mean(satellites)

# Calculate HDOP statistics
average_hdop = statistics.mean(hdop_values)
minimum_hdop = min(hdop_values)
maximum_hdop = max(hdop_values)

# Calculate altitude statistics
average_altitude = statistics.mean(altitudes)

# Count fix quality occurrences
fix_counts = {}

for quality in fix_qualities:
    fix_counts[quality] = fix_counts.get(quality, 0) + 1

# Calculate position statistics
average_latitude = statistics.mean(latitudes)
average_longitude = statistics.mean(longitudes)

minimum_latitude = min(latitudes)
maximum_latitude = max(latitudes)

minimum_longitude = min(longitudes)
maximum_longitude = max(longitudes)

latitude_range = maximum_latitude - minimum_latitude
longitude_range = maximum_longitude - minimum_longitude

# Approximate coordinate variation in metres
mean_latitude_rad = math.radians(average_latitude)

latitude_variation_m = latitude_range * 111320

longitude_variation_m = (
    longitude_range * 111320 * math.cos(mean_latitude_rad)
)

# Display analysis
print("\n========== GNSS DATA ANALYSIS ==========")

print("\n--- General ---")
print("Total measurements:", len(records))

print("\n--- Satellite Statistics ---")
print("Average satellites:", round(average_satellites, 2))

print("\n--- HDOP Statistics ---")
print("Average HDOP:", round(average_hdop, 2))
print("Minimum HDOP:", round(minimum_hdop, 2))
print("Maximum HDOP:", round(maximum_hdop, 2))

print("\n--- Altitude Statistics ---")
print("Average altitude:", round(average_altitude, 2), "m")

print("\n--- Fix Quality Distribution ---")
for quality, count in sorted(fix_counts.items()):
    print(f"Fix quality {quality}: {count} measurements")

print("\n--- Position Statistics ---")
print("Latitude range:", round(latitude_range, 7), "degrees")
print("Longitude range:", round(longitude_range, 7), "degrees")

print("\n--- Approximate Position Variation ---")
print("North-South range:", round(latitude_variation_m, 2), "m")
print("East-West range:", round(longitude_variation_m, 2), "m")

print("\n========================================")
