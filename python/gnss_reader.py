
import serial
import pynmea2

PORT = "/dev/ttyACM0"
BAUDRATE = 9600

with serial.Serial(PORT, BAUDRATE, timeout=2) as gps:

    print("Connected to ZED-F9P")
    print("Waiting for GGA messages...\n")

    while True:
        line = gps.readline().decode(
            "ascii", errors="replace"
        ).strip()

        if line.startswith("$") and "GGA" in line:
            try:
                msg = pynmea2.parse(line)

                fix_quality = int(msg.gps_qual)

                print("=" * 40)

                if fix_quality > 0:
                    print("GNSS STATUS: FIX VALID")
                    print("UTC Time:", msg.timestamp)
                    print("Latitude:", msg.latitude)
                    print("Longitude:", msg.longitude)
                    print("Fix Quality:", fix_quality)
                    print("Satellites Used:", msg.num_sats)
                    print("HDOP:", msg.horizontal_dil)
                    print(
                        "Altitude:",
                        msg.altitude,
                        msg.altitude_units
                    )
                else:
                    print("GNSS STATUS: NO VALID FIX")
                    print("Fix Quality:", fix_quality)

            except (pynmea2.ParseError, ValueError, TypeError):
                print("Invalid or incomplete NMEA sentence")
