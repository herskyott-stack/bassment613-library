# builds the @hersky.store calendar: 1 video about 10 pieces, then the 10 pieces one by one, then the next set
import json,sys,datetime as dt
from plan import C
from posts import info,m,short
ORDER=[int(x) for x in sys.argv[2].split(',')];HOLD=[int(x) for x in sys.argv[3].split(',') if x];f=sys.argv[1]
U='https://raw.githubusercontent.com/herskyott-stack/bassment613-library/social-media/brands/drop/';A='17841425199455111'
TAG={'hockey':'#hockeyjersey','ball':'#basketballjersey','duff':'#festivalbag','pack':'#festivalbag','tote':'#totebag','bag':'#festivalbag','fanny':'#fannypack','flag':'#festivalflag','bandana':'#bandana','gaiter':'#festivalgear','pins':'#enamelpins','holo':'#stickers','patch':'#patches','patchsq':'#patches','beanie':'#beanie','snapback':'#snapback','trucker':'#truckerhat','bucket':'#buckethat'}
SE={'newyear':'#newyears #2027','xmas':'#christmas','winter':'#winterstyle','val':'#valentinesday','lunar':'#lunarnewyear #yearofthegoat','clover':'#stpatricksday','hatch':'#easter'}
END=['Made to order. Canada and the US.\nhersky.info/merch','2 pieces is 5% off, 5 or more is 15% off. Mix anything.\nhersky.info/merch','Spin it in 3D before you buy it: hersky.info/merch','US$5.95 shipping, free over US$75.\nhersky.info/merch']
I=[]
for n,c in enumerate(ORDER):
  t,h,L=C[c-1];lo=min(info(s)['p'] for s,_,_ in L);hi=max(info(s)['p'] for s,_,_ in L)
  cap=f"{t}: 10 pieces, and the idea behind each one.\n\n"+'\n'.join(f"{i+1}. {short(info(s)['name'])}, US${m(info(s)['p'])}" for i,(s,_,_) in enumerate(L))+"\n\nPrice sheet: 2 pieces 5% off, 3 are 7%, 4 are 10%, 5 or more 15%. Mix anything.\nWhere: hersky.info/merch\nMade to order. US$5.95 shipping in Canada and the US, free over US$75.\n\nWhich number are you taking?\n\n#hersky #ravewear #festivalfashion #riddim"
  I.append(dict(id=f'drop{c:02d}-video',type='reel',media=[U+f'reel{c:02d}.mp4'],caption=cap,ai=True,c=c))
  for i,(s,_,d) in enumerate(L):
    x=info(s);g,k=s.split('.',1);tg=' '.join(['#hersky','#ravewear',TAG.get(g,'#embroidery'),SE.get(k.split('-')[0],'#festivalfashion')])
    I.append(dict(id=f'drop{c:02d}-{i+1:02d}',type='image',media=[U+f'{c:02d}-{i+1:02d}.jpg'],caption=f"{d}\n\n{short(x['name'])}, {x['kind'].lower()}. US${m(x['p'])}.\n{END[(i+n)%4]}\n\n{tg}",c=c))
S=[f'{dt.date(2026,12,27)+dt.timedelta(d)} {h}:00' for d in range(36) for h in(12,18,21)];S+=['2027-01-31 12:00','2027-01-31 18:00'];S=sorted(S)
Q=json.load(open(f));Q['items']=[x for x in Q['items'] if x['account']!=A];last={}
assert len(S)==len(I)==110
for s,x in zip(S,I):
  last[s]=last.get(s,0)+1;c=x.pop('c');Q['items'].append(dict(slot=s,order=last[s],account=A,account_name='hersky.store',**x,**({'hold':True} if c in HOLD else {})))
json.dump(Q,open(f,'w'),indent=1,ensure_ascii=False)
for x in Q['items']:
  if x['account']==A and x['type']=='reel':print(x['slot'],x['id'],x.get('hold',''))
