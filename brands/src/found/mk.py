import sys,json,subprocess,numpy as np
from snd import *
from playwright.sync_api import sync_playwright
R='#ff4f55';K='#121314';W='#f1ece2';S2='#ffb020'
# voices: label, pattern(16), find, idx, kwargs
BEATS={
'f-kitchen':dict(bpm=96,hook='This beat is a kitchen',end='What should we make a beat from next?',V=[
 ('Wooden bowl','x.....x.x.....x.','wood-bowl-put-wood',1,dict(d=.5,lvl=.42,lp=2500)),
 ('Nuts in a pot','....x.......x...','metal-pot-drop-nuts',0,dict(d=.45,lvl=.22,hp=150,pk=1)),
 ('Fork on a dish','x.x.x.xxx.x.x.x.','fork-on-dish',1,dict(d=.13,lvl=.09,hp=1500)),
 ('Bottle uncork','...x......x..x..','glass-uncork',0,dict(d=.35,lvl=.2))]),
'f-casino':dict(bpm=124,hook='This beat is a card table',end='Poker night or rave?',V=[
 ('Die on the table','x...x...x...x...','die-throw',2,dict(d=.3,lvl=.6,semi=-14,lp=420,drive=3)),
 ('Chips','....x.......x..x','chips-collide',1,dict(d=.2,lvl=.13)),
 ('Card slide','..x...x...x...x.','card-slide',1,dict(d=.16,lvl=.06,hp=600)),
 ('Dice in a hand','x..x..x...x..x..','dice-grab',0,dict(d=.25,lvl=.05,hp=900))]),
'f-swords':dict(bpm=140,hook='This beat is a sword fight',end='Who wins: the DJ or the knight?',V=[
 ('Body hit','x.....x...x.....','impactpunch-heavy',0,dict(d=.45,lvl=.45,lp=1800)),
 ('Sword clash','........x.......','tinysized-sfx-sword-clash',2,dict(d=.7,lvl=.24,hp=200)),
 ('Chainmail','x.x.x.x.x.x.x.xx','chainmail',0,dict(d=.14,lvl=.09,hp=900)),
 ('Sword out','......x.......x.','sword-unsheathe',1,dict(d=.3,lvl=.15))]),
'f-animals':dict(bpm=104,hook='The worst band in Ottawa',end='Who is the best member?',V=[
 ('A punch','x...x...x...x...','impactpunch-heavy',2,dict(d=.35,lvl=.42,lp=1500)),
 ('Penguin','..x...x...x..xx.','penguin',2,dict(d=.38,lvl=.24)),
 ('Seagull','....x.......x...','seagull-hit',0,dict(d=.33,lvl=.19)),
 ('Squeaky toy','x.......x..x....','squeak-toy-squeak',1,dict(d=.35,lvl=.15))])}
def load(V):
  o=[]
  for lb,pat,p,i,k in V:
    n,x=voice(p,i,**k);o.append(dict(label=lb,pat=pat,x=x,pk=peaks(x),name=n))
  return o
def beat(n):
  c=BEATS[n];v=load(c['V']);st=60/c['bpm']/4;bar=16*st;ev=[];hits=[]
  T=0;on=[0,1,2,3]
  def play(t0,act,bars):
    for b in range(bars):
      for q in range(16):
        for j in act:
          if v[j]['pat'][q]=='x':
            t=t0+(b*16+q)*st;ev.append((t,v[j]['x'],1 if q%4==0 else .85));hits.append([round(t,4),j])
  secs=[dict(t=0,k='full')];play(0,on,1);T=bar
  solo=max(1.25,8*st)
  for j in on:
    secs.append(dict(t=T,k='solo',j=j));ev.append((T+.05,v[j]['x'],1.25));hits.append([T+.05,j]);ev.append((T+.05+solo*.5,v[j]['x'],1.25));hits.append([T+.05+solo*.5,j]);T+=solo
  for m in ([0],[0,1],[0,1,2]):secs.append(dict(t=T,k='build',act=m));play(T,m,1);T+=bar
  loops=2 if bar>2 else 3
  secs.append(dict(t=T,k='full'));play(T,on,loops);E=T;T+=bar*loops
  secs.append(dict(t=T,k='end'));play(T,on,1);T+=bar
  grid=[s['t'] for s in secs]
  return dict(kind='beat',hook=c['hook'],end=c['end'],V=[{k:w for k,w in z.items() if k!='x'} for z in v],secs=secs,hits=hits,st=st,D=T+.3),ev
def guess():
  Q=[('bicycle-spokes',0,1.1,'Bike spokes',['Bike spokes','Card shuffle','Zipper']),('coin-spin-fall',0,1.35,'A spinning coin',['Glass breaking','A spinning coin','Keys']),('glass-uncork',1,.55,'A bottle uncorking',['A water drop','A bottle uncorking','A drum'])]
  ev=[];secs=[];T=0;V=[];hits=[]
  for r,(p,i,d,ans,op) in enumerate(Q):
    n,x=voice(p,i,d=d,lvl=.22,hp=90);V.append(dict(label=ans,pk=peaks(x),name=n));secs.append(dict(t=T,k='q',r=r,op=op,ans=op.index(ans)))
    for o in (.35,2.0):ev.append((T+o,x,1.2));hits.append([T+o,r])
    _,tk=voice('fork-on-dish',1,d=.1,lvl=.05)
    for o in (3.5,4.0,4.5):ev.append((T+o,tk,.8))
    secs.append(dict(t=T+5,k='a',r=r,op=op,ans=op.index(ans)));ev.append((T+5.1,x,1.2));hits.append([T+5.1,r]);T+=6.7
  secs.append(dict(t=T,k='end'));return dict(kind='guess',hook='Guess the sound',end='How many did you get?',V=V,secs=secs,hits=hits,st=.1,D=T+2.2),ev
