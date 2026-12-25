# id: (style, voice, speed, bed, [(say, headline(html), clip, start)])
R='/home/claude/beatmasterdj/src/assets/'
P=lambda x:R+'real/'+x
V={
'floorkill':('bold','am_fenrir',1.08,'fit',[
 ("Three things that kill a wedding dance floor.","3 things that<br><b>kill</b> a dance floor",'v13',3.2),
 ("One. An hour of the same genre.","1. One genre<br>for an hour",'v06',2.2),
 ("Two. Stopping the music for announcements.","2. Stopping the music<br>to talk",'v15',4),
 ("Three. Playing for yourself instead of the room.","3. Playing for yourself,<br>not the room",'v02',31),
 ("We mix live, watch the room, and change it before you get bored.","Live mixed.<br><b>Never a playlist.</b>",'v12',3),
 ("Beatmaster DJ, Ottawa and Gatineau. Beatmaster D J dot C A.","<b>beatmasterdj.ca</b><br>Ottawa + Gatineau",'v12',8)]),
'packed':('bold','am_puck',1.08,'vj',[
 ("How do we keep a dance floor packed?","How we keep<br>the floor <b>packed</b>",'v12',2.5),
 ("First, everyone's songs. Your aunt gets one. Your cousins get one.","1. Something for<br>every age",'v13',9),
 ("Then short blends. No dead air between tracks.","2. No dead air.<br>Ever.",'v05',8),
 ("When the floor thins out, we switch the energy, right away.","3. Floor thins out?<br>Switch it up fast",'v05',88),
 ("And we save your biggest songs for the last hour.","4. Save the big ones<br>for the last hour",'v06',5),
 ("That's the job. Beatmaster D J dot C A.","That's the job.<br><b>beatmasterdj.ca</b>",'v12',14.6)]),
'whyus':('clean','am_michael',1.06,'who',[
 ("Why book Beatmaster DJ?","Why Beatmaster DJ?",'photo:'+P('edm.jpg'),0),
 ("Five point oh on Google, from eighteen reviews.","<b>5.0 on Google</b><br>18 reviews",'v13',9),
 ("Five hundred plus events.","<b>500+</b> events",'v05',150),
 ("Live mixing, never a playlist.","Live mixing.<br>Never a playlist.",'v02',30),
 ("An M C in English and French.","MC in English<br>and French",'v15',10),
 ("And one flat fee. No surprise costs.","One <b>flat fee</b>",'v12',4),
 ("Wedding packages start at two thousand and thirty four dollars. Beatmaster D J dot C A.","Weddings from <b>$2,034</b><br>beatmasterdj.ca",'v12',7.5)]),
'classic':('wed','af_heart',1.04,'wed',[
 ("What does a twenty eight hundred dollar wedding DJ actually include?","What does a<br><b>$2,825</b> wedding DJ<br>include?",'photo:'+P('weddings/wedding-forest-ceremony.jpg'),0),
 ("Your ceremony music.","Ceremony music",'photo:'+P('weddings/wedding-bridal-party.jpg'),0),
 ("Six hours of live mixing.","6 hours,<br>mixed live",'v12',2.5),
 ("Two wireless mics and an M C for the speeches.","2 wireless mics<br>+ MC services",'v15',2),
 ("Premium sound, and an enhanced lighting package.","Premium sound<br>+ lighting",'v13',10.2),
 ("And a playlist built with you.","A playlist<br>built with you",'v14',1),
 ("That's Classic. Two thousand, eight hundred and twenty five, flat.","<b>Classic: $2,825</b><br>flat fee",'v12',5.8),
 ("Check your date at Beatmaster D J dot C A.","Check your date<br><b>beatmasterdj.ca</b>",'v13',9)]),
'first15':('bold','am_puck',1.1,'fit',[
 ("Newly engaged? This one ends December thirty first.","Engaged?<br>This ends <b>Dec 31</b>",'v13',2.6),
 ("Use code FIRST fifteen for fifteen percent off your first booking.","Code <b>FIRST15</b><br>15% off your<br>first booking",'v12',3),
 ("On the Classic wedding package, that's over four hundred dollars off.","$2,825 Classic<br>= <b>$423 off</b>",'v05',30),
 ("Put your deposit down by December thirty first to lock it in.","Deposit by<br><b>December 31</b>",'v06',6),
 ("Beatmaster D J dot C A.","<b>beatmasterdj.ca</b>",'v12',14.6)]),
'review1':('wed','af_bella',1.03,'wed',[
 ("A real Google review, from Sydney.","A real Google review<br><b>★★★★★</b>",'photo:'+P('weddings/sydney-blake-tent-dance.jpg'),0),
 ("He kept the energy going on the dance floor all night long.","“He kept the energy going on the dance floor all night long”",'v12',2.5),
 ("Even though it was a tented wedding, it felt like I was in a club!","“Even though it was a tented wedding, it felt like I was in a club!”",'v06',5),
 ("Read the rest on Google. Then book your night at Beatmaster D J dot C A.","Sydney I. on Google<br><b>beatmasterdj.ca</b>",'v13',9)]),
'learn':('clean','am_fenrir',1.06,'req',[
 ("Learn to DJ in twenty twenty seven.","Learn to DJ<br>in <b>2027</b>",'v02',14),
 ("One on one. Every week. With a working DJ.","1-on-1, weekly,<br>with a working DJ",'v05',5),
 ("Month one, you learn the gear and your first clean blends.","Gear, phrasing,<br>clean transitions",'v02',40),
 ("By month three, you've got a clean thirty minute mix.","3 months →<br>your first clean<br>30-minute mix",'v02',50),
 ("Hobbyist Foundation is four hundred dollars a month.","Hobbyist Foundation<br><b>$400 / month</b>",'v05',88),
 ("In Ottawa, or online. Beatmaster D J dot C A, slash mentorship.","Ottawa or online<br><b>beatmasterdj.ca<br>/mentorship</b>",'photo:'+P('mentorship.jpg'),0)]),
'corp':('clean','af_heart',1.06,'req',[
 ("Your staff party deserves better than someone's phone on a speaker.","Your staff party<br>deserves better than<br><b>a phone on a speaker</b>",'photo:'+R+'corporate/desert-oasis-1.jpg',0),
 ("Real sound. Real lights. A real DJ.","Real sound.<br>Real lights.<br>Real DJ.",'photo:'+R+'corporate/desert-oasis-2.jpg',0),
 ("Clean music for dinner, then a proper dance floor after.","Dinner music,<br>then a dance floor",'v13',9),
 ("Corporate packages start at two thousand and thirty four dollars, flat.","Corporate from<br><b>$2,034</b> flat",'v12',4),
 ("Get your date in at Beatmaster D J dot C A.","<b>beatmasterdj.ca</b>",'photo:'+R+'corporate/desert-oasis-1.jpg',0)]),
'requests':('bold','af_bella',1.1,'req',[
 ("How to get your song played at a wedding.","How to get<br>your song <b>played</b>",'v13',9),
 ("Do ask early. Don't wait for the last song.","DO ask early",'v12',2.4),
 ("Do name one song. Don't hand over your whole playlist.","DON'T bring a<br>40-song playlist",'v05',17),
 ("Don't yell it over a speaker. We can't hear you.","DON'T yell over<br>the speaker",'v06',2),
 ("And don't lean on the decks. Please.","DON'T lean<br>on the decks 🙏",'v02',30),
 ("Hersky Song Queue lets guests send songs by QR code instead.","HERSKY SongQueue:<br>scan, send, dance",'v12',7),
 ("Beatmaster D J dot C A.","<b>beatmasterdj.ca</b>",'v12',14.6)]),
'djdonts':('bold','am_fenrir',1.08,'vj',[
 ("New DJ? Stop doing these.","New DJ?<br><b>Stop doing these</b>",'v02',14),
 ("Don't run everything in the red. It sounds worse, not louder.","DON'T redline<br>the mixer",'v02',22),
 ("Don't blend two basslines. Swap them.","DON'T stack two<br>basslines. Swap them.",'v02',30),
 ("Don't stare at the laptop. Look up, and read the floor.","DON'T stare at<br>the laptop",'v05',8),
 ("Do prepare more music than you need.","DO pack more<br>music than you need",'v05',30),
 ("Want one on one help? Beatmaster D J dot C A, slash mentorship.","1-on-1 lessons<br><b>from $350 / month</b><br>beatmasterdj.ca/mentorship",'v05',88)]),
'visuals':('clean','am_puck',1.08,'vj',[
 ("Your names, on the wall, moving to your song.","Your names,<br>on the wall,<br>moving to <b>your song</b>",'v02',14),
 ("That's the Hersky VJ app. We built it, and we run it live.","HERSKY VJ app<br>built by us,<br>run live by us",'v02',24),
 ("It's included in the Premium wedding package.","Included in<br><b>Premium</b>",'v06',5),
 ("Eight hours. Ceremony, cocktail hour, reception, lighting rig and visuals.","8 hours: ceremony,<br>cocktail, reception,<br>lights + visuals",'v13',9.4),
 ("Three thousand, nine hundred and fifty five, flat. Beatmaster D J dot C A.","<b>$3,955</b> flat fee<br>beatmasterdj.ca",'v02',50)]),
'small':('wed','am_michael',1.05,'wed',[
 ("Small wedding? You still want a full floor.","Small wedding?<br>Still want a<br><b>full floor</b>",'photo:'+P('weddings/wedding-tent-toasts.jpg'),0),
 ("Keep the dance floor small. Forty people look like a hundred.","Keep the dance<br>floor <b>small</b>",'v13',9),
 ("Put the bar close to it.","Put the bar<br>close by",'v14',2),
 ("Dim the room, and light the floor.","Dim the room.<br>Light the floor.",'v12',4),
 ("And start with a song everybody knows.","Open with a song<br>everybody knows",'v12',7),
 ("Essential, four hours, two thousand and thirty four dollars. Beatmaster D J dot C A.","Essential: 4 hrs, <b>$2,034</b><br>beatmasterdj.ca",'v13',3)]),
}
