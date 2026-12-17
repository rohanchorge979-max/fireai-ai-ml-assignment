"""Synthetic labelled corruption evaluation; does not claim real NYC dataset performance."""
import json,time
from pathlib import Path
import pandas as pd
from .corruption_injector import inject,PROBLEM_TYPES
from .detectors import rule_detector,statistical_detector,detection_metrics
BASE=Path(__file__).parent
def main():
 df=pd.DataFrame({'Created Date':[(pd.Timestamp('2023-01-01')+pd.Timedelta(days=i)).strftime('%Y-%m-%d 10:00:00') for i in range(200)],'Closed Date':[(pd.Timestamp('2023-01-01')+pd.Timedelta(days=i)).strftime('%Y-%m-%d 11:00:00') for i in range(200)],'Agency':['NYPD']*200,'Complaint Type':['Noise']*200,'Descriptor':['Loud music']*200,'Status':['Closed']*200,'Latitude':[40.7]*200,'Longitude':[-73.9]*200,'Incident Zip':['10001']*200,'Borough':['MANHATTAN']*200,'Resolution Description':[f'Closed after inspection case {i}' for i in range(200)]})
 results=[]
 for problem in PROBLEM_TYPES:
  corrupt,truth=inject(df,problem,.05,42);start=time.perf_counter();alerts=rule_detector(corrupt)+statistical_detector(corrupt);elapsed=time.perf_counter()-start
  pred=pd.Series(False,index=corrupt.index)
  for a in alerts:
   if a['row'] is not None and a['row'] in pred.index:pred.loc[a['row']]=True
  # Duplicate injection increases rows; align labels with injected frame.
  truth=truth.reindex(range(len(corrupt)),fill_value=False)
  m=detection_metrics(truth,pred.reindex(truth.index,fill_value=False))
  results.append({'corruption':problem,**m,'elapsed_seconds':round(elapsed,6),'rows_per_second':round(len(corrupt)/elapsed,2) if elapsed else None})
 out={'dataset':'synthetic fixture (not NYC source data)','seed':42,'rows':len(df),'results':results,'llm':'not benchmarked; requires API key and human-labelled review'}
 (BASE/'synthetic_evaluation.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))
if __name__=='__main__':main()
