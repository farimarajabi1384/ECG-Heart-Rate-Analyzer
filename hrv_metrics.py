import numpy as np

def calculate_hr_std(heart_rates):

    if len(heart_rates) == 0:
        raise ValueError("Heart rate array cannot be empty.")

    if not np.all(np.isfinite(heart_rates)):
        raise ValueError("Heart rates must be finite.")

    if np.any(heart_rates <= 0):
        raise ValueError("Heart rates must be positive.")

    return np.std(heart_rates)

def calculate_sdnn(rr_intervals):
    if len(rr_intervals) == 0:
        raise ValueError("RR interval array cannot be empty.")

    if len(rr_intervals) < 2:
        raise ValueError("At least two RR intervals are needed.")

    if not np.all(np.isfinite(rr_intervals)):
        raise ValueError("RR intervals must be finite.")

    if np.any(rr_intervals <= 0):
        raise ValueError("RR intervals need to be positive.")

    sdnn = np.std(rr_intervals)

    return sdnn

def calculate_rmssd(rr_intervals):

    if len(rr_intervals) < 2:
        raise ValueError("At least two RR intervals are needed.")

    if not np.all(np.isfinite(rr_intervals)):
        raise ValueError("RR intervals must be finite.")

    if np.any(rr_intervals <= 0):
        raise ValueError("RR intervals must be positive.")

    differences = np.diff(rr_intervals)

    squared_differences = differences ** 2

    rmssd = np.sqrt(np.mean(squared_differences))

    return rmssd