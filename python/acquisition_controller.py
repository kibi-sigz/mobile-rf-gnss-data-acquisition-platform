#!/usr/bin/env python3

import csv
import json
import os
import socket
import subprocess
import threading
import time
from datetime import datetime, timezone
from pathlib import Path

# --------------------------------------------------
# CONFIGURATION
# --------------------------------------------------

PROJECT_DIR = Path(__file__).resolve().parent.parent
DATA_DIR = PROJECT_DIR / "data"

GNSS_DIR = DATA_DIR / "gnss"
SDR_DIR = DATA_DIR / "sdr"

GPSD_HOST = "127.0.0.1"
GPSD_PORT = 2947

RTL_POWER = "/usr/local/bin/rtl_power"

DURATION = 30
FREQUENCY_RANGE = "88M:108M:100k"
GAIN = "40"
REPORT_INTERVAL = "1"

# --------------------------------------------------
# OUTPUT FILES
# --------------------------------------------------

GNSS_DIR.mkdir(parents=True, exist_ok=True)
SDR_DIR.mkdir(parents=True, exist_ok=True)

SESSION = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")

GNSS_FILE = GNSS_DIR / f"combined_gnss_{SESSION}.csv"
RF_FILE = SDR_DIR / f"combined_rf_{SESSION}.csv"
LOG_FILE = DATA_DIR / f"acquisition_{SESSION}.log"

stop_event = threading.Event()

# --------------------------------------------------
# LOGGING
# --------------------------------------------------

def log(message):
    timestamp = datetime.now(timezone.utc).isoformat()
    line = f"[{timestamp}] {message}"

    print(line, flush=True)

    with open(LOG_FILE, "a") as file:
        file.write(line + "\n")


# --------------------------------------------------
# GNSS ACQUISITION THROUGH GPSD
# --------------------------------------------------

def gnss_worker():

    fields = [
        "host_utc",
        "host_monotonic_s",
        "gnss_utc",
        "latitude",
        "longitude",
        "altitude_m",
        "fix_mode",
        "speed_mps",
        "track_deg",
        "epx_m",
        "epy_m",
        "epv_m"
    ]

    try:
        sock = socket.create_connection(
            (GPSD_HOST, GPSD_PORT),
            timeout=5
        )

        sock.settimeout(2)
        sock.sendall(b'?WATCH={"enable":true,"json":true};\n')

        buffer = b""
        records = 0

        with sock, open(GNSS_FILE, "w", newline="") as file:

            writer = csv.DictWriter(file, fieldnames=fields)
            writer.writeheader()

            log("GNSS worker connected to GPSD")

            while not stop_event.is_set():

                try:
                    chunk = sock.recv(4096)

                    if not chunk:
                        break

                    buffer += chunk

                    while b"\n" in buffer:

                        raw, buffer = buffer.split(b"\n", 1)

                        try:
                            message = json.loads(raw.decode("utf-8"))

                        except (UnicodeDecodeError, json.JSONDecodeError):
                            continue

                        if message.get("class") != "TPV":
                            continue

                        mode = message.get("mode", 0)

                        # Only record fixes with valid position
                        if mode < 2:
                            continue

                        row = {
                            "host_utc": datetime.now(timezone.utc).isoformat(),
                            "host_monotonic_s": time.monotonic(),
                            "gnss_utc": message.get("time"),
                            "latitude": message.get("lat"),
                            "longitude": message.get("lon"),
                            "altitude_m": message.get("alt"),
                            "fix_mode": mode,
                            "speed_mps": message.get("speed"),
                            "track_deg": message.get("track"),
                            "epx_m": message.get("epx"),
                            "epy_m": message.get("epy"),
                            "epv_m": message.get("epv")
                        }

                        writer.writerow(row)
                        file.flush()

                        records += 1

                        log(
                            f"GNSS fix {records}: "
                            f"mode={mode}, "
                            f"lat={row['latitude']}, "
                            f"lon={row['longitude']}"
                        )

                except socket.timeout:
                    continue

        log(f"GNSS worker finished: {records} valid fixes")

    except Exception as error:
        log(f"GNSS ERROR: {error}")


# --------------------------------------------------
# SDR ACQUISITION
# --------------------------------------------------

def sdr_worker():

    command = [
        RTL_POWER,
        "-f", FREQUENCY_RANGE,
        "-g", GAIN,
        "-i", REPORT_INTERVAL,
        "-e", f"{DURATION}s",
        str(RF_FILE)
    ]

    log("Starting RTL-SDR acquisition")
    log("Command: " + " ".join(command))

    start_monotonic = time.monotonic()

    try:
        process = subprocess.Popen(
            command,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
            text=True,
            bufsize=1
        )

        def read_stderr():
            for line in process.stderr:
                log("RTL_POWER: " + line.strip())

        stderr_thread = threading.Thread(
            target=read_stderr,
            daemon=True
        )

        stderr_thread.start()

        while process.poll() is None:

            if stop_event.wait(0.2):
                process.terminate()
                break

        process.wait()
        stderr_thread.join(timeout=2)

        elapsed = time.monotonic() - start_monotonic

        log(
            f"RTL-SDR finished: exit={process.returncode}, "
            f"elapsed={elapsed:.3f}s"
        )

    except Exception as error:
        log(f"SDR ERROR: {error}")


# --------------------------------------------------
# MAIN CONTROLLER
# --------------------------------------------------

def main():

    log("======================================")
    log("MOBILE RF AND GNSS ACQUISITION")
    log(f"Session: {SESSION}")
    log(f"Duration: {DURATION} seconds")
    log("======================================")

    gnss_thread = threading.Thread(
        target=gnss_worker,
        daemon=True
    )

    gnss_thread.start()

    # Allow GNSS connection to initialize
    time.sleep(2)

    try:
        sdr_worker()

    except KeyboardInterrupt:
        log("Keyboard interrupt received")

    finally:
        stop_event.set()
        gnss_thread.join(timeout=5)

        log("Acquisition session completed")
        log(f"GNSS output: {GNSS_FILE}")
        log(f"RF output: {RF_FILE}")
        log(f"Session log: {LOG_FILE}")


if __name__ == "__main__":
    main()
