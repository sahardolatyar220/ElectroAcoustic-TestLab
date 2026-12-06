import numpy as np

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


print("=== NORMAL SYSTEM ===")

run_measurement(
    actual_gain=20,
    distortion=0.01,
    noise_level=0.01
)

print("\n=== FAULTY SYSTEM ===")

run_measurement(
    actual_gain=17,
    distortion=0.08,
    noise_level=0.2
)
