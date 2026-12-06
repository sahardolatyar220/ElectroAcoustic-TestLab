import numpy as np
import pytest

from src.signal_generator import generate_sine_wave
from src.hearing_aid import (
    apply_frequency_gain,
    apply_compression
)
from src.measurements import measure_gain


@pytest.mark.parametrize(
    "frequency, expected_gain",
    [(500, 10), (750, 12.5), (1000, 15), (4000, 25)]
)
def test_frequency_gain(frequency, expected_gain):

    _, signal = generate_sine_wave(
        frequency, 0.01, 1, 44100
    )

    output = apply_frequency_gain(
        signal,
        44100,
        [250, 500, 1000, 2000, 4000, 8000],
        [5, 10, 15, 20, 25, 15]
    )

    assert measure_gain(signal, output) == pytest.approx(
        expected_gain
    )


def test_compression_below_threshold():

    signal = np.array([0.01, -0.01])

    output = apply_compression(signal, -30, 3)

    assert output == pytest.approx(signal)


def test_compression_above_threshold():

    signal = np.array([1.0, -1.0])

    output = apply_compression(signal, -30, 3)

    assert output == pytest.approx([0.1, -0.1])
    
