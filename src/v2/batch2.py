import os,json,datetime as d,shutil
from playwright.sync_api import sync_playwright
import posts
from posts import page
r='/home/claude/beatmasterdj/src/assets/real/'
N={
'c-all':[('photo',r+'club-2.jpg','One call','1 DJ that does it all',''),('list','#101418','On the night','We bring',['Live mixing, any genre','MC in English + French','Sound and lights','Live visuals (Premium and up)','QR song requests']),('list','#FF7A3D','The rest of the week','We build',['Websites: from $1,440','DJ + VJ apps: from $19','1-on-1 DJ lessons: from $350 / month']),('card','#101418','beatmasterdj.ca','Weddings from $2,034','Flat fee. Ottawa + Gatineau.')],
'c-apps':[('photo',r+'mentorship.jpg','HERSKY apps','Built by a DJ who gigs with them',''),('list','#C08BFF','HERSKY VJ','$69.99 once',['Live visuals that hear the music','Your logo, photos or video','Runs itself while you mix']),('list','#B8F21D','HERSKY Rack','$29 once',['304 sound machines','Pull a monster, get a bass','Saves WAVs for your DAW']),('list','#28E0A0','HERSKY Sounds','$19 once',['Tap a box, build a beat','8 styles, always in key','Works on your phone']),('card','#101418','HERSKY Pass','$9 a month','All three in your browser, plus new paid apps. Renews monthly, cancel any time. hersky.info/shop')],
'c-gigbag':[('photo',r+'about-crew.jpg','For DJs','3 DJ problems, 3 apps',''),('card','#C08BFF','Problem 1','Blank screen behind you','HERSKY VJ fills it with your logo and follows the music. $69.99 once.'),('card','#B8F21D','Problem 2','Your bass sounds like everyone’s','HERSKY Rack: drag a monster’s jaw until it growls. $29 once.'),('card','#28E0A0','Problem 3','Beat idea, no laptop','HERSKY Sounds runs on your phone. $19 once.'),('card','#101418','hersky.info/shop','All 3: $9 a month','Or buy once and keep them. Try each one free first.')]}
FIT="(([lo,hi])=>{const c=document.querySelector('#c'),h=c.querySelector('h1');let f=parseFloat(getComputedStyle(h).fontSize);const bad=()=>{const r=c.getBoundingClientRect();return r.top<lo||r.bottom>hi||h.scrollWidth>h.clientWidth+2};while(bad()&&f>56){f-=4;h.style.fontSize=f+'px'}return bad()})"
with sync_playwright() as p:
  pg=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--allow-file-access-from-files']).new_page()
  for n,S in N.items():
    for i,s in enumerate(S):
      for kind in('img','story'):
        x=page(*s,i,len(S)) if kind=='img' else page(*s,0,1)
        if kind=='story': x=x.replace('height:1350px','height:1920px').replace('.at{position:absolute;top:56px','.at{position:absolute;top:262px').replace('style="bottom:110px"','style="bottom:400px"').replace('style="top:330px"','style="top:640px"').replace('style="top:190px"','style="top:480px"')
        pg.set_viewport_size(dict(width=1080,height=1350 if kind=='img' else 1920));open('/tmp/x.html','w').write('<meta charset=utf8>'+x);pg.goto('file:///tmp/x.html');pg.evaluate('document.fonts.ready')
        if pg.evaluate(FIT,[130,1255] if kind=='img' else [330,1540]):print('OVER',kind,n,i)
        pg.screenshot(path=f'../pub/{kind}/{n}-{i+1}.jpg',type='jpeg',quality=88)
from PIL import Image
o=Image.new('RGB',(5*270,3*338))
for a,(n,S) in enumerate(N.items()):
  for i in range(len(S)):o.paste(Image.open(f'../pub/img/{n}-{i+1}.jpg').resize((270,338)),(i*270,a*338))
