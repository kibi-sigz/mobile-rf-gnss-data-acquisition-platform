import csv
import matplotlib.pyplot as plt
from pathlib import Path

folder = Path.home() / "RF_GNSS_DATA" / "experiment_02"
files = list(folder.glob("*fft.csv"))

if len(files) != 1:
    raise SystemExit(
        f"Expected exactly one FFT CSV file, found {len(files)}: {files}"
    )

fft_file = files[0]

frequency = []
north = []
east = []

with open(fft_file, newline="") as f:
    reader = csv.DictReader(f)

    for row in reader:
        frequency.append(float(row["frequency_hz"]))
        north.append(float(row["north_amplitude_m"]))
        east.append(float(row["east_amplitude_m"]))

def make_plot(values, direction, filename):
    # Ignore DC (zero frequency) when identifying the strongest peak.
    peak_index = max(range(1, len(values)), key=lambda i: values[i])

    peak_frequency = frequency[peak_index]
    peak_period = 1 / peak_frequency
    peak_amplitude = values[peak_index]

    plt.figure(figsize=(12, 6))
    plt.plot(frequency, values, linewidth=1)

    plt.scatter(
        [peak_frequency],
        [peak_amplitude],
        zorder=3,
        label=f"Strongest peak: {peak_frequency:.5f} Hz"
    )

    plt.annotate(
        f"{peak_frequency:.5f} Hz\n"
        f"Period: {peak_period:.1f} s\n"
        f"Amplitude: {peak_amplitude:.3f} m",
        xy=(peak_frequency, peak_amplitude),
        xytext=(20, 20),
        textcoords="offset points",
        arrowprops={"arrowstyle": "->"}
    )

    plt.title(f"Stationary GNSS — {direction} Displacement Frequency Spectrum")
    plt.xlabel("Frequency (Hz)")
    plt.ylabel("Amplitude (m)")
    plt.xlim(0, 0.5)
    plt.grid(True, alpha=0.3)
    plt.legend()
    plt.tight_layout()
    plt.savefig(folder / filename, dpi=300)
    plt.close()

    print(f"\n{direction.upper()} STRONGEST PEAK")
    print(f"Frequency:  {peak_frequency:.5f} Hz")
    print(f"Period:     {peak_period:.2f} seconds")
    print(f"Amplitude:  {peak_amplitude:.5f} m")
    print(f"Saved:      {filename}")

make_plot(north, "North", "06_north_frequency_spectrum.png")
make_plot(east, "East", "07_east_frequency_spectrum.png")

print("\nFFT visualization complete.")
