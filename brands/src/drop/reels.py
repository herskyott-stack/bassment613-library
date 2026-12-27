import sys,os,math,subprocess,json,re,numpy as np,cv2,soundfile as sf
from scipy.signal import resample_poly
from playwright.sync_api import sync_playwright
import posts as Q
from posts import C,FF,info,short,m,pick,mean,lumi,BG,K
from audio import beat
W,H,F=1080,1920,24;sr=44100
VO=['af_heart','am_michael','am_puck','af_bella','af_heart','am_michael','am_fenrir','af_bella','am_puck','af_heart']
FT=[("Anton","uppercase",1.0),("Elite","none",.78),("VT","none",1.25),("Shri","none",.86),("Unb","none",.66),("Marker","none",.86),("Ops","uppercase",.8),("Abril","none",.95),("Bungee","none",.74),("Bowlby","none",.74)]
def lines(ci):
  t,h,L=C[ci];o=[('hook',None,h)]
  for i,(s,c,d) in enumerate(L):
    x=info(s);n=x['name'].split(',')[0] if t!='Holiday drop' else x['name'].split(',')[0];o.append(('item',i,f"{n}. {d}"))
  o+= [('price',None,"Now the price sheet. Two pieces, five percent off. Three, seven. Four, ten. Five or more, fifteen percent off, and you can mix anything."),('end',None,"Get them at hersky dot info, slash merch. Made to order, shipped across Canada and the U S.")]
  return o
def voice(ci,k):
  f=f'aud/{ci+1:02d}.json'
  if os.path.exists(f):return json.load(open(f))
  X=[];T=[];t=.15
  for q,(kd,i,say) in enumerate(lines(ci)):
    say=say.replace('2027','twenty twenty seven') if '2027' in say else say
    a,_=k.create(say,voice=VO[ci],speed=1.14,lang='en-us');a=a.astype(np.float32);z=np.where(abs(a)>.012)[0];a=a[max(0,z[0]-300):z[-1]+900];a=resample_poly(a,147,80);T.append(0 if q==0 else t-.08);X.append((t,a));t+=len(a)/sr+(.30 if kd!='end' else 1.2)
  D=t;vo=np.zeros(int(D*sr)+sr,np.float32)
  for a0,a in X:j=int(a0*sr);vo[j:j+len(a)]+=a
  vo=vo[:int(D*sr)];vo*=.9/abs(vo).max();b=f'aud/b{ci}.wav';beat(b,D,bpm=[140,100,124,110,128,96,150,105,118,112][ci],root=[36,33,38,34,40,31,35,37,32,39][ci],seed=40+ci);mu=sf.read(b)[0][:,0][:len(vo)];mu=np.pad(mu,(0,len(vo)-len(mu)))
  e=np.convolve(abs(vo[::50]),np.ones(150)/150,'same');e=np.interp(np.arange(len(vo)),np.arange(len(e))*50,np.clip(e/.06,0,1));x=np.tanh(vo*1.05+mu*(.26-.17*e));sf.write(f'aud/{ci+1:02d}.wav',np.stack([x,x],1)*.92,sr);json.dump([T,D],open(f,'w'));return T,D
BASE=lambda bg,b:f"<html><style>{FF}*{{margin:0}}body{{width:{W}px;height:{H}px;overflow:hidden;position:relative;background:{bg}}}</style><body>{b}</body></html>"
def pat(ci,ink):
  a=ink+'22';return [f"repeating-linear-gradient(115deg,{a} 0 26px,#0000 26px 90px)",f"radial-gradient({a} 34%,#0000 36%) 0 0/54px 54px",f"conic-gradient({a} 25%,#0000 0 50%,{a} 0 75%,#0000 0) 0 0/120px 120px",f"radial-gradient(circle at 50% 44%,#0000 330px,{a} 331px 350px,#0000 351px 450px,{a} 451px 470px,#0000 471px 580px,{a} 581px 600px,#0000 601px)",f"linear-gradient(160deg,{a},#0000 60%)",f"repeating-conic-gradient(from 0deg at 50% 44%,{a} 0 9deg,#0000 9deg 18deg)",f"linear-gradient({a} 3px,#0000 3px) 0 0/90px 90px,linear-gradient(90deg,{a} 3px,#0000 3px) 0 0/90px 90px",f"radial-gradient(circle at 50% 44%,#fff5,#0000 620px)",f"repeating-linear-gradient(0deg,{a} 0 8px,#0000 8px 34px)",f"radial-gradient(ellipse at 20% 10%,{a},#0000 50%),radial-gradient(ellipse at 90% 80%,{a},#0000 50%)"][ci]
