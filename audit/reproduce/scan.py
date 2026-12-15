"""Stream the full FEC individual file once, excluding the duplicate by_date tree.
Usage: python scan.py indiv26.zip hits.csv (ripgrep optional for speed). No donor contact data are written."""
from pathlib import Path
import time,zipfile,csv,re,sys,shutil,subprocess,threading,hashlib,json
start=time.monotonic()
root=Path(__file__).resolve().parent
zpath=Path(sys.argv[1]) if len(sys.argv)>1 else root/'indiv26.zip'
out=Path(sys.argv[2]) if len(sys.argv)>2 else root/'hits.csv'
for _ in range(90):
 if zipfile.is_zipfile(zpath):break
 time.sleep(2)
z=zipfile.ZipFile(zpath);item=z.getinfo('itcont.txt')
print(item.file_size,item.date_time,flush=True)
# All aliases contain one of these immutable letter runs after case folding.
pattern=r'ANTHROP|ANTRHOP|ANTROPIC|OPEN|GOOGLE|ALPHABET|DEEP|MICROSOFT|AMAZON|AWS|META|FACEBOOK|NVIDIA|X[^A-Z0-9\r\n|]*AI'
rx=re.compile(pattern.encode())
fields=[0,4,5,6,11,12,13,14,15,16,17,18,20]
cnt=0;errors=[];lines=0
def scan(source,w,fast):
 global cnt
 for line in source:
  a=line.rstrip(b'\r\n').split(b'|')
  if len(a)!=21:continue
  if not (rx.search(a[11].upper()) or rx.search(a[12].upper())): continue
  w.writerow([a[j].decode('latin1') for j in fields])
  cnt+=1
  if cnt%100000==0:print(cnt,round(time.monotonic()-start),flush=True)
with out.with_suffix('.part').open('w',encoding='utf8',newline='') as sink,z.open(item) as f:
 w=csv.writer(sink);w.writerow('cmte image type entity employer occupation date amount other transaction file memo sub'.split())
 if shutil.which('rg'):
  proc=subprocess.Popen(['rg','--no-config','--text','--no-unicode','--no-heading','--no-line-number','--color','never','-i','-e',pattern,'-'],stdin=subprocess.PIPE,stdout=subprocess.PIPE)
  def pump():
   global lines
   try:
    while chunk:=f.read(4*1024*1024):
     lines+=chunk.count(b'\n');proc.stdin.write(chunk)
   except Exception as e:errors.append(str(e))
   finally:proc.stdin.close()
  job=threading.Thread(target=pump);job.start();scan(proc.stdout,w,True);job.join()
  assert proc.wait()==0 and not errors,errors
 else:
  scan(f,w,False)
out.with_suffix('.part').replace(out)
meta=dict(file=zpath.name,bytes=zpath.stat().st_size,member=item.filename,uncompressed=item.file_size,crc32='%08x'%item.CRC,stamp=item.date_time,lines=lines,candidate_rows=cnt)
out.with_suffix('.json').write_text(json.dumps(meta,indent=2),encoding='utf8')
print(meta,round(time.monotonic()-start))

