import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

from src.hearing_aid import apply_compression

input_db = np.linspace(-60, 0, 61)

input_signal = 10 ** (input_db / 20)

output_signal = apply_compression(
    input_signal,
    threshold_db=-30,
    ratio=3
)

output_db = 20 * np.log10(np.abs(output_signal))

plt.figure(figsize=(10, 6))

plt.plot(
    input_db, input_db,
    "--", linewidth=2,
    label="Without Compression"
)

plt.plot(
    input_db, output_db,
    linewidth=2,
    label="With Compression (3:1)"
)

plt.axvline(
    -30,
    linestyle=":",
    label="Threshold (-30 dB)"
)

plt.xlabel("Input Level (dB)")
plt.ylabel("Output Level (dB)")
plt.title("Simulated Hearing Aid - Dynamic Range Compression")

plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()

output_dir = Path(__file__).resolve().parent / "result"
output_dir.mkdir(exist_ok=True)

plt.savefig(
    output_dir / "compression.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
