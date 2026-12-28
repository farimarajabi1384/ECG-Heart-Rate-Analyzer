import numpy as np
import os
import matplotlib.pyplot as plt
from ecg_analyzer import analyze_ecg_file
from ecg_class import ECGAnalyzer

records = []
analysis_results =[]

while True:

    file_name = input("Enter file name here: ")

    while True:
        try:
            sampling_rate = float(input("Please enter sampling rate: "))

            if not np.isfinite(sampling_rate) or sampling_rate <= 0:

                print("Sampling rate must be a positive and finite number.")
                continue

            break

        except ValueError:
            print("Please enter a valid number.")

    while True:
        try:        
            min_distance_seconds = float(input("Please enter minimum distance seconds: "))

            if not np.isfinite(min_distance_seconds) or min_distance_seconds <= 0:

                print("Minimum distance must be a positive and finite number.")
                continue

            break

        except ValueError:
            print("Please enter a valid number.")

    try:
        analyzer = ECGAnalyzer(
            file_name,
            sampling_rate,
            min_distance_seconds
        )

        results = analyzer.analyze()

        print("ECG analysis completed successfully.")

        record = {
            "record_id": f"Record {len(records) + 1}",
            "mean_hr": results["mean_hr"],
            "min_hr": results["min_hr"],
            "max_hr": results["max_hr"],
            "hr_std": results["hr_std"],
            "sdnn": results["sdnn"] * 1000,
            "rmssd": results["rmssd"] * 1000
            }

        analysis_result = {
            "record_id": record["record_id"],
            "file_name": file_name,
            "sampling_rate": sampling_rate,
            "min_distance_seconds": min_distance_seconds,
            "results": results
        }

        records.append(record)
        analysis_results.append(analysis_result)

    except FileNotFoundError:
        print("File does not exist. Please check the file name and try again.")

    except ValueError as error:
        print("Analysis Error: ", error)

    while True:
        another_file = input("Do you want to analyze another file? (yes/no)").lower()

        if another_file == "yes":
            break

        elif another_file == "no":
            break

        else:
            print("Please enter yes or no.")
        
    if another_file == "no":
        break

if len(records) > 0:

    print("\nRecord ID | Mean HR | Min HR | Max HR | HR STD | SDNN (ms) | RMSSD (ms)")
    print("-" * 85)

    for record in records:
        print(
            f"{record['record_id']:<12}"
            f"{record['mean_hr']:<12.2f}"
            f"{record['min_hr']:<12.2f}"
            f"{record['max_hr']:<12.2f}"
            f"{record['hr_std']:<12.2f}"
            f"{record['sdnn']:<12.2f}"
            f"{record['rmssd']:<12.2f}"
            )

if len(records) > 0:

    number_of_records = len(records)

    total_hr = 0
    total_sdnn = 0
    total_rmssd = 0

    for record in records:
        total_hr += record["mean_hr"]
        total_sdnn += record["sdnn"]
        total_rmssd += record["rmssd"]

    cohort_mean_hr = total_hr / number_of_records
    cohort_mean_sdnn = total_sdnn / number_of_records
    cohort_mean_rmssd = total_rmssd / number_of_records

    print("\n========== Cohort Summary ==========")
    print(f"Number Of Records: {number_of_records}")
    print(f"Average Mean HR: {cohort_mean_hr:.2f} BPM")
    print(f"Average Mean SDNN: {cohort_mean_sdnn:.2f} ms")
    print(f"Average RMSSD: {cohort_mean_rmssd:.2f} ms")
    print("====================================")

if len(records) > 0:

    os.makedirs("reports", exist_ok= True)

    with open("reports/cohort_summary.txt", "w") as report:

        report.write("========== Cohort Summary ==========\n")
        report.write(f"Number Of Records: {number_of_records}\n")
        report.write(f"Average Mean HR: {cohort_mean_hr:.2f} BPM\n")
        report.write(f"Average Mean SDNN: {cohort_mean_sdnn:.2f} ms\n")
        report.write(f"Average RMSSD: {cohort_mean_rmssd:.2f} ms\n")
        report.write("====================================\n")

        report.write("\n========== Patient Records ==========\n")
        report.write(
            f"{'Record ID':<12}"
            f"{'Mean HR':<12}"
            f"{'Min HR':<12}"
            f"{'Max HR':<12}"
            f"{'HR STD':<12}"
            f"{'SDNN (ms)':<12}"
            f"{'RMSSD (ms)':<12}\n"
        )

        report.write("-" * 84 + "\n")

        for record in records:
            report.write(
            f"{record['record_id']:<12}"
            f"{record['mean_hr']:<12.2f}"
            f"{record['min_hr']:<12.2f}"
            f"{record['max_hr']:<12.2f}"
            f"{record['hr_std']:<12.2f}"
            f"{record['sdnn']:<12.2f}"
            f"{record['rmssd']:<12.2f}\n"
        )


