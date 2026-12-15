"""Recalculate the audit from the FEC subset, fixed directories and original benchmarks. Python 3.10+."""
from pathlib import Path
from collections import defaultdict,Counter
from decimal import Decimal as D
from datetime import date,timedelta
import csv,json,sys,re
work=Path(__file__).resolve().parent
dest=Path(sys.argv[1]) if len(sys.argv)>1 else work/'tables'
dest.mkdir(exist_ok=True,parents=True)
def read(name):
 with (work/(name+'.csv')).open(encoding='utf-8-sig',newline='') as f:yield from csv.DictReader(f)
def write(name,header,rows):
 with (dest/(name+'.csv')).open('w',encoding='utf-8-sig',newline='') as f:
  c=csv.writer(f);c.writerow(header.split());c.writerows(rows)
def norm(x):return re.sub('[^A-Z0-9]+',' ',x.upper()).strip()
def dollars(cents):return format(D(cents)/100,'.2f')
def url(n):return 'https://docquery.fec.gov/dcdev/posted/'+str(n)+'.fec'
def peak(ds):
 # Enumerate the exact signed maximum over complete inclusive windows, even near corrections.
 if not ds:return ['','',0,0]
 day=date(2025,1,1);last=date(2026,11,11)
 val=sum(ds.get(day+timedelta(days=j),0)for j in range(13));start=day;best=val
 while day<last:
  val+=ds.get(day+timedelta(days=13),0)-ds.get(day,0)
  day+=timedelta(days=1)
  if val>best:start=day;best=val
 end=start+timedelta(days=12)
 # The last tied start with the same included receipt dates avoids leading empty days.
 inside=sorted(t for t in ds if start<=t<=end)
 if inside:
  candidate=min(inside[0],last)
  if sum(ds.get(candidate+timedelta(days=i),0)for i in range(13))==best:
   start=candidate;end=start+timedelta(days=12)
 return [start.isoformat(),end.isoformat(),best,sum(start<=t<=end for t in ds)]
roster={x['member_id']:x for x in read('roster')};cm={x['committee_id']:x for x in read('committees')}
firms={x['company']:x['alias'].split('|') for x in read('aliases')}
aliases={v:k for k,vs in firms.items() for v in vs}
assert len(aliases)==sum(map(len,firms.values()))
old={x['sub']:x for x in read('baseline')};raw=json.loads((work/'raw.json').read_text());api=json.loads((work/'checks.json').read_text())
assert len(old)==9009 and len(roster)==533
seen=set();base=set();data=[];extras=[];other=[];collisions=[];tot=Counter();jt=defaultdict(Counter);rows=defaultdict(list);daily=defaultdict(Counter);pac=defaultdict(Counter);pacrows=[];exclude=Counter();nonexact=Counter();nonexact_amt=Counter();queue=[]
hdr='company member_id member seat committee_id committee designation date usd field employer_alias occupation_alias type file transaction sub image FEC_file'
extraheader=hdr+' job_in_employer_field electronic_file_match OpenFEC_match'
for x in read('hits'):
 k=x['cmte'];d=x['date'];t=d[4:]+d[:4]
 if x['entity']!='IND' or x['memo']=='X' or x['type'] not in ('15','15E') or not '20250101'<=t<='20261123' or k not in cm:continue
 e=aliases.get(norm(x['employer']));o=aliases.get(norm(x['occupation']));m=cm[k]['member_id'];g=cm[k]['designation']
 if not e and not o:
  if m and re.search(r'\b(ANTHROPIC|OPEN[ .-]?AI|AMAZON|GOOGLE|META|FACEBOOK|NVIDIA|MICROSOFT|ALPHABET|DEEP[ .-]?MIND|AWS|X[ .-]?AI)\b',x['occupation'],re.I):
   nonexact[norm(x['occupation'])]+=1
   nonexact_amt[norm(x['occupation'])]+=int(x['amount'])
   queue.append([m,roster[m]['member'],k,t,norm(x['occupation']),x['amount'],x['transaction'],x['file'],url(x['file'])])
  continue
 if e and o and e!=o:collisions.append(x['sub']);continue
 key=x['sub']
 if key in seen:continue
 seen.add(key);co=e or o;v=int(x['amount'])*100
 dt=date.fromisoformat(t[:4]+'-'+t[4:6]+'-'+t[6:])
 mode='both' if e and o else 'employer' if e else 'occupation'
 bucket='campaign' if m else ('joint' if g=='J' else 'leadership' if g=='D' else 'outside')
 tot[bucket,mode,co]+=v;tot[bucket,mode,co,'n']+=1
 if bucket=='outside':continue
 name=roster[m]['member'] if m else '';seat=roster[m]['seat'] if m else ''
 record=[co,m,name,seat,k,cm[k]['committee'],g,dt.isoformat(),dollars(v),mode,norm(x['employer']) if e else '',norm(x['occupation']) if o else '',x['type'],x['file'],x['transaction'],key,x['image'],url(x['file'])]
 if not e:
  q=raw[key];assert q[1]==k and q[2].upper()==x['transaction'].upper() and q[3]==t and D(q[4])*100==v and norm(q[6])==norm(x['occupation'])and norm(q[5])==norm(x['employer'])
  if key in api:
   q2=api[key];assert q2['committee_id']==k and q2['contribution_receipt_date'][:10]==dt.isoformat() and D(str(q2['contribution_receipt_amount']))*100==v and q2['memo_code']!='X' and norm(q2['contributor_occupation'])==norm(x['occupation'])
  item=record+[q[5],'Yes','Yes' if key in api else 'Not checked']
  (extras if m else other).append(item)
 if m:
  if e:
   b=old[key];assert [b['company'],b['committee_id'],b['date'],b['image'],int(b['cents'])]==[co,k,dt.isoformat(),x['image'],v];base.add(key)
  data.append(record);rows[co,m].append((dt,v,mode));daily[co,m][dt]+=v
 else:
  jt[co,k][mode]+=v;jt[co,k]['n']+=1
