import sys,re,io,json,os,numpy as np,cv2
from playwright.sync_api import sync_playwright
SRC=os.environ.get('SRC','/home/claude/hersky-info/public/store/index.html')
h=open(SRC).read()
h=h.replace('const V=(()=>{const cv','const V=window.V=(()=>{const cv')
h=h.replace('function route(){','window.OI=(g,d,c)=>{const p=find(g,d);if(!p)throw Error("no piece");openItem(p,c||p.c,false)};function route(){',1)
h=h.replace('gl.clearColor(0,0,0,0)','gl.clearColor(...(window.BGC||[0,0,0,1]))')
i=h.index('function draw(now){const q=');j=h.index('}\n',i+2500) if False else i+6000
seg=h[i:j]
seg=re.sub(r'R\.begin\(\{','(window.CUT?R.clear():0),window.CUT||R.begin({',seg,count=1)
seg=seg.replace('if(v.zoom<1.6&&R.ready','if(!window.CUT&&v.zoom<1.6&&R.ready',1)
h=h[:i]+seg+h[j:]
CSS="#stage{position:fixed!important;inset:0!important;height:100vh!important;width:100vw!important;z-index:99999!important}#hint,#views,#shad,.bar,#buy,#info{display:none!important}"
def grab(pg):return cv2.imdecode(np.frombuffer(pg.screenshot(type='png'),np.uint8),1).astype(np.float32)
def shot(pg,k,out,yaw,col):
  g,d=k.split('.',1)
  pg.evaluate("([g,d,c])=>{document.querySelector('#stage').classList.remove('live');OI(g,d,c)}",[g,d,col])
  pg.wait_for_function("document.querySelector('#stage').classList.contains('live')",timeout=60000);pg.wait_for_timeout(1200)
  I=[]
  for y in ([yaw] if not isinstance(yaw,(list,tuple)) else yaw):
    im=[]
    for c in ([0,0,0,1],[1,1,1,1]):
      pg.evaluate("([y,c])=>new Promise(r=>{window.CUT=1;window.BGC=c;V.v.spin=0;V.v.vel=0;V.v.yaw=V.v.ty=y;V.wake();requestAnimationFrame(()=>requestAnimationFrame(r))})",[y,c]);im.append(grab(pg))
    a=1-np.clip((im[1]-im[0]).mean(2)/255,0,1);rgb=np.where(a[...,None]>.02,im[0]/np.maximum(a[...,None],.02),0)
    o=np.dstack([np.clip(rgb,0,255),a*255]).astype(np.uint8);ys,xs=np.where(a>.1);o=o[max(0,ys.min()-4):ys.max()+4,max(0,xs.min()-4):xs.max()+4];I.append(o)
  for n,o in enumerate(I):cv2.imwrite(out+(f'_{n}' if len(I)>1 else '')+'.png',o)
  return [o.shape for o in I]
if __name__=='__main__':
  J=json.load(open(sys.argv[1]))
  with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=swiftshader','--enable-webgl','--ignore-gpu-blocklist']);pg=b.new_page(viewport=dict(width=1100,height=1200),reduced_motion='reduce')
    pg.on('pageerror',lambda e:print('ERR',str(e)[:200],flush=True));pg.route('**/store/index.html',lambda r:r.fulfill(content_type='text/html',body=h));pg.route('**/open.er-api.com/**',lambda r:r.abort())
    pg.goto('http://localhost:8123/store/index.html#item-hockey-aop-ember');pg.wait_for_function("document.querySelector('#stage').classList.contains('live')",timeout=120000);pg.add_style_tag(content=CSS)
    n,m=int(sys.argv[2]),int(sys.argv[3])
    for q,(k,out,col) in enumerate(J):
      if q%m!=n or os.path.exists(out+'.png'):continue
      g=k.split('.')[0];y=0 if g in('patch','patchsq','holo','pins','bandana','flag','gaiter') else (.32 if q%3==0 else -.32 if q%3==1 else 0)
      if g in('snapback','trucker','bucket','beanie'):y=[.35,-.35,0][q%3]
      if g in('pullover','washed','hoodie','zip','crew','tee'):y=.32 if q%2 else .06
      for t in(0,1):
        try:print(q,k,shot(pg,k,out,y,col),flush=True);break
        except Exception as e:print('FAIL',k,str(e)[:160],flush=True)
