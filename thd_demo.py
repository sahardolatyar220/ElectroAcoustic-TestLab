from src.signal_generator import generate_sine_wave
from src.measurements import calculate_thd


sample_rate = 44100
frequency = 1000

t, clean_signal = generate_sine_wave(
    frequency=frequency,
    amplitude=1,
    duration=1,
    sample_rate=sample_rate
)

_, harmonic_signal = generate_sine_wave(
    frequency=3 * frequency,
    amplitude=0.1,
    duration=1,
    sample_rate=sample_rate
)

distorted_signal = clean_signal + harmonic_signal

clean_thd = calculate_thd(
    clean_signal, sample_rate, frequency
)

distorted_thd = calculate_thd(
    distorted_signal, sample_rate, frequency
)

print(f"Clean Signal THD: {clean_thd:.2f}%")
print(f"Distorted Signal THD: {distorted_thd:.2f}%")