def scene(ci,kd,i):
  ff,tt,k=FT[ci];t,h,L=C[ci]
  if kd=='item':
    s,c,d=L[i];x=info(s);mc,_=mean(f'cuts/{ci+1:02d}-{i+1:02d}');bg=pick(i*3+ci*7+1,mc,6);ink='#0b0b0b' if lumi(bg)>.45 else '#ffffff';inv=bg;top=(i+ci)%2==0
    nm=f"<div data-w=940 style=\"position:absolute;left:70px;top:{210 if top else 1190}px;font:{int(170*k)}px/1.05 '{ff}';text-transform:{tt};color:{ink}\">{short(x['name'])}</div>"
    tag=f"<div style=\"position:absolute;{'right:70px' if top else 'left:70px'};top:{1165 if top else 235}px;background:{ink};color:{inv};font:{int(92*k)}px/1 '{ff}';padding:20px 30px;transform:rotate({4 if top else -4}deg)\">US${m(x['p'])}</div>"
    cap=f"<div style=\"position:absolute;left:70px;width:820px;top:{1325 if top else 1380}px;font:700 50px/1.22 'Inter Display';color:{ink}\"><span style='opacity:.75;font-size:42px'>{x['kind']}</span><br>{d}</div>"
    n=f"<div style=\"position:absolute;right:70px;top:150px;font:700 40px 'Inter Display';color:{ink}\">{i+1}/10</div>"
    return BASE(f'{pat(ci,ink)},{bg}',nm+tag+cap+n),(top,)
  bg=BG[(ci*5+1)%12];ink='#0b0b0b' if lumi(bg)>.45 else '#ffffff'
  if kd=='hook':
    ws=t.replace(',','').split(' ');b='';y=230;L2=[]
    for w in ws:
      if L2 and len(L2[-1]+' '+w)<=10:L2[-1]+=' '+w
      else:L2.append(w)
    fs=int((250 if len(L2)<3 else 200)*k)
    for w in L2:b+=f"<div data-w=960 style=\"position:absolute;left:60px;top:{y}px;font:{fs}px/1.05 '{ff}';text-transform:{tt};color:{ink}\">{w}</div>";y+=int(fs*1.05)
    return BASE(f'{pat(ci,ink)},{bg}',b+f"<div style=\"position:absolute;left:60px;top:1490px;width:860px;font:800 58px/1.18 'Inter Display';color:{ink}\">10 pieces. The idea, the price, and where to get them.</div>"),(y,)
  if kd=='price':
    r=''.join(f"<div style='display:flex;justify-content:space-between;border-bottom:4px solid {ink};padding:26px 0'><span>{a}</span><span>{b}</span></div>" for a,b in(('1 piece','full price'),('2 pieces','5% off'),('3 pieces','7% off'),('4 pieces','10% off'),('5 or more','15% off')))
    lo=min(info(s)['p'] for s,_,_ in L);hi=max(info(s)['p'] for s,_,_ in L)
    return BASE(f'{pat(ci,ink)},{bg}',f"<div data-w=940 style=\"position:absolute;left:70px;top:230px;font:{int(180*k)}px/1.05 '{ff}';text-transform:{tt};color:{ink}\">Price sheet</div><div style=\"position:absolute;left:70px;width:900px;top:500px;font:800 72px 'Inter Display';color:{ink}\">{r}</div><div style=\"position:absolute;left:70px;width:840px;top:1210px;font:700 48px/1.3 'Inter Display';color:{ink}\">Mix any pieces. These ten run US${m(lo)} to US${m(hi)}.<br>Shipping US$5.95, free over US$75.</div>"),()
  return BASE(f'{pat(ci,bg)},{ink}',f"<div data-w=940 style=\"position:absolute;left:70px;top:250px;font:{int(210*k)}px/1.05 '{ff}';text-transform:{tt};color:{bg}\">Get yours</div><div data-w=940 style=\"position:absolute;left:70px;top:1210px;font:900 110px/1.1 'Inter Display';color:{bg}\">hersky.info/merch</div><div style=\"position:absolute;left:70px;width:820px;top:1360px;font:700 50px/1.3 'Inter Display';color:{bg}\">Spin every piece in 3D.<br>Made to order. Canada and the US.</div>"),()
def spr(f,w,h):
  im=cv2.imread(f,cv2.IMREAD_UNCHANGED);k=min(w/im.shape[1],h/im.shape[0]);im=cv2.resize(im,None,fx=k,fy=k,interpolation=cv2.INTER_AREA if k<1 else cv2.INTER_CUBIC);p=90;im=cv2.copyMakeBorder(im,p,p,p,p,cv2.BORDER_CONSTANT,value=(0,0,0,0));a=im[...,3].astype(np.float32)/255;pm=(im[...,:3]*a[...,None]).astype(np.uint8);return np.dstack([pm,im[...,3]])
