from ecg_analyzer import analyze_ecg_file

class ECGAnalyzer:
    def __init__(self, file_name, sampling_rate, min_distance_seconds):
        self.file_name = file_name
        self.sampling_rate = sampling_rate
        self.min_distance_seconds = min_distance_seconds

    def analyze(self):
        return analyze_ecg_file(
            self.file_name,
            self.sampling_rate,
            self.min_distance_seconds
        )