assert set(old)==base and not collisions
for x in read('pac'):
 co=x['company'];m=x['member_id'];c=int(x['cents']);pac[co][m]+=c
 pacrows.append([co,m,roster[m]['member'],x['committee_id'],x['pac_id'],x['date'],dollars(c),x['file'],x['transaction'],url(x['file'])])
assert len(pacrows)==1459
write('campaign_receipts',hdr,sorted(data));write('added_receipts',extraheader,sorted(extras));write('other_added_receipts',extraheader,sorted(other))
write('pac_payments','company member_id member committee_id pac_id date signed_usd file transaction FEC_file',sorted(pacrows))
write('separate_committees','company committee_id committee designation rows employer_only both occupation_only signed_usd',([co,k,cm[k]['committee'],cm[k]['designation'],x['n'],dollars(x['employer']),dollars(x['both']),dollars(x['occupation']),dollars(x['employer']+x['occupation']+x['both'])] for (co,k),x in sorted(jt.items())))
mem=[];summary=[];side=[];clusters=[];events=[];ratios=[]
for co in firms:
 employers=[];added=[];reached=[];positivepac=[];plus=set()
 for m,x in roster.items():
  items=rows[co,m];ds=daily[co,m];orig=sum(v for t,v,mode in items if mode!='occupation');delta=sum(v for t,v,mode in items if mode=='occupation')
  if items:reached.append(m)
  if any(mode!='occupation'for t,v,mode in items):employers.append(m)
  if delta:added.append(m)
  full=orig+delta;pay=pac[co][m]
  if pay>0:positivepac.append(m)
  s,t,val,numdays=peak(ds)
  nc=sum(s<=q.isoformat()<=t for q,v,f in items)
  per=round(val*100/full,2) if full and min(x[1] for x in items)>=0 else ''
  line=[co,m,x['member'],x['seat'],x['party'],x['chamber'],x['energy_commerce'],x['matched']]
  mem.append(line+([dollars(orig),dollars(delta),dollars(full),len(items),sum(f=='occupation' for q,v,f in items),dollars(pay)] if int(x['matched']) else ['']*6))
  if items:
   clusters.append(line+[s,t,dollars(val),nc,numdays,dollars(full),per,'yes' if nc>=3 and numdays>=2 and val>0 else '',sum(v<0 for _,v,_ in items)])
   for day,amt in sorted(ds.items()):events.append([co,m,day.isoformat(),dollars(amt),dollars(sum(v for z,v,f in items if z==day and f=='occupation')),sum(z==day for z,v,f in items)])
 b=tot['campaign','employer',co]+tot['campaign','both',co];d=tot['campaign','occupation',co]
 summary.append([co,dollars(b),dollars(d),dollars(b+d),tot['campaign','occupation',co,'n'],len(added),len(employers),len(reached),len(set(reached)-set(employers)),dollars(sum(pac[co].values())),len(positivepac),len(set(positivepac)|set(reached))])
 for designation in ['joint','leadership']:
  am=[tot[designation,method,co] for method in ('employer','both','occupation')]
  side.append([co,designation,*map(dollars,am),dollars(sum(am)),tot[designation,'occupation',co,'n']])
 for include in (False,True):
  for occ in (False,True):
   grp=[[],[]]
   for m,x in roster.items():
    if x['chamber']!='House' or x['matched']!='1':continue
    grp[int(x['energy_commerce'])].append(sum(v for t,v,f in rows[co,m] if occ or f!='occupation')+(pac[co][m] if include else 0))
   assert list(map(len,grp))==[375,54]
   av=[sum(g)/len(g) for g in grp]
   ratios.append([co,'either' if occ else 'employer','individuals + PAC' if include else 'individuals',dollars(sum(grp[1])),dollars(sum(grp[0])),round(av[1]/100,2),round(av[0]/100,2),round(av[1]/av[0],5) if av[0] else ''])
