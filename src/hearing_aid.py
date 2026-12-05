import numpy as np


def apply_gain(signal, gain_db):
    gain_linear = 10 ** (gain_db / 20)

    output_signal = signal * gain_linear

    return output_signal
