import sys,os,subprocess,numpy as np,soundfile as sf
from scipy.signal import resample_poly
from playwright.sync_api import sync_playwright
sys.path.insert(0,'.')
from vids import V
_a=sys.argv[:];import music as M;sys.argv=_a
from kokoro_onnx import Kokoro
k=Kokoro('/home/claude/v/tts/kokoro-v1.0.onnx','/home/claude/v/tts/voices-v1.0.bin')
ACC={'floorkill':'#FF4B2B','packed':'#8DF23A','whyus':'#FFD23F','classic':'#F6D9A8','first15':'#FFD23F','review1':'#F6D9A8','learn':'#37E1FF','corp':'#8DF23A','requests':'#FF7AD9','djdonts':'#FF4B2B','visuals':'#C08BFF','small':'#F6D9A8'}
CSS={'bold':"font-family:Anton;text-transform:uppercase;font-size:124px;line-height:1.06;left:56px;bottom:520px;width:900px;text-shadow:0 6px 30px #000a",
'clean':"font-family:'Inter Display';font-weight:900;font-size:104px;letter-spacing:-3px;line-height:1.04;left:60px;top:300px;width:880px;text-shadow:0 6px 34px #000b",
'wed':"font-family:'Cardo';font-weight:700;font-size:100px;line-height:1.1;left:90px;width:900px;top:620px;text-align:center;text-shadow:0 4px 30px #000c"}
def run(c): subprocess.run(c,check=True)
def dur(n): return M.sr*n
want=sys.argv[1:] or list(V)
test='--test' in want; want=[w for w in want if w!='--test'] or list(V)
with sync_playwright() as p:
  b=p.chromium.launch(executable_path='/usr/bin/google-chrome');pg=b.new_page(viewport=dict(width=1080,height=1920))
  for n in want:
    st,vo,sp,bed,L=V[n];t=.25;out=[np.zeros(int(24000*t),np.float32)];T=[]
    for say,h,c,s in L:
      a,sr=k.create(say,voice=vo,speed=sp,lang='en-us');a=a.astype(np.float32);i=np.where(np.abs(a)>.012)[0];a=a[max(0,i[0]-400):i[-1]+1200]
      T.append(t);out+=[a,np.zeros(int(24000*.16),np.float32)];t+=len(a)/24000+.16
    D=t+1.2;out.append(np.zeros(int(24000*1.2),np.float32));T[0]=0;E=T[1:]+[D]
    v=np.concatenate(out);v=v/np.abs(v).max()*.9;v=resample_poly(v,2,1);v=M.filt(v,85,'high');m=M.bed(bed,len(v)/48000+.02)[:len(v)];m/=np.abs(m).max()
    e=np.clip(np.sqrt(np.maximum(M.filt(v**2,5,'low',1),0))/.12,0,1);x=np.tanh((v+m*.5*(1-.65*np.nan_to_num(e)))*1.05);r=int(.8*48000);x[-r:]*=np.linspace(1,0,r)
    sf.write(f'../aud/{n}.wav',np.stack([x,x],1)*.92,48000)
    segs=[]
    for i,(say,h,c,s) in enumerate(L):
      d=round((E[i]-T[i])*30)/30
      pg.set_content(f"<style>*{{margin:0}}body{{background:transparent;width:1080px;height:1920px;position:relative;overflow:hidden}}#t{{position:absolute;color:#fff;{CSS[st]}}}b{{color:{ACC[n]};font-weight:inherit}}#g{{position:absolute;inset:0;background:linear-gradient(#0006,#0002 25%,#0003 50%,#0008 80%)}}#f{{position:absolute;left:0;top:190px;width:1080px;text-align:center;font:800 32px 'Inter Display';color:#fff;letter-spacing:1px;opacity:.9;text-shadow:0 2px 10px #000}}</style><div id=g></div><div id=f>@beatmasterdj.ca</div><div id=t>{h}</div>")
      pg.evaluate("document.fonts.ready");ov=f'../ov/{n}{i}.png'
      w=pg.evaluate("(()=>{const t=document.querySelector('#t');let f=parseFloat(getComputedStyle(t).fontSize);while((t.scrollWidth>t.clientWidth+1||t.offsetHeight>760)&&f>50){f-=4;t.style.fontSize=f+'px'}const r=t.getBoundingClientRect();return [f,r.top,r.bottom]})()")
      pg.screenshot(path=ov,omit_background=True)
      seg=f'../tmp/{n}{i}.mp4'; z='1.0+0.05*n/%d'%max(1,round(d*30))
      N=round(d*30)
      if c.startswith('photo:'):
        src=['-loop','1','-framerate','30','-i',c[6:]]
        f=f"[0:v]split[a][b];[a]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,boxblur=12,scale=1080:1920,eq=brightness=-.12[bg];[b]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920[fg];[bg][fg]overlay"
        from PIL import Image
        W,H=Image.open(c[6:]).size
        if W/H>1: f=f"[0:v]split[a][b];[a]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,boxblur=12,scale=1080:1920,eq=brightness=-.12[bg];[b]scale=1500:-2,crop=1080:ih[fg];[bg][fg]overlay=0:(H-h)/2"
      else:
        src=['-ss',str(s),'-i',f'../src/{c}.mp4']
        if c in('v05','v02'):
          crop='crop=ih*3/4:ih' if c=='v05' else 'crop=iw*.86:ih*.55:iw*.07:ih*.215'
          f=f"[0:v]fps=30,split[a][b];[a]scale=135:240:force_original_aspect_ratio=increase,crop=135:240,boxblur=8,scale=1080:1920,eq=brightness=-.1[bg];[b]{crop},scale=1080:-2:flags=lanczos,unsharp=5:5:.5[fg];[bg][fg]overlay=0:(H-h)/2"
        else: f="[0:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,unsharp=5:5:.4,tpad=stop_mode=clone:stop_duration=6"
      f+=f",format=yuv420p[v];[v][1:v]overlay=x=0:y='if(lt(t,.18),36*(1-t/.18),0)',setsar=1,format=yuv420p[o]"
      run(['ffmpeg','-v','error','-y',*src,'-loop','1','-framerate','30','-i',ov,'-filter_complex',f,'-map','[o]','-frames:v',str(N),'-r','30','-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p',seg]);segs.append(seg)
    open(f'../tmp/{n}.txt','w').write(''.join(f"file '{os.path.abspath(s)}'\n" for s in segs))
    run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'../tmp/{n}.txt','-i',f'../aud/{n}.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-14:TP=-1.5:LRA=11','-ar','48000','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',f'../out/{n}.mp4'])
    run(['ffmpeg','-v','error','-y','-i',f'../out/{n}.mp4','-vf',f"select='"+'+'.join(f'eq(n\\,{int((T[i]*.35+E[i]*.65)*30)})' for i in range(len(L)))+f"',scale=216:384,tile=8x1",'-frames:v','1','-fps_mode','passthrough',f'../tmp/s_{n}.jpg'])
    print(n,round(D,1),os.path.getsize(f'../out/{n}.mp4')//1000,'KB',flush=True)