prefix='company member_id member seat party chamber energy_commerce matched'
write('company_totals','company employer_usd increase_usd revised_usd added_rows changed_members employer_reach revised_reach added_reach pac_net_usd positive_pac_reach either_or_pac_reach',summary)
write('other_totals','company category employer_only both occupation_only signed_usd added_rows',side)
memberhdr=prefix+' employer_usd increase_usd revised_usd receipts added_rows pac_net_usd'
write('members',memberhdr,mem);write('changes',memberhdr,sorted([x for x in mem if x[9] and float(x[9])],key=lambda x:-float(x[9])))
write('peak_13_days',prefix+' start end peak_usd receipts active_dates campaign_usd pct_of_campaign_amount multiple_dates_3plus_receipts negative_rows',sorted(clusters,key=lambda x:-float(x[10])))
write('daily','company member_id date signed_usd added_usd rows',events)
write('energy_commerce','company field scope committee_usd other_House_usd committee_mean other_House_mean ratio',ratios)
print('campaign',len(data),len(extras),'outside additions',len(other),'unique changed',len(set(x[1] for x in extras)),'co-member',len(clusters))
print('Totals',[(sum(D(x[q])for x in summary))for q in (1,2,3,9)])
print('New pairs and concentrations')
for x in summary: print(x[:9])
print('ratios', [x[-1] for x in ratios[:4]])
print('clustering',[(x[2],x[8:14])for x in sorted((x for x in clusters if x[0]=='Anthropic' and x[-2]),key=lambda x:-float(x[10]))[:5]])
print("non-alias occupation phrases",sum(nonexact.values()))
print('universe reach',len({x[1]for x in mem if int(x[11]or 0)>int(x[12]or 0)}),len({x[1]for x in mem if int(x[11]or 0)}))
print("new across roster",{x[2]for x in mem if int(x[11]or 0)}-{x[2]for x in mem if int(x[11]or 0)>int(x[12]or 0)})
print('any including PAC', len({x[1]for x in mem if int(x[11]or 0)>int(x[12]or 0) or float(x[13]or 0)>0}),len({x[1]for x in mem if int(x[11]or 0) or float(x[13]or 0)>0}))
print('leaders',[(x[0],x[2],x[8],x[9],x[10],x[11]) for x in sorted(clusters,key=lambda x:-float(x[10]))[:8]])
print('increases',len(extras),len(set(e[15] for e in extras)),len(set(e[13] for e in extras)))
assert len({tuple(x[13:15])for x in extras+other})==len(extras+other)



write('excluded_phrases','member_id member committee_id date_yyyymmdd occupation_phrase excluded_usd transaction file FEC_file',sorted(queue))
print([(k,q,nonexact_amt[k]) for k,q in nonexact.items()])
