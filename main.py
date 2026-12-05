import matplotlib.pyplot as plt
from src.signal_generator import generate_sine_wave

t, signal = generate_sine_wave(
    frequency=1000,
    amplitude=0.5,
    duration=1,
    sample_rate=44100
)
plt.plot(t[:220], signal[:220])
plt.xlabel("Time (s)")
plt.ylabel("Amplitude")
plt.title("Input Test Signal - 1000 Hz")
plt.grid(True)
plt.show()