o.save('/tmp/cs/new.jpg')
src=open('mkqueue.py').read().split('img=[')[0];exec(src)
SH='\n\n🎛️ Try them free: hersky.info/shop\n🌐 Everything HERSKY: hersky.info';HP='\n\n#djapps #djlife #musicproducer #beatmaking #hersky'
C.update({
'bases':"Music, mic, lights, visuals. Got all your bases covered? ⚾ One DJ, one flat fee. Wedding packages from $2,034 (live visuals come with Premium and Ultimate)."+BK+HW,
'onedj':"DJ, MC, lights, crowd reading, visuals, requests. One booking instead of six phone calls. Which one would you forget? 👇"+BK+HE,
'vjapp':"The light show behind the DJ is an app we built. It hears the track and moves by itself. HERSKY VJ: $69.99 CAD once, or $9/month for every HERSKY app. The free demo runs 15 minutes at a time.\n\n🎛️ hersky.info/vj\n🌐 Everything HERSKY: hersky.info\n\n#vj #livevisuals #djlife #visuals #hersky",
'sounds':"🔊 Sound on. Tap a box, a drummer shows up. Tap six, you've got a band. HERSKY Sounds: $19 CAD once, works on your phone."+SH+HP,
'rack':"🔊 Sound on. This slime is a bass patch. HERSKY Rack: 304 sound machines, $29 CAD once. Grimjaw, the purple one, is free to play."+SH+"\n\n#riddim #dubstep #sounddesign #musicproducer #hersky",
'pass':"Buy all three for $117.99, or get every HERSKY app for $9 CAD a month. Renews monthly, cancel any time. Which way would you go?"+SH+HP,
'planner':"Every couple asks these three 😂 QR song requests and a do-not-play list. The planner is free for our couples. What's on your do-not-play list?"+BK+HW,
'sites':"DJ on Saturday. Building your website on Monday. Sites from $1,440, and the first 30-minute call is free.\n\n🌐 hersky.info/web-design\n\n#ottawabusiness #webdesign #smallbusinessottawa #gatineau #hersky",
'day':"One DJ from the ceremony to the last song. Premium: 8 hours, $3,955 flat. Which part of the day are you most nervous about?"+BK+HW,
'c-all':"What does HERSKY actually do? Here's the whole list, with prices."+BK+HE,
'c-apps':"The HERSKY apps, with real prices (CAD). Buy once, or $9/month for all of them, renews monthly, cancel any time."+SH+HP,
'c-gigbag':"DJs: which of these three is your problem right now? 👇"+SH+HP,
'p-first15':"Code FIRST15 is almost done. 15% off a first booking, and your deposit has to be in by December 31, 2026. One code per booking, applied to the package price."+BK+HW})
PLAN={26:['bases','c-timeline','c-all','planner','c-firstdance','vjapp'],27:['c-apps','c-venue','sounds','c-newdj','onedj','c-edm'],28:['sites','c-school','c-corp','rack','c-private','c-gigbag'],29:['day','c-bilingual','c-songqueue','pass','p-first15','c-mentor']}
REEL={'bases','onedj','vjapp','sounds','rack','pass','planner','sites','day'}
ST={26:'rv-sydney-1 v:whyus c-venue-1 p-dates-1 c-all-2 v:review1 rv-jordan-1 c-vj-1 c-vj-2 rv-ben-1 v:classic p-return20-1',
27:'v:bases c-apps-2 c-apps-3 rv-sergiu-1 v:djdonts c-edm-1 c-edm-2 v:planner c-apps-4 c-apps-5 v:floorkill v:vjapp',
28:'v:sounds c-web-1 c-web-2 c-web-3 v:corp c-private-1 c-private-2 c-school-1 v:learn c-all-3 rv-joseph-1 v:onedj',
29:'v:sites p-first15-1 c-venue-2 v:visuals c-gigbag-2 c-gigbag-3 v:small c-gigbag-4 c-all-4 v:rack c-school-2 p-return20-1'}
base='https://raw.githubusercontent.com/herskyott-stack/bassment613-library/social-media/';H=['09','11','13','16','19','21'];Q=[]
for n in REEL-{'pass'}: shutil.copy(f'/home/claude/n/out/{n}.mp4',f'../pub/vid/{n}.mp4')
def ok(u): assert os.path.exists(u.replace(base,'../pub/')) or 'pass.mp4' in u,u;return u
for day,F in PLAN.items():
  s=ST[day].split();assert len(s)==12,day
  for k,h in enumerate(H):
    n=F[k];q={'slot':f'2026-12-{day} {h}:00','order':1,'id':n}
    if n in REEL:q.update(type='reel',media=[ok(base+f'vid/{n}.mp4')])
    else:
      f=[ok(base+f'img/{n}-{i}.jpg') for i in range(1,9) if os.path.exists(f'../pub/img/{n}-{i}.jpg')];q.update(type='carousel' if len(f)>1 else 'image',media=f)
    q['caption']=C[n];assert 'Jake' not in C[n];Q.append(q)
    for j,z in enumerate(s[2*k:2*k+2]):
      Q.append({'slot':q['slot'],'order':2+j,'id':'story-'+z.replace('v:',''),'type':'story','media':[ok(base+(f'vid/{z[2:]}.mp4' if z[:2]=='v:' else f'story/{z}.jpg'))]})
json.dump({'account':'17841444167966657','timezone':'America/Toronto','items':Q},open('../pub/queue.json','w'),indent=1,ensure_ascii=False);print(len(Q),{t:sum(q['type']==t for q in Q) for t in('reel','carousel','image','story')})
