import numpy as np


def calculate_rms(signal):
    rms = np.sqrt(np.mean(signal ** 2))
    return rms

def measure_gain(input_signal, output_signal):
    rms_in = calculate_rms(input_signal)
    rms_out = calculate_rms(output_signal)

    gain_db = 20 * np.log10(rms_out / rms_in)

    return gain_db