import matplotlib.pyplot as plt

from src.signal_generator import generate_sine_wave
from src.hearing_aid import apply_gain
from src.measurements import measure_gain


t, signal = generate_sine_wave(
    frequency=1000,
    amplitude=0.5,
    duration=1,
    sample_rate=44100
)

output_signal = apply_gain(signal, gain_db=6)

measured_gain = measure_gain(signal, output_signal)

print(f"Measured Gain: {measured_gain:.2f} dB")

plt.plot(t[:220], signal[:220], label="Input Signal")
plt.plot(t[:220], output_signal[:220], label="Output Signal")

plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.title("Hearing Aid - Input vs Output")
plt.legend()
plt.grid(True)
plt.show()