import cairocffi as ca,numpy as np,cv2,math,sys,os
N=1760
T=dict(W='FFFFFF',K='000000',G='96A1A8',OG='A67843',Y='FFCC00',O='E25C27',F='CC3366',R='CC3333',M='660000',N='333366',B='005397',A='3399FF',P='6B5294',KG='01784E',KW='7BA35A')
rgb=lambda k:tuple(int(T[k][i:i+2],16) for i in(0,2,4))
def lum(name):
  im=cv2.imread(f'art/{name}.webp',cv2.IMREAD_UNCHANGED).astype(np.float32);a=im[...,3]/255;g=im[...,:3]@np.array([.114,.587,.299],np.float32);return g,a
def head(name,h,blur=1.0,crop=None):
  g,a=lum(name)
  if crop:g=g[crop[1]:crop[3],crop[0]:crop[2]];a=a[crop[1]:crop[3],crop[0]:crop[2]]
  g=np.where(a>.5,g,0);w=round(g.shape[1]*h/g.shape[0]);g=cv2.GaussianBlur(cv2.medianBlur(g.astype(np.uint8),3),(0,0),blur)
  k=h/g.shape[0];G=cv2.resize(g,(w,h),interpolation=cv2.INTER_CUBIC);A=cv2.resize(a,(w,h),interpolation=cv2.INTER_CUBIC);G=cv2.GaussianBlur(G,(0,0),k*.45);A=cv2.GaussianBlur(A,(0,0),k*.4);return G,A>.5
class L:
  def __init__(s):s.m=np.zeros((N,N,4),np.uint8)
  def draw(s,f,col):
    sf=ca.ImageSurface(ca.FORMAT_A8,N,N);c=ca.Context(sf);c.set_antialias(ca.ANTIALIAS_BEST);c.set_source_rgba(1,1,1,1);c.set_line_join(ca.LINE_JOIN_ROUND);c.set_line_cap(ca.LINE_CAP_ROUND);f(c);sf.flush()
    a=np.frombuffer(sf.get_data(),np.uint8).reshape(N,sf.get_stride())[:,:N]>127;s.put(a,col);return a
  def put(s,a,col):s.m[a]=(*rgb(col)[::-1],255)
  def face(s,G,A,x,y,cols,lv=(70,165)):
    h,w=G.shape;M=np.zeros((N,N),bool);g=np.zeros((N,N),np.float32);y0,x0=int(y),int(x);ys=max(0,y0);xs=max(0,x0);ye=min(N,y0+h);xe=min(N,x0+w)
    M[ys:ye,xs:xe]=A[ys-y0:ye-y0,xs-x0:xe-x0];g[ys:ye,xs:xe]=G[ys-y0:ye-y0,xs-x0:xe-x0]
    s.put(M,cols[0]);s.put(M&(g>lv[0]),cols[1]);s.put(M&(g>lv[1]),cols[2]);return M
  def outline(s,px,col):
    a=s.m[...,3]>0;d=cv2.distanceTransform((~a).astype(np.uint8),cv2.DIST_L2,5);s.put((~a)&(d<px),col)
def poly(c,p):
  c.move_to(*p[0]);[c.line_to(*q) for q in p[1:]];c.close_path()
def text(l,t,x,y,size,col,font='Stardos Stencil',track=0,arc=None,bold=True):
  def f(c):
    c.select_font_face(font,ca.FONT_SLANT_NORMAL,ca.FONT_WEIGHT_BOLD if bold else ca.FONT_WEIGHT_NORMAL);c.set_font_size(size)
    W=[c.text_extents(ch)[4]+track for ch in t];tot=sum(W)-track
    if arc:
      cx,cy,r,mid,sg=arc;a=mid-sg*tot/r/2
      for ch,w in zip(t,W):
        am=a+sg*w/r/2;c.save();c.translate(cx+r*math.cos(am),cy+r*math.sin(am));c.rotate(am+sg*math.pi/2);c.move_to(-(w-track)/2,0);c.show_text(ch);c.restore();a+=sg*w/r
    else:
      X=x-tot/2
      for ch,w in zip(t,W):c.move_to(X,y);c.show_text(ch);X+=w
  return l.draw(f,col)
