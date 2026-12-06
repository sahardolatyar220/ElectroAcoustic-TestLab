import numpy as np
import matplotlib.pyplot as plt

from src.hearing_aid import apply_compression


input_db = np.linspace(-60, 0, 61)

input_signal = 10 ** (input_db / 20)

output_signal = apply_compression(
    input_signal,
    threshold_db=-30,
    ratio=3
)

output_db = 20 * np.log10(np.abs(output_signal))

plt.plot(input_db, input_db, "--", label="Without Compression")
plt.plot(input_db, output_db, label="With Compression")

plt.axvline(-30, linestyle=":", label="Threshold")

plt.xlabel("Input Level (dB)")
plt.ylabel("Output Level (dB)")
plt.title("Dynamic Range Compression")
plt.legend()
plt.grid(True)
plt.show()
