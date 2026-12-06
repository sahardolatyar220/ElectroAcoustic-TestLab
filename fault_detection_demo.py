from src.fault_detection import detect_faults


normal_results, normal_pass = detect_faults(
    measured_gain=19.5,
    expected_gain=20,
    thd=1.5,
    snr=25
)

faulty_results, faulty_pass = detect_faults(
    measured_gain=17,
    expected_gain=20,
    thd=8,
    snr=15
)

print("Normal System:")
print(normal_results)
print("Overall:", "PASS" if normal_pass else "FAIL")

print("\nFaulty System:")
print(faulty_results)
print("Overall:", "PASS" if faulty_pass else "FAIL")
