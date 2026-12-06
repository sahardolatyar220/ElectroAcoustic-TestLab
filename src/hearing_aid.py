import numpy as np


def apply_gain(signal, gain_db):
    gain_linear = 10 ** (gain_db / 20)

    output_signal = signal * gain_linear

    return output_signal

def apply_frequency_gain(signal, sample_rate, frequencies, gains_db):
    spectrum = np.fft.rfft(signal)

    freq_bins = np.fft.rfftfreq(len(signal), d=1 / sample_rate)

    gain_curve_db = np.interp(freq_bins, frequencies, gains_db)

    gain_linear = 10 ** (gain_curve_db / 20)

    modified_spectrum = spectrum * gain_linear

    output_signal = np.fft.irfft(modified_spectrum, n=len(signal))

    return output_signal