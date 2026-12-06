from src.fault_detection import detect_faults


def test_normal_system():
    results, overall_pass = detect_faults(
        19.5, 20, 1.5, 25
    )

    assert all(results.values())
    assert overall_pass is True


def test_faulty_system():
    results, overall_pass = detect_faults(
        17, 20, 8, 15
    )

    assert not any(results.values())
    assert overall_pass is False


def test_boundary_values():
    results, overall_pass = detect_faults(
        19, 20, 3, 20
    )

    assert all(results.values())
    assert overall_pass is True


def test_single_fault():
    results, overall_pass = detect_faults(
        20, 20, 8, 25
    )

    assert results["Gain"] is True
    assert results["THD"] is False
    assert results["SNR"] is True
    assert overall_pass is False
    