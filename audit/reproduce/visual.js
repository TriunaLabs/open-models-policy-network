const $=id=>document.getElementById(id),cash=n=>n.toLocaleString('en-US',{style:'currency',currency:'USD',minimumFractionDigits:0,maximumFractionDigits:2}),esc=s=>String(s).replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('>','&gt;').replaceAll('"','&quot;'),ymd=n=>new Date(n*86400000).toISOString().slice(0,10),day=s=>Date.parse(s+'T00:00:00Z')/86400000;
let span=13,zoom=false,co='Anthropic',id='M001199',rows=[];
const {members,companies,changes,records}=DATA,first=day('2025-01-01'),last=day('2026-11-23'),days=last-first+1;
const opts=Object.keys(members).sort((a,b)=>members[a][0].localeCompare(members[b][0]));
function select(c,m,send=true){
 co=c;id=m;$('company').value=c;$('find').value='';zoom=false;choices();draw();
 if(send)$('explore').scrollIntoView({block:'start'})
}
function choices(){
 const q=$('find').value.toLowerCase().trim();
 const ls=opts.filter(k=>members[k].join(' ').toLowerCase().includes(q))
 if(!ls.includes(id))id=ls[0]||'';
 $('member').innerHTML=ls.map(k=>'<option value="'+k+'">'+esc(members[k][0])+' · '+members[k][1]+(members[k][2]?'':' / unmapped')+'</option>').join('');
 if(!ls.length)$('member').innerHTML='<option>No match</option>';else $('member').value=id
}
function best(a){
 let mx=-Infinity,start=0,sum=0
 for(let i=0;i<a.length;i++){sum+=a[i];if(i>=span)sum-=a[i-span];if(i>=span-1&&sum>mx){mx=sum;start=i-span+1}}
 let t=start;while(t<=start+span-1&&a[t]===0)t++
 if(t<=days-span&&t<start+span&&a.slice(t,t+span).reduce((m,n)=>m+n,0)===mx)start=t
 return [start,start+span-1,mx]
}
const presets=[['Anthropic','M001199','Mast'],['Anthropic','C001119','Craig'],['Google','R000605','Rounds'],['Google','S001195','Jason Smith'],['Anthropic','B001292','Beyer'],['Anthropic','F000480','Fong'],['Anthropic','M001217','Moskowitz'],['Anthropic','R000122','Reed'],['Anthropic','R000605','Rounds']]
$('company').innerHTML=companies.map(r=>'<option>'+r[0]+'</option>').join('')
$('presets').innerHTML=presets.slice(0,7).map((r,i)=>'<button data-pick="'+i+'">'+r[2]+' · '+r[0]+'</button>').join('');
$('firms').innerHTML=companies.map(([c,old,add,rev,n,prior,after,pac],i)=>'<tr id="f'+i+'"><td><button data-company="'+i+'">'+c+'</button></td><td>'+cash(old)+'</td><td class="amt plus">'+(add?'+'+cash(add):'$0')+'<i style="width:'+100*add/31500+'%"></i></td><td><b>'+cash(rev)+'</b></td><td>'+n+'</td><td>'+prior+' → '+after+'</td><td>'+cash(pac)+'</td></tr>').join('')
document.querySelector('#changes tbody').innerHTML=changes.map(([c,k,a,b,n],i)=>'<tr><td><button data-pair="'+i+'">'+esc(members[k][0])+'</button> · '+members[k][1]+'</td><td class="left">'+c+'</td><td>'+cash(a)+'</td><td class="plus">+'+cash(b)+'</td><td>'+cash(a+b)+'</td><td>'+n+'</td></tr>').join('')
$('find').oninput=()=>{choices();zoom=false;draw()};$('member').onchange=e=>{id=e.target.value;zoom=false;draw()};$('company').onchange=e=>{co=e.target.value;zoom=false;draw()}
document.addEventListener('click',e=>{
 const d=e.target.dataset
 if(d.pick!==undefined){if(d.up)span=13;select(...presets[+d.pick].slice(0,2),!!d.up)}
 if(d.pair!==undefined)select(...changes[+d.pair].slice(0,2))
 if(d.company!==undefined){const c=companies[+d.company][0];select(c,DATA.defaults[c]||'M001199')}
 if(d.span){span=+d.span;draw()}
})
$('zoom').onclick=()=>{zoom=!zoom;draw()}
function draw(){
 companies.forEach((r,i)=>$('f'+i).classList.toggle('focus',r[0]===co))
 document.querySelectorAll('[data-span]').forEach(el=>el.setAttribute('aria-pressed',+el.dataset.span===span))
 document.querySelectorAll('[data-pick]').forEach(el=>{const a=presets[+el.dataset.pick];el.setAttribute('aria-pressed',a[0]===co&&a[1]===id)})
 $('zoom').innerText=zoom?'Full period':'Zoom to peak'
 rows=(records[co+'|'+id]||[]);const m=members[id]
 $('ledger').parentElement.open=false;$('ledger').parentElement.hidden=rows.length===0;
 $('selection').innerHTML=m?'<h3>'+esc(m[0])+' · '+m[1]+' &nbsp; / &nbsp; '+co+'</h3>':''
 $('summary').innerHTML='';$('chart').scrollLeft=0
 const a=Array(days).fill(0),b=a.slice(),p=a.slice()
 let ind=0,total=0,extra=0,pactot=0,neg=false;
 for(const [dt,amt,k]of rows){const i=day(dt)-first;if(k==='PAC'){p[i]+=amt;pactot+=amt}else{ind++;a[i]+=amt;total+=amt;if(k==='occupation'){extra+=amt;b[i]+=amt}if(amt<0)neg=true}}
 $('zoom').disabled=!ind
 if(!rows.length)$('chart').innerHTML='<div class="blank">'+(!m?'No member matches this search.':m[2]?'No qualifying individual receipts or connected PAC payments for this selection.':'No authorized campaign committee mapped in the fixed roster. This member was excluded from the comparison.')+'</div>'
 if(!rows.length)return
 const [s,t,peak]=best(a)
 let lo=zoom?Math.max(0,s-span):0,hi=zoom?Math.min(days-1,t+span):days-1
 const sum=(r,k)=>r.slice(0,k).reduce((x,y)=>x+y,0)
 const series=[[],[]];let old=0,cur=0,max=0,min=0
 for(let i=0;i<days;i++){old+=a[i]-b[i];cur+=a[i];series[0].push(old);series[1].push(cur);max=Math.max(max,old,cur);min=Math.min(min,old,cur)}
 if(min===max)max=1
 const L=98,R=940,W=R-L,ref=n=>L+W*(n-lo+.5)/(hi-lo+1),y=n=>212-(n-min)*163/(max-min)
 let svg='<svg viewBox="0 0 972 370" role="img" aria-label="Daily campaign receipts. A complete transaction table follows.">'
 if(ind)svg+='<rect x="'+ref(s-.5)+'" y="32" width="'+(ref(t+.5)-ref(s-.5))+'" height="282" fill="#f7dec7"/>'
 svg+='<text x="12" y="19" class="tag">INDIVIDUAL RECEIPTS · CUMULATIVE</text>'
 const mark=(a,b,c,d,col='#ccd6d0')=>'<line x1="'+a+'" y1="'+b+'" x2="'+c+'" y2="'+d+'" stroke="'+col+'"/>'
 for(let i=0;i<5;i++){let n=min+i*(max-min)/4;svg+=mark(L,y(n),R,y(n))+'<text x="87" y="'+(y(n)+4)+'" text-anchor="end" class="tick">'+cash(n)+'</text>'}
 for(let i=0;i<=6;i++){let u=Math.round(lo+(hi-lo)*i/6),x=ref(u);svg+=mark(x,40,x,316,'#dfe6e0')+'<text class="tick" text-anchor="'+(i===6?'end':i===0?'start':'middle')+'" x="'+x+'" y="341">'+ymd(first+u)+'</text>'}
 for(let j of [1,0]){
 let d='M'+L+' '+y(lo?series[j][lo-1]:0)
 for(let i=lo;i<=hi;i++)if(i===0||series[j][i]!==series[j][i-1])d+=' H'+ref(i)+' V'+y(series[j][i])
 svg+='<path d="'+d+' H'+R+'" stroke="'+(j?'#066451':'#8d9992')+'" fill="none" stroke-width="'+(j?3:1.5)+'" '+(j?'':'stroke-dasharray="5 5"')+'/>'
 }
 let biggest=Math.max(1,...a.concat(p,b).map(Math.abs))
 for(let [j,label,col]of [[0,'Employer','#096351'],[1,'Added','#ab4220'],[2,'PAC','#65537c']]){
 let h=246+j*29;svg+=mark(L,h,R,h)+'<text x="87" y="'+(h+4)+'" text-anchor="end" class="tick">'+label+'</text>'
 for(let i=lo;i<=hi;i++){
 const amt=j===0?a[i]-b[i]:j===1?b[i]:p[i];if(!amt)continue
 const x=ref(i),r=3.5+8*Math.sqrt(Math.abs(amt)/biggest),tip=ymd(first+i)+' · '+label+' · '+cash(amt)
 svg+='<g tabindex="0" aria-label="'+tip+'" data-tip="'+tip+'" fill="'+(amt<0?'white':col)+'" stroke="'+col+'" stroke-width="1.5"><title>'+tip+'</title>'+(j===2?'<rect x="'+(x-r)+'" y="'+(h-r)+'" width="'+2*r+'" height="'+2*r+'"/>':'<circle cx="'+x+'" cy="'+h+'" r="'+r+'"/>')+'</g>'
 }}
 $('chart').innerHTML=svg+'</svg><div class="note" id="tip" style="padding-left:14px">Daily markers show signed amounts by category.</div>'
 const chart=$('chart')
 if(ind&&chart.scrollWidth>chart.clientWidth)chart.scrollLeft=Math.max(0,chart.scrollWidth*(ref((s+t)/2)/972)-chart.clientWidth/2)
 $('chart').querySelectorAll('[data-tip]').forEach(el=>el.onfocus=el.onmouseenter=el.onclick=()=>{$('tip').innerText=el.dataset.tip})
 const count=rows.filter(r=>r[2]!=='PAC'&&day(r[0])-first>=s&&day(r[0])-first<=t).length
 $('summary').innerHTML='<div class="stats"><b>'+cash(total)+' in campaign receipts</b> &nbsp;·&nbsp; '+cash(extra)+' added from occupation &nbsp;·&nbsp; '+cash(pactot)+' in separate PAC payments<br>'+(ind?'Peak '+span+' days &nbsp;·&nbsp; '+ymd(first+s)+' to '+ymd(first+t)+' &nbsp;·&nbsp; <b>'+cash(peak)+'</b> across '+count+' entries'+(total>0&&!neg?' ('+(100*peak/total).toFixed(1)+'%)':''):'No qualifying individual receipts.')+'</div>'+(neg?'<p class="note">Includes negative entries. Peak shares are suppressed because adjustments can distort percentages.</p>':'')+(id==='B001303'&&co==='Anthropic'?'<p><b>Refunded.</b> The campaign separately reported returning $35,000.</p>':'')+(id==='M001199'&&co==='Anthropic'?'<p>Joint receipts are excluded from the plot. <a href="#scope">Reconcile the $57,000 figure ↓</a></p>':'')
 $('count').textContent='Inspect '+rows.length+' transactions and sources'
 $('ledger').innerHTML='<table><thead><tr><th>Date</th><th>Amount</th><th>Source field</th><th>Campaign ID</th><th>Transaction</th><th>FEC filing</th></tr></thead><tbody>'+rows.map(([dt,n,k,c,f,tx])=>'<tr><td>'+dt+'</td><td>'+cash(n)+'</td><td>'+k+'</td><td>'+c+'</td><td>'+esc(tx)+'</td><td><a href="https://docquery.fec.gov/dcdev/posted/'+f+'.fec" target="_blank" rel="noopener">'+f+' ↗</a></td></tr>').join('')+'</tbody></table>'
}
$('save').onclick=()=>{
 const text=[['company','member_id','member','date','signed_usd','type','committee_id','file','transaction'],...rows.map(row=>[co,id,members[id][0],...row])].map(row=>row.map(x=>'"'+String(x).replaceAll('"','""')+'"').join(',')).join('\r\n')
 const a=document.createElement('a');a.href=URL.createObjectURL(new Blob([text],{type:'text/csv'}));a.download=co+'-'+id+'.csv';a.click();setTimeout(()=>URL.revokeObjectURL(a.href),1000)
}
select(co,id,false)
</script></html>
