import json,re,subprocess,numpy as np,soundfile as sf,os
from scipy.signal import butter,sosfilt,resample
L='/home/claude/bassment613-library/';M=json.load(open(L+'sprite-map.json'));SR=44100
def find(p,i=0):
  k=sorted(x for x in M if re.search(p,x));assert k,p;return k[i%len(k)]
def raw(name):
  f,a,b=M[name];p=f'/tmp/bs_{name[:120]}.wav'
  if not os.path.exists(p):subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i',f'{L}s{f:02d}.mp3','-ac','1','-ar',str(SR),p],check=True)
  x=sf.read(p)[0];e=abs(x);i=np.argmax(e>e.max()*.06);return x[max(0,i-60):]/max(e.max(),1e-6)
def filt(x,f,t):return sosfilt(butter(4,f,t,fs=SR,output='sos'),x)
def pitch(x,semi):return resample(x,int(len(x)/2**(semi/12)))
def env(x,d,fade=.02):
  x=x[:int(d*SR)].copy();n=min(len(x),int(fade*SR));x[-n:]*=np.linspace(1,0,n);return x
def rms(x):
  w=x[:int(.15*SR)];return np.sqrt((w**2).mean())+1e-9
def voice(p,i=0,semi=0,d=.6,hp=0,lp=0,lvl=.2,drive=0,pk=0):
  n=find(p,i);x=raw(n)
  if pk:x=x[max(0,np.argmax(abs(x))-250):]
  if semi:x=pitch(x,semi)
  if hp:x=filt(x,hp,'high')
  if lp:x=filt(x,lp,'low')
  if drive:x=np.tanh(x/abs(x).max()*drive)
  x=env(x,d);x=x*min(lvl/rms(x),1/abs(x).max());return n,x
def peaks(x,n=90):
  s=np.array_split(x[:int(1.2*SR)],n);p=np.array([abs(a).max() if len(a) else 0 for a in s]);return [round(float(v),3) for v in p/max(p.max(),1e-6)]
def mix(ev,D,path):
  y=np.zeros(int((D+2)*SR))
  for t,x,g in ev:
    i=int(t*SR)
    if i<len(y):x=x[:len(y)-i];y[i:i+len(x)]+=x*g
  y=y[:int(D*SR)];r=int(.4*SR);y[-r:]*=np.linspace(1,0,r);y=np.tanh(y/np.percentile(abs(y),99.7)*.8);sf.write(path,np.stack([y,y],1)*.9,SR);return y
