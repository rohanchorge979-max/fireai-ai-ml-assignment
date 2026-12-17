"""Seeded, labelled corruption injection for representative NYC 311-like frames."""
import random
import pandas as pd
PROBLEM_TYPES=['renamed_or_dropped_column','column_type_change','date_format_switch','latitude_longitude_swapped','exact_duplicates','near_duplicates','agency_null_spike','closed_before_created','zip_borough_inconsistent','complaint_descriptor_inconsistent','resolution_status_contradiction','personal_data_in_text']
ALIASES={'Complaint Type':'complaint_type','Descriptor':'descriptor','Resolution Description':'resolution_description','Created Date':'created_date','Closed Date':'closed_date','Agency':'agency','Latitude':'latitude','Longitude':'longitude','Incident Zip':'incident_zip','Borough':'borough','Status':'status'}
def col(df,name):
 for c in (name,ALIASES.get(name),name.lower().replace(' ','_')):
  if c in df.columns:return c
 return None
def inject(df,problem,rate=.02,seed=7):
 if not 0<rate<=1:raise ValueError('rate must be in (0, 1]')
 if problem not in PROBLEM_TYPES:raise ValueError(f'Unknown problem: {problem}')
 if len(df)==0:raise ValueError('Cannot inject into empty dataframe')
 out=df.copy(deep=True);rng=random.Random(seed);n=max(1,int(len(out)*rate));idx=rng.sample(list(out.index),min(n,len(out)))
 labels=pd.Series(False,index=out.index,name='is_corrupt')
 def mark(): labels.loc[idx]=True
 if problem=='renamed_or_dropped_column':
  if len(out.columns):out=out.rename(columns={out.columns[0]:'unexpected_'+str(out.columns[0])})
  mark()
 elif problem=='column_type_change':
  c=col(out,'Latitude') or out.columns[0];out[c]=out[c].astype(str);labels.loc[:]=True
 elif problem=='date_format_switch':
  c=col(out,'Created Date')
  if c:
   parsed=pd.to_datetime(out.loc[idx,c],errors='coerce');out.loc[idx,c]=parsed.dt.strftime('%d-%m-%Y');mark()
 elif problem=='latitude_longitude_swapped':
  a,b=col(out,'Latitude'),col(out,'Longitude')
  if a and b:
   x=out.loc[idx,a].copy();out.loc[idx,a]=out.loc[idx,b].values;out.loc[idx,b]=x.values;mark()
 elif problem=='exact_duplicates':
  copies=out.loc[idx].copy();labels.loc[idx]=True;out=pd.concat([out,copies],ignore_index=True);labels=pd.concat([labels.reset_index(drop=True),pd.Series(True,index=range(len(labels),len(labels)+len(copies)))])
 elif problem=='near_duplicates':
  c=col(out,'Created Date')
  if c:
   d=pd.to_datetime(out.loc[idx,c],errors='coerce');out.loc[idx,c]=(d+pd.Timedelta(minutes=2)).astype(str)
  else:out.loc[idx,out.columns[0]]=out.loc[idx,out.columns[0]].astype(str)+' '
  mark()
 elif problem=='agency_null_spike':
  c=col(out,'Agency')
  if c:out.loc[idx,c]=None;mark()
 elif problem=='closed_before_created':
  a,b=col(out,'Created Date'),col(out,'Closed Date')
  if a and b:
   d=pd.to_datetime(out.loc[idx,a],errors='coerce');out.loc[idx,b]=(d-pd.Timedelta(days=1)).astype(str);mark()
 elif problem=='zip_borough_inconsistent':
  c=col(out,'Incident Zip')
  if c:out.loc[idx,c]='00000';mark()
 elif problem=='complaint_descriptor_inconsistent':
  c=col(out,'Descriptor')
  if c:out.loc[idx,c]='UNRELATED_TEST_DESCRIPTOR';mark()
 elif problem=='resolution_status_contradiction':
  a,b=col(out,'Resolution Description'),col(out,'Status')
  if a and b:out.loc[idx,a]='The issue remains unresolved';out.loc[idx,b]='Closed';mark()
 elif problem=='personal_data_in_text':
  c=col(out,'Resolution Description') or col(out,'Descriptor')
  if c:out.loc[idx,c]='Contact demo.person@example.com or 212-555-0100';mark()
 return out,labels.reset_index(drop=True)
