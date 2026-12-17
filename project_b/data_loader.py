"""Download NYC 311 requests created in calendar 2023 from NYC Open Data (Socrata)."""
from pathlib import Path
import os, time
import pandas as pd
import requests

DATASET = 'erm2-nwe9'
BASE = f'https://data.cityofnewyork.us/resource/{DATASET}.json'
WHERE = "created_date >= '2023-01-01T00:00:00' AND created_date < '2024-01-01T00:00:00'"

def download_2023(output='data/nyc311_2023.csv', limit=50000, app_token=None, max_rows=None):
    """Paginate the public API; max_rows=None requests all matching rows."""
    headers = {'X-App-Token': app_token} if app_token else {}
    session = requests.Session(); frames=[]; offset=0
    while True:
        page_size = min(int(limit), 50000)
        params = {'$where': WHERE, '$limit': page_size, '$offset': offset, '$order': 'created_date'}
        response = session.get(BASE, params=params, headers=headers, timeout=120)
        response.raise_for_status(); rows=response.json()
        if not rows: break
        frames.append(pd.DataFrame(rows)); offset += len(rows)
        if max_rows is not None and offset >= max_rows: break
        if len(rows) < page_size: break
        time.sleep(0.1)
    if not frames: raise RuntimeError('NYC API returned no rows. Check network, dataset and date filter.')
    frame=pd.concat(frames, ignore_index=True)
    if max_rows is not None: frame=frame.iloc[:max_rows].copy()
    path=Path(output); path.parent.mkdir(parents=True, exist_ok=True); frame.to_csv(path,index=False)
    return frame

if __name__ == '__main__':
    df=download_2023(app_token=os.getenv('NYC_APP_TOKEN'))
    print(f'Downloaded {len(df):,} rows and {len(df.columns)} columns to data/nyc311_2023.csv')