def eye(l,cx,cy,w,a,b,k):
  def al(s):
    def f(c):c.move_to(cx-w*s,cy);c.curve_to(cx-w*.4*s,cy-w*.62*s,cx+w*.4*s,cy-w*.62*s,cx+w*s,cy);c.curve_to(cx+w*.4*s,cy+w*.62*s,cx-w*.4*s,cy+w*.62*s,cx-w*s,cy);c.fill()
    return f
  l.draw(al(1.18),k);l.draw(al(1),a);ci=lambda r,x=0,y=0:(lambda c:(c.arc(cx+x,cy+y,r,0,7),c.fill()));l.draw(ci(w*.36),b);l.draw(ci(w*.17),k);l.draw(ci(w*.08,w*.12,-w*.13),a)
def stitch(m,out,px=440):
  a=m[...,3]>0;c=m[...,:3].astype(np.float32);key=m[...,0].astype(np.int32)*65536+m[...,1].astype(np.int32)*256+m[...,2];yy,xx=np.mgrid[0:N,0:N].astype(np.float32);sh=np.ones((N,N),np.float32)
  for i,k in enumerate(np.unique(key[a])):
    r=(key==k)&a;d=cv2.distanceTransform(r.astype(np.uint8),cv2.DIST_L2,5);th=math.radians([38,-32,62,12,-58,80][i%6]);u=xx*math.cos(th)+yy*math.sin(th);v=-xx*math.sin(th)+yy*math.cos(th)
    s=.90+.15*np.sin(2*np.pi*u/11)+.05*np.sin(2*np.pi*(v/95+u/22));s*=.62+.38*np.clip(d/9,0,1);gx=cv2.Sobel(np.minimum(d,16),cv2.CV_32F,1,1,ksize=5) if False else 0
    dd=cv2.GaussianBlur(np.minimum(d,18),(0,0),3);gy=dd-np.roll(np.roll(dd,5,0),5,1);s+=gy*.022;dark=k==0
    if dark:sh[r]=0;c[r]=np.clip(10+s[r]*20,0,50)[:,None];sh[r]=1
    else:sh[r]=s[r]
  o=np.clip(c*sh[...,None],0,255);A=a.astype(np.float32);ys,xs=np.where(a);y0,y1,x0,x1=ys.min(),ys.max()+1,xs.min(),xs.max()+1;o=o[y0:y1,x0:x1];A=A[y0:y1,x0:x1]
  for size,suf in((px,''),(1200,'-big')):
    k=size/max(A.shape);wh=(max(1,round(A.shape[1]*k)),max(1,round(A.shape[0]*k)));p=cv2.resize(o*A[...,None],wh,interpolation=cv2.INTER_AREA);q=cv2.resize(A,wh,interpolation=cv2.INTER_AREA);res=np.dstack([p/np.maximum(q,.01)[...,None],q*255]);cv2.imwrite(f'new/{out}{suf}.png',np.clip(res,0,255).astype(np.uint8))
  cv2.imwrite(f'new/{out}-flat.png',m[y0:y1,x0:x1]);return A.shape[1]/A.shape[0]
FULL=lambda h:head('tone-blood',h,.9)
MASK=lambda h:head('mask-chrome',h,1.0)
C=N/2
def star(cx,cy,R,r,n,rot=-math.pi/2):return [(cx+(R if i%2==0 else r)*math.cos(rot+i*math.pi/n),cy+(R if i%2==0 else r)*math.sin(rot+i*math.pi/n)) for i in range(2*n)]
def ny():
  l=L();rn=np.random.default_rng(3)
  for i in range(28):
    a=i*2*math.pi/28;R=820 if i%2==0 else 640;cs=['Y','F','A'][i%3]
    def f(c,a=a,R=R):w=.034;c.move_to(C+230*math.cos(a),700+230*math.sin(a));c.line_to(C+R*math.cos(a-w),700+R*.84*math.sin(a-w));c.line_to(C+(R+60)*math.cos(a),700+(R+60)*.84*math.sin(a));c.line_to(C+R*math.cos(a+w),700+R*.84*math.sin(a+w));c.close_path();c.fill()
    l.draw(f,cs)
    if i%2:l.draw(lambda c,a=a,R=R:(poly(c,star(C+(R+125)*math.cos(a),700+(R+125)*.84*math.sin(a),46,18,4)),c.fill()),'W')
  G,A=FULL(1240);x=C-G.shape[1]/2;M=np.zeros((N,N),np.uint8);M[60:60+G.shape[0],int(x):int(x)+G.shape[1]]=A;l.put(cv2.dilate(M,np.ones((41,41),np.uint8))>0,'K');l.face(G,A,x,60,['P','F','W'])
  def bar(c):c.rectangle(120,1180,N-240,440);c.fill()
  a=text(l,'2027',C,1600,560,'K','Black Ops One',26);d=cv2.dilate(a.astype(np.uint8),cv2.getStructuringElement(2,(75,75)))>0;l.put(d,'K');text(l,'2027',C,1600,560,'Y','Black Ops One',26);return l
