import numpy as np,soundfile as sf,sys
sr=44100
def beat(path,D,bpm=140,root=36,seed=1):
  r=np.random.default_rng(seed);N=int(sr*D);x=np.zeros(N+sr);B=60/bpm
  def add(s,t,g):
    i=int(t*sr)
    if i<N:x[i:i+len(s)]+=s[:len(x)-i]*g
  t=np.arange(int(.35*sr))/sr;kick=np.sin(2*np.pi*(48*t+70*(1-np.exp(-t*35))/35*2))*np.exp(-t*9)
  t2=np.arange(int(.25*sr))/sr;sn=(r.normal(size=len(t2))*.7*np.exp(-t2*18)+np.sin(2*np.pi*190*t2)*np.exp(-t2*22))
  t3=np.arange(int(.05*sr))/sr;hat=np.diff(r.normal(size=len(t3)+1))*np.exp(-t3*90)
  notes=[0,0,3,-2];bar=0
  while bar*4*B<D:
    T=bar*4*B;add(kick,T,.95);add(kick,T+B*1.5,.6);add(sn,T+2*B,.5)
    for q in range(8):add(hat,T+q*B/2,.13 if q%2 else .08)
    f=440*2**((root+notes[bar%4]-69)/12)
    for k,(st,l,w) in enumerate([(0,1.4,3),(1.5,.45,6),(2.5,.7,4),(3.25,.7,8)]):
      n=int(l*B*sr);tt=np.arange(n)/sr;ph=2*np.pi*f*tt;l1=.5-.5*np.cos(2*np.pi*w/(2*B)*tt)
      s=sum(np.sin(ph*h)/h*np.clip(l1*7-h+2,0,1) for h in range(1,9));e=np.minimum(1,np.minimum(tt/.008,(n/sr-tt)/.03));add(np.tanh(s*1.6)*e,T+st*B,.34)
    bar+=1
  x=x[:N];x=np.tanh(x*1.1);x[-int(.5*sr):]*=np.linspace(1,0,int(.5*sr));x/=abs(x).max();sf.write(path,np.stack([x,x],1)*.85,sr)
