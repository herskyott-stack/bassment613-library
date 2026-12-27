# Adds the holiday designs to the store page and to the price list the checkout uses. Safe to run twice.
import json,re,base64,io,sys,os
from PIL import Image
R=sys.argv[1];AR=json.load(open('new/ar.json'))
ALLP=['team-red','purple','team-royal','carolina','light-pink','lavender','team-gold','black','adobe','forest-green','maroon','bone','dusty-rose']
ex=lambda L,*x:[a for a in L if a not in x]
D={
'newyear-gold':('Countdown 2027','Countdown','Gold',['Y','F','A','P','W','K'],dict(p=ex(ALLP,'purple','team-gold','carolina'),w=['washed-black','slate','washed-maroon'],h=['black','storm-blue'],c=['black','maroon'],t=['black','french-navy'],z=['black'],b=['black','navy','dark-grey'],pa=['black','white'])),
'xmas-lights':('Lights Out','Lights Out','Tangled',['KG','R','W','OG','Y','A','F','K'],dict(p=['team-red','black','bone','maroon','light-pink'],w=['washed-black','washed-maroon','slate'],h=['black','sandstone'],c=['black','maroon'],t=['black','natural-raw'],z=['dust','black'],b=['red','white','black'],pa=['white','black'])),
'winter-ice':('Deep Freeze','Deep Freeze','Ice',['N','A','W'],dict(p=['black','bone','light-pink','lavender','carolina','team-red'],w=['washed-black','slate','alpine'],h=['black','sandstone'],c=['black','maroon'],t=['black','natural-raw'],z=['black','dust'],b=['black','white','heather-grey','royal'],pa=['white','black'])),
'val-candy':('Heartwired, Candy','Heartwired','Candy',['M','F','W','K'],dict(p=['light-pink','black','bone','dusty-rose','lavender'],w=['washed-pink','washed-black','slate'],h=['black','sandstone'],c=['black','forest'],t=['black','natural-raw'],z=['black','dust'],b=['baby-pink','black','white'],pa=['white','black'])),
'val-blood':('Heartwired, Blood','Heartwired','Blood',['K','R','W','M'],dict(p=['bone','light-pink','team-royal','black','team-red'],w=['washed-pink','slate','washed-black'],h=['sandstone','storm-blue','black'],c=['black','forest'],t=['natural-raw','black','french-navy'],z=['dust','black'],b=['red','white','black'],pa=['white','black'])),
'lunar-fire':('Fire Goat','Fire Goat','Ember',['R','Y','M','OG','W','K'],dict(p=['black','bone','team-gold','forest-green','team-royal'],w=['washed-black','slate','alpine'],h=['black','sandstone','storm-blue'],c=['black','forest'],t=['black','natural-raw','french-navy'],z=['black','dust'],b=['black','gold','navy'],pa=['black','white'])),
'clover-lucky':('Lucky Four','Lucky Four','Clover',['KG','KW','Y','W','K'],dict(p=['black','bone','team-gold','light-pink','lavender'],w=['washed-black','slate'],h=['black','sandstone'],c=['black','maroon'],t=['black','natural-raw'],z=['black','dust'],b=['black','white','heather-grey'],pa=['white','black'])),
'hatch-candy':('Hatched','Hatched','Candy',['P','Y','F','A','W','K'],dict(p=['light-pink','carolina','bone','black','team-gold'],w=['washed-pink','alpine','washed-black'],h=['black','sandstone'],c=['black','forest'],t=['black','natural-raw'],z=['black','dust'],b=['baby-pink','white','black'],pa=['white','black']))}
GN=dict(p='pullover',w='washed',h='hoodie',c='crew',t='tee',z='zip',b='beanie',pa='patch')
f=R+'/public/store/index.html';t=open(f).read();cf=R+'/src/data/store-catalog.json';raw=open(cf).read();C=json.loads(raw)
if '"newyear-gold":{' in t:print('already in');sys.exit()
def webp(k,s=None):
  im=Image.open(f'new/{k}.png')
  if s:im.thumbnail(s)
  b=io.BytesIO();im.save(b,'WEBP',quality=88,method=6);return base64.b64encode(b.getvalue()).decode()
N={};I={}
for k,(n,sh,pal,th,av) in D.items():
  a=AR[k];w,h=(5.8,round(5.8/a,2)) if a>=1 else (round(5.8*a,2),5.8)
  A={GN[g]:c for g,c in av.items()};N[k]=dict(name=n,short=sh,pal=pal,fam='Holidays',base=k.split('-')[0],th=th,w=w,h=h,av=A,pf={'patch':.5 if k=='lunar-fire' else .44},id=1);I['art-'+k]=webp(k)
  for g,c in A.items():C['P'][f'{g}.{k}']={'n':n,'up':0 if g in('beanie','patch') else 500,'c':c}
  C['P']['sticker.'+k]={'n':n,'up':0,'c':['white'],'print':1};C['P']['holo.'+k]={'n':n,'up':0,'c':['holo'],'print':1}
js=lambda o:json.dumps(o,separators=(',',':'),ensure_ascii=False)[1:-1]
t=t.replace('"new":{','"new":{'+js(N)+',',1).replace('"img":{','"img":{'+js(I)+',',1).replace('"ic":{','"ic":{'+js({'Holidays':webp('val-candy',(90,112))})+',',1)
open(f,'w').write(t)
ind=1 if raw.startswith('{\n ') else None
open(cf,'w').write(json.dumps(C,separators=(',',':'),ensure_ascii=False) if ind is None else json.dumps(C,indent=len(raw.split('\n')[1])-len(raw.split('\n')[1].lstrip()),ensure_ascii=False))
print('added',len(N),'designs',len(C['P']),'items')
