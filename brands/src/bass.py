import sys,os,subprocess,html
from playwright.sync_api import sync_playwright
from audio import beat
R='#ff4f55';K='#17191a';W='#f1ece2'
# id: (bg, ink, accent, headline, lines)
ST={
's01-what':(R,K,W,'Ottawa has its own music marketplace',['Samples, merch, art and show tickets.','Music only. Straight from the people who make it.']),
's02-library':(K,W,R,'1,070,003 sounds',['Search by genre, key, BPM or pack.','Preview them in your browser. Downloads open later.']),
's03-find':(W,K,R,'Find a sound in 3 steps',['1. Open the sample library','2. Pick a genre, key and BPM','3. Press play and hear it first']),
's04-who':(K,W,R,'Who can upload?',['DJs and producers','Bands and live acts','Visual artists','Music brands and merch stores','Promoters and venues']),
's05-apply':(R,K,W,'How to apply',['1. Tell us who you are and what you’ll sell','2. Send your links','3. A person reads it. Every time.']),
's06-ninety':(W,K,R,'You keep 90%',['Of every sale. That’s the standard split.','No listing fees.']),
's07-first100':(K,W,R,'First 100 sellers keep 95%',['On merch, samples and art.','Applications are open now.']),
's08-tickets':(R,K,W,'Ticket fees, up front',['10% platform fee, already inside the ticket price.','The artist or promoter keeps the other 90%.','Ticket sales open later.']),
's09-resale':(W,K,R,'Your ticket gets resold? Get 5%',['Artists can turn on a 5% royalty on every resale of their show.','Ticket sales open later.']),
's10-rules':(K,W,R,'What gets taken down',['Stolen packs','Bootlegs','Unlicensed remixes','If it isn’t yours, it isn’t for sale.']),
's11-plans':(R,K,W,'Sample plans, in CAD',['$9.99: 100 sounds a month','$19.99: 300 sounds','$29.99: 600 sounds + upload yours','Not open yet.']),
's12-status':(W,K,R,'What works right now',['Yes: sample search and previews','Yes: seller applications','Not yet: downloads, checkout, payouts'])}
CAR={
'c-sell':[(R,K,W,'How to sell your music stuff in Ottawa',['Swipe']),(K,W,R,'Who can sell',['DJs, producers, bands','Visual artists','Music brands and merch stores','Promoters and venues']),(W,K,R,'Apply in one form',['Your name and what you do','What you want to sell','Links to your work','Your email']),(K,W,R,'A person reads it',['We check you’re a real music seller and the work is yours.']),(R,K,W,'Applications are open',['thecapitaltea.ca/submit','Selling and payouts open later.'])],
'c-royalty':[(K,W,R,'Where does the money go?',['Swipe for every split']),(W,K,R,'90% to you',['The standard share on every sale.']),(R,K,W,'95% for the first 100',['Approved sellers, on merch, samples and art.']),(K,W,R,'Tickets: 90% to you',['The 10% fee is already in the ticket price.']),(W,K,R,'Resales: 5% to the artist',['If you turn it on for your show.']),(R,K,W,'Payouts open later',['No payout date yet. We’d rather say so.','thecapitaltea.ca/submit'])],
'c-library':[(W,K,R,'How to dig through a million sounds',['Swipe']),(K,W,R,'Start with BPM and key',['Match your project first. Half the bad options disappear.']),(R,K,W,'Then pick a genre',['Riddim, tearout, EDM or real instruments.']),(W,K,R,'Hear it before you want it',['Every preview plays in your browser.']),(K,W,R,'Check the source',['Sounds by other creators link to their source and licence.']),(R,K,W,'Go dig',['thecapitaltea.ca/samples','Previews are open. Downloads open later.'])]}
REEL={'r-split':(9.6,[(K,W,R,'You sell a sample pack',[]),(W,K,R,'You keep 90%',[]),(R,K,W,'First 100 sellers?',[]),(K,W,R,'95%',['On merch, samples and art']),(R,K,W,'Applications are open',['thecapitaltea.ca/submit','Selling opens later'])]),
'r-library':(9.6,[(R,K,W,'1,070,003 sounds',[]),(K,W,R,'Riddim',[]),(W,K,R,'Tearout',[]),(R,K,W,'Real instruments',[]),(K,W,R,'Hear them first',['thecapitaltea.ca/samples','Downloads open later'])])}
def cone(acc,ink,k=1):return f'<svg class=cone viewBox="-100 -100 200 200" style="transform:scale({k})"><circle r=98 fill="{acc}"/><circle r=88 fill="none" stroke="{ink}" stroke-width=1.5 /><circle r=78 fill="none" stroke="{ink}" stroke-width=1.5 /><circle r=68 fill="none" stroke="{ink}" stroke-width=1.5 /><circle r=32 fill="{ink}"/></svg>'
def page(s,w,h,k=1,off=0,only=False):
  bg,ink,acc,t,L=s;top=300 if h>1400 else 90;fs=190 if len(t)<16 else 158 if len(t)<26 else 128
  li=''.join(f'<li>{html.escape(x)}</li>' for x in L)
  return f"<meta charset=utf8><style>*{{margin:0;box-sizing:border-box}}body{{width:{w}px;height:{h}px;overflow:hidden;position:relative;background:{bg};color:{ink};font-family:'Inter Display'}}.cone{{position:absolute;width:900px;height:900px;right:-330px;bottom:{-120 if h>1400 else -420}px}}.b{{position:absolute;left:72px;top:{top}px;font:400 44px Anton;letter-spacing:.01em}}#c{{position:absolute;left:72px;right:72px;top:{top+90}px;transform:translateY({off}px)}}h1{{font:400 {fs}px/1.05 Anton;text-transform:uppercase;text-wrap:balance}}ul{{padding:0;margin-top:40px;max-width:800px}}li{{list-style:none;font-weight:700;font-size:50px;line-height:1.24;margin-bottom:22px;position:relative}}</style>{cone(acc,ink,k)}<div class=b>BASSMENT 613</div><div id=c><h1>{html.escape(t)}</h1><ul>{li}</ul></div>"
