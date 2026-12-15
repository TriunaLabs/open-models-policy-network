from pathlib import Path
import csv,collections,datetime as dt,sys
out=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).resolve().parent/'tables'
t=out
def read(fn):
 return list(csv.DictReader(fn.open(encoding='utf-8-sig')))
def load(n):return read(t/(n+'.csv'))
def write(fn,head,rows):
 with fn.open('w',newline='',encoding='utf-8-sig')as f:
  cv=csv.writer(f);cv.writerow(head.split());cv.writerows(rows)
def money(n):return f'{n:.2f}'
daily=collections.defaultdict(list)
for x in load('daily'):daily[x['company'],x['member_id']].append((dt.date.fromisoformat(x['date']),int(float(x['signed_usd'])),int(x['rows'])))
summary=load('company_totals')
allpeak=load('peak_13_days')
sensitivity=[]
first=dt.date(2025,1,1);end=dt.date(2026,11,23);length=(end-first).days+1
for x in allpeak:
 co=x['company'];i=x['member_id'];a=[0]*length
 for day,v,n in daily[co,i]:a[(day-first).days]+=v
 from itertools import accumulate
 sums=[0]+list(accumulate(a))
 vals=[max(y-z for y,z in zip(sums[span:],sums)) for span in [7,13,30,90]]
 assert vals[1]==float(x['peak_usd'])
 sensitivity.append([co,i,x['member'],x['seat'],*[money(v)for v in vals],x['campaign_usd']])
write(out/'timing_sensitivity.csv','company member_id member seat max_7_days_usd max_13_days_usd max_30_days_usd max_90_days_usd full_usd',sensitivity)
print(len(sensitivity),'timing comparisons verified')
