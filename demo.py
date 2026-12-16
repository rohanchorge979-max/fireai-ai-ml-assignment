import pandas as pd
from project_b.corruption_injector import inject, PROBLEM_TYPES
from project_b.detectors import rule_detector, statistical_detector, hybrid_detector

def main():
    sample = pd.DataFrame({
        "Created Date": ["2023-01-01 10:00:00", "2023-01-02 10:00:00"],
        "Closed Date": ["2023-01-02 10:00:00", "2023-01-01 09:00:00"],
        "Agency": ["NYPD", None], "Complaint Type": ["Noise", "Heat"],
        "Descriptor": ["Loud music", "No heat"], "Status": ["Closed", "Closed"],
        "Latitude": [40.7, 40.8], "Longitude": [-73.9, -73.8],
        "Incident Zip": ["10001", "10002"], "Borough": ["MANHATTAN", "BROOKLYN"],
        "Resolution Description": ["Closed after inspection", "No further action"]
    })
    corrupted, labels = inject(sample, "personal_data_in_text", rate=.5)
    print("Problem types defined:", len(PROBLEM_TYPES))
    print("Synthetic labelled corrupt rows:", int(labels.sum()))
    print("Rule alerts:", len(rule_detector(corrupted)))
    print("Statistical alerts:", len(statistical_detector(corrupted)))
    print("Hybrid keys:", list(hybrid_detector(corrupted)))

if __name__ == "__main__":
    main()
