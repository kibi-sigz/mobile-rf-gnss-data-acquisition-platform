#!/usr/bin/env python3

import csv
from pathlib import Path
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from collections import Counter

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

PROJECT = Path(__file__).resolve().parent.parent

GNSS_DIR = PROJECT / "data" / "gnss"
SDR_DIR = PROJECT / "data" / "sdr"
OUTPUT_DIR = PROJECT / "data" / "combined"

LOCAL_TIMEZONE = ZoneInfo("Europe/Saratov")
MAX_MATCH_DIFFERENCE = 1.5  # seconds

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def parse_gnss_time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def parse_rf_time(date_value, time_value):
    local_time = datetime.strptime(
        f"{date_value.strip()} {time_value.strip()}",
        "%Y-%m-%d %H:%M:%S"
    )

    return local_time.replace(
        tzinfo=LOCAL_TIMEZONE
    ).astimezone(timezone.utc)


def main():

    # Find matching files from the same acquisition session
    gnss_files = {
        p.stem.replace("combined_gnss_", ""): p
        for p in GNSS_DIR.glob("combined_gnss_*.csv")
    }

    rf_files = {
        p.stem.replace("combined_rf_", ""): p
        for p in SDR_DIR.glob("combined_rf_*.csv")
    }

    sessions = sorted(set(gnss_files) & set(rf_files))

    if not sessions:
        raise SystemExit("ERROR: No matching GNSS and RF session files found.")

    session = sessions[-1]

    gnss_file = gnss_files[session]
    rf_file = rf_files[session]

    print("GNSS:", gnss_file)
    print("RF:  ", rf_file)

    # --------------------------------------------------
    # LOAD VALID GNSS FIXES
    # --------------------------------------------------

    fixes = []

    with open(gnss_file, newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:

            if not row.get("gnss_utc"):
                continue

            if int(row.get("fix_mode") or 0) < 2:
                continue

            if not row.get("latitude") or not row.get("longitude"):
                continue

            fixes.append({
                "time": parse_gnss_time(row["gnss_utc"]),
                "latitude": row["latitude"],
                "longitude": row["longitude"],
                "altitude_m": row.get("altitude_m", ""),
                "fix_mode": row["fix_mode"],
                "speed_mps": row.get("speed_mps", ""),
                "track_deg": row.get("track_deg", ""),
                "epx_m": row.get("epx_m", ""),
                "epy_m": row.get("epy_m", ""),
                "epv_m": row.get("epv_m", "")
            })

    if not fixes:
        raise SystemExit("ERROR: No valid GNSS fixes found.")

    fixes.sort(key=lambda item: item["time"])

    print("\nValid GNSS fixes:", len(fixes))
    print("First GNSS UTC:", fixes[0]["time"].isoformat())
    print("Last GNSS UTC: ", fixes[-1]["time"].isoformat())

    # --------------------------------------------------
    # LOAD RF ROWS
    # --------------------------------------------------

    with open(rf_file, newline="") as file:
        rf_rows = [
            row for row in csv.reader(file)
            if len(row) >= 7
        ]

    if not rf_rows:
        raise SystemExit("ERROR: No RF measurements found.")

    bin_count = max(len(row) - 6 for row in rf_rows)

    # --------------------------------------------------
    # OUTPUT STRUCTURE
    # --------------------------------------------------

    base_fields = [
        "rf_local_timestamp",
        "rf_timestamp_utc",
        "gnss_timestamp_utc",
        "gnss_delta_s",
        "latitude",
        "longitude",
        "altitude_m",
        "fix_mode",
        "speed_mps",
        "track_deg",
        "epx_m",
        "epy_m",
        "epv_m",
        "frequency_low_hz",
        "frequency_high_hz",
        "frequency_step_hz",
        "samples"
    ]

    bin_fields = [
        f"power_bin_{i:03d}_dbm"
        for i in range(bin_count)
    ]

    output_file = OUTPUT_DIR / f"rf_gnss_aligned_{session}.csv"

    matched = 0
    unmatched = 0
    differences = []
    reporting_times = set()
    rows_per_report = Counter()

    # --------------------------------------------------
    # MATCH RF ROWS TO GNSS FIXES
    # --------------------------------------------------

    with open(output_file, "w", newline="") as file:

        writer = csv.DictWriter(
            file,
            fieldnames=base_fields + bin_fields
        )

        writer.writeheader()

        for rf in rf_rows:

            try:
                rf_time = parse_rf_time(rf[0], rf[1])
            except ValueError:
                continue

            reporting_times.add(rf_time)
            rows_per_report[rf_time] += 1

            nearest = min(
                fixes,
                key=lambda fix: abs(
                    (fix["time"] - rf_time).total_seconds()
                )
            )

            delta = (
                nearest["time"] - rf_time
            ).total_seconds()

            row = {
                "rf_local_timestamp": f"{rf[0].strip()} {rf[1].strip()}",
                "rf_timestamp_utc": rf_time.isoformat(),
                "gnss_timestamp_utc": "",
                "gnss_delta_s": "",
                "latitude": "",
                "longitude": "",
                "altitude_m": "",
                "fix_mode": "",
                "speed_mps": "",
                "track_deg": "",
                "epx_m": "",
                "epy_m": "",
                "epv_m": "",
                "frequency_low_hz": rf[2].strip(),
                "frequency_high_hz": rf[3].strip(),
                "frequency_step_hz": rf[4].strip(),
                "samples": rf[5].strip()
            }

            if abs(delta) <= MAX_MATCH_DIFFERENCE:

                row.update({
                    "gnss_timestamp_utc": nearest["time"].isoformat(),
                    "gnss_delta_s": delta,
                    "latitude": nearest["latitude"],
                    "longitude": nearest["longitude"],
                    "altitude_m": nearest["altitude_m"],
                    "fix_mode": nearest["fix_mode"],
                    "speed_mps": nearest["speed_mps"],
                    "track_deg": nearest["track_deg"],
                    "epx_m": nearest["epx_m"],
                    "epy_m": nearest["epy_m"],
                    "epv_m": nearest["epv_m"]
                })

                matched += 1
                differences.append(abs(delta))

            else:
                unmatched += 1

            for i, value in enumerate(rf[6:]):
                row[bin_fields[i]] = value.strip()

            writer.writerow(row)

    # --------------------------------------------------
    # SUMMARY
    # --------------------------------------------------

    print("\n========== ALIGNMENT RESULTS ==========")
    print("RF measurement rows:", len(rf_rows))
    print("RF reporting events:", len(reporting_times))
    print("GNSS matched rows:", matched)
    print("Unmatched RF rows:", unmatched)

    print("\nRows per RF reporting event:")
    print(Counter(rows_per_report.values()))

    if differences:
        print("\nMean absolute timestamp difference:",
              round(sum(differences) / len(differences), 6), "seconds")

        print("Maximum absolute timestamp difference:",
              round(max(differences), 6), "seconds")

    print("\nOutput:", output_file)
    print("=======================================")


if __name__ == "__main__":
    main()
