import sys,os,subprocess,json,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from playwright.sync_api import sync_playwright
sys.path.insert(0,'/home/claude/m/code');_a=sys.argv[:];sys.argv=['x'];import music as M;sys.argv=_a
AP='/home/claude/m/apps/public/apps/'
V={ # voice,speed,lines
'bases':('am_puck',1.08,["Got all your bases covered?","First base. Music, mixed live.","Second. Mics, and an M C.","Third. The lights.","And home. Live visuals.","One DJ. Every base covered. Beatmaster D J dot C A."]),
'onedj':('af_bella',1.1,["How many people does it take to run your party?","D J.","M C.","Lights.","Reading the crowd.","Live visuals.","Song requests.","One DJ does all of it.","One booking. Beatmaster D J dot C A."]),
'pass':('am_michael',1.08,["We make apps for DJs. Here's the bill.","A light show that hears the music. Sixty nine ninety nine.","Three hundred bass machines. Twenty nine.","A beat maker for your phone. Nineteen.","All three, once. One seventeen ninety nine.","Or get every app, for nine dollars a month.","Cancel any time. Hersky dot info, slash shop."]),
'sites':('am_fenrir',1.08,["On Saturday, we D J your party.","On Monday, we build your website.","These are all ours.","Stores, booking pages, full web apps.","Sites start at fourteen hundred and forty dollars. The first call is free. Hersky dot info."]),
'day':('af_heart',.98,["Five o'clock. Your ceremony, every cue on time.","Cocktail hour. Music you can talk over.","Seven. Your entrances, in English and French.","Eight thirty. The first dance.","Nine. The floor opens, and it stays open.","One A M. Last song. One DJ, all day. Beatmaster D J dot C A."])}
FIX={'vjapp':20,'sounds':21,'rack':21,'planner':18.5}
def nt(m):return 440*2**((m-69)/12)
def bed(n,D):
  sr=48000;N=int(D*sr);b=np.zeros(N);r=np.random.default_rng(3)
  P={'bases':(128,[(60,64,67),(65,69,72),(67,71,74),(60,64,67)],'organ'),'onedj':(126,[(45,57,60),(45,57,60),(43,55,59),(41,53,57)],'tech'),'pass':(96,[(50,57,62,65),(48,55,60,64)],'lofi'),'planner':(88,[(57,60,64,67),(53,57,60,64),(55,59,62,65),(52,55,59,62)],'lofi'),'sites':(116,[(52,59,64),(52,59,64),(57,64,69),(55,62,67)],'pluck'),'day':(72,[(53,60,65,69),(50,57,62,65),(46,53,58,62),(48,55,60,64)],'piano')}[n]
  B=60/P[0];k=M.kick(.18,50);s=M.snare(.08);h=M.hat();i=0
  while i*B<D-1.2:
    T=i*B;c=P[1][(i//4)%len(P[1])];st=P[2]
    def tone(m,t0,l,g,harm,dec):
      n=int(l*sr);t=np.arange(n)/sr;f=nt(m);M.add(b,M.fade(sum(a*np.sin(2*np.pi*f*q*t) for q,a in harm)*np.exp(-t/dec)),t0,g)
    if st=='organ':
      org=[(1,1),(2,.7),(3,.5),(4,.35),(6,.2)]
      M.add(b,k,T,.5) if i%2==0 else M.add(b,s,T,.3)
      for m in c:tone(m+(0),T+B/2,B*.3,.08,org,9)
      tone(c[i%3]+12,T,B*.45,.09,org,9);tone(c[0]-24,T,B*.6,.25,[(1,1),(2,.3)],.4)
    if st=='tech':
      M.add(b,k,T,.95);M.add(b,h,T+B/2,.3);M.add(b,s,T,.3) if i%2 else 0
      for q in (.25,.5,.75):tone(c[0]-12,T+q*B,B*.22,.4,[(1,1),(2,.5),(3,.3)],.12)
      if i%4==3:[tone(m+12,T+B*.5,.3,.12,[(1,1),(2,.6),(3,.4)],.1) for m in c]
    if st=='lofi':
      M.add(b,k,T,.6) if i%4 in(0,2) else M.add(b,s,T,.28);M.add(b,h,T+B*.55,.1);M.add(b,k,T+B*.5,.35) if i%4==2 else 0
      if i%4==0:[tone(m,T+.02*j,B*3.8,.13,[(1,1),(2,.25),(3,.06)],1.3) for j,m in enumerate(c)]
      tone(c[0]-24 if c[0]>45 else c[0]-12,T,B*.8,.3,[(1,1),(2,.2)],.5)
    if st=='pluck':
      M.add(b,k,T,.6);M.add(b,s,T,.2) if i%2 else 0
      for q in range(4):tone(c[(i+q)%3]+12+(12 if q==2 else 0),T+q*B/4,.3,.13,[(1,1),(2,.4),(4,.15)],.09)
      tone(c[0]-12,T+B/2,B*.4,.35,[(1,1),(2,.3)],.3)
    if st=='piano':
      tone(c[0]-12,T,B*3,.16,[(1,1),(2,.4),(3,.15)],1.4) if i%4==0 else 0
      for q in (0,.5):tone(c[int(i*2+q*2)%4]+12,T+q*B,B*2,.14,[(1,1),(2,.35),(3,.12),(4,.05)],.7)
      if i%4==0:M.add(b,M.fade(M.filt(sum(M.saw(nt(m),int(4*B*sr),(-7,6)) for m in c),700),.4,.4),T,.05)
    i+=1
  return b
def audio(n):
  sr=48000
  if n in V:
    from kokoro_onnx import Kokoro
    k=Kokoro('/home/claude/v/tts/kokoro-v1.0.onnx','/home/claude/v/tts/voices-v1.0.bin');vo,sp,L=V[n];t=.2;T=[];o=[np.zeros(int(24000*t),np.float32)];g=.38 if n=='day' else .2
    for s in L:
      a,_=k.create(s,voice=vo,speed=sp,lang='en-us');a=a.astype(np.float32);i=np.where(abs(a)>.012)[0];a=a[max(0,i[0]-400):i[-1]+1200];T.append(t);o+=[a,np.zeros(int(24000*g),np.float32)];t+=len(a)/24000+g
    D=t+1.5;o.append(np.zeros(int(24000*1.5),np.float32));T[0]=0;v=np.concatenate(o);v=resample_poly(v/abs(v).max()*.9,2,1);v=M.filt(v,85,'high');m=bed(n,len(v)/sr+.02)[:len(v)];m/=abs(m).max();e=np.clip(np.sqrt(np.maximum(M.filt(v**2,5,'low',1),0))/.12,0,1);x=np.tanh((v+m*.5*(1-.65*np.nan_to_num(e)))*1.05)
  else:
    D=FIX[n];T=[0];N=int(D*sr)
    if n=='planner':
      x=bed(n,D);x=x/abs(x).max()*.55
      for q in (.3,2,4.6,6.6,9.4,11.2,14.6):
        tt=np.arange(int(.18*sr))/sr;M.add(x,(np.sin(2*np.pi*(900+1400*tt/.18)*tt))*np.exp(-tt/.05),q,.35)
    else:
      def g(f,s,d):
        subprocess.run(['ffmpeg','-v','error','-y','-ss',str(s),'-t',str(d),'-i',AP+f,'-ac','1','-ar','48000','tmp/_%s.wav'%n],check=True);a=sf.read('tmp/_%s.wav'%n)[0];return M.fade(a,.01,.04)
      a=g('vj.mp4',6,D) if n=='vjapp' else g('sounds.mp4',2.2,D) if n=='sounds' else np.concatenate([g('rack.mp4',3.2,4.6),g('rack.mp4',24.6,5.2),g('rack.mp4',40.4+5.5,2.6),g('rack.mp4',57.2,8.6)])
      x=np.zeros(N);a=a[:N];x[:len(a)]=a;x=x/max(.01,abs(x).max())*.9
  r=int(.7*sr);x[-r:]*=np.linspace(1,0,r);sf.write(f'aud/{n}.wav',np.stack([x,x],1)*.92,sr);json.dump([T,D],open(f'aud/{n}.json','w'));return T,D
mode=sys.argv[1]
for n in sys.argv[2:]:
  T,D=audio(n) if mode=='a' or not os.path.exists(f'aud/{n}.json') else json.load(open(f'aud/{n}.json'))
  if mode=='a':print(n,round(D,1),[round(x,1) for x in T]);continue
  with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']);pg=b.new_page(viewport=dict(width=1080,height=1920));pg.on('pageerror',lambda e:print('ERR',n,e));pg.goto('file:///home/claude/n/p.html');pg.evaluate('([n,T,D])=>go(n,T,D)',[n,T,D])
    if mode=='t':
      from PIL import Image
      ts=[(T+[D])[i]*.3+(T+[D])[i+1]*.7 for i in range(len(T))] if len(T)>1 else [D*q for q in (.05,.17,.3,.42,.55,.7,.82,.97)]
      ims=[]
      for i,t in enumerate(ts):pg.evaluate('t=>seek(t)',t);pg.screenshot(path=f'tmp/t.jpg',type='jpeg',quality=85);ims.append(Image.open('tmp/t.jpg').resize((324,576)))
      o=Image.new('RGB',(330*len(ims),576));[o.paste(m,(330*i,0)) for i,m in enumerate(ims)];o.save(f'tmp/s_{n}.jpg')
    else:
      f=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-i',f'aud/{n}.wav','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',f'out/{n}.mp4'],stdin=subprocess.PIPE)
      for i in range(int(D*30)):pg.evaluate('t=>seek(t)',i/30);f.stdin.write(pg.screenshot(type='jpeg',quality=92))
      f.stdin.close();f.wait();print(n,D,os.path.getsize(f'out/{n}.mp4')//1000,'KB',flush=True)