def put(fr,s,cx,cy,sc,rot):
  h,w=s.shape[:2];M=cv2.getRotationMatrix2D((w/2,h/2),rot,sc);M[0,2]+=cx-w/2;M[1,2]+=cy-h/2;r=int(math.hypot(w,h)/2*max(sc,.01)*.86)+4;x0,x1=max(0,int(cx-r)),min(W,int(cx+r));y0,y1=max(0,int(cy-r)),min(H,int(cy+r))
  if x1<=x0 or y1<=y0:return
  M[0,2]-=x0;M[1,2]-=y0;q=cv2.warpAffine(s,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR);a=q[...,3];roi=fr[y0:y1,x0:x1]
  sh=cv2.GaussianBlur(cv2.resize(a,None,fx=.125,fy=.125,interpolation=cv2.INTER_AREA),(0,0),3.2);sh=cv2.resize(sh,(x1-x0,y1-y0));sh=np.roll(sh,22,0);sh[:22]=0
  inv=255-cv2.max(cv2.convertScaleAbs(sh,alpha=.42),a);bgp=cv2.multiply(roi,cv2.merge([inv]*3),scale=1/255);roi[:]=cv2.add(bgp,q[...,:3])
def ease(t):return 1-math.pow(2,-9*t)*math.cos(t*9) if t<1.6 else 1
def make(ci,pg,k):
  T,D=voice(ci,k);S=lines(ci);T=T+[D];o=f'vid/n-reel{ci+1:02d}.mp4';enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(F),'-i','-','-i',f'aud/{ci+1:02d}.wav','-vf','format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','23','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',o],stdin=subprocess.PIPE)
  cuts=[f'cuts/{ci+1:02d}-{i+1:02d}.png' for i in range(10)];small=[spr(c,370,370) for c in cuts];prev=None
  for q,(kd,i,say) in enumerate(S):
    h,x=scene(ci,kd,i);open(f'p{ci}.html','w').write(h);pg.goto(f'file:///home/claude/h/p{ci}.html');pg.evaluate("document.fonts.ready");pg.evaluate("document.querySelectorAll('[data-w]').forEach(e=>{e.style.whiteSpace='nowrap';e.style.width='max-content';let f=parseFloat(getComputedStyle(e).fontSize);while(e.offsetWidth>+e.dataset.w&&f>20){f-=2;e.style.fontSize=f+'px'}})");pg.wait_for_timeout(80)
    bg=cv2.imdecode(np.frombuffer(pg.screenshot(type='png'),np.uint8),1);n0,n1=round(T[q]*F),round(T[q+1]*F);big=spr(cuts[i],900,740) if kd=='item' else None;d=1 if q%2 else -1
    for n in range(n0,n1):
      t=(n-n0)/F;fr=bg.copy();e=ease(t/.55)
      if kd=='item':put(fr,big,540+d*(1-e)*900,(790 if x[0] else 800)+8*math.sin(t*1.7),1.0+.012*t,d*(1-e)*14+3.2*math.sin(t*1.15+q))
      elif kd=='hook':
        y0=min(980,max(x[0]+170,800))
        for j,(cx,cy,r) in enumerate([(250,0,-9),(820,30,8),(540,150,3),(230,285,7),(850,290,-7)]):
          e2=ease(max(0,(t+.35-j*.09)/.5));put(fr,small[[0,3,1,6,8][j]],cx,y0+cy,max(.05,e2),r+3*math.sin(t*1.6+j))
      elif kd=='end':
        for j in range(3):e2=ease(max(0,(t-j*.1)/.5));put(fr,small[[2,5,9][j]],210+j*330,830+20*math.sin(t*2+j),max(.05,e2)*1.05,[-8,2,9][j]+3*math.sin(t*1.5+j))
      if prev is not None and t<.17:
        c=int(H*(1-(1-t/.17)**2));z=fr.copy();z[c:]=prev[:H-c] if d>0 else prev[c:];fr=z
      enc.stdin.write(fr.tobytes())
    prev=fr
  enc.stdin.close();enc.wait();print(o,round(D,1),os.path.getsize(o)//1000,flush=True)
if __name__=='__main__':
  from kokoro_onnx import Kokoro
  k=Kokoro('tts/kokoro-v1.0.onnx','tts/voices-v1.0.bin')
  with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page(viewport=dict(width=W,height=H))
    for c in sys.argv[1:]:make(int(c)-1,pg,k)
