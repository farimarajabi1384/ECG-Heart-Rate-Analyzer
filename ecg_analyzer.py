import numpy as np
from hrv_metrics import calculate_hr_std, calculate_sdnn, calculate_rmssd

def analyze_ecg_file(file_name, sampling_rate, min_distance_seconds):
    ecg_data = np.loadtxt(file_name, delimiter=",", ndmin=1)

    if ecg_data.size == 0:
        raise ValueError("File is empty.")

    if ecg_data.ndim != 1:
        raise ValueError("ECG data must be a one dimensional array.")

    if not np.all(np.isfinite(ecg_data)):
        raise ValueError("Invalid values detected.")

    if len(ecg_data) < 3:
        raise ValueError("ECG Signal Is Too Short!")

    if sampling_rate <= 0:
        raise ValueError("Invalid Sampling Rate!")

    if min_distance_seconds <= 0:
        raise ValueError("Invalid minimum distance seconds!")

    min_distance_samples = int(min_distance_seconds * sampling_rate)

    if min_distance_samples < 1:
        raise ValueError("Min Distance Is Too Small!")

    r_peaks = []
    rejected_peaks = 0

    for i in range(1, len(ecg_data) - 1):

        if ecg_data[i] > ecg_data[i - 1] and ecg_data[i] > ecg_data[i + 1]:
                
            if len(r_peaks) == 0:
                r_peaks.append(i)

            else:
                previous_peak = r_peaks[-1]

                if i - previous_peak >= min_distance_samples:
                    r_peaks.append(i)
            
                else:
                    rejected_peaks += 1

                    if ecg_data[i] > ecg_data[previous_peak]:
                        r_peaks[-1] = i

    if len(r_peaks) == 0:
        raise ValueError("No R Peaks Detected!")

    if len(r_peaks) < 2:
        raise ValueError("Not Enough R Peaks!")

    r_peaks_array = np.array(r_peaks)
    r_samples = np.diff(r_peaks_array)
    rr_intervals = r_samples / sampling_rate 

    rr_median = np.median(rr_intervals)
    borderline_interval = 1.5 * rr_median

    suspicious_intervals = []

    for interval in rr_intervals:
        if interval > borderline_interval:
            suspicious_intervals.append(interval)

    heart_rates = 60 / rr_intervals

    hr_status = []

    for hr in heart_rates:
        if 60 <= hr <= 100:
            hr_status.append("Within Reference Range")
        else:
            hr_status.append("Outside Reference Range")

    hr_std = calculate_hr_std(heart_rates)
    sdnn = calculate_sdnn(rr_intervals)
    rmssd = calculate_rmssd(rr_intervals)

    mean_rr = np.mean(rr_intervals)
    min_rr = np.min(rr_intervals)
    max_rr = np.max(rr_intervals)

    mean_hr = np.mean(heart_rates)
    min_hr = np.min(heart_rates)
    max_hr = np.max(heart_rates)

    return {
        "ecg_data": ecg_data,
        "r_peaks": r_peaks,
        "rejected_peaks": rejected_peaks,
        "rr_intervals": np.array(rr_intervals).tolist(),
        "suspicious_intervals": np.array(suspicious_intervals).tolist(),
        "heart_rates": np.array(heart_rates).tolist(),
        "hr_status": hr_status,
        "mean_rr": float(mean_rr),
        "min_rr": float(min_rr),
        "max_rr": float(max_rr),
        "mean_hr": float(mean_hr),
        "min_hr": float(min_hr),
        "max_hr": float(max_hr),
        "hr_std": float(hr_std),
        "sdnn": float(sdnn),
        "rmssd": float(rmssd)
    }