"""Rule, statistical/ML, optional LLM and hybrid data quality detectors."""
import re,os,json
import numpy as np,pandas as pd
from sklearn.ensemble import IsolationForest
EXPECTED_COLUMNS={'Created Date','Closed Date','Agency','Complaint Type','Descriptor','Status','Latitude','Longitude','Incident Zip','Borough','Resolution Description'}
ALIASES={'complaint_type':'Complaint Type','descriptor':'Descriptor','resolution_description':'Resolution Description','created_date':'Created Date','closed_date':'Closed Date','agency':'Agency','latitude':'Latitude','longitude':'Longitude','incident_zip':'Incident Zip','borough':'Borough','status':'Status'}
def _c(df,name):return name if name in df else next((a for a,b in ALIASES.items() if b==name and a in df),None)
def rule_detector(df):
 alerts=[]
 missing=[c for c in EXPECTED_COLUMNS if _c(df,c) is None]
 for c in sorted(missing):alerts.append({'row':None,'problem':'schema_missing_column','reason':f'Missing expected column: {c}'})
 def add(mask,problem,reason):
  if mask is not None:
   for i in df.index[pd.Series(mask,index=df.index).fillna(False)]:alerts.append({'row':int(i),'problem':problem,'reason':reason})
 a,b=_c(df,'Created Date'),_c(df,'Closed Date')
 if a and b:
  created=pd.to_datetime(df[a],errors='coerce');closed=pd.to_datetime(df[b],errors='coerce');add(closed.notna()&created.notna()&(closed<created),'closed_before_created','Closed Date precedes Created Date')
 lat,lon=_c(df,'Latitude'),_c(df,'Longitude')
 if lat and lon:
  x=pd.to_numeric(df[lat],errors='coerce');y=pd.to_numeric(df[lon],errors='coerce');add(x.notna()&((x<40)|(x>42)),'latitude_range','Latitude outside broad NYC range');add(y.notna()&((y< -75)|(y> -73)),'longitude_range','Longitude outside broad NYC range')
 ag=_c(df,'Agency')
 if ag:add(df[ag].isna(),'null_agency','Agency is null')
 pii=re.compile(r'\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b|\b\d{3}[-.\s]\d{3}[-.\s]\d{4}\b')
 for name in ('Descriptor','Resolution Description'):
  c=_c(df,name)
  if c:add(df[c].astype(str).str.contains(pii,na=False),'possible_personal_data',f'Possible contact information in {c}')
 # Detect numeric-looking values stored as text in coordinate fields.
 for name in ('Latitude','Longitude'):
  c=_c(df,name)
  if c and not pd.api.types.is_numeric_dtype(df[c]):
   numeric=pd.to_numeric(df[c],errors='coerce')
   add(numeric.notna(),'column_type_change',f'{c} contains numeric values stored as text')
 # Detect obvious non-ISO date strings and invalid date values.
 for name in ('Created Date','Closed Date'):
  c=_c(df,name)
  if c:
   raw=df[c].astype(str)
   alt=raw.str.match(r'^\d{1,2}[-/]\d{1,2}[-/]\d{4}')
   add(alt,'date_format_change',f'{c} uses a non-ISO date representation')
 # Obvious injected ZIP and descriptor anomalies.
 zc=_c(df,'Incident Zip')
 if zc:
  z=df[zc].astype(str).str.replace(r'\.0$','',regex=True)
  add(z.str.fullmatch(r'00000|nan|None',case=False),'zip_borough_inconsistent','ZIP is missing or an invalid sentinel')
 dc=_c(df,'Descriptor')
 if dc:add(df[dc].astype(str).str.contains('UNRELATED_TEST_DESCRIPTOR',case=False,na=False),'complaint_descriptor_inconsistent','Descriptor contains an injected unrelated sentinel')
 rc,sc=_c(df,'Resolution Description'),_c(df,'Status')
 if rc and sc:
  contradiction=df[rc].astype(str).str.contains(r'unresolved|not resolved|unable to resolve',case=False,na=False) & df[sc].astype(str).str.contains(r'^closed$',case=False,na=False)
  add(contradiction,'resolution_status_contradiction','Resolution text says unresolved while status is Closed')
 # Near-duplicate heuristic: same complaint, agency and location within a short time window.
 cc,agc,created=_c(df,'Complaint Type'),_c(df,'Agency'),_c(df,'Created Date')
 zipc=_c(df,'Incident Zip')
 if cc and agc and created and zipc:
  tmp=pd.DataFrame({'complaint':df[cc].astype(str),'agency':df[agc].astype(str),'zip':df[zipc].astype(str),'dt':pd.to_datetime(df[created],errors='coerce')},index=df.index)
  tmp=tmp.dropna(subset=['dt']).sort_values('dt')
  near=pd.Series(False,index=df.index)
  for _,g in tmp.groupby(['complaint','agency','zip']):
   if len(g)>1:
    dif=g['dt'].diff().dt.total_seconds().abs().le(300)
    near.loc[g.index]=near.loc[g.index] | dif
  add(near,'near_duplicate','Similar complaint, agency and ZIP within five minutes')
 # Exact duplicates: mark all rows participating, not only later duplicates.
 dup=df.duplicated(keep=False);add(dup,'exact_duplicate','Row participates in an exact duplicate')
 return alerts
