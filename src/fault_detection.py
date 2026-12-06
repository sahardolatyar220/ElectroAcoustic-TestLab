def detect_faults(
    measured_gain,
    expected_gain,
    thd,
    snr,
    gain_tolerance=1,
    max_thd=3,
    min_snr=20
):
    gain_error = abs(measured_gain - expected_gain)

    results = {
        "Gain": gain_error <= gain_tolerance,
        "THD": thd <= max_thd,
        "SNR": snr >= min_snr
    }

    overall_pass = all(results.values())

    return results, overall_pass
