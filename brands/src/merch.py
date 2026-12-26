import json,subprocess,sys,os,math
from playwright.sync_api import sync_playwright
from audio import beat
C=json.load(open('/home/claude/hersky-info/src/data/store-catalog.json'))
def info(k):
  g,d=k.split('.');return C['G'][g]['n'],C['P'][k]['n'],(C['G'][g]['b']+C['P'][k]['up'])/100
CSS="""#stage{position:fixed!important;inset:0!important;height:calc(100vh - var(--cut,0px))!important;width:100vw!important;z-index:99999!important}#hint,#views,#shad,.bar,#buy,#info{display:none!important}
#ov{position:fixed;inset:0;z-index:999999;pointer-events:none;color:#fff;font-family:Anton;text-shadow:0 2px 24px #000b}#ov .t{position:absolute;left:64px;right:64px;line-height:1.04;text-transform:uppercase}#ov .s{font-family:'Inter Display';font-weight:700;text-transform:none;line-height:1.25}"""
def load(b,k,w,h,html):
  pg=b.new_page(viewport=dict(width=w,height=h));pg.on('pageerror',lambda e:print('ERR',e))
  pg.route('**/store/index.html',lambda r:r.fulfill(content_type='text/html',body=open('/home/claude/hersky-info/public/store/index.html').read().replace('const V=(()=>{const cv','const V=window.V=(()=>{const cv')))
  pg.goto('http://localhost:8123/store/index.html#item-'+k.replace('.','-',1));pg.wait_for_function("document.querySelector('#stage').classList.contains('live')",timeout=60000)
  pg.add_style_tag(content=CSS);pg.evaluate("h=>{const d=document.createElement('div');d.id='ov';d.innerHTML=h;document.body.append(d)}",html);pg.wait_for_timeout(1500);return pg
def pose(pg,y):pg.evaluate("y=>new Promise(r=>{V.v.spin=0;V.v.vel=0;V.v.yaw=V.v.ty=y;V.wake();requestAnimationFrame(()=>requestAnimationFrame(r))})",y)
def label(k,top,bot,fs):
  g,d,p=info(k);return f'<div style="position:absolute;left:0;right:0;bottom:0;height:{bot+520}px;background:linear-gradient(#0000,#07070a 64%)"></div><div style="position:absolute;left:64px;right:64px;bottom:{bot}px"><div style="font-size:{fs}px;line-height:1.05;text-transform:uppercase">{d}</div><div class=s style="font-size:44px;margin:14px 0 18px">{g}</div><div style="display:flex;justify-content:space-between;align-items:baseline"><span style="font-size:80px;line-height:1">US${p:.2f}</span><span class=s style="font-size:42px">hersky.info/merch</span></div></div>'
def reel(b,name,k,seed):
  D=9;f=24;pg=load(b,k,1080,1920,label(k,230,330,150));beat(f'out/{name}.wav',D,seed=seed)
  p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate',str(f),'-c:v','mjpeg','-i','-','-i',f'out/{name}.wav','-vf','format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','21','-r','30','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',f'out/{name}.mp4'],stdin=subprocess.PIPE)
  for i in range(D*f):
    u=i/(D*f);pose(pg,-.5+2*math.pi*(u+.05*math.sin(4*math.pi*u)));p.stdin.write(pg.screenshot(type='jpeg',quality=90))
  p.stdin.close();p.wait();pose(pg,-.35);pg.screenshot(path=f'out/{name}.jpg',type='jpeg',quality=88);pg.close();print(name,os.path.getsize(f'out/{name}.mp4')//1000)
def car(b,name,ks,title):
  for i,k in enumerate(ks):
    h=label(k,90,64,104)+'<style>:root{--cut:190px}body{background:#000}</style>'+(f'<div class="t s" style="top:44px;font-size:42px">{title}</div>' if i==0 else '')
    pg=load(b,k,1080,1350,h);pose(pg,-.35);pg.wait_for_timeout(300);pg.screenshot(path=f'out/{name}-{i+1}.jpg',type='jpeg',quality=90);pg.close()
  print(name)
CARS={'m-festfit':(['bandana.aop-neon','fanny.aop-toxic','flag.aop-synth'],'Festival kit, 3 pieces'),'m-hats':(['snapback.wave-acid','bucket.retro-aurora','snapback.bars-neon'],'3 hats for the rail'),'m-hoods':(['washed.swirl-heat','pullover.split-laser','washed.melt-lava'],'3 heavy hoodies')}
REELS={'m-toxic':('hockey.aop-toxic',2),'m-sunset':('ball.aop-synth',3),'m-pharaoh':('pack.aop-pharaoh',4),'m-watch':('duff.aop-watch',5)}
if __name__=='__main__':
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist'])
    for n in sys.argv[1:]:
      reel(b,n,*REELS[n]) if n in REELS else car(b,n,*CARS[n])
