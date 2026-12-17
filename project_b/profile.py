"""Profile raw NYC 311 data and save reproducible summary JSON."""
import json
from pathlib import Path
import pandas as pd

def profile(df):
    result={'rows':int(len(df)),'columns':int(len(df.columns)),'column_names':list(df.columns),
      'dtypes':{c:str(t) for c,t in df.dtypes.items()},
      'null_count':{c:int(v) for c,v in df.isna().sum().items()},
      'null_percent':{c:round(float(v)*100,3) for c,v in df.isna().mean().items()},
      'duplicate_rows':int(df.duplicated().sum())}
    for col in ('created_date','Created Date','closed_date','Closed Date'):
        if col in df:
            parsed=pd.to_datetime(df[col],errors='coerce')
            result.setdefault('date_parse_failures',{})[col]=int(parsed.isna().sum())
    for col in ('borough','Borough','agency','Agency','complaint_type','Complaint Type'):
        if col in df: result.setdefault('top_values',{})[col]=df[col].value_counts(dropna=False).head(15).to_dict()
    return result

def profile_file(source='data/nyc311_2023.csv', output='project_b/nyc311_2023_profile.json'):
    df=pd.read_csv(source,low_memory=False); result=profile(df)
    path=Path(output);path.parent.mkdir(parents=True,exist_ok=True);path.write_text(json.dumps(result,indent=2,default=str))
    return result

if __name__=='__main__':
    result=profile_file();print(json.dumps({k:result[k] for k in ('rows','columns','duplicate_rows')},indent=2))
