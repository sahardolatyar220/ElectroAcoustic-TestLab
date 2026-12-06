import numpy as np
import pytest

from src.signal_generator import generate_sine_wave
from src.hearing_aid import apply_gain
from src.measurements import (
    calculate_rms,
    measure_gain,
    calculate_thd,
    calculate_snr
)


def test_rms():
    signal = np.array([1, -1, 1, -1])

    assert calculate_rms(signal) == pytest.approx(1.0)


def test_gain():
    signal = np.array([0.1, -0.1, 0.1, -0.1])

    output = apply_gain(signal, 20)

    assert measure_gain(signal, output) == pytest.approx(20)


def test_thd():
    t, signal = generate_sine_wave(1000, 1, 1, 44100)

    harmonic = 0.1 * np.sin(2 * np.pi * 3000 * t)

    distorted_signal = signal + harmonic

    assert calculate_thd(
        distorted_signal, 44100, 1000
    ) == pytest.approx(10)


def test_snr():
    signal = np.array([1, -1, 1, -1])

    noise = np.array([0.1, 0.1, -0.1, -0.1])

    assert calculate_snr(signal, noise) == pytest.approx(20)
    