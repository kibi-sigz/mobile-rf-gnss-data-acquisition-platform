
import subprocess
import sys
from datetime import datetime, timezone

SCRIPTS = [
    ("GNSS Analysis", "gnss_analyze.py"),
    ("GNSS Quality Report", "gnss_quality_report.py"),
    ("GNSS Monitoring", "gnss_monitor.py"),
    ("GNSS Data Validation", "validate.py")
]

print("\n========== GNSS PIPELINE ==========")
print("Started:", datetime.now(timezone.utc).isoformat())

results = []

for name, script in SCRIPTS:

    print(f"\nRunning: {name}")
    print("-" * 40)

    result = subprocess.run(
        [sys.executable, script],
        capture_output=True,
        text=True
    )

    if result.stdout:
        print(result.stdout)

    if result.returncode == 0:
        print(f"STATUS: {name} completed successfully")
        results.append((name, "SUCCESS"))
    else:
        print(f"STATUS: {name} FAILED")

        if result.stderr:
            print("ERROR:")
            print(result.stderr)

        results.append((name, "FAILED"))

print("\n========== PIPELINE SUMMARY ==========")

for name, status in results:
    print(f"{name}: {status}")

successful = sum(
    1 for name, status in results
    if status == "SUCCESS"
)

failed = len(results) - successful

print("\nSuccessful tasks:", successful)
print("Failed tasks:", failed)

print("Finished:", datetime.now(timezone.utc).isoformat())
print("======================================")