def xmas():
  l=L()
  def ant(c,s):
    P=lambda x,y:(C+s*x,y);c.set_line_width(50);c.move_to(*P(150,640));c.curve_to(*P(260,470),*P(560,520),*P(640,130));c.stroke()
    for x0,y0,x1,y1 in((330,515,300,230),(500,430,500,150),(590,310,790,250),(430,480,680,500)):c.move_to(*P(x0,y0));c.line_to(*P(x1,y1));c.stroke()
  for s in(1,-1):l.draw(lambda c,s=s:ant(c,s),'OG')
  l.outline(16,'K')
  G,A=FULL(1330);x=C-G.shape[1]/2;M=np.zeros((N,N),np.uint8);M[330:330+G.shape[0],int(x):int(x)+G.shape[1]]=A;l.put(cv2.dilate(M,np.ones((29,29),np.uint8))>0,'K');l.face(G,A,x,330,['KG','R','W'])
  wire=[(-790,250),(-640,360),(-500,210),(-330,380),(-160,300),(0,390),(160,300),(330,380),(500,210),(640,360),(790,250)]
  def w(c):
    c.set_line_width(16);c.move_to(C+wire[0][0],wire[0][1])
    for (a,b),(d,e) in zip(wire,wire[1:]):c.curve_to(C+a+70,b+70,C+d-70,e+70,C+d,e)
    c.stroke()
  l.draw(w,'KG')
  for i,(a,b) in enumerate(wire):
    k=['Y','R','A','Y','F'][i%5]
    l.draw(lambda c:(c.save(),c.translate(C+a,b+62),c.scale(.72,1),c.arc(0,0,70,0,7),c.restore(),c.fill()),'K');l.draw(lambda c:(c.save(),c.translate(C+a,b+62),c.scale(.70,1),c.arc(0,0,56,0,7),c.restore(),c.fill()),k);l.draw(lambda c:(c.rectangle(C+a-20,b-12,40,30),c.fill()),'G')
  return l
def flake(l,R,col,w,cy=C):
  def f(c):
    c.set_line_width(w)
    for i in range(6):
      a=i*math.pi/3+math.pi/6;c.move_to(C,cy);c.line_to(C+R*math.cos(a),cy+R*math.sin(a))
      for q,z in((.62,.24),(.80,.20),(.94,.0)):
        if z:
          for s in(1,-1):
            x,y=C+R*q*math.cos(a),cy+R*q*math.sin(a);c.move_to(x,y);c.line_to(x+R*z*math.cos(a+s*math.pi/3.4),y+R*z*math.sin(a+s*math.pi/3.4))
      c.stroke()
  l.draw(f,col)
def winter():
  l=L();flake(l,830,'N',104);flake(l,830,'A',62);flake(l,815,'W',20)
  l.draw(lambda c:(poly(c,[(C+600*math.cos(i*math.pi/3),C+600*math.sin(i*math.pi/3)) for i in range(6)]),c.fill()),'N');l.draw(lambda c:(poly(c,[(C+565*math.cos(i*math.pi/3),C+565*math.sin(i*math.pi/3)) for i in range(6)]),c.fill()),'A');l.draw(lambda c:(poly(c,[(C+528*math.cos(i*math.pi/3),C+528*math.sin(i*math.pi/3)) for i in range(6)]),c.fill()),'N')
  G,A=MASK(800);l.face(G,A,C-G.shape[1]/2,C-400,['N','A','W'])
  for i,x in enumerate(range(-300,301,75)):
    h=[90,170,120,230,160,240,130,180,100][i];l.draw(lambda c:(poly(c,[(C+x-34,1250),(C+x+34,1250),(C+x,1250+h)]),c.fill()),'W')
  return l
def hp(c,cx,cy,s):
  c.move_to(cx,cy+s*.95);c.curve_to(cx-s*.5,cy+s*.45,cx-s*1.05,cy+s*.12,cx-s*1.02,cy-s*.34);c.curve_to(cx-s*1.0,cy-s*.85,cx-s*.3,cy-s*.95,cx,cy-s*.42);c.curve_to(cx+s*.3,cy-s*.95,cx+s*1.0,cy-s*.85,cx+s*1.02,cy-s*.34);c.curve_to(cx+s*1.05,cy+s*.12,cx+s*.5,cy+s*.45,cx,cy+s*.95);c.close_path()
