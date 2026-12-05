import numpy as np


def generate_sine_wave(frequency, amplitude, duration, sample_rate):
    t = np.arange(int(sample_rate * duration)) / sample_rate

    signal = amplitude * np.sin(2 * np.pi * frequency * t)

    return t, signal