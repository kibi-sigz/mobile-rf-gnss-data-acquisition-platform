import csv
import matplotlib.pyplot as plt
from datetime import datetime

FILE = "stationary_gnss_10min_20261206_192028_analysis.csv"

with open(FILE, newline="") as f:
    rows = list(csv.DictReader(f))

times = [
    datetime.fromisoformat(r["gnss_timestamp_utc"].replace("Z", "+00:00"))
    for r in rows
]

north = [float(r["north_from_mean_m"]) for r in rows]
east = [float(r["east_from_mean_m"]) for r in rows]
distance = [float(r["distance_from_mean_m"]) for r in rows]
eph = [float(r["eph_m"]) for r in rows]
epv = [float(r["epv_m"]) for r in rows]

# 1. North displacement over time
plt.figure(figsize=(12, 5))
plt.plot(times, north)
plt.axhline(0, linestyle="--")
plt.title("Stationary GNSS: North Displacement Over Time")
plt.xlabel("UTC Time")
plt.ylabel("North displacement (m)")
plt.grid(True)
plt.tight_layout()
plt.savefig("01_north_displacement.png", dpi=150)

# 2. East displacement over time
plt.figure(figsize=(12, 5))
plt.plot(times, east)
plt.axhline(0, linestyle="--")
plt.title("Stationary GNSS: East Displacement Over Time")
plt.xlabel("UTC Time")
plt.ylabel("East displacement (m)")
plt.grid(True)
plt.tight_layout()
plt.savefig("02_east_displacement.png", dpi=150)

# 3. Horizontal position scatter
plt.figure(figsize=(7, 7))
plt.scatter(east, north, s=12)
plt.scatter(0, 0, marker="x", s=100, label="Mean position")
plt.title("Stationary GNSS: Horizontal Position Scatter")
plt.xlabel("East displacement (m)")
plt.ylabel("North displacement (m)")
plt.axis("equal")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("03_horizontal_scatter.png", dpi=150)

# 4. Distance from mean over time
plt.figure(figsize=(12, 5))
plt.plot(times, distance)
plt.title("Stationary GNSS: Distance From Mean Position")
plt.xlabel("UTC Time")
plt.ylabel("Horizontal distance (m)")
plt.grid(True)
plt.tight_layout()
plt.savefig("04_distance_from_mean.png", dpi=150)

# 5. Receiver uncertainty over time
plt.figure(figsize=(12, 5))
plt.plot(times, eph, label="Horizontal uncertainty (eph)")
plt.plot(times, epv, label="Vertical uncertainty (epv)")
plt.title("GNSS Receiver-Reported Position Uncertainty")
plt.xlabel("UTC Time")
plt.ylabel("Estimated uncertainty (m)")
plt.grid(True)
plt.legend()
plt.tight_layout()
plt.savefig("05_receiver_uncertainty.png", dpi=150)

print("VISUALIZATION COMPLETE")
print("Observations:", len(rows))
print("Generated graphs:")
for name in [
    "01_north_displacement.png",
    "02_east_displacement.png",
    "03_horizontal_scatter.png",
    "04_distance_from_mean.png",
    "05_receiver_uncertainty.png"
]:
    print(name)
