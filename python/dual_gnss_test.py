
#!/usr/bin/env python3

import csv
import os
import re
import threading
import time
from datetime import datetime, timezone

import serial

# --------------------------------------------------
# Configuration
# --------------------------------------------------

PORTS = {
    "USB": "/dev/ttyACM0",
    "UART": "/dev/serial0",
}

BAUDRATE = 38400
DURATION_SECONDS = 60
OUTPUT_DIR = "data"

stop_event = threading.Event()
csv_lock = threading.Lock()

os.makedirs(OUTPUT_DIR, exist_ok=True)

filename = os.path.join(
    OUTPUT_DIR,
    f"dual_gnss_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv"
)

FIELDS = [
    "interface",
    "pi_utc_arrival",
    "monotonic_ns",
    "gnss_utc",
    "latitude",
    "longitude",
    "fix_quality",
    "satellites",
    "hdop",
    "altitude_m",
    "raw_sentence",
]


# --------------------------------------------------
# NMEA parsing
# --------------------------------------------------

def convert_coordinate(value, hemisphere):
    if not value:
        return None

    degrees_digits = 2 if hemisphere in ("N", "S") else 3

    degrees = float(value[:degrees_digits])
    minutes = float(value[degrees_digits:])

    coordinate = degrees + minutes / 60.0

    if hemisphere in ("S", "W"):
        coordinate = -coordinate

    return coordinate


def parse_gga(sentence):
    sentence = sentence.strip()

    if not sentence.startswith("$") or "*" not in sentence:
        return None

    body, checksum_text = sentence[1:].split("*", 1)

    try:
        checksum = 0
        for character in body:
            checksum ^= ord(character)

        expected = int(checksum_text[:2], 16)

        if checksum != expected:
            return None

        fields = body.split(",")

        if not fields[0].endswith("GGA") or len(fields) < 12:
            return None

        return {
            "gnss_utc": fields[1],
            "latitude": convert_coordinate(fields[2], fields[3]),
            "longitude": convert_coordinate(fields[4], fields[5]),
            "fix_quality": int(fields[6] or 0),
            "satellites": int(fields[7] or 0),
            "hdop": float(fields[8] or 0),
            "altitude_m": float(fields[9] or 0),
        }

    except (ValueError, IndexError):
        return None


# --------------------------------------------------
# Interface reader
# --------------------------------------------------

def reader(interface, port, writer):
    try:
        with serial.Serial(
            port=port,
            baudrate=BAUDRATE,
            bytesize=serial.EIGHTBITS,
            parity=serial.PARITY_NONE,
            stopbits=serial.STOPBITS_ONE,
            timeout=1
        ) as connection:

            print(f"[{interface}] Connected to {port}")

            while not stop_event.is_set():

                raw = connection.readline()

                if not raw:
                    continue

                arrival_monotonic = time.monotonic_ns()

                arrival_utc = datetime.now(
                    timezone.utc
                ).isoformat(timespec="milliseconds")

                sentence = raw.decode(
                    "ascii", errors="replace"
                ).strip()

                if not sentence.startswith("$"):
                    continue

                if not sentence.split(",")[0].endswith("GGA"):
                    continue

                parsed = parse_gga(sentence)

                if parsed is None:
                    print(f"[{interface}] Invalid GGA/checksum")
                    continue

                row = {
                    "interface": interface,
                    "pi_utc_arrival": arrival_utc,
                    "monotonic_ns": arrival_monotonic,
                    **parsed,
                    "raw_sentence": sentence,
                }

                with csv_lock:
                    writer.writerow(row)

                print(
                    f"[{interface}] "
                    f"UTC={parsed['gnss_utc']} "
                    f"Fix={parsed['fix_quality']} "
                    f"Sats={parsed['satellites']} "
                    f"HDOP={parsed['hdop']}"
                )

    except serial.SerialException as error:
        print(f"[{interface}] Serial error: {error}")

    except Exception as error:
        print(f"[{interface}] Unexpected error: {error}")


# --------------------------------------------------
# Main experiment
# --------------------------------------------------

def main():

    print("\nDUAL GNSS INTERFACE EXPERIMENT")
    print("--------------------------------")
    print(f"Duration: {DURATION_SECONDS} seconds")
    print(f"Output: {filename}\n")

    with open(filename, "w", newline="") as csvfile:

        writer = csv.DictWriter(
            csvfile,
            fieldnames=FIELDS
        )

        writer.writeheader()

        threads = []

        for interface, port in PORTS.items():

            thread = threading.Thread(
                target=reader,
                args=(interface, port, writer),
                daemon=True
            )

            threads.append(thread)
            thread.start()

        try:
            time.sleep(DURATION_SECONDS)

        except KeyboardInterrupt:
            print("\nExperiment interrupted.")

        finally:
            stop_event.set()

            for thread in threads:
                thread.join(timeout=3)

    print("\nExperiment finished.")
    print(f"Results saved to: {filename}")


if __name__ == "__main__":
    main()