def val(p=('M','F','W','K')):
  l=L();a,b,w,k=p;H=lambda s,col:l.draw(lambda c:(hp(c,C,C,s),c.fill()),col)
  H(850,k);H(815,b);I=H(740,a)
  # circuit traces from the edge
  def tr(c):
    c.set_line_width(20)
    for s in(1,-1):
      for x0,y0,x1,y1 in((640,-330,430,-330),(690,-190,470,-120),(660,-40,460,40),(560,110,360,230),(440,230,240,400),(480,-450,330,-520)):
        c.move_to(C+s*x0,C+y0);c.line_to(C+s*(x0+x1)/2,C+y0);c.line_to(C+s*x1,C+y1);c.stroke()
  l.draw(tr,b)
  for s in(1,-1):
    for x,y in((430,-330),(470,-120),(460,40),(360,230),(240,400),(330,-520)):l.draw(lambda c:(c.arc(C+s*x,C+y,30,0,7),c.fill()),w)
  G,A=FULL(1290);x=C-G.shape[1]/2;y=C-790;M=np.zeros((N,N),np.uint8);M[int(y):int(y)+G.shape[0],int(x):int(x)+G.shape[1]]=A;l.put(cv2.dilate(M,np.ones((33,33),np.uint8))>0,k);l.face(G,A,x,int(y),[k,b,w]);return l
def lunar():
  l=L();ci=lambda r,col:l.draw(lambda c:(c.arc(C,C,r,0,7),c.fill()),col);ci(850,'M');ci(815,'Y');ci(770,'R')
  for i in range(24):
    a=i*2*math.pi/24;x,y=C+700*math.cos(a),C+700*math.sin(a)
    if i%2:l.draw(lambda c:(poly(c,star(x,y,40,17,4)),c.fill()),'Y')
    else:l.draw(lambda c:(c.arc(x,y,20,0,7),c.fill()),'Y')
  # goat horns: curling
  def horn(s,w0,col):
    P=[]
    for t in np.linspace(0,1,90):
      a=math.radians(-95+t*395);r=250*(1-.62*t);P.append((C+s*(300+r*math.cos(a)*1.02),720+r*math.sin(a)*1.08,w0*(1-.78*t)))
    P=[(C+s*120,560,w0),(C+s*200,490,w0)]+P[4:]
    def f(c):
      for (x,y,w),(x2,y2,_) in zip(P,P[1:]):c.set_line_width(w);c.move_to(x,y);c.line_to(x2,y2);c.stroke()
    l.draw(f,col);return P
  for s in(1,-1):
    horn(s,150,'K');P=horn(s,112,'Y')
    def rg(c):
      c.set_line_width(13)
      for i in range(6,len(P)-14,7):
        x,y,w=P[i];x2,y2,_=P[i+1];n=math.hypot(x2-x,y2-y);nx,ny=-(y2-y)/n,(x2-x)/n;c.move_to(x+nx*w*.33,y+ny*w*.33);c.line_to(x-nx*w*.33,y-ny*w*.33);c.stroke()
    l.draw(rg,'OG')
  G,A=FULL(1240);x=C-G.shape[1]/2;y=250;M=np.zeros((N,N),np.uint8);M[y:y+G.shape[0],int(x):int(x)+G.shape[1]]=A;l.put(cv2.dilate(M,np.ones((29,29),np.uint8))>0,'K');l.face(G,A,x,y,['M','Y','W']);return l
