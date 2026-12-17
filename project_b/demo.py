import pandas as pd
from .corruption_injector import inject,PROBLEM_TYPES
from .detectors import rule_detector,statistical_detector,hybrid_detector
def main():
 sample=pd.DataFrame({'Created Date':[(pd.Timestamp('2023-01-01')+pd.Timedelta(days=i)).strftime('%Y-%m-%d 10:00:00') for i in range(20)],'Closed Date':[(pd.Timestamp('2023-01-01')+pd.Timedelta(days=i)).strftime('%Y-%m-%d 11:00:00') for i in range(20)],'Agency':['NYPD']*20,'Complaint Type':['Noise']*20,'Descriptor':['Loud music']*20,'Status':['Closed']*20,'Latitude':[40.7]*20,'Longitude':[-73.9]*20,'Incident Zip':['10001']*20,'Borough':['MANHATTAN']*20,'Resolution Description':[f'Closed after inspection case {i}' for i in range(20)]})
 print('Corruption categories:',len(PROBLEM_TYPES))
 for p in PROBLEM_TYPES:
  corrupted,labels=inject(sample,p,rate=.1);print(p,'labelled rows=',int(labels.sum()),'rule alerts=',len(rule_detector(corrupted)),'stat alerts=',len(statistical_detector(corrupted)))
 print('Hybrid pipeline:',list(hybrid_detector(corrupted)))
if __name__=='__main__':main()
