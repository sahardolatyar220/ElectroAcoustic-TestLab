import numpy as np


def calculate_rms(signal):
    rms = np.sqrt(np.mean(signal ** 2))
    return rms

def measure_gain(input_signal, output_signal):
    rms_in = calculate_rms(input_signal)
    rms_out = calculate_rms(output_signal)

    gain_db = 20 * np.log10(rms_out / rms_in)

    return gain_db

def calculate_thd(signal, sample_rate, fundamental_frequency):
    spectrum = np.abs(np.fft.rfft(signal))

    freq_bins = np.fft.rfftfreq(
        len(signal), d=1 / sample_rate
    )

    fundamental_index = np.argmin(
        np.abs(freq_bins - fundamental_frequency)
    )

    fundamental_amplitude = spectrum[fundamental_index]

    harmonic_power = 0

    for harmonic in range(2, 6):
        harmonic_frequency = harmonic * fundamental_frequency

        if harmonic_frequency >= sample_rate / 2:
            break

        harmonic_index = np.argmin(
            np.abs(freq_bins - harmonic_frequency)
        )

        harmonic_power += spectrum[harmonic_index] ** 2

    thd = np.sqrt(harmonic_power) / fundamental_amplitude * 100

    return thd

def calculate_snr(signal, noise):
    rms_signal = calculate_rms(signal)

    rms_noise = calculate_rms(noise)

    snr_db = 20 * np.log10(rms_signal / rms_noise)

    return snr_db
