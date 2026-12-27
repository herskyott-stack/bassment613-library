import sys,math,subprocess,os
from merch import *
N=49;f=24
def fast(b,name,k,seed):
  os.makedirs(f'fr/{name}',exist_ok=True)
  pg=load(b,k,720,1280,'<style>#ov{zoom:.6667}</style>'+label(k,230,330,150));beat(f'out/{name}.wav',8,seed=seed)
  for i in range(N):
    pose(pg,-.95*math.cos(math.pi*i/(N-1)));pg.screenshot(path=f'fr/{name}/{i:03d}.jpg',type='jpeg',quality=92);print(name,i,flush=True)
  pg.close();seq=(list(range(N))+list(range(N-2,0,-1)))*2
  # open near front so the first frame shows the full art
  s=N//2;seq=seq[s:]+seq[:s]
  open(f'fr/{name}.txt','w').write(''.join(f"file '{name}/{i:03d}.jpg'\nduration {1/f}\n" for i in seq))
  subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',f'fr/{name}.txt','-i',f'out/{name}.wav','-vf','fps=24,format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',f'out/{name}.mp4'],check=True)
  print(name,'DONE',os.path.getsize(f'out/{name}.mp4'),flush=True)
with sync_playwright() as p:
  b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
  for n in sys.argv[1:]: fast(b,n,*REELS[n])
