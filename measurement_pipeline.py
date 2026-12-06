import csv
import numpy as np
from pathlib import Path

from src.signal_generator import generate_sine_wave
from src.hearing_aid import apply_gain
from src.measurements import (
    calculate_rms,
    measure_gain,
    calculate_thd,
    calculate_snr
)
from src.fault_detection import detect_faults


sample_rate = 44100
frequency = 1000
expected_gain = 20

rng = np.random.default_rng(42)


def run_measurement(actual_gain, distortion, noise_level):

    t, input_signal = generate_sine_wave(
        frequency=frequency,
        amplitude=0.01,
        duration=1,
        sample_rate=sample_rate
    )

    output_signal = apply_gain(input_signal, actual_gain)

    harmonic = (
        distortion
        * 0.01
        * 10 ** (actual_gain / 20)
        * np.sin(2 * np.pi * 3 * frequency * t)
    )

    distorted_signal = output_signal + harmonic

    noise = rng.normal(0, 1, len(output_signal))

    noise = noise * (
        noise_level * calculate_rms(output_signal)
        / calculate_rms(noise)
    )

    final_signal = distorted_signal + noise

    gain = measure_gain(input_signal, final_signal)
    thd = calculate_thd(final_signal, sample_rate, frequency)
    snr = calculate_snr(distorted_signal, noise)

    results, overall_pass = detect_faults(
        gain, expected_gain, thd, snr
    )

    print(f"Gain: {gain:.2f} dB")
    print(f"THD: {thd:.2f}%")
    print(f"SNR: {snr:.2f} dB")

    for name, passed in results.items():
        print(f"{name}: {'PASS' if passed else 'FAIL'}")

    print("Overall:", "PASS" if overall_pass else "FAIL")

    return {
        "Gain (dB)": round(gain, 2),
        "THD (%)": round(thd, 2),
        "SNR (dB)": round(snr, 2),
        "Status": "PASS" if overall_pass else "FAIL"
    }


print("=== NORMAL SYSTEM ===")

normal_report = run_measurement(
    actual_gain=20,
    distortion=0.01,
    noise_level=0.01
)


print("\n=== FAULTY SYSTEM ===")

faulty_report = run_measurement(
    actual_gain=17,
    distortion=0.08,
    noise_level=0.2
)


# Automated CSV report

reports = [
    {"System": "Normal", **normal_report},
    {"System": "Faulty", **faulty_report}
]

output_dir = Path(__file__).resolve().parent / "result"
output_dir.mkdir(exist_ok=True)

report_path = output_dir / "measurement_report.csv"

with open(report_path, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(
        file,
        fieldnames=[
            "System",
            "Gain (dB)",
            "THD (%)",
            "SNR (dB)",
            "Status"
        ]
    )

    writer.writeheader()
    writer.writerows(reports)

print("\nMeasurement report saved successfully.")
print(report_path)
