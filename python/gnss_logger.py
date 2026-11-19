import serial
import pynmea2
import csv
import os

PORT = "/dev/ttyACM0"
BAUDRATE = 9600

CSV_FILE = "data/gnss_log.csv"



os.makedirs("data", exist_ok=True)

file_exists = os.path.isfile(CSV_FILE)

with open(CSV_FILE, "a", newline="") as file:
    writer = csv.writer(file)

    if not file_exists:
        writer.writerow([
            "utc_time",
            "latitude",
            "longitude",
            "fix_quality",
            "satellites",
            "hdop",
            "altitude_m"
        ])


with serial.Serial(PORT, BAUDRATE, timeout=2) as gps:
    with open(CSV_FILE, "a", newline="") as file:

        writer = csv.writer(file)

        print("Connected to ZED-F9P")
        print("Recording GNSS data...")
        print("Press CTRL+C to stop.\n")

        while True:
            line = gps.readline().decode(
                "ascii", errors="replace"
            ).strip()

            if line.startswith("$") and "GGA" in line:
                try:
                    msg = pynmea2.parse(line)
                    fix_quality = int(msg.gps_qual)

                    if fix_quality > 0:

                        row = [
                            str(msg.timestamp),
                            msg.latitude,
                            msg.longitude,
                            fix_quality,
                            msg.num_sats,
                            msg.horizontal_dil,
                            msg.altitude
                        ]

                        writer.writerow(row)
                        file.flush()

                        print("GNSS record saved:", row)

                except (pynmea2.ParseError, ValueError, TypeError):
                    print("Invalid or incomplete NMEA sentence")
