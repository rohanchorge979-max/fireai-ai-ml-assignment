"""Inject labelled data-quality defects into a pandas DataFrame."""
import random
import pandas as pd

PROBLEM_TYPES = [
    "renamed_or_dropped_column", "column_type_change", "date_format_switch",
    "latitude_longitude_swapped", "exact_duplicates", "near_duplicates",
    "agency_null_spike", "closed_before_created", "zip_borough_inconsistent",
    "complaint_descriptor_inconsistent", "resolution_status_contradiction",
    "personal_data_in_text"
]

def inject(df: pd.DataFrame, problem: str, rate: float = 0.02, seed: int = 7):
    if not 0 < rate <= 1:
        raise ValueError("rate must be in (0, 1]")
    out = df.copy(deep=True)
    rng = random.Random(seed)
    n = max(1, int(len(out) * rate))
    idx = rng.sample(list(out.index), min(n, len(out)))
    labels = pd.Series(False, index=out.index, name="is_corrupt")
    labels.loc[idx] = True

    if problem == "renamed_or_dropped_column":
        if len(out.columns): out = out.rename(columns={out.columns[0]: "unexpected_" + out.columns[0]})
    elif problem == "column_type_change":
        col = "Latitude" if "Latitude" in out else out.columns[0]
        out[col] = out[col].astype(str)
    elif problem == "date_format_switch":
        col = "Created Date"
        if col in out:
            half = len(idx)//2
            out.loc[idx[:half], col] = pd.to_datetime(out.loc[idx[:half], col], errors="coerce").dt.strftime("%d-%m-%Y")
    elif problem == "latitude_longitude_swapped":
        if {"Latitude", "Longitude"}.issubset(out.columns):
            a = out.loc[idx, "Latitude"].copy()
            out.loc[idx, "Latitude"] = out.loc[idx, "Longitude"].values
            out.loc[idx, "Longitude"] = a.values
    elif problem == "exact_duplicates":
        out.loc[idx] = out.loc[idx].values
        out = pd.concat([out, out.loc[idx]], ignore_index=True)
        labels = pd.concat([labels, pd.Series(True, index=range(len(labels), len(labels)+len(idx)))])
    elif problem == "near_duplicates":
        if "Created Date" in out:
            dates = pd.to_datetime(out.loc[idx, "Created Date"], errors="coerce")
            out.loc[idx, "Created Date"] = (dates + pd.Timedelta(minutes=2)).astype(str)
        elif "Descriptor" in out:
            out.loc[idx, "Descriptor"] = out.loc[idx, "Descriptor"].astype(str) + " "
    elif problem == "agency_null_spike":
        if "Agency" in out: out.loc[idx, "Agency"] = None
    elif problem == "closed_before_created":
        if {"Closed Date", "Created Date"}.issubset(out.columns):
            created = pd.to_datetime(out.loc[idx, "Created Date"], errors="coerce")
            out.loc[idx, "Closed Date"] = (created - pd.Timedelta(days=1)).astype(str)
    elif problem == "zip_borough_inconsistent":
        if {"Incident Zip", "Borough"}.issubset(out.columns):
            out.loc[idx, "Incident Zip"] = "00000"
    elif problem == "complaint_descriptor_inconsistent":
        if {"Complaint Type", "Descriptor"}.issubset(out.columns):
            out.loc[idx, "Descriptor"] = "UNRELATED_TEST_DESCRIPTOR"
    elif problem == "resolution_status_contradiction":
        if {"Resolution Description", "Status"}.issubset(out.columns):
            out.loc[idx, "Resolution Description"] = "The issue remains unresolved"
            out.loc[idx, "Status"] = "Closed"
    elif problem == "personal_data_in_text":
        col = "Resolution Description" if "Resolution Description" in out else "Descriptor"
        out.loc[idx, col] = "Contact test.person@example.com or 212-555-0100"
    else:
        raise ValueError(f"Unknown problem: {problem}")
    return out, labels
