import numpy as np

from src.signal_generator import generate_sine_wave
from src.measurements import calculate_rms, calculate_snr


t, signal = generate_sine_wave(
    frequency=1000,
    amplitude=1,
    duration=1,
    sample_rate=44100
)

rng = np.random.default_rng(42)

noise = rng.normal(0, 1, len(signal))

target_snr_db = 20

target_noise_rms = calculate_rms(signal) / (
    10 ** (target_snr_db / 20)
)

noise = noise * (target_noise_rms / calculate_rms(noise))

noisy_signal = signal + noise

measured_snr = calculate_snr(signal, noise)

print(f"Expected SNR: {target_snr_db:.2f} dB")
print(f"Measured SNR: {measured_snr:.2f} dB")