if __name__=='__main__':
  with sync_playwright() as p:
    b=p.chromium.launch();pg=b.new_page()
    def shot(s,w,h,f,q=90,**k):
      pg.set_content(page(s,w,h,**k));pg.evaluate('document.fonts.ready');return pg.screenshot(path=f,type='jpeg',quality=q) if f else pg.screenshot(type='jpeg',quality=q)
    if 's' in sys.argv[1]:
      pg.set_viewport_size(dict(width=1080,height=1920))
      for n,s in ST.items():
        shot(s,1080,1920,f'out/{n}.jpg');e=pg.evaluate("[document.querySelector('#c').getBoundingClientRect().bottom,document.querySelector('h1').scrollWidth]");e[0]>1560 or e[1]>940 and print('OVER',n,e)
      pg.set_viewport_size(dict(width=1080,height=1350))
      for n,S in CAR.items():
        for i,s in enumerate(S):
          shot(s,1080,1350,f'out/{n}-{i+1}.jpg');e=pg.evaluate("[document.querySelector('#c').getBoundingClientRect().bottom,document.querySelector('h1').scrollWidth]")
          if e[0]>1290 or e[1]>940:print('OVER',n,i,e)
    if 'r' in sys.argv[1]:
      import math
      pg.set_viewport_size(dict(width=1080,height=1920));B=60/140
      for q,(n,(D,S)) in enumerate(REEL.items()):
        beat(f'out/{n}.wav',D,seed=20+q,root=34+q*3);cuts=[0,4*B,8*B,12*B,16*B] 
        p_=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-framerate','30','-c:v','mjpeg','-i','-','-i',f'out/{n}.wav','-vf','format=yuv420p','-c:v','libx264','-preset','veryfast','-crf','20','-c:a','aac','-b:a','160k','-shortest','-movflags','+faststart',f'out/{n}.mp4'],stdin=subprocess.PIPE)
        for f in range(int(D*30)):
          t=f/30;i=max(j for j,c in enumerate(cuts) if c<=t+1e-6);u=t-cuts[i];ph=(t%(4*B));k=1+.09*math.exp(-ph*7)+(.06*math.exp(-(ph-1.5*B)*7) if ph>=1.5*B else 0);p_.stdin.write(shot(S[i],1080,1920,None,88,k=k,off=70*math.exp(-u*14)))
        p_.stdin.close();p_.wait();print(n)
