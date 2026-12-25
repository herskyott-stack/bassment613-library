import json,datetime as d,os
BK='\n\n📅 beatmasterdj.ca\n🌐 Everything HERSKY: hersky.info';HW='\n\n#ottawawedding #gatineauwedding #weddingdj #ottawadj #hersky';HD='\n\n#djtips #learntodj #djlife #ottawadj #hersky';HE='\n\n#ottawaevents #ottawadj #eventplanner #djlife #hersky'
C={
'rv-brianna':"“Packed the entire night.” Thank you, Brianna 🙏 5.0 on Google and we'd like to keep it there."+BK+HW,
'rv-matt':"Matt said it, not us 😅 Highly recommended, straight from Google."+BK+HE,
'rv-sergiu':"Volume matters as much as song choice. People should be able to dance AND talk. Thanks Sergiu ⭐⭐⭐⭐⭐"+BK+HW,
'rv-jordan':"Easy to work with is part of the job. Thanks Jordan ⭐⭐⭐⭐⭐"+BK+HE,
'rv-ben':"Crowd bouncing = job done. Thanks Benjamin ⭐⭐⭐⭐⭐"+BK+HE,
'rv-sydney':"DJ or Spotify playlist? Sydney tried to answer that one for us 👇 Weddings from $2,034, flat fee."+BK+HW,
'rv-joseph':"Short review, big smile. Thanks Joseph ⭐⭐⭐⭐⭐"+BK+HE,
'rv-ivan':"Private parties from $1,695, flat fee. Thanks Ivan ⭐⭐⭐⭐⭐"+BK+HE,
'c-playlist':"Save this before you send your DJ a 200-song list 😂 What's on YOUR do-not-play list?"+BK+HW,
'c-timeline':"A simple music timeline for the whole day. Save it, then send it to your partner."+BK+HW,
'c-packages':"Real prices, no “DM for a quote”. Flat fee, live mixed. Swipe for what each package includes."+BK+HW,
'c-addons':"The add-on menu, with prices. Which one would your guests lose it over? ✨"+BK+HW,
'c-venue':"Five questions that save you a headache on the day. Save this for your next venue tour."+BK+HW,
'c-newdj':"New to DJing? Pick one of these and work on it this week. Which one's hardest for you?\n\n🎧 1-on-1 lessons from $350/month: beatmasterdj.ca/mentorship"+HD,
'c-mentor':"Three monthly tracks, one teacher: a working DJ.\n\nHobbyist $400/month · Performer $375/month · Pro $350/month\nOttawa or online.\n\n🎧 beatmasterdj.ca/mentorship"+HD,
'c-floor':"The floor empties for a reason. Here are the three we see most."+BK+HW,
'c-school':"Student council, this one's for you. School dances from $1,356, flat fee, age-appropriate music."+BK+"\n\n#prom #ottawaschools #schooldance #ottawadj #hersky",
'c-private':"30th, 40th, 50th, just because. Private parties from $1,695, flat fee."+BK+HE,
'c-corp':"Tag whoever plans your staff party. Corporate from $2,034, flat fee."+BK+HE,
'p-first15':"15% off a first booking with code FIRST15. Your deposit has to be in by December 31, 2026. One code per booking, applied to the package price."+BK+HW,
'p-return20':"Danced with us before? Code RETURN20 is 20% off your next booking. Deposit by December 31, 2026. One code per booking."+BK+HE,
'c-songqueue':"HERSKY SongQueue: guests scan, send a song, and we see it live in the booth. No yelling needed."+BK+HW,
'c-vj':"Your names or logo, moving to the music. The HERSKY VJ visuals are included in Premium ($3,955) and Ultimate ($5,650).\n\nTry the app: hersky.info/vj"+BK+HW,
'c-web':"DJ by night, website builder in between. Projects from $1,440 and the first 30-minute call is free.\n\n🌐 hersky.info\n\n#ottawabusiness #webdesign #smallbusinessottawa #hersky",
'c-edm':"Clubs, raves, festivals. Riddim, dubstep, house and open format. Packages from $1,695, flat fee."+BK+"\n\n#riddim #dubstep #ottawaedm #ravelife #hersky",
'p-dates':"Eyeing a summer 2027 Saturday? A signed agreement and a 50% deposit holds the date."+BK+HW,
'c-bilingual':"Bilingue? Nous aussi. English and French MC for Ottawa and Gatineau weddings."+BK+"\n\n#mariagegatineau #gatineauwedding #ottawawedding #weddingdj #hersky",
'c-firstdance':"Still picking your first dance? Start here. Tell us your song 👇"+BK+HW,
'floorkill':"Three ways to empty a dance floor 😬 Have you seen number two?"+BK+HW,
'packed':"How we keep the floor packed, start to last song."+BK+HW,
'whyus':"5.0 on Google. 500+ events. One flat fee. Weddings from $2,034."+BK+HW,
'classic':"What $2,825 gets you: 6 hours, ceremony to last dance, live mixed."+BK+HW,
'first15':"Newly engaged? 💍 Code FIRST15 takes 15% off your first booking. Deposit by December 31, 2026."+BK+HW,
'review1':"A real Google review from a real tent wedding. Thank you, Sydney ⭐⭐⭐⭐⭐"+BK+HW,
'learn':"Your 2027 skill, sorted. Hobbyist Foundation is $400/month, 1-on-1, weekly, in Ottawa or online.\n\n🎧 beatmasterdj.ca/mentorship"+HD,
'corp':"Tag your office party planner 👀 Corporate packages from $2,034, flat fee."+BK+HE,
'requests':"Do's and don'ts for getting your song played 😂 Tag the friend who leans on the decks."+BK+HW,
'djdonts':"New DJs: stop doing these. Which one are you guilty of?\n\n🎧 Lessons from $350/month: beatmasterdj.ca/mentorship"+HD,
'visuals':"Your names on the wall, moving to your song. Included in the Premium package, $3,955 flat.\n\nTry the HERSKY VJ app: hersky.info/vj"+BK+HW,
'small':"Small guest list, full dance floor. Save these four tricks. Essential package: 4 hours, $2,034 flat."+BK+HW}
img=['p-first15','c-playlist','rv-brianna','c-packages','c-floor','rv-matt','c-addons', 'c-timeline','rv-sydney','c-mentor','c-vj','rv-jordan','c-firstdance','c-private', 'c-venue','rv-sergiu','c-songqueue','c-corp','rv-ben','c-bilingual','c-edm', 'p-return20','c-newdj','rv-ivan','c-school','c-web','rv-joseph','p-dates']
vid=['packed','first15','requests','whyus','djdonts','classic','floorkill','learn','review1','visuals','small','corp']
sto=['old-wed','old-req','packed','old-vj','first15','old-mix','whyus','old-who','floorkill','learn','review1','new-store']
assert len(img)==28 and set(img+vid)==set(C),set(C)^set(img+vid)
base='https://raw.githubusercontent.com/herskyott-stack/bassment613-library/social-media/'
Q=[];hr={9:'i',10:'i',11:'v',12:'i',13:'s',14:'i',15:'v',16:'i',17:'s',18:'i',19:'v',20:'i',21:'s'};it={'i':iter(img),'v':iter(vid),'s':iter(sto)}
for day in range(4):
  for h,k in hr.items():
    n=next(it[k]);s=(d.datetime(2026,12,25)+d.timedelta(days=day,hours=h)).strftime('%Y-%m-%d %H:00');q={'slot':s,'id':n}
    if k=='i':
      f=[base+f'img/{n}-{i}.jpg' for i in range(1,8) if os.path.exists(f'../img/{n}-{i}.jpg')];q.update(type='carousel' if len(f)>1 else 'image',media=f,caption=C[n])
    elif k=='v': q.update(type='reel',media=[base+f'vid/{n}.mp4'],caption=C[n])
    else: q.update(type='story',media=[base+f'vid/{n}.mp4'])
    Q.append(q)
os.makedirs('../pub',exist_ok=True);json.dump({'account':'17841444167966657','timezone':'America/Toronto','items':Q},open('../pub/queue.json','w'),indent=1,ensure_ascii=False);print(len(Q),Q[0]['slot'],Q[-1]['slot'])
