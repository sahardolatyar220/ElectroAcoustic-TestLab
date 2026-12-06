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

def apply_compression(signal, threshold_db=-30, ratio=3):
    amplitude = np.abs(signal)

    input_db = 20 * np.log10(np.maximum(amplitude, 1e-12))

    output_db = np.where(
        input_db > threshold_db,
        threshold_db + (input_db - threshold_db) / ratio,
        input_db
    )

    gain_db = output_db - input_db

    gain_linear = 10 ** (gain_db / 20)

    output_signal = signal * gain_linear
    return output_signal