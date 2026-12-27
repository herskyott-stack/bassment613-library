import numpy as np, json
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
SR=44100; BAR=60/140*4; ST=BAR/16
rng=np.random.default_rng(613)
def filt(x,f,k): return sosfilt(butter(2,f,k,fs=SR,output='sos'),x)
def tt(d): return np.arange(int(d*SR))/SR
def kick():
    t=tt(.34); return np.tanh(2.2*np.sin(2*np.pi*(48*t+26*(1-np.exp(-t*32))/6))*np.exp(-t*9))+.25*rng.normal(size=len(t))*np.exp(-t*300)
def snare():
    t=tt(.32); n=filt(rng.normal(size=len(t)),1400,'high')
    return .75*n*np.exp(-t*17)+.8*np.sin(2*np.pi*195*t)*np.exp(-t*24)
def hat(o=False):
    t=tt(.2 if o else .06); return .42*filt(rng.normal(size=len(t)),7500,'high')*np.exp(-t*(18 if o else 70))
def bass(f,d,w):
    t=tt(d); lfo=.5+.5*np.sin(2*np.pi*w*t-np.pi/2)
    x=np.sin(2*np.pi*f*t+(1+6*lfo)*np.sin(2*np.pi*f*2*t)+2*lfo*np.sin(2*np.pi*f*3.01*t))
    x=np.tanh(2.5*x*(.35+.65*lfo)); sub=np.sin(2*np.pi*f*t)
    env=np.minimum(1,t/.004)*np.minimum(1,(d-t)/.02); return (.55*filt(x,90,'high')+.55*sub)*env
def stab(f):
    t=tt(.5); x=sum(np.sign(np.sin(2*np.pi*f*r*t))*.2 for r in(1,1.189,1.498,2.004)); return filt(x,2200,'low')*np.exp(-t*7)
P={'kick':[0,6,10],'snare':[8],'hat':[0,2,4,6,8,10,12,13,14,15],
   'bass':[(0,3,55,7),(3,3,55,9.3),(6,2,65.4,9.3),(9,3,51.9,14),(12,4,49,18.6)],'stab':[0,3,6]}
def song(name,bars,on):
    N=int((bars*BAR+.25)*SR); S={k:np.zeros(N) for k in P}
    def add(k,x,t):
        i=int(t*SR); x=x[:N-i]; S[k][i:i+len(x)]+=x
    for b in range(bars):
        for k in P:
            if b not in on[k]: continue
            for s in P[k]:
                if k=='bass': add(k,bass(s[2],s[1]*ST*.96,s[3]),b*BAR+s[0]*ST)
                else: add(k,{'kick':kick,'snare':snare,'hat':lambda:hat(s==14),'stab':lambda:stab(220 if b%2==0 else 196)}[k](),b*BAR+s*ST)
    g={'kick':.95,'snare':.7,'hat':.5,'bass':.62,'stab':.45}
    duck=np.ones(N)
    for b in on['kick']:
        for s in P['kick']:
            i=int((b*BAR+s*ST)*SR); d=1-.65*np.exp(-tt(.2)*18); e=min(N,i+len(d)); duck[i:e]=np.minimum(duck[i:e],d[:e-i])
    S['bass']*=duck; m=sum(S[k]*g[k] for k in S); m=np.tanh(m*1.25); m*=.89/np.abs(m).max()
    f=int(.25*SR); m[-f:]*=np.linspace(1,0,f)
    wavfile.write(f'out/{name}.wav',SR,(np.stack([m,m],1)*32767).astype('int16'))
R=range
song('nojob',9,{'kick':R(9),'snare':R(9),'hat':R(1,9),'bass':[1,2,3,4,5,6,7,8],'stab':[0,4,5,7,8]})
song('build',10,{'kick':[0,4,5,6,7,8,9],'snare':[1,4,5,6,7,8,9],'hat':[2,4,5,6,7,8,9],'bass':[3,4,5,6,7,8,9],'stab':[6,7,8,9]})
song('art',9,{'kick':R(9),'snare':R(1,9),'hat':R(9),'bass':[2,3,4,5,6,7,8],'stab':R(9)})
