import os,json,datetime as d
from playwright.sync_api import sync_playwright
import posts
SEQ=['p-first15:1','c-addons:1','c-addons:2','c-addons:3','rv-matt:1','c-bilingual:1','c-bilingual:2','c-bilingual:3','c-corp:1','c-corp:2','rv-ivan:1','c-newdj:1','c-newdj:2','c-newdj:3','c-newdj:4','c-newdj:5','c-newdj:6','rv-brianna:1','c-songqueue:1','c-songqueue:2','c-songqueue:3',
'rv-sydney:1','c-venue:1','c-venue:2','p-dates:1','c-private:1','c-private:2','rv-jordan:1','c-vj:1','c-vj:2','c-edm:1','c-edm:2','rv-ben:1','c-web:1','c-web:2','c-web:3','rv-sergiu:1','c-school:1','c-school:2','rv-joseph:1','p-return20:1']
SUB={('c-addons',1):('k','Add-ons, with prices'),('c-venue',1):('k','Before you book'),('c-corp',1):('h','Staff party planners, this one’s for you')}
if __name__=='__main__':
  os.makedirs('../pub/story',exist_ok=True)
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);pg=b.new_page(viewport=dict(width=1080,height=1920))
    for s in SEQ:
      n,i=s.split(':');i=int(i);l,ph,k,h,t=posts.B[n][i-1]
      if (n,i) in SUB: a,v=SUB[(n,i)];k,h=(v,h) if a=='k' else (k,v)
      x=posts.page(l,ph,k,h,t,0,1).replace('height:1350px','height:1920px').replace('.at{position:absolute;top:56px','.at{position:absolute;top:262px').replace('style="bottom:110px"','style="bottom:400px"').replace('style="top:330px"','style="top:640px"').replace('style="top:190px"','style="top:480px"')
      open('/tmp/x.html','w').write('<meta charset=utf8>'+x);pg.goto('file:///tmp/x.html');pg.evaluate("document.fonts.ready")
      o=pg.evaluate("(()=>{const c=document.querySelector('#c'),h=c.querySelector('h1');let f=parseFloat(getComputedStyle(h).fontSize);const bad=()=>{const r=c.getBoundingClientRect();return r.top<330||r.bottom>1540||h.scrollWidth>h.clientWidth+2};while(bad()&&f>56){f-=4;h.style.fontSize=f+'px'}return bad()})()")
      if o: print('OVER',s)
      pg.screenshot(path=f'../pub/story/{n}-{i}.jpg',type='jpeg',quality=88)
  old={i['id']:i for i in json.load(open('../pub/queue.json'))['items'] if i['type']!='story'}
  base='https://raw.githubusercontent.com/herskyott-stack/bassment613-library/social-media/'
  F={'25 11:00':'c-packages','25 13:30':'requests','25 16:00':'c-playlist','25 18:30':'first15','25 21:00':'c-floor','26 09:00':'whyus','26 11:30':'c-timeline','26 14:00':'djdonts','26 16:30':'c-mentor','26 19:00':'classic','26 21:00':'c-firstdance'}
  it=iter(SEQ);Q=[]
  for x in (25,26):
    for h in range(9,22):
      for m in ('00','30'):
        t=f'{x} {h:02d}:{m}';slot='2026-12-'+t
        if t in F: Q.append({**old[F[t]],'slot':slot})
        else: s=next(it).replace(':','-');Q.append({'slot':slot,'id':'story-'+s,'type':'story','media':[base+f'story/{s}.jpg']})
  assert next(it,None) is None and len(Q)==52
  json.dump({'account':'17841444167966657','timezone':'America/Toronto','items':Q},open('../pub/queue.json','w'),indent=1,ensure_ascii=False)
  print(len(Q),sum(q['type']=='story' for q in Q))