def snare():
  base=load([('Bowl','x.....x.x.......','wood-bowl-put-wood',1,dict(d=.5,lvl=.42,lp=2500)),('Hat','x.x.x.x.x.x.x.x.','fork-on-dish',1,dict(d=.12,lvl=.07,hp=1800))])
  C=load([('Poker chips','....x.......x...','chips-collide',1,dict(d=.2,lvl=.25)),('Nuts in a pot','....x.......x...','metal-pot-drop-nuts',0,dict(d=.45,lvl=.23,hp=150,pk=1)),('Sword clash','....x.......x...','tinysized-sfx-sword-clash',2,dict(d=.5,lvl=.23,hp=200))])
  st=60/92/4;bar=16*st;ev=[];hits=[];secs=[];T=0
  for rnd in range(2):
    for j,c in enumerate(C):
      secs.append(dict(t=T,k='pick',j=j))
      for q in range(16):
        for b in base:
          if b['pat'][q]=='x':ev.append((T+q*st,b['x'],1))
        if c['pat'][q]=='x':ev.append((T+q*st,c['x'],1.1));hits.append([T+q*st,j])
      T+=bar
  secs.append(dict(t=T,k='end'));return dict(kind='snare',hook='Pick the snare',end='Comment A, B or C',V=[{k:w for k,w in z.items() if k!='x'} for z in C],secs=secs,hits=hits,st=st,D=T+1.8),ev
def door():
  n,o=voice('rpg-audio-creak',1,d=.79,lvl=.2);n,s=voice('rpg-audio-creak',1,semi=-24,d=2.6,lvl=.26);n,g=voice('rpg-audio-creak',1,semi=-45,d=3.2,lvl=.38,lp=2800,drive=8)
  st=60/140/4;bar=16*st;ev=[];hits=[];secs=[];T=0
  _,k=voice('impactpunch-heavy',0,d=.4,lvl=.45,lp=1800);_,c=voice('metal-pot-drop-nuts',0,d=.4,lvl=.22,hp=200,pk=1);_,h=voice('chainmail',0,d=.1,lvl=.07,hp=1500)
  def drop(t0,bars):
    for b in range(bars):
      t=t0+b*bar
      for q in range(16):
        if q in(0,6):ev.append((t+q*st,k,1))
        if q==8:ev.append((t+q*st,c,1))
        if q%2==0:ev.append((t+q*st,h,1))
      for q,l,off in((0,5,0),(6,2,.25),(9,3,.5),(13,3,.1)):
        a=int(off*SR);w=g[a:a+int(l*st*SR*.95)].copy();w[:200]*=np.linspace(0,1,200);w[-600:]*=np.linspace(1,0,600);ev.append((t+q*st,w,1));hits.append([t+q*st,2])
  secs.append(dict(t=0,k='full'));drop(0,1);T=bar
  for j,(x,d) in enumerate(((o,2.0),(s,3.0),(g,3.0))):
    secs.append(dict(t=T,k='solo',j=j));ev.append((T+.1,x,1.1));hits.append([T+.1,j])
    if j==0:ev.append((T+1.05,x,1.1));hits.append([T+1.05,j])
    T+=d
  secs.append(dict(t=T,k='full'));drop(T,4);T+=4*bar;secs.append(dict(t=T,k='end'));drop(T,1);T+=bar
  V=[dict(label='A door creak',pk=peaks(o),name=n),dict(label='Two octaves down',pk=peaks(s[::2])),dict(label='Lower, then distorted',pk=peaks(g[::2]))]
  return dict(kind='door',hook='This bass is a creaky door',end='What should we turn into bass next?',V=V,secs=secs,hits=hits,st=st,D=T+.3),ev
mode=sys.argv[1]
for n in sys.argv[2:]:
  sp,ev=beat(n) if n in BEATS else dict(zip(('f-guess','f-snare','f-door'),(guess,snare,door)))[n]()
  y=mix(ev,sp['D'],f'out/{n}.wav');S=abs(np.fft.rfft(y));f=np.fft.rfftfreq(len(y),1/SR);E=(S**2).sum()
  print(n,round(sp['D'],1),'low<150',round((S[f<150]**2).sum()/E,2),'150-2k',round((S[(f>=150)&(f<2000)]**2).sum()/E,2),'high',round((S[f>=2000]**2).sum()/E,2),[v['name'][-30:] for v in sp['V'] if 'name' in v])
  with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport=dict(width=1080,height=1920));pg.on('pageerror',lambda e:print('ERR',e));pg.goto('file:///home/claude/bs/p.html');pg.evaluate('document.fonts.load("100px Anton")');pg.evaluate('s=>init(s)',sp)
    if mode=='t':
      from PIL import Image;import io
      ts=[.2]+[s['t']+.25 for s in sp['secs'][1:]];ts=ts[:9]+ts[-1:] if len(ts)>10 else ts;o=Image.new('RGB',(len(ts)*205,362))
      for i,t in enumerate(ts):pg.evaluate('t=>draw(t)',t);o.paste(Image.open(io.BytesIO(pg.screenshot(type='jpeg'))).resize((202,360)),(i*205,0))
      o.save(f'out/t_{n}.jpg')
    else:
      P=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-i',f'out/{n}.wav','-vf','format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-af','loudnorm=I=-14:TP=-1.5','-ar','48000','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',f'out/{n}.mp4'],stdin=subprocess.PIPE)
      for i in range(int(sp['D']*30)):pg.evaluate('t=>draw(t)',i/30);P.stdin.write(pg.screenshot(type='jpeg',quality=92))
      P.stdin.close();P.wait();print('done',n,flush=True)
