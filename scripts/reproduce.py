"""Rebuild AINewsIQ's open-model tables with Python 3.10+. No network or API key required."""
from collections import Counter
from pathlib import Path
import csv, hashlib, json, sys

BASE=Path(__file__).resolve().parents[1]
report=BASE/'report'
def read(name):
    return (report/name).read_text(encoding='utf-8-sig')

def extract(text,marker):
    return json.JSONDecoder().raw_decode(text.split(marker,1)[1])[0]

def table(filename,fields,items):
    import io
    out=io.StringIO()
    writer=csv.writer(out,lineterminator='\n')
    writer.writerow(fields.split())
    for row in items:
        writer.writerow(row)
    p=BASE/'data'/filename
    if '--write' in sys.argv:
        p.parent.mkdir(exist_ok=True)
        p.write_bytes(out.getvalue().encode())
    elif p.read_bytes()!=out.getvalue().encode():
        raise ValueError('Mismatch in '+filename)

def check(ok,message):
    if not ok:raise ValueError(message)

def main():
    network=extract(read('network.html'),'const data=')
    nodes=network['nodes']
    ids={n['id'] for n in nodes}
    edges=network['edges']
    check(len(ids)==len(nodes),'Duplicate node identifier')
    check(all(e[k] in ids for e in edges for k in ('source','target')),'Broken endpoint')
    table('entities.csv','id label category role distinct_neighbors',(
        (n['id'],n['label'],n['category'],network['roles'][n['role']][0],
         len({e['target'] if e['source']==n['id'] else e['source'] for e in edges if n['id'] in (e['source'],e['target'])})) for n in nodes))
    table('relationships.csv','atlas_id source target relation family evidence date_display amount_display reference notes source_url',(
        (i,e['source'],e['target'],e['relation'],network['families'][e['family']][0],e['evidence_tier'],e['date'],e['amount'],e['filing_id'],e['notes'],e.get('link') or '') for i,e in enumerate(edges,1)))
    table('lobbying.csv','atlas_id client firm period amount_display notes example_filing',(
        (i,e['source'],e['target'],e['date'],e['amount'],e['notes'],e['link']) for i,e in enumerate(edges,1) if e.get('overlap')))
    table('company_positions.csv','id company topic speaker excerpt date context url',(
        (n['id'],*(n['voice'].get(k,'') for k in ('company','topic','speaker','excerpt','date','context','url'))) for n in nodes if n.get('voice')))
    page=read('fec.html')
    roster,records,stats,titles=[extract(page,key+'=') for key in ('roster','records','stats','titles')]
    rows=[]
    totals=[]
    for company,recipients in records.items():
        totals_cents=Counter()
        reached={'I':set(),'P':set()}
        per_member=Counter()
        for ident,items in recipients.items():
            member,seat,chamber,*_=roster[ident]
            for day,cid,cents,reference,kind in items:
                check(kind in reached and isinstance(cents,int),'Unknown filing type or currency')
                date=day[:4]+'-'+day[4:6]+'-'+day[6:]
                donor=stats[company][5] if kind=='P' else ''
                source='https://docquery.fec.gov/cgi-bin/'+('fecimg/?'+str(reference) if kind=='I' else 'forms/'+donor+'/'+str(reference)+'/')
                rows.append((company,ident,member,seat,chamber,cid,titles[cid],date,kind,donor,cents,source))
                totals_cents[kind]+=cents
                per_member[ident,kind]+=cents
                reached[kind].add(ident)
        check(totals_cents['I']==stats[company][0] and totals_cents['P']==stats[company][2],company+' totals differ')
        for ident in roster:
            if ident in recipients:
                totals.append((company,ident,roster[ident][0],per_member[ident,'I'],per_member[ident,'P']))
    table('campaign_records.csv','company member_id member seat chamber recipient_id committee date kind pac_id signed_cents source_url',rows)
    table('campaign_totals.csv','company member_id member employer_matched_cents pac_net_cents',totals)
    q=list(csv.DictReader(read('quantization-repositories.csv').splitlines()))
    counts=[]
    for model in sorted({r['declared_base'] for r in q}):
        for first,last in [(6,8),(9,9),(10,12),(13,13)]:
            names={r['repository'] for r in q if r['declared_base']==model and f'2026-12-{first:02}'<=r['created_at_utc'][:10]<=f'2026-12-{last:02}'}
            counts.append((model,first,last,len(names),len({n.split('/')[0] for n in names})))
    table('publishing_windows.csv','base december_first_utc december_last_utc listings accounts',counts)
    print('Network',len(nodes),'entities,',len(edges),'records,',len({e['relation'] for e in edges}),'types')
    print('Grades',dict(Counter(e['evidence_tier'] for e in edges)),'| source links',sum(bool(e.get('link')) for e in edges))
    print('Campaign rows',len(rows),'| roster',len(roster))
    print('Qwen4 windows',[(a,b,n,c) for m,a,b,n,c in counts if 'Qwen4' in m])
    manifest=BASE/'SHA256SUMS'
    if '--write' not in sys.argv and manifest.exists():
        for line in manifest.read_text(encoding='utf8').splitlines():
            expected,name=line.split('  ',1)
            file=(BASE/name).resolve()
            check(BASE in file.parents and hashlib.sha256(file.read_bytes()).hexdigest()==expected,'Checksum mismatch '+name)
        print('Checksums verified')
if __name__=='__main__':
    main()