if len(analysis_results) > 0:

    for analysis in analysis_results:

        record_id = analysis["record_id"]
        file_name = analysis["file_name"]
        sampling_rate = analysis["sampling_rate"]
        min_distance_seconds = analysis["min_distance_seconds"]
        results = analysis["results"]
        rr_intervals = results["rr_intervals"]
        sorted_rr = sorted(rr_intervals)

        while True:
            try:
                search_rr = float(input(f"Enter RR interval to search: "))

                if not np.isfinite(search_rr):
                    print("RR interval must be finite.")
                    continue

                if search_rr <= 0:
                    print("RR interval must be positive.")
                    continue

                break

            except ValueError:
                print("Please enter a valid number.") 

        found = np.isclose(rr_intervals, search_rr, atol=0.001, rtol=0)

        if np.any(found):
            print("RR Interval Found!")

        else:
            print("RR Interval Not Found!")

        record_folder = f"reports/{record_id}"
        os.makedirs(record_folder, exist_ok= True)

        with open(f"{record_folder}/report.txt", "w") as report:
                
            report.write("========== ECG Analysis Report ==========\n")
            report.write(f"Record ID: {record_id}\n")
            report.write(f"Input File: {file_name}\n")
            report.write(f"Sampling Rate: {sampling_rate} Hz\n")
            report.write(f"Minimum Peak Distance: {min_distance_seconds} seconds\n")

            report.write("\n========== R Peak Analysis ==========\n")
            report.write(f"Detected R Peaks: {results['r_peaks']}\n")
            report.write(f"Number of R Peaks: {len(results['r_peaks'])}\n")
            report.write(f"Rejected Peaks: {results['rejected_peaks']}\n")

            report.write("\n========== RR Interval Analysis ==========\n")
            report.write(f"RR Intervals: {results['rr_intervals']}\n")
            report.write(f"Sorted RR Intervals: {sorted_rr}\n")
            report.write(f"Mean RR: {results['mean_rr']:.3f} seconds\n")
            report.write(f"Minimum RR: {results['min_rr']:.3f} seconds\n")
            report.write(f"Maximum RR: {results['max_rr']:.3f} seconds\n")

            report.write("\n========== Missing Beat Analysis ==========\n")

            if len(results["suspicious_intervals"]) > 0:
                report.write(f"Suspicious RR Intervals: {results['suspicious_intervals']}\n")

            else:
                report.write("No suspicious RR intervals detected.\n")
                
            report.write("\n========== Heart Rate Analysis ==========\n")
            report.write(f"Heart Rates: {results['heart_rates']}\n")
            report.write(f"Mean HR: {results['mean_hr']:.2f} BPM\n")
            report.write(f"Minimum HR: {results['min_hr']:.2f} BPM\n")
            report.write(f"Maximum HR: {results['max_hr']:.2f} BPM\n")
            report.write(f"HR STD: {results['hr_std']:.2f} BPM\n")

            report.write("\n========== Heart Rate Status ==========\n")

            for i in range(len(results["heart_rates"])):
                hr = results["heart_rates"][i]
                status = results["hr_status"][i]

                report.write(f"Heart Rate {i+1}: {hr:.2f} BPM - {status}\n")

            report.write("\n========== HRV Analysis ==========\n")
            report.write(f"SDNN: {results['sdnn'] * 1000:.2f} ms\n")
            report.write(f"RMSSD: {results['rmssd'] * 1000:.2f} ms\n")

        plt.figure(figsize= (12,5))

        ecg_data = results["ecg_data"]
        r_peaks = results["r_peaks"]

        plt.plot(ecg_data, label = "ECG Signal")
        plt.scatter(r_peaks, ecg_data[r_peaks], color = "red", label = "Detected R Peaks")

        plt.title(f"ECG Signal - {record_id}")
        plt.xlabel("Sample Index")
        plt.ylabel("Amplitude")
        plt.legend()
        plt.grid(True)

        plt.savefig(f"{record_folder}/ecg_signal.png", dpi = 300)

        plt.show()
        plt.close()

        plt.figure(figsize= (10, 5))

        plt.plot(
            range(1, len(rr_intervals) + 1),
            rr_intervals,
            marker = "o",
            label = "RR Intervals"
        )

        plt.title(f"RR Timeline - {record_id}")
        plt.xlabel("RR Interval Number")
        plt.ylabel("RR Interval (seconds)")
        plt.legend()
        plt.grid(True)

        plt.savefig(f"{record_folder}/rr_timeline.png", dpi = 300)

        plt.show()
        plt.close()

        plt.figure(figsize= (10, 5))

        plt.hist(rr_intervals, bins = 10, edgecolor = "black", label = "RR Intervals")

        plt.title(f"RR Interval Histogram - {record_id}")
        plt.xlabel("RR Interval (seconds)")
        plt.ylabel("Frequency")
        plt.legend()
        plt.grid(True)

        plt.savefig(f"{record_folder}/rr_histogram.png", dpi = 300)

        plt.show()
        plt.close()