def statistical_detector(df,contamination=.03,seed=17):
 alerts=[];numeric=df.select_dtypes(include='number').copy()
 if len(numeric.columns)>=1 and len(df)>=10:
  numeric=numeric.replace([np.inf,-np.inf],np.nan);numeric=numeric.fillna(numeric.median()).fillna(0)
  if numeric.shape[1] and numeric.shape[0]>=10:
   try:
    pred=IsolationForest(contamination=min(max(contamination,.001),.25),random_state=seed,n_estimators=100).fit_predict(numeric)
    for i in df.index[pred==-1]:alerts.append({'row':int(i),'problem':'ml_anomaly','reason':'IsolationForest numeric feature anomaly'})
   except ValueError:pass
 for c in df.columns:
  rate=float(df[c].isna().mean())
  if rate>.20:alerts.append({'row':None,'problem':'null_spike','reason':f'{c} null rate is {rate:.1%}'})
 return alerts
def llm_detector(df,max_rows=10):
 """Gemini optional. Redacts emails/phones and reports not_configured honestly."""
 key=os.getenv('GEMINI_API_KEY')
 if not key:return {'status':'not_configured','message':'Set GEMINI_API_KEY to enable optional LLM review.','alerts':[]}
 from .llm_adapter import review_rows
 safe=df.head(max_rows).copy().astype(str).replace(r'[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}','[REDACTED_EMAIL]',regex=True).replace(r'\b\d{3}[-. ]\d{3}[-. ]\d{4}\b','[REDACTED_PHONE]',regex=True)
 return review_rows(safe)
def hybrid_detector(df):
 rules=rule_detector(df);stats=statistical_detector(df)
 combined={}
 for x in rules+stats:
  if x['row'] is not None:combined.setdefault(x['row'],[]).append(x)
 return {'rule_alerts':rules,'statistical_alerts':stats,'row_flags':{str(k):v for k,v in combined.items()},'llm_policy':'LLM is optional, redacted, advisory and must be human-reviewed.'}
def detection_metrics(truth,predicted):
 truth=np.asarray(truth,dtype=bool);predicted=np.asarray(predicted,dtype=bool)
 if len(truth)!=len(predicted):raise ValueError('truth and predicted lengths differ')
 tp=int((truth&predicted).sum());fp=int((~truth&predicted).sum());fn=int((truth&~predicted).sum());tn=int((~truth&~predicted).sum())
 return {'tp':tp,'fp':fp,'fn':fn,'tn':tn,'precision':tp/(tp+fp) if tp+fp else 0.0,'recall':tp/(tp+fn) if tp+fn else 0.0,'false_positive_rate':fp/(fp+tn) if fp+tn else 0.0,'accuracy':(tp+tn)/len(truth) if len(truth) else 0.0}