def stpat():
  l=L()
  def leaf(c,a,s):c.save();c.translate(C,820);c.rotate(a);c.translate(0,-430*s/1.0);hp(c,0,0,400*s);c.restore();c.fill()
  def stem(w):
    def f(c):c.set_line_width(w);c.move_to(C,900);c.curve_to(C+30,1250,C+90,1450,C+280,1640);c.stroke()
    return f
  l.draw(stem(120),'K');l.draw(stem(76),'KG')
  An=[math.pi/4+i*math.pi/2 for i in range(4)]
  for k,s in(('K',1.0),):
    for a in An:l.draw(lambda c:leaf(c,a,s),k)
  for a in An:
    def lf(c,z,o):c.save();c.translate(C,820);c.rotate(a);c.translate(0,-430);hp(c,0,o,z);c.restore();c.fill()
    l.draw(lambda c:lf(c,362,0),'KG');l.draw(lambda c:lf(c,270,0),'KW');l.draw(lambda c:lf(c,214,0),'KG')
    def vein(c):c.set_line_width(18);c.save();c.translate(C,820);c.rotate(a);c.move_to(0,-150);c.line_to(0,-560);c.move_to(0,-330);c.line_to(120,-470);c.move_to(0,-330);c.line_to(-120,-470);c.restore();c.stroke()
    l.draw(vein,'Y')
  l.draw(lambda c:(c.arc(C,820,365,0,7),c.fill()),'K');l.draw(lambda c:(c.arc(C,820,335,0,7),c.fill()),'Y')
  G,A=MASK(560);M=np.zeros((N,N),np.uint8);x=int(C-G.shape[1]/2);M[545:545+G.shape[0],x:x+G.shape[1]]=A;l.face(G,A,x,545,['K','KG','W']);return l
def easter():
  l=L()
  def egg(c,s):c.move_to(C,C-830*s);c.curve_to(C+430*s,C-830*s,C+640*s,C-120*s,C+640*s,C+230*s);c.curve_to(C+640*s,C+600*s,C+360*s,C+830*s,C,C+830*s);c.curve_to(C-360*s,C+830*s,C-640*s,C+600*s,C-640*s,C+230*s);c.curve_to(C-640*s,C-120*s,C-430*s,C-830*s,C,C-830*s);c.close_path()
  l.draw(lambda c:(egg(c,1.02),c.fill()),'K');E=l.draw(lambda c:(egg(c,.975),c.fill()),'P')
  def band(y,h,col,amp=46,n=9):
    def f(c):
      egg(c,.975);c.clip();W=1400;P=[(C-W/2+i*W/(2*n),y+(amp if i%2 else -amp)) for i in range(2*n+1)];c.move_to(*P[0]);[c.line_to(*q) for q in P[1:]];[c.line_to(q[0],q[1]+h) for q in P[::-1]];c.close_path();c.fill()
    l.draw(f,col)
  band(1230,74,'Y');band(1340,74,'F');band(1450,74,'A')
  band(330,60,'Y',34);band(420,60,'A',34)
  for i in range(-4,5):l.draw(lambda c:(egg(c,.95),c.clip(),c.arc(C+i*140,1630+abs(i)*-14,34,0,7),c.fill()),'W')
  # cracked window with the face looking out
  rn=np.random.default_rng(8);pts=[]
  for i in range(26):
    a=i*2*math.pi/26;r=(505 if i%2 else 400)*(1+.06*rn.uniform(-1,1));pts.append((C+r*1.06*math.cos(a),840+r*.86*math.sin(a)))
  z=lambda k:[(C+(x-C)*k,840+(y-840)*k) for x,y in pts]
  l.draw(lambda c:(poly(c,z(1.09)),c.fill()),'W');l.draw(lambda c:(poly(c,z(1.0)),c.fill()),'K')
  G,A=MASK(640);x=int(C-G.shape[1]/2);l.face(G,A,x,530,['K','F','W'])
  def cr(c):
    c.set_line_width(20)
    for P in([(C+430,600),(C+470,540),(C+440,490),(C+490,440)],[(C-480,980),(C-545,1030),(C-520,1090),(C-600,1130)],[(C-200,490),(C-240,420),(C-190,370),(C-230,300)]):c.move_to(*P[0]);[c.line_to(*q) for q in P[1:]];c.stroke()
  l.draw(cr,'K');return l
R={'newyear-gold':ny,'xmas-lights':xmas,'winter-ice':winter,'val-candy':val,'val-blood':lambda:val(('K','R','W','M')),'lunar-fire':lunar,'clover-lucky':stpat,'hatch-candy':easter}
if __name__=='__main__':
  os.makedirs('new',exist_ok=True);import json;AR=json.load(open('new/ar.json')) if os.path.exists('new/ar.json') else {}
  for k in sys.argv[1:] or R:
    l=R[k]();AR[k]=round(stitch(l.m,k),4);cs={tuple(c) for c in l.m[l.m[...,3]>0][:,:3].reshape(-1,3)[::7]};inv={rgb(q)[::-1]:q for q in T};print(k,AR[k],[inv.get(tuple(int(v) for v in c)) for c in cs])
  json.dump(AR,open('new/ar.json','w'))
