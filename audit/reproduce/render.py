from pathlib import Path
import csv,json,collections
w=Path(__file__).parent
import sys
out=Path(sys.argv[1]) if len(sys.argv)>1 else w.parent
def load(n):
 d=out if n!='roster' else w
 return list(csv.DictReader((d/(n+'.csv')).open(encoding='utf-8-sig')))
records=collections.defaultdict(list)
for key in ['campaign_receipts','pac_payments']:
 for x in load(key):records[x['company']+'|'+x['member_id']].append([x['date'],float(x.get('signed_usd',x.get('usd'))),x.get('field','PAC'),x['committee_id'],x['file'],x['transaction']])
for key in records:records[key].sort()
companies=[[r['company'],float(r['employer_usd']),float(r['increase_usd']),float(r['revised_usd']),int(r['added_rows']),int(r['employer_reach']),int(r['revised_reach']),float(r['pac_net_usd'])]for r in load('company_totals')]
defaults={}
for x in load('peak_13_days'):defaults.setdefault(x['company'],x['member_id'])
defaults['Anthropic']='M001199'
data=dict(records=records,defaults=defaults,companies=companies,members={r['member_id']:[r['member'],r['seat'],int(r['matched'])] for r in load('roster')},changes=[[r['company'],r['member_id'],float(r['employer_usd']),float(r['increase_usd']),r['added_rows']]for r in load('changes')])
source=(w/'visual.html').read_text(encoding='utf8').replace('__PAYLOAD__',json.dumps(data,ensure_ascii=False,separators=(',',':')).replace('<',r'\u003c'))+(w/'visual.js').read_text(encoding='utf8')
(out/'index.html').write_text(source,encoding='utf8')
print('HTML',len(source),'combinations with records',len(records))

