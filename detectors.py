"""Baseline detector families. Results are flags with human-readable reasons."""
import re
import pandas as pd

EXPECTED_COLUMNS = {"Created Date", "Closed Date", "Agency", "Complaint Type",
                    "Descriptor", "Status", "Latitude", "Longitude", "Incident Zip",
                    "Borough", "Resolution Description"}

def rule_detector(df: pd.DataFrame):
    alerts = []
    missing = EXPECTED_COLUMNS - set(df.columns)
    for c in sorted(missing):
        alerts.append({"row": None, "problem": "schema", "reason": f"Missing expected column: {c}"})
    if {"Created Date", "Closed Date"}.issubset(df.columns):
        created = pd.to_datetime(df["Created Date"], errors="coerce")
        closed = pd.to_datetime(df["Closed Date"], errors="coerce")
        for i in df.index[closed.notna() & created.notna() & (closed < created)]:
            alerts.append({"row": int(i), "problem": "closed_before_created", "reason": "Closed Date precedes Created Date"})
    if {"Latitude", "Longitude"}.issubset(df.columns):
        lat = pd.to_numeric(df["Latitude"], errors="coerce")
        lon = pd.to_numeric(df["Longitude"], errors="coerce")
        for i in df.index[lat.notna() & ((lat < 40) | (lat > 42))]:
            alerts.append({"row": int(i), "problem": "latitude_range", "reason": "Latitude outside broad NYC range"})
        for i in df.index[lon.notna() & ((lon < -75) | (lon > -73))]:
            alerts.append({"row": int(i), "problem": "longitude_range", "reason": "Longitude outside broad NYC range"})
    if "Agency" in df:
        for i in df.index[df["Agency"].isna()]:
            alerts.append({"row": int(i), "problem": "null_agency", "reason": "Agency is null"})
    text_cols = [c for c in ["Descriptor", "Resolution Description"] if c in df]
    pii = re.compile(r"\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b|\b\d{3}[-.\s]\d{3}[-.\s]\d{4}\b")
    for c in text_cols:
        for i, value in df[c].items():
            if isinstance(value, str) and pii.search(value):
                alerts.append({"row": int(i), "problem": "possible_personal_data", "reason": f"Possible contact information in {c}"})
    return alerts

def statistical_detector(df: pd.DataFrame):
    alerts = []
    for col in df.select_dtypes(include="number").columns:
        s = df[col].dropna()
        if len(s) < 5: continue
        q1, q3 = s.quantile(.25), s.quantile(.75)
        iqr = q3-q1
        if iqr == 0: continue
        mask = (df[col] < q1-3*iqr) | (df[col] > q3+3*iqr)
        for i in df.index[mask.fillna(False)]:
            alerts.append({"row": int(i), "problem": "numeric_outlier", "reason": f"{col} is beyond 3*IQR"})
    for col in df.columns:
        null_rate = float(df[col].isna().mean())
        if null_rate > 0.20:
            alerts.append({"row": None, "problem": "null_spike", "reason": f"{col} null rate is {null_rate:.1%}"})
    return alerts

def llm_detector(df: pd.DataFrame, max_rows: int = 10):
    """LLM adapter placeholder: never silently pretends a model was called."""
    sample = df.head(max_rows)
    return {"status": "not_configured",
            "message": "Configure Gemini and implement a schema-grounded batch prompt before reporting LLM metrics.",
            "sample_rows": len(sample), "alerts": []}

def hybrid_detector(df: pd.DataFrame):
    rules = rule_detector(df)
    stats = statistical_detector(df)
    # Conservative baseline: all deterministic alerts retained; statistical alerts labelled separately.
    return {"rule_alerts": rules, "statistical_alerts": stats,
            "llm_review": "only flagged samples should be sent after privacy filtering"}
