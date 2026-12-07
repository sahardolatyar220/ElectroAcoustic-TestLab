import matplotlib.pyplot as plt
from pathlib import Path

from src.signal_generator import generate_sine_wave
from src.hearing_aid import apply_frequency_gain
from src.measurements import measure_gain


sample_rate = 44100

frequencies = [250, 500, 1000, 2000, 4000, 8000]
gains_db = [5, 10, 15, 20, 25, 15]

measured_gains = []

for frequency in frequencies:
    t, signal = generate_sine_wave(
        frequency=frequency,
        amplitude=0.01,
        duration=1,
        sample_rate=sample_rate
    )

    output_signal = apply_frequency_gain(
        signal,
        sample_rate,
        frequencies,
        gains_db
    )

    measured_gain = measure_gain(signal, output_signal)
    measured_gains.append(measured_gain)

    print(f"{frequency} Hz: {measured_gain:.2f} dB")


plt.figure(figsize=(10, 6))

plt.semilogx(
    frequencies, gains_db,
    "o-", linewidth=2,
    label="Expected Gain"
)

plt.semilogx(
    frequencies, measured_gains,
    "x--", linewidth=2,
    label="Measured Gain"
)

plt.xlabel("Frequency (Hz)")
plt.ylabel("Gain (dB)")
plt.title("Simulated Hearing Aid - Frequency Response")

plt.xticks(frequencies, frequencies)
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

output_dir = Path(__file__).resolve().parent / "result"
output_dir.mkdir(exist_ok=True)

plt.savefig(
    output_dir / "frequency_response.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
