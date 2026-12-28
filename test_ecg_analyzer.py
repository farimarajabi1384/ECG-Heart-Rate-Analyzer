import numpy as np
from ecg_analyzer import analyze_ecg_file
from ecg_class import ECGAnalyzer

results = analyze_ecg_file(
    "test_data/realistic_ecg.csv",
    250,
    0.2
)

assert len(results["r_peaks"]) >= 2
assert np.all(np.array(results["rr_intervals"]) > 0)
assert np.all(np.array(results["heart_rates"]) > 0)

print("Valid ECG Tests!")

print("Detected R peaks:", results["r_peaks"])
print("RR Intervals:", results["rr_intervals"])
print("Mean HR:", results["mean_hr"])

try:
    analyze_ecg_file(
        "test_data/empty_ecg.csv",
        250,
        0.2
    )

except ValueError:
    print("Empty file test passed!")

else:
    raise AssertionError("Empty file test failed!")

try:
    analyze_ecg_file(
        "test_data/invalid_values.csv",
        250,
        0.2
    )

except ValueError:
    print("Invalid file test passed!")

else:
    raise AssertionError("Invalid file test failed!")

for sampling_rate in [0, -250]:

    try:
        analyze_ecg_file(
            "test_data/realistic_ecg.csv",
            sampling_rate,
            0.2
        )

    except ValueError:
        print(f"Invalid sampling rate test passed: {sampling_rate}")

    else:
        raise AssertionError("Invalid sampling rate test failed.")

for min_distance in [0, -0.3]:

    try:
        analyze_ecg_file(
            "test_data/realistic_ecg.csv",
            250,
            min_distance
        )

    except ValueError:
        print(f"Invalid minimum distance test passed: {min_distance}")

    else:
        raise AssertionError("Minimum distance test failed!")

try:
    analyze_ecg_file(
        "test_data/short_ecg.csv",
        250,
        0.2
    )

except ValueError:
    print("Short signal test passed!")

else:
    raise AssertionError("Short signal test failed!")

try:
    analyze_ecg_file(
        "test_data/nonexistent.csv",
        250,
        0.3
    )

except FileNotFoundError:
    print("File not found test passed!")

else:
    raise AssertionError("File not found test failed!")

try:
    analyze_ecg_file(
        "test_data/multidimensional_ecg.csv",
        250,
        0.3
    )

except ValueError:
    print("Multidimensional data test passed!")

else:
    raise AssertionError("Multidimensional data test failed!")

analyzer = ECGAnalyzer(
    "test_data/realistic_ecg.csv",
    250,
    0.2
    )

try:
    analyze_ecg_file(
        "test_data/malformed_ecg.csv",
        250,
        0.3
    )

except ValueError:
    print("Malformed file test passed!")

else:
    raise AssertionError("Malformed file test failed!")

class_results = analyzer.analyze()

assert len(class_results["r_peaks"]) >= 2
assert np.all(np.array(class_results["rr_intervals"]) > 0)
assert np.all(np.array(class_results["heart_rates"]) > 0)

print("Class tests passed!")

test_signal = np.zeros(1000)

test_signal[100] = 1.0
test_signal[105] = 2.0

test_signal[300] = 1.5
test_signal[500] = 1.2
test_signal[700] = 1.8
test_signal[900] = 1.4

np.savetxt(
    "test_data/peak_selection.csv",
    test_signal,
    delimiter=","
)

selection_results = analyze_ecg_file(
    "test_data/peak_selection.csv",
    250,
    0.2
    )

assert selection_results["r_peaks"] == [105, 300, 500, 700, 900]

print("stronger peak selection test passed!")

heart_rates = results["heart_rates"]
hr_status = results["hr_status"]

assert len(heart_rates) == len(hr_status)

for i in range(len(heart_rates)):
    hr = heart_rates[i]
    status = hr_status[i]

    if 60 <= hr <= 100:
        assert status == "Within Reference Range"

    else:
        assert status == "Outside Reference Range"

print("Heart rate status tests passed!")

suspicious_intervals = results["suspicious_intervals"]

assert isinstance(suspicious_intervals, list)

for interval in suspicious_intervals:
    assert interval > 1.5 * np.median(results["rr_intervals"])

print("Missing beat detection tests passed!")

test_rr = np.array([1.0, 1.0, 2.0, 1.0])

test_median = np.median(test_rr)
borderline_interval = 1.5 * test_median

test_suspicious = []

for interval in test_rr:
    if interval > borderline_interval:
        test_suspicious.append(interval)

assert test_suspicious == [2.0]

print("Missing beat detection specific test passed!")