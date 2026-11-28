#!/usr/bin/env python3
"""One-off transcription of source-backed research; builds initial JSON files."""
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'data'
AS_OF='2026-11-28'
sources={}
def s(k,title,url,kind,note):
    assert k not in sources
    sources[k]={'id':k,'title':title,'url':url,'source_type':kind,'assessment':note}

s('INDEX','South Park Studios episode index','https://southpark.cc.com/wiki/List_of_Episodes','rights-holder wiki','Useful title/production metadata; partly out of air order and some dates disagree with players.')
s('TV','South Park Studios: seasons catalog','https://southpark.cc.com/seasons/south-park','rights-holder catalog','Legal viewing entry point; some episodes unavailable and region/paywall dependent; not a reuse licence.')
s('P1','Paramount+ season 1 catalog','https://www.paramountplus.com/shows/south-park/episodes/1/','licensed streaming catalog','Volcano S1E2, Weight Gain 4000 S1E3; Damien S1E10; catalog and Comedy Central disagree.')
s('P5','Paramount+ Towelie / season 5 catalog','https://www.paramountplus.com/shows/video/tsIIVtV2C1bqj_KjlkhJxXXQSmCT1D4m/','licensed streaming catalog','Lists Towelie S5E8 and Cartmanland S5E6; subscription/region dependent; not a licence.')
s('PILOT','Cartman Gets an Anal Probe guide','https://southpark.cc.com/w/index.php/Cartman_Gets_an_Anal_Probe','rights-holder wiki','Episode and production background; editable guide, not a recording of independent playback.')
s('ELEPHANT','An Elephant Makes Love to a Pig, historic guide','https://southpark.cc.com/w/index.php?title=An_Elephant_Makes_Love_to_a_Pig&oldid=9','rights-holder wiki','Old guide states the cafeteria scene was cut from pilot, later used here; Shelly and Fluffy identified.')
s('FLUFFY','Fluffy character guide','https://southpark.cc.com/w/index.php/Fluffy','rights-holder wiki','Identifies Cartman’s female pot-bellied pig, with two episode appearances; wiki uses production numbering.')
s('CHEROKEE','Cherokee Hair Tampons','https://southpark.cc.com/wiki/Cherokee_Hair_Tampons','rights-holder wiki','Guide explicitly notes the pig’s return; wiki E07 versus Comedy Central player E06.')
s('CHEROKEESCRIPT','Cherokee Hair Tampons script reference','https://southpark.wiki.gg/images/407.pdf?ff4710=','fan-hosted script copy','The script copy places Stan and Butters in a hallway with Fluffy; its provenance and hosting authority are unverified. It is not proof of a final frame or rights to reproduce.')
s('CHEROKEETRANS','Cherokee Hair Tampons fan transcript','https://www.planearium.de/downloads/scripts/scripts-407.htm','fan transcript','Names Stan and Butters in the hallway scene. Its provenance and independence from other accounts are unverified; it is a lead, not authenticated playback.')
s('COW','Cow Days guide','https://southpark.cc.com/wiki/Cow_Days','rights-holder wiki','Names two Visitor locations, including the limo at the end.')
s('COWFAQ','Is there an alien in every episode?','https://southpark.cc.com/news/x7pyvh/fan-question-is-it-true-there-s-an-alien-hidden-in-every-episode','rights-holder editorial','Studio says no; explicitly cites limo and pageant examples; its embedded limo still was visually inspected. Page is not permission to reproduce it.')
s('COWSTILL','Cow Days limo fan screenshot','https://www.reddit.com/r/southpark/comments/bi0zk9/s02e13_cow_days_spotted_an_alien_driving_a_limo/','third-party screenshot','Screenshot inspected: Visitor visible in limo window. Upstream version, authenticity and image permissions not established.')
s('FILM','Bigger, Longer & Uncut guide','https://southpark.cc.com/w/index.php/South_Park:_Bigger,_Longer_%26_Uncut','rights-holder wiki','Film facts and three Visitor leads. A film, not S2E2 despite misleading wiki fields.')
s('FILMIMAGE','Bigger, Longer & Uncut bill still','https://www.cbr.com/south-park-movie-trivia/','third-party screenshot','Inspected published still shows a Visitor-like face on Sheila’s bill; access/reuse rights unknown.')
s('FILMIMAGE2','Bigger, Longer & Uncut bill annotated still','https://alien-ufo-research.com/researchdiscussion/south-park-aliens/','third-party screenshot','Independent host, potentially same underlying frame; cannot independently authenticate film version.')
s('FILMUK','UK film viewing availability','https://www.justwatch.com/uk/movie/south-park-bigger-longer-and-uncut','availability directory','Legal provider links; availability, subscriptions and prices change. No reuse permission.')
s('FILMAPPLE','Film on Apple TV UK','https://tv.apple.com/gb/movie/south-park-bigger-longer/umc.cmc.62s4owcdtuu1k4lh6r5cn11qe','licensed streaming catalog','UK viewing listing linked by JustWatch; rent/buy and regional terms apply.')
s('CONTEST08','Find the Aliens in Season 12','https://southpark.cc.com/news/a9aaly/find-the-aliens-in-season-12','rights-holder editorial','Contemporaneous 2008 promotion says one Visitor in each of the first seven S12 episodes; not all episodes ever.')
s('CONTEST09','Become a South Park Citizen','https://southpark.cc.com/news/tk5sk7/become-a-south-park-citizen','rights-holder editorial','During contest entry, added alien was in Wednesday Comedy Central broadcast, not site stream; later editions unknown.')
s('CONTEST09B','Find the Alien Contest reminder','https://southpark.cc.com/news/hthwen/find-the-alien-contest-reminder-two-more-chances','rights-holder editorial','Confirms second half of season 13, weekly entry and contemporaneous site exclusion.')
s('WINNER','Season Premiere Tonight: Matthew Klinner','https://southpark.cc.com/news/yhlhov/season-premiere-tonight','rights-holder editorial','Names the contest winner and prospectively says his likeness will appear at the end of the S14 premiere opening; the frame was not inspected.')
s('CONTESTSTILLS','Contemporary contest images','https://www.cliqueclack.com/tv/2009/10/14/south-park-what-an-obscure-place-for-an-alien/','contemporary third-party screenshots','Both published images inspected; links do not establish licence or original broadcast source independently.')
s('EEK','Eek, A Penis! guide','https://southpark.cc.com/wiki/Eek,_A_Penis!','rights-holder wiki','Says a Visitor is in trees behind Cartman and Kenny.')
s('EEKSTILL','Eek tree, fan screenshot','https://alien-ufo-research.com/images/forum-images/eek-1.png','third-party screenshot','Inspected annotated low-resolution frame; shape is subtle, version and hosting rights uncertain.')
s('TOWELIE','Towelie guide and production art','https://southpark.cc.com/wiki/Towelie_(episode)','rights-holder wiki / production art','Specifies test-tube Visitor, script-only Gary name, four-animator shot and merchandise joke.')
s('TOWELIEIMG','Towelie official Visitor image','https://images.paramount.tech/path/mgid:file:gsp:entertainment-assets:/sps/shared/blog/art/0508_BTS_05_Visitor.jpg','rights-holder image reference','Embedded by official guide; raw image fetch returned error; availability and reproduction rights not guaranteed.')
s('TOWELIEFAN1','Towelie still, fan post 1','https://www.reddit.com/r/southpark/comments/cjysop/found_an_alien_on_one_of_the_mutant_towels_at_the/','third-party screenshot','Inspected; shows the mark. No proof of exact stream version or permission.')
s('TOWELIEFAN2','Towelie still, fan post 2','https://www.reddit.com/r/southpark/comments/8hzk8t/found_a_well_hidden_visitor_in_towelie/','third-party screenshot','Independently posted capture inspected; same scene; rights not established.')
s('VISITORS','Visitors character guide','https://southpark.cc.com/wiki/Visitors','rights-holder wiki','Useful lead list; stale last-appearance metadata and no evidence of a Visitor in every episode.')
s('FANGUIDE','Fan-created South Park Visitor gallery','https://alien-ufo-research.com/researchdiscussion/south-park-aliens/','fan archive','Fan screenshot lead; some episode numbers and captions are wrong. Images public but permissions and source versions unverified.')
s('GALLERY','South Park Archives Visitor image gallery','https://southpark.wiki.gg/wiki/Visitors/Gallery','fan archive','Specific image captions and links are leads, not independent playback or reuse permission. One Super Fun Time image explicitly does not show claimed figure.')
s('VISITORFAN','South Park Archives Visitors article','https://southpark.wiki.gg/wiki/Visitors','fan archive','Fan list supplies scene descriptions; repeated claims may share sources.')
s('STOUGH','Eric Stough, Visitor FAQ, July 2001','https://southpark.cc.com/news/6vyha2/354-breayle-july-30-2001','rights-holder editorial','Animation director confirms one in Merlin’s lair and two in Super Best Friends; latter locations redacted.')
s('PINK','Pinkeye guide','https://southpark.cc.com/wiki/Pinkeye','rights-holder wiki','Lists morgue-jar and calendar leads; not independently observed in the episode.')
s('ROGER','Roger Ebert Should Lay Off the Fatty Foods','https://southpark.cc.com/wiki/Roger_Ebert_Should_Lay_Off_the_Fatty_Foods','rights-holder wiki','Guide reports Visitor control-panel outline; exact frame unverified.')
s('SPOOKY','Spookyfish guide','https://southpark.cc.com/wiki/Spookyfish','rights-holder wiki','Describes fake split-screen seam and reports separate sign/tree Visitor leads.')
s('SPOOKYSTILL','Spookyfish seam screenshot','https://www.reddit.com/r/TVDetails/comments/6rcqrn/in_the_south_park_episode_spookyfish_whenever/','third-party screenshot','Still visually inspected; seam visible. Rights/version not established.')
s('SPONT','Spontaneous Combustion guide','https://southpark.cc.com/wiki/Spontaneous_Combustion','rights-holder wiki','Moon Visitor lead; exact appearance and version require playback.')
s('NANNERS','Chef Goes Nanners guide','https://southpark.cc.com/wiki/Chef_Goes_Nanners','rights-holder wiki','Visitor behind tree at Klan rally; Fluffy/Sparky drawings; warns source numbers in production order.')
s('CONDOM','Proper Condom Use guide','https://southpark.cc.com/wiki/Proper_Condom_Use','rights-holder wiki','One tree Visitor described; a different wiki.gg scene is not corroboration. Do not assert an episode-wide count.')
s('JARED','Jared Has Aides guide','https://southpark.cc.com/wiki/Jared_Has_Aides','rights-holder wiki','Restaurant, spoon and mayor Visitor leads; wiki E02 vs air-order E01.')
s('MARG','Margaritaville guide','https://southpark.cc.com/wiki/Margaritaville','rights-holder wiki','Reports Visitor above Channel 9 logo on news.')
s('CARTMOM1','Cartman’s Mom Is a Dirty Slut','https://southpark.cc.com/w/index.php?title=Cartman%27s_Mom_Is_a_Dirty_Slut&oldid=14542','rights-holder wiki','Guide reports Visitor behind Chief Running Water during lab finale.')
s('CARTMOM2','Cartman’s Mom Is Still a Dirty Slut','https://southpark.cc.com/wiki/Cartman%27s_Mom_Is_Still_a_Dirty_Slut','rights-holder wiki','Reports Visitor among potential fathers and the dated original paternity reveal.')
s('CHICKEN','Chickenlover guide','https://southpark.cc.com/wiki/Chickenlover','rights-holder wiki','Reports petting-zoo Visitor and classroom background Easter eggs.')
s('TENNIS','Conjoined Fetus Lady guide','https://southpark.cc.com/wiki/Conjoined_Fetus_Lady','rights-holder wiki','Reports Visitor playing tennis on poster during dodgeball talk.')
s('SUMMER','Summer Sucks guide','https://southpark.cc.com/wiki/Summer_Sucks','rights-holder wiki','Reports swimming-pool Visitor.')
s('SALTY','Chef’s Chocolate Salty Balls guide','https://southpark.cc.com/wiki/Chef%27s_Chocolate_Salty_Balls','rights-holder wiki','Reports theater and crowd Visitors; captions require frame review.')
s('BUTTERS09','Butters’ Bottom Bitch guide','https://southpark.cc.com/w/index.php?title=Butters%27_Bottom_Bitch','rights-holder wiki / production art','Notes schedule Visitor and acknowledges Rebecca previously kissed Butters; contains specific production art.')
s('HOOKED','Hooked on Monkey Fonics guide','https://southpark.cc.com/wiki/Hooked_on_Monkey_Fonics','rights-holder wiki','Rebecca kisses Butters; wiki labels production 0313 as E13, official player E12.')
s('TWEEK','Tweek Vs. Craig guide','https://southpark.cc.com/w/index.php/Tweek_Vs._Craig','rights-holder wiki','Identifies family gesture, Stripe, live-action Pam Brady flashbacks; wiki E04 vs player E05.')
s('CRAIG','Craig Tucker character guide','https://southpark.cc.com/w/index.php/Craig_Tucker','rights-holder wiki','Craig/Tweek have a history before their later relationship.')
s('CREEK','Tweek x Craig guide','https://southpark.cc.com/wiki/Tweek_x_Craig','rights-holder wiki','2015 plot, submitted fan art, source of the pair’s later relationship; fan art rights are separate.')
s('CREEKPRESS','Tweek x Craig production press release','https://southpark.cc.com/news/pbttyf/episode-1906-tweek-x-craig-press-release','rights-holder editorial','Studio explicitly solicited fan art before airing.')
s('PARENTS','What are the boys’ dads’ names?','https://southpark.cc.com/news/qcfr0m/fan-question-what-are-the-names-of-all-the-boys-dads','rights-holder editorial','Names fathers and Chris/Stephen and Swanson/Valmer changes; incorrectly calls Tweek vs Craig season 4.')
s('DAD','Who is Cartman’s father?','https://southpark.cc.com/news/or8g7w/fan-question-who-is-cartman-s-father','rights-holder editorial','Confirms Jack Tenorman and Scott half-brother; 201 retcon, not current paternity ambiguity.')
s('SCOTT','Scott Tenorman Must Die guide','https://southpark.cc.com/wiki/Scott_Tenorman_Must_Die','rights-holder wiki','Story of arranged shooting and chili; broadcast vs production ordering differs.')
s('KENNYBABY','What was that episode with baby Kenny?','https://southpark.cc.com/news/cflsfq/fan-question-what-was-that-episode-with-baby-kenny','rights-holder editorial','Lists 2000/2010 rebirths, dialogue says 52nd; not a present-day death total.')
s('KENNYCOUNT','Official Kenny death count (2014 snapshot)','https://southpark.cc.com/news/9etmll/fan-question-is-there-an-official-death-count-for-kenny','rights-holder editorial','97 was a 2014 tally under stated inclusion rules, not a current universal number.')
s('MYSTERION','Mysterion Rises guide','https://southpark.cc.com/wiki/Mysterion_Rises','rights-holder wiki','His memory and cult origin in this arc; other episodes may contradict generalizations.')
s('CARTMANLAND','Cartmanland guide','https://southpark.cc.com/wiki/Cartmanland','rights-holder wiki','Earlier line recognizes frequent Kenny deaths; not all characters always forget.')
s('KITTY','Did Cartman’s cat change sex?','https://southpark.cc.com/news/7ej88a/fan-question-did-cartman-s-cat-change-sex','rights-holder editorial','Compares Cat Orgy / Major Boobage; speculative explanation is explicitly a guess.')
s('Randy','Randy Marsh guide','https://southpark.cc.com/w/index.php/Randy_Marsh','rights-holder wiki','Randy debuted as geologist in Volcano before his father relationship was established.')
s('VOLCANO','Volcano historic guide','https://southpark.cc.com/w/index.php?title=Volcano&oldid=3779','rights-holder wiki','Identifies Randy and later family reveal; episode number/date conflict with Paramount and copyright record.')
s('COPYRIGHT','US Copyright Office Volcano record','https://publicrecords.copyright.gov/detailed-record/voyager_11674664','official public record','Supports Aug 20 date, but conflict with Comedy Central listing remains; do not silently select chronology.')
s('TOKIENOLD','Tolkien Black wiki history','https://southpark.cc.com/w/index.php?title=Tolkien_Black&diff=22386&oldid=20288','rights-holder wiki revision','Historical naming evidence; not a claim that every historical copy was changed.')
s('TOKIENLOG','Wiki move log Feb 2022','https://southpark.cc.com/w/index.php?title=Special:Log/&offset=20220220160602%7C6661&limit=500','rights-holder wiki log','Text replacement and page move from Token to Tolkien recorded Feb 10, 2022.')
s('BIGFIX','The Big Fix guide','https://southpark.cc.com/w/index.php?title=The_Big_Fix','rights-holder wiki','S25E02 retcons his name and the characters’ supposed knowledge.')
s('DADSNAME','Krazy Kripples guide','https://southpark.cc.com/wiki/Krazy_Kripples','rights-holder wiki','Names Jimmy’s earlier surname Swanson; subsequent Valmer supported by studio FAQ.')
s('MOMSNAME','Starvin’ Marvin guide','https://southpark.cc.com/w/index.php?title=Starvin%27_Marvin_%28episode%29','rights-holder wiki','Notes Kyle’s mother called Carol, then Sheila; not proof all mothers are the same person.')
s('DEEP','Deep Learning guide','https://southpark.cc.com/wiki/Deep_Learning','rights-holder wiki','Credits Trey Parker & ChatGPT and describes the plot. Exact creative contribution not independently audited.')
s('GOTH','Goth Kids 3 production guide','https://southpark.cc.com/w/index.php?title=Goth_Kids_3%3A_Dawn_of_the_Posers','rights-holder wiki / production art','Documents 2013 outage, delay, unused title and names; art is copyrighted.')
s('VARIETY','2013 missed deadline report','https://variety.com/2013/tv/news/south-park-misses-episode-deadline-due-to-power-outage-1200732465/','independent reporting','Contemporary report quotes Comedy Central on outage and one-week delay.')
s('SIXDAYS','Six Days to South Park','https://southpark.cc.com/news/k8423e/six-days-to-south-park-behind-the-scenes','rights-holder editorial','Super Fun Time specific production ran Thu Apr 17 to Wed Apr 23 2008; not every episode guarantee.')
s('PAPER','Construction-paper FAQ','https://southpark.cc.com/news/712d55/faq-do-you-still-use-construction-paper-to-animate-the-show','rights-holder editorial','Pilot textures scanned for computer animation; no claim every frame of pilot was paper.')
s('PAPER2','Do you hand draw every scene?','https://southpark.cc.com/news/78zs1w/fan-question-do-you-hand-draw-every-scene','rights-holder editorial','Maya and scanned pilot paper textures described as of 2016; production workflow can change.')
s('TITLES','When are episode names chosen?','https://southpark.cc.com/news/elsvn9/fan-questions-do-you-pick-episode-names-before-production-or-during-it','rights-holder editorial','Contemporaneous production examples: The Cissy and It’s a Jersey Thing draft title changes.')
s('AWESOM','Behind the scenes of AWESOM-O','https://southpark.cc.com/news/un2onf/behind-the-scenes-of-awesom-o','rights-holder editorial','Studio describes Honda ASIMO name and Ghost in the Shell scene homage.')
s('BLACKFRIDAY','Behind the scenes of Black Friday','https://southpark.cc.com/news/uzfz90/behind-the-scenes-of-black-friday','rights-holder editorial','Details 2013 3D intro work and design, plus rejected four-part idea.')
s('PAND2','Pandemic 2: The Startling guide','https://southpark.cc.com/wiki/Pandemic_2:_The_Startling','rights-holder wiki','Real live-action guinea pigs in costume as giant creatures.')
s('POST','SOUTH PARK: POST COVID guide','https://southpark.cc.com/w/index.php?title=SOUTH_PARK%3A_POST_COVID','rights-holder wiki','Details the original future: Shelley and Sharon die; not a permanent present-day death.')
s('RETURN','SOUTH PARK: POST COVID: THE RETURN OF COVID guide','https://southpark.cc.com/wiki/SOUTH_PARK:_POST_COVID:_THE_RETURN_OF_COVID','rights-holder wiki','In revised future Sharon, Shelley and Kenny are alive; event, not ordinary season episode.')
s('GAMES1','The Stick of Truth guide','https://southpark.cc.com/wiki/South_Park:_The_Stick_of_Truth','rights-holder wiki','Game-only story, Visitors, Kenny’s game mechanic and load-screen cameos.')
s('GAMES2','The Fractured but Whole guide','https://southpark.cc.com/w/index.php/South_Park:_The_Fractured_but_Whole','rights-holder wiki','Game-only references, reconstructed mall and disputed Terrance continuity.')
s('TERRANCEFAN','Terrance Mephesto character archive','https://southpark.wiki.gg/wiki/Terrance_Mephesto','fan archive','Reports a game dialogue claim about Terrance and lists possible later TV appearances, including Scott Tenorman Must Die; none independently played or authenticated.')
s('UBI','Ubisoft Fractured but Whole launch','https://news.ubisoft.com/en-us/article/7AYgu7uLPc0fAJV1XlFXE6/south-park-the-fractured-but-whole-october-17-release-date-announced','game publisher','Official 2017 sequel and New Kid role; copyright/streaming permission remains separate.')
s('SNOW','South Park Snow Day launch','https://southpark.cc.com/news/odj620/south-park-snow-day-launch-today','rights-holder editorial / publisher','2024 game is 3D cooperative; marketing claim of series first not independently verified.')
s('LOVER','Cartman Finds Love guide','https://southpark.cc.com/w/index.php?title=Cartman_Finds_Love','rights-holder wiki','Nichole and Cupid Me debut, Tolkien matchmaker story.')
s('CISSY','The Cissy guide','https://southpark.cc.com/w/index.php/The_Cissy','rights-holder wiki','Randy’s Lorde identity follows previous episode, with story and art notes.')
s('BERRIES','Member Berries guide','https://southpark.cc.com/wiki/Member_Berries','rights-holder wiki','Election mascot phrase returns 12 years later; distinguishes promotional video from final episode.')
s('FRANCHISE','Franchise Prequel guide','https://southpark.cc.com/wiki/Franchise_Prequel','rights-holder wiki','S21E4 story and game tie-in; verify clips directly before edit.')
s('SATAN18','Nobody Got Cereal guide','https://southpark.cc.com/w/index.php?title=Nobody_Got_Cereal','rights-holder wiki','Satan dies in ManBearPig fight; old wiki speculation of permanence is outdated.')
s('SATAN25','Sermon on the Mount guide','https://southpark.cc.com/w/index.php?title=Sermon_on_the_%27Mount','rights-holder wiki','Satan appears in S27 premiere in 2025, contradicting old permanent-death claims.')
s('SATAN28','The Crap Out official announcement','https://southpark.cc.com/news/zj0nfp/the-crap-out','rights-holder editorial','Later 2025 event explicitly includes Satan; confirms continued later appearances.')
s('SHOTS','Shots!!! guide','https://southpark.cc.com/w/index.php?title=Shots%21%21%21','rights-holder wiki','300th episode and in-story 300,000 dollar milestone.')
s('S29','Season 29 official catalog','https://southpark.cc.com/seasons/south-park/u4jry6/season-29','rights-holder catalog','Lists City Endings and official clips. Metadata reviewed; not a full season viewing.')
s('WIKIUK','S29 official Kenny ghost clip page','https://southpark.cc.com/video-clips/4dqqjk/south-america-we-forgot-about-kenny','rights-holder clip page','Page describes Kenny’s spirit appearing, but reported the video unavailable when fetched; playback not inspected.')
s('OFFICIALCLIPS','Official South Park clips catalog','https://southpark.cc.com/video-clips/gh0tg7/south-park-goth-kids-intro','rights-holder clip page','Named Goth intro clip; page may report unavailable depending on region.')
s('MYTHS','UK government copyright exceptions','https://www.gov.uk/guidance/exceptions-to-copyright','government guidance','UK quotation/criticism exceptions are contextual, not blanket rights or legal advice.')
s('YOUTUBE','YouTube copyright and fair use','https://support.google.com/youtube/answer/9783148','platform guidance','Short clips can still be claimed/blocked; platform systems are distinct from legal exceptions.')

# Additional legal viewing links; their page descriptions were retrieved through search/fetch.
for k,title,url,note in [
 ('CLIPTOW','Towelie: Tynacorp clip','https://southpark.cc.com/video-clips/7o0xdz/south-america-tynacorp','Tynacorp history; may be related rather than exact Visitor shot.'),
 ('CLIPSPK','Spookyfish: Cartman vs Cartman','https://southpark.cc.com/video-clips/otrffb/south-america-cartman-vs-cartman','Official description says the two Cartmans meet; exact seam requires playback.'),
 ('CLIPCRAIG','Tweek vs Craig: Parents Are No Help','https://southpark.cc.com/video-clips/03jatr/south-park-parents-are-no-help','Official clip page describes both families; exact gesture needs playback.'),
 ('CLIPPIG','Love Gravy clip','https://southpark.cc.com/video-clips/knk2iz/south-america-love-gravy','Official S1E5 Fluffy and elephant scene, not later return.'),
 ('CLIPBUT','Butters: Go Get Some','https://southpark.cc.com/video-clips/cb084e/south-america-go-get-some','Official S13E9 kissing scene; availability may vary.'),
 ('CLIPKYLE','Hooked on Monkey Fonics: Pandora’s Box','https://southpark.cc.com/video-clips/7jw9rz/south-america-pandora-s-box','Related 1999 episode clip; does not assert it contains Butters’s kiss.'),
 ('CLIPTOKEN','The Big Fix: I Suck','https://southpark.cc.com/video-clips/6vymr6/south-america-i-suck','Page describes name revelation and reported unavailable when fetched; not guaranteed playable.'),
 ('CLIPAI','Deep Learning: ChatGPT Dude','https://southpark.cc.com/video-clips/lq511h/south-america-chatgpt-dude','Official teaser; does not independently verify writing credits.'),
 ('CLIPSATAN18','ManBearPig vs Satan','https://southpark.cc.com/video-clips/m3pvve/south-america-manbearpig-vs-satan','Official scene page; target fight, playback untested.'),
 ('CLIPSATAN25','Satan Knows Everything','https://southpark.cc.com/video-clips/zqdbqx/south-america-satan-knows-everything','Official later clip page, S28E5; not first S27 return.'),
 ('CLIPCANCEL','Cancelled: We’re All Famous','https://southpark.cc.com/video-clips/24cadc/south-america-we-re-all-famous','Official scene page describes the Earth reality show.'),
 ('CLIPLO','The Cissy: I AM Lorde','https://southpark.cc.com/clips/zbxf06/i-am-lorde','Official scene page reveals Randy’s identity; playback untested.'),
 ('CLIPSHOW','Goth Kids Intro','https://southpark.cc.com/video-clips/gh0tg7/south-park-goth-kids-intro','Official intro clip page; musical rights are separate.'),
 ('CLIPGHOST','We Forgot About Kenny','https://southpark.cc.com/video-clips/4dqqjk/south-america-we-forgot-about-kenny','Official S29 clip page describes Kenny’s spirit; playback untested.'),
 ('CLIPCAT','Richard the Turd','https://southpark.cc.com/video-clips/s0vlqy/south-park-richard-the-turd','Official Cat Orgy clip describes Kitty in heat.'),
 ('CLIPS13','Butters: You Gotta Take Your Medicine','https://southpark.cc.com/video-clips/zhp6az/south-america-you-gotta-take-your-medicine','Official S13E9 boys tease Butters about kissing.')]:
    s(k,title,url,'rights-holder clip page',note+' Region/availability not verified; no reuse licence.')

# Media table. Primary episode is season and title; air number / production code are separate.
episodes={}
def ep(k,title,kind,season=None,num=None,prod=None,note='',extra=None):
    episodes[k]={'id':k,'title':title,'media_type':kind,'season':season,'episode_number':num,'numbering_system':'U.S. air order where known; player order can differ. Null for unresolved/non-episodic.','production_code':prod,'numbering_note':note,'metadata_source_urls':[sources['INDEX']['url']]+([sources[extra]['url']] if extra else [])}
E='television episode'
ep('E101','Cartman Gets an Anal Probe',E,1,1,'0101',extra='PILOT')
ep('E105','An Elephant Makes Love to a Pig',E,1,5,'0105',extra='ELEPHANT')
ep('EVOL','Volcano',E,1,None,'0103','Paramount S01E02 / CC player and wiki S01E03; conflicting dates Aug 20 and Aug 27.',extra='VOLCANO')
ep('EPINK','Pinkeye',E,1,7,'0107',extra='PINK')
ep('EDAM','Damien',E,1,10,'0108','Air/player E10; official wiki uses production-order E08.',extra='P1')
ep('ETOM',"Tom's Rhinoplasty",E,1,11,'0111',extra='INDEX')
ep('EMECH','Mecha-Streisand',E,1,12,'0112',extra='INDEX')
ep('EMOM1',"Cartman's Mom Is a Dirty Slut",E,1,13,'0113',extra='CARTMOM1')
ep('EMOM2',"Cartman's Mom Is Still a Dirty Slut",E,2,2,'0202',extra='CARTMOM2')
ep('ECHICK','Chickenlover',E,2,3,'0203',extra='CHICKEN')
ep('ETENNIS','Conjoined Fetus Lady',E,2,5,'0205',extra='TENNIS')
ep('ESUMMER','Summer Sucks',E,2,8,'0208',extra='SUMMER')
ep('ESALTY',"Chef's Chocolate Salty Balls",E,2,9,'0209',extra='SALTY')
ep('EROGER','Roger Ebert Should Lay Off the Fatty Foods',E,2,11,'0211',extra='ROGER')
ep('ECOW','Cow Days',E,2,13,'0213',extra='COW')
ep('ECHEFAID','Chef Aid',E,2,14,'0214',extra='INDEX')
ep('ESPOOKY','Spookyfish',E,2,15,'0215',extra='SPOOKY')
ep('EMANSON','Merry Christmas Charlie Manson!',E,2,16,'0216',extra='INDEX')
ep('EGNOMES','Gnomes',E,2,17,'0217',extra='INDEX')
ep('ECOMB','Spontaneous Combustion',E,3,2,'0302',extra='SPONT')
ep('ETWEEK','Tweek Vs. Craig',E,3,5,'0304','CC player E05; official wiki/production E04.',extra='TWEEK')
ep('ECATORGY','Cat Orgy',E,3,7,'0307',extra='KITTY')
ep('EHOOK','Hooked on Monkey Fonics',E,3,12,'0313','CC player E12; official wiki/production E13.',extra='HOOKED')
ep('EPRE','Cartman Joins NAMBLA',E,4,5,'0406','CC player E05; official wiki/production E06.',extra='KENNYBABY')
ep('ECHER','Cherokee Hair Tampons',E,4,6,'0407','CC player E06; official wiki/production E07.',extra='CHEROKEE')
ep('ENAN','Chef Goes Nanners',E,4,7,'0408','CC player E07; official wiki/production E08.',extra='NANNERS')
ep('EFINGER','Something You Can Do with Your Finger',E,4,8,'0409','Comedy Central player E08; wiki/production 0409.',extra='GALLERY')
ep('EHAND','Do the Handicapped Go to Hell?',E,4,9,'0410','Comedy Central player E09; wiki/production 0410.',extra='GALLERY')
ep('EPROBABLY','Probably',E,4,10,'0411','Comedy Central player E10; wiki/production 0411.',extra='GALLERY')
ep('EHITS','It Hits the Fan',E,5,1,'0502','Paramount E01; official wiki/production E02.',extra='STOUGH')
ep('ESUPER','Super Best Friends',E,5,3,'0504','Air-order E03; official wiki/production E04. Distribution restricted.',extra='STOUGH')
ep('ESCOTT','Scott Tenorman Must Die',E,5,4,'0501','Paramount E04; official wiki/production E01.',extra='SCOTT')
ep('ELAND','Cartmanland',E,5,6,'0506','Paramount E06; CC player E05.',extra='CARTMANLAND')
ep('ECONDOM','Proper Condom Use',E,5,7,'0507','Paramount E07; CC player E06.',extra='CONDOM')
ep('ETOW','Towelie',E,5,8,'0508','Paramount E08; CC player E07.',extra='TOWELIE')
ep('EKDIES','Kenny Dies',E,5,13,'0513','CC player may shift numbers because restricted episode is absent.',extra='INDEX')
ep('EBUTTERS5',"Butters' Very Own Episode",E,5,14,'0514','CC player may shift numbers.',extra='PARENTS')
ep('EJARED','Jared Has Aides',E,6,1,'0602','Air/player E01; official wiki/production E02.',extra='JARED')
ep('EFREAK','Freak Strike',E,6,3,'0601','Paramount and CC player E03; official wiki/production E01.',extra='INDEX')
ep('EASSPEN','Asspen',E,6,2,'0603','Paramount and CC player E02; official wiki/production E03.',extra='GALLERY')
ep('EVEAL','Fun with Veal',E,6,4,'0605','Air order E04; official wiki/production E05.',extra='INDEX')
ep('EFREE','Free Hat',E,6,9,'0609',extra='INDEX')
ep('EBIGDOUCHE','The Biggest Douche in the Universe',E,6,15,'0615',extra='GALLERY')
ep('EFUTURE',"My Future Self n' Me",E,6,16,'0616',extra='GALLERY')
ep('ERED','Red Sleigh Down',E,6,17,'0617',extra='INDEX')
ep('ECANCEL','Cancelled',E,7,1,'0704','Air/player E01; official wiki/production 0704.',extra='CLIPCANCEL')
ep('EKRAZY','Krazy Kripples',E,7,2,'0702',extra='DADSNAME')
ep('EGOOB','Goobacks',E,8,7,'0806','Air/player E07; production 0806, not 0807.',extra='GALLERY')
ep('EMORE','More Crap',E,11,9,'1109',extra='GALLERY')
ep('ELIST','The List',E,11,14,'1114',extra='GALLERY')
ep('ETONSIL','Tonsil Trouble',E,12,1,'1201',extra='CONTEST08')
ep('EBRITNEY',"Britney's New Look",E,12,2,'1202',extra='CONTEST08')
ep('EMAJOR','Major Boobage',E,12,3,'1203',extra='KITTY')
ep('ECANADA','Canada on Strike',E,12,4,'1204',extra='CONTEST08')
ep('EEEK','Eek, A Penis!',E,12,5,'1205',extra='EEK')
ep('EOVER','Over Logging',E,12,6,'1206',extra='CONTEST08')
ep('ESUPERFUN','Super Fun Time',E,12,7,'1207',extra='SIXDAYS')
ep('EPAN2','Pandemic 2: The Startling',E,12,11,'1211',extra='PAND2')
ep('ERING','The Ring',E,13,1,'1301',extra='INDEX')
ep('EMARG','Margaritaville',E,13,3,'1303',extra='MARG')
ep('EPINE','Pinewood Derby',E,13,6,'1306',extra='GALLERY')
ep('EDEADCELEB','Dead Celebrities',E,13,8,'1308',extra='CONTESTSTILLS')
ep('EBUTTERSBITCH',"Butters' Bottom Bitch",E,13,9,'1309',extra='BUTTERS09')
ep('EWTF','W.T.F.',E,13,10,'1310',extra='GALLERY')
ep('ESMURF','Dances With Smurfs',E,13,13,'1313',extra='CONTEST09B')
ep('ESEXUAL','Sexual Healing',E,14,1,'1401','Pre-broadcast announcement said winner likeness would appear in premiere opening; frame not verified.',extra='WINNER')
ep('EMYST','Mysterion Rises',E,14,12,'1412',extra='MYSTERION')
ep('ECOON','Coon vs. Coon & Friends',E,14,13,'1413',extra='KENNYBABY')
ep('EINSHEEP','Insheeption',E,14,10,'1410',extra='GALLERY')
ep('EOLD',"You're Getting Old",E,15,7,'1507',extra='GALLERY')
ep('EFINDLOVE','Cartman Finds Love',E,16,7,'1607',extra='LOVER')
ep('EGOTH','Goth Kids 3: Dawn of the Posers',E,17,4,'1704',extra='GOTH')
ep('EBLACK','Black Friday',E,17,7,'1707',extra='BLACKFRIDAY')
ep('ECISSY','The Cissy',E,18,3,'1803',extra='CISSY')
ep('ETWEEKX','Tweek x Craig',E,19,6,'1906',extra='CREEK')
ep('EBERRY','Member Berries',E,20,1,'2001',extra='BERRIES')
ep('EFRAN','Franchise Prequel',E,21,4,'2104',extra='FRANCHISE')
ep('ECEREAL','Nobody Got Cereal?',E,22,7,'2207',extra='SATAN18')
ep('ESHOTS','Shots!!!',E,23,3,'2303',extra='SHOTS')
ep('EPAN','The Pandemic Special','television special',24,1,'2401',extra='INDEX')
ep('EVAX','South ParQ Vaccination Special','television special',24,2,'2402',extra='INDEX')
ep('EFIX','The Big Fix',E,25,2,'2502',extra='BIGFIX')
ep('EDEEP','Deep Learning',E,26,4,'2604',extra='DEEP')
ep('ESERMON',"Sermon on the 'Mount",E,27,1,'2701',extra='SATAN25')
ep('ECRAP','The Crap Out',E,28,5,'2805',extra='SATAN28')
ep('ECITY','City Endings',E,29,6,'2906',extra='S29')
ep('MOVIE','South Park: Bigger, Longer & Uncut','feature film',None,None,None,'1999 feature film; not a television season/episode.',extra='FILM')
ep('POST','South Park: Post Covid','streaming event',None,None,None,'2021 event 01, not a season-24 episode.',extra='POST')
ep('RETURN','South Park: Post Covid: The Return of Covid','streaming event',None,None,None,'2021 event 02, not a season-24 episode.',extra='RETURN')
ep('STICK','South Park: The Stick of Truth','video game',None,None,None,'2014 game; video-game continuity is separate.',extra='GAMES1')
ep('FRACT','South Park: The Fractured but Whole','video game',None,None,None,'2017 game; video-game continuity is separate.',extra='GAMES2')
ep('SNOW','South Park: Snow Day!','video game',None,None,None,'2024 game; video-game continuity is separate.',extra='SNOW')

facts=[]; aliens=[]
def add(id,title,category,explanation,eps,evidence,srcs,status,confidence,scene,rating,why,footage=None,notes=''):
    assert id not in {x['id'] for x in facts}, id
    assert all(x in episodes for x in eps),(id,eps)
    assert all(x in sources for x in srcs),(id,srcs)
    first=episodes[eps[0]]
    facts.append({'id':id,'title':title,'category':category,'explanation':explanation,'media_ids':eps,'season':first['season'],'episode':first['episode_number'],'evidence':evidence,'source_ids':srcs,'source_urls':[sources[x]['url'] for x in srcs],'confidence':confidence,'status':status,'suggested_footage':{'scene_locator':scene,'viewing_url':sources[footage or ('FILMUK' if first['media_type']=='feature film' else 'GAMES1' if first['id']=='STICK' else 'GAMES2' if first['id']=='FRACT' else 'SNOW' if first['id']=='SNOW' else 'TV')]['url'],'link_scope':('official clip/page; shot and playability must be checked' if footage and sources[footage]['source_type']=='rights-holder clip page' else 'legitimate catalog / provider entry; target shot not verified'),'verified_timecode':None},'interestingness':{'score_out_of_10':rating,'reason':why},'limitations':notes})

def alien(id,aid,eid,title,scene,appearance,srcs,shot,*,status='UNVERIFIED',conf='LOW',kind='regular episode / version not checked',difficulty='hard',verification='Written guide or gallery caption only; episode playback and target frame not independently verified.',shot_authority='Third-party public reference; hosting and reuse permission not established.',notes=''):
    if shot is None:
        shot_authority='No identifiable public screenshot reference found; seek a rights-holder still or independently verify.'
    add(id,title,'Hidden Visitors',appearance,[eid],verification,srcs,status,conf,scene,8 if status!='UNVERIFIED' else 6,'Small visual detail invites a freeze-frame comparison.',notes=notes)
    eps=episodes[eid]
    aliens.append({'id':aid,'discovery_id':id,'media_id':eid,'season':eps['season'],'episode':eps['episode_number'],'title':eps['title'],'approx_timestamp_seconds':None,'timestamp_basis':'Not independently verified; null is intentional.','scene_location':scene,'appearance':appearance,'difficulty':difficulty,'classification':kind,'verification_status':status,'independent_verification':verification,'source_urls':[sources[x]['url'] for x in srcs],'screenshot_reference_url':shot,'screenshot_reference_rights':shot_authority,'legal_viewing_url':sources['FILMUK' if eid=='MOVIE' else 'TV']['url'],'limitations':notes})

# Specific visual leads. A "CONFIRMED" still-level finding is NOT a viewed/version-checked episode.
alien('D001','A001','ETOW','The towel in the test tube has a Visitor','Tynacorp: Commander Thomas speaks in front of a tank','A small Visitor-shaped mark is woven into a pale towel in the tank behind the commander.',['TOWELIE','TOWELIEFAN1','TOWELIEFAN2'],sources['TOWELIE']['url'],status='CONFIRMED',conf='HIGH',difficulty='hard',verification='Two separately posted fan stills were visually inspected and match the location described by the rights-holder guide. The guide embeds its own production image, but the raw image could not be inspected; episode playback, stream version and timecode were not verified.',shot_authority='Rights-holder guide embeds a screenshot; its raw image failed retrieval. Link only, no republication permission.',notes='Paramount S05E08; Comedy Central player calls it E07.')
alien('D002','A002','ECOW','The limousine has an alien chauffeur','End of Cow Days, as the limousine passes','A gray Visitor is visible through the limousine’s front window.',['COWFAQ','COW','COWSTILL'],sources['COWFAQ']['url'],status='CONFIRMED',conf='HIGH',difficulty='medium',verification='The rights-holder FAQ’s embedded limo still and a fan screenshot were visually inspected; the FAQ also identifies a Visitor driving. They do not establish a particular episode edition, playback or timecode.',shot_authority='Rights-holder FAQ embeds the inspected limo still; link only, no republication permission.')
alien('D003','A003','MOVIE','A Visitor is printed on the movie money','Sheila hands money to Conan O’Brien','A Visitor-like face replaces the portrait on a bill.',['FILM','FILMIMAGE','FILMIMAGE2'],sources['FILMIMAGE2']['url'],status='CONFIRMED',conf='HIGH',kind='feature film / edition not checked',difficulty='hard',verification='Two published stills were visually inspected and match the rights-holder film guide; source edition and playback were not authenticated.',notes='Use the film listing, not the wiki’s misleading season/episode fields.')
alien('D004','A004','EDEADCELEB','A Visitor sits in the beauty-pageant audience','Pageant audience with the boys seated in front','A Visitor face is visible among pageant spectators.',['COWFAQ','CONTESTSTILLS','CONTEST09'],sources['CONTESTSTILLS']['url'],status='CONFIRMED',conf='HIGH',kind='2009 contest image / later-edition status unknown',difficulty='medium',verification='Contemporary third-party image was visually inspected; a rights-holder FAQ independently identifies a pageant Visitor. Article associates the image with the contest, not an authenticated stream edition.',notes='Only the original entry-period website exclusion is documented; later editions may differ.')
alien('D005','A005','EEEK','A Visitor-shaped figure in the snow-covered trees','Cartman and Kenny talking outdoors','A green Visitor-shaped figure is reported behind the pair, against a tree.',['EEK','EEKSTILL','CONTEST08'],sources['EEKSTILL']['url'],status='STRONGLY SUPPORTED',conf='MEDIUM',kind='2008 season-12 hunt / version not checked',difficulty='hard',verification='Official guide gives location; an annotated fan still was visually inspected but is low-resolution and edition/timecode are unknown.',notes='The 2008 promotion says a Visitor was hidden in each of the first seven episodes; it does not establish a later broadcast-only rule.')
alien('D006','A006','EBUTTERSBITCH','A tiny Visitor on Butters’ schedule','Butters holds his schedule while discussing his business','The official guide and a contemporary contest article report a small Visitor on the schedule.',['BUTTERS09','CONTESTSTILLS','CONTEST09'],sources['CONTESTSTILLS']['url'],status='STRONGLY SUPPORTED',conf='MEDIUM',kind='2009 contest image / later-edition status unknown',difficulty='very hard',verification='The 2009 article’s schedule still was inspected; its small printed mark is not conclusively legible at that resolution. Guide and article agree on the object.',notes='Do not say present in current streams; the 2009 site version excluded contest Visitors during entry.')
alien('D007','A007','EPINK','Morgue jar Visitor','Morgue, before the zombie outbreak','The guide/gallery report a Visitor-like specimen in a jar on a shelf.',['PINK','GALLERY'],'https://southpark.wiki.gg/wiki/File:SPPE4.jpg')
alien('D008','A008','EPINK','Morgue calendar Visitor','Morgue calendar near the shelves','A calendar is reported to have a tiny Visitor picture.',['PINK','GALLERY'],'https://southpark.wiki.gg/wiki/File:Calendar.png',notes='A low-resolution thumbnail was inspected but is too small to confirm this specific mark.')
alien('D009','A009','EMOM1','The lab’s unexpected paternity candidate','Mephesto’s lab, finale pan across possible fathers','A Visitor is reported behind Chief Running Water during the final pan.',['CARTMOM1','VISITORFAN','FANGUIDE'],'https://alien-ufo-research.com/images/forum-images/dirty-1.jpg')
alien('D010','A010','EMOM2','A Visitor returns among the potential fathers','Hospital / final assembly of possible fathers','A Visitor is reported among the gathered men, near Chief Running Water.',['CARTMOM2','GALLERY'],'https://southpark.wiki.gg/wiki/File:CartmansMomisStillaDirtySlut17.gif')
alien('D011','A011','ECHICK','A petting-zoo Visitor by a horse','Animal scene at the petting zoo','A Visitor is reported behind a horse.',['CHICKEN','GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_Petting_Zoo.png')
alien('D012','A012','ETOM','A classroom alien drawing blinks','Classroom, while the children are under desks','The fan guide says a Visitor drawing on the classroom board briefly blinks.',['VISITORFAN','GALLERY'],None,notes='General gallery only; no image identified that shows the claimed blinking frame.')
alien('D013','A013','ESPOOKY','The Spookyfish road sign','Bus-stop road sign behind the boys','The official guide reports a Visitor head on the sign.',['SPOOKY','GALLERY'],'https://southpark.wiki.gg/wiki/File:SpookyVisitro.png',notes='Fan and guide disagree in descriptive detail; do not specify which sign figure transforms without playback.')
alien('D014','A014','ESPOOKY','A Visitor by the backyard tree','As Stan’s dog digs up the buried bodies','The guide reports a Visitor behind a tree.',['SPOOKY','VISITORFAN'],None,notes='The general gallery is not a target-frame screenshot; no specific image identified.')
alien('D015','A015','ECOMB','The moon has a hidden outline','Cartman-on-cross sequence as the camera pans outward','The guide and gallery report a Visitor outline on the moon.',['SPONT','GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_Moon.png')
alien('D016','A016','EROGER','A Visitor among the planetarium controls','Control room, behind Cartman','Guide reports a Visitor outline hidden among colored lights and buttons.',['ROGER','GALLERY'],'https://southpark.wiki.gg/wiki/File:Visiitor_Compi%3Duter.png')
alien('D017','A017','ENAN','The rally’s hidden spectator','Jimbo and Ned at the Klan rally, by a tree','Guide reports a Visitor behind the tree to Jimbo’s right.',['NANNERS','GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_KKK.png',notes='Sensitive imagery: if cleared, contextualize; use a clean crop or original graphic as fallback.')
alien('D018','A018','EHITS','Merlin keeps a Visitor','Merlin’s lair','Animation director Eric Stough says a Visitor is in Merlin’s lair.',['STOUGH','GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_Hits_the_Fan.png',status='STRONGLY SUPPORTED',conf='HIGH',verification='Direct production-staff statement specifies the lair; fan gallery supplies an image lead. The image and episode were not independently inspected.')
alien('D019','A019','ESUPER','Jesus’ reflection might become a Visitor','A reflection involving Jesus','The fan gallery captions a temporary Visitor-shaped reflection.',['GALLERY','STOUGH'],'https://southpark.wiki.gg/wiki/File:Super_Best_Visitor.png',notes='Director confirms two in the episode but redacts locations; do not treat this as a director-confirmed location. Episode distribution is restricted.')
alien('D020','A020','ECONDOM','A possible Visitor in the trees above Stan','Boys outside with the condom box','The official guide reports a Visitor in the trees above Stan; precise shape and version are unverified.',['CONDOM'],None,notes='A fan tree image was not matched to this scene and a gallery image depicts a different Butters scene; no target screenshot is linked. Do not infer a total.')
alien('D021','A021','EJARED','The restaurant’s ghostly spectator','Jared at a restaurant, behind the upper-right table','Guide reports a faint Visitor behind a table.',['JARED','GALLERY'],'https://southpark.wiki.gg/wiki/File:Hidden_Visitor_1_-_Jared_Has_Aides_(602).jpg')
alien('D022','A022','EJARED','Chef’s Visitor-shaped spoon','Chef cooks to make Butters gain weight','Guide says Chef’s spoon is a Visitor shape.',['JARED','GALLERY'],'https://southpark.wiki.gg/wiki/File:Hidden_Visitor_2_-_Jared_Has_Aides_(602).jpg')
alien('D023','A023','EJARED','Visitor behind the mayor','Crowd around the mayor during Jared’s punishment','Guide reports a Visitor behind the mayor.',['JARED','GALLERY'],'https://southpark.wiki.gg/wiki/File:Hidden_Visitor_3_-_Jared_Has_Aides_(602).jpg')
alien('D024','A024','EMARG','The Channel 9 alien logo','News segment interviewing residents','A Visitor is reported above the Channel 9 logo.',['MARG','VISITORFAN'],'https://eeggs.com/images/items/3670.full.jpg',notes='The linked image is an unverified third-party reference; its host also wrongly claims every episode has an alien.')
alien('D025','A025','MOVIE','Cartman’s framed alien picture','Cartman’s bedroom shelf in the film','Official film guide reports a framed Visitor photo.',['FILM','GALLERY'],'https://southpark.wiki.gg/wiki/File:Cartman%27s_Room.jpg',kind='feature film / edition not checked')
alien('D026','A026','MOVIE','A Visitor joins the film’s finale crowd','Final musical number, crowd','The guide reports a Visitor in the crowd.',['FILM','GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_in_his_mountain_town.png',kind='feature film / edition not checked')
alien('D027','A027','MOVIE','A Visitor attends Asses of Fire','Film-within-the-film audience','The fan gallery captions a Visitor among cinema patrons.',['GALLERY','FILM'],'https://southpark.wiki.gg/wiki/File:Visiters_of_Fire.png',kind='feature film / edition not checked')
alien('D028','A028','EDAM','Visitor drawings in the classroom','Mr. Garrison’s classroom','Fan gallery identifies several drawings of Visitors.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_Drawings.png',notes='Damien: CC player E10, wiki/production 0108 E08.')
alien('D029','A029','ESUMMER','A swimmer in the pool','Swimming lessons at the town pool','Official guide and gallery report a Visitor in the pool.',['SUMMER','GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_Swimming.png')
alien('D030','A030','ECOW','The figure by the carnival tent','In front of a red carnival tent','Official guide says a Visitor is behind Stan; fan image caption calls it a figure peeking from a tent.',['COW','GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_Tent.png')
alien('D031','A031','ESALTY','The Visitor above Kenny’s hand','Crowd leaves the film theater and tramples Kenny','Official guide reports a Visitor above Kenny’s bloody hand.',['SALTY','GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_Crowd.png')
alien('D032','A032','ESALTY','A Visitor in the theater audience','Movie theater, above a seated man with a cowboy hat','A second audience Visitor is reported in the official guide.',['SALTY','GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitro_Crowd_2.png')
alien('D033','A033','EGOOB','The rooftop figure in Goobacks','A building rooftop','The fan gallery reports a Visitor on top of a building.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_Little_Future.png')
alien('D034','A034','EMORE','Bono’s Visitor-shaped door handles','Exterior/doorway of Bono’s mansion','The fan gallery describes the handles as Visitor-shaped.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_Door_handle.png')
alien('D035','A035','EBRITNEY','A silhouette at the video awards','2007 VMA sequence, video wall','The gallery reports a dancing Visitor silhouette.',['GALLERY','CONTEST08'],'https://southpark.wiki.gg/wiki/File:Visitor_Pole_Dancer.png',kind='2008 season-12 hunt / version not checked')
alien('D036','A036','EMAJOR','An alien shape in a fantasy arch','Kenny’s fantasy sequence, near a woman being tortured','Gallery claims a Visitor is painted on an arch.',['GALLERY','CONTEST08'],'https://southpark.wiki.gg/wiki/File:Visiter_Sand.png',kind='2008 season-12 hunt / version not checked')
alien('D037','A037','ECANADA','A figure in the Canadian crowd','Crowd beside a Canadian character','Gallery reports an eyeless Visitor peering past another person.',['GALLERY','CONTEST08'],'https://southpark.wiki.gg/wiki/File:Visitor_Canadian.png',kind='2008 season-12 hunt / version not checked')
alien('D038','A038','EOVER','A well-dressed figure near Randy','Internet porn simulator location','Gallery identifies a well-dressed Visitor observing Randy.',['GALLERY','CONTEST08'],'https://southpark.wiki.gg/wiki/File:Well_Drezzed.png',kind='2008 season-12 hunt / version not checked')
alien('D039','A039','ESUPERFUN','The alleged Pioneer Village fence mark','End of the Pioneer Village standoff, fence','The gallery alleges a Visitor etched into a fence.',['GALLERY','CONTEST08'],None,kind='2008 season-12 hunt / version not checked',notes='The gallery explicitly says the mark is NOT visible in its linked photo; target-frame screenshot needed.')
alien('D040','A040','EPINE','A Visitor on a sign at the derby','Pinewood Derby sign','Gallery identifies a Visitor on a sign.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_Derby.png')
alien('D041','A041','EPAN','A Visitor reportedly runs in the pandemic special','A running crowd','Gallery describes a running Visitor.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:TPS-Hidden-Visitor.png',kind='2020 television special / version not checked')
alien('D042','A042','EVAX','Two Visitors in the vaccination queue','Back of the line for a vaccine','Gallery reports two Visitors at the back of the line.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:Charactersinline1.png',kind='2021 television special / version not checked')
alien('D043','A043','ESERMON','A Visitor at the pool party','Pool-party crowd','Gallery captions a Visitor at the party.',['GALLERY','SATAN25'],'https://southpark.wiki.gg/wiki/File:SermonOnTheMount54.png',kind='2025 episode / version not checked',verification='Fan gallery caption only. A tiny thumbnail was inspected but is insufficient to identify the target figure.')
alien('D044','A044','EGNOMES','A Visitor in the Gnomes crowd','Crowd laughing near the end','The fan gallery reports a Visitor in the crowd.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_Crowd3.png')
alien('D045','A045','ETENNIS','A Visitor playing tennis on a poster','Chef’s talk to the dodgeball team','Official guide reports a Visitor outline in a tennis poster.',['TENNIS','GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_Tennis.png')
alien('D046','A046','EASSPEN','A Visitor goes skiing','Ski-slope crowd','Gallery reports a Visitor skiing.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:Asspen04.jpg')
alien('D047','A047','EASSPEN','A chair allegedly changes shape','Kyle’s chair','Gallery claims a chair detail briefly turns into a Visitor.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_Chair.png')
alien('D048','A048','EVEAL','A Visitor behind Butters','Scene involving Butters','Gallery reports a Visitor behind Butters.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:Fun_with_Vealsitor.png')
alien('D049','A049','EBIGDOUCHE','A ghostly shape between Chef and Liane','Audience of John Edward’s show','Fan gallery identifies a faint Visitor between Chef and Liane.',['GALLERY','VISITORFAN'],'https://southpark.wiki.gg/wiki/File:Visitor_Shirt.png')
alien('D050','A050','EFUTURE','A figure under Butters’ window','Stotch living room window','Gallery reports a Visitor under the window.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:MyFutureSelfnMe17.jpg')
alien('D051','A051','ERED','A Visitor in the Christmas crowd','Final crowd sequence','Gallery identifies a Visitor in the holiday crowd.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:Visitor_Red_SLeigh.png')
alien('D052','A052','EWTF','An alleged pay-phone Visitor','Pepsi Center entrance and pay phone','Gallery captions a Visitor at the pay phone.',['GALLERY','CONTEST09'],'https://southpark.wiki.gg/wiki/File:VISITOR_WTF2.jpg',kind='2009 contest-era / insertion status unresolved',notes='Not established whether this specific appearance is the contest-only insert or another background gag.')
alien('D053','A053','EINSHEEP','The recurring missing-Visitor poster','School cafeteria','The gallery reports the “missing Visitor” poster on the wall.',['GALLERY','VISITORS'],'https://southpark.wiki.gg/wiki/File:Insheeption01.jpg',difficulty='medium')
alien('D054','A054','EMANSON','A Visitor on Manson’s forehead','Car chase','Fan gallery reports that Manson’s smiley forehead mark changes into a Visitor.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:Manson_Visitor.png',notes='Caption only in gallery; do not infer transformation timing.')
alien('D055','A055','EFINGER','A Visitor in a bedroom wall image','Stan’s wall / bridge picture','The gallery claims a bridge pillar briefly turns into a Visitor.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:Hidden_Visitor_-_Something_You_Can_Do_with_Your_Finger_(409).jpg')
alien('D056','A056','EHAND','Visitors atop the confessional','Church confessional','Gallery reports two brief wooden Visitor figures on top.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:Hidden_Visitor_1_-_Do_the_Handicapped_Go_to_Hell_(410).jpg')
alien('D057','A057','EPROBABLY','An alien on Cartman’s church','Exterior/top of Cartman’s church','Gallery reports a Visitor at the top of the church.',['GALLERY'],'https://southpark.wiki.gg/wiki/File:Hidden_Visitor_-_Probably_(411).jpg')

# Additional traceable documentary evidence, legal viewing directories and game sources.
s('E201','201 episode guide','https://southpark.cc.com/wiki/201','rights-holder wiki','Plot and production/censorship context; episode is restricted on the fetched official player.')
s('SHELLEY','Shelley Marsh character guide','https://southpark.cc.com/w/index.php/Shelley_Marsh','rights-holder wiki','Identifies Shelley as Stan’s older sister. Spelling varies across publications.')
s('KENNYPROFILE','Kenny McCormick character guide','https://southpark.cc.com/wiki/Kenny_McCormick','rights-holder wiki','Describes the extended Kenny Dies / Red Sleigh Down arc and other appearances.')
s('BESTFRIENDS','Best Friends Forever guide','https://southpark.cc.com/wiki/Best_Friends_Forever','rights-holder wiki','Records Kenny riding the same Mine Shaft rollercoaster and describes the episode’s Emmy.')
s('WARCRAFT','Blizzard helped make the Warcraft episode','https://southpark.cc.com/blog/2015/04/21/fan-question-is-it-true-blizzard-entertainment-helped-with-the-warcraft-episode','rights-holder editorial','Studio states Blizzard staff helped shoot in-game material and describes a directed crowd scene.')
s('UBIPOLICY','Ubisoft Video Policy','https://www.ubisoft.com/legal/documents/VideoPolicy/en-INTL','game publisher policy','Conditional policy for Ubisoft-owned footage; separate licensed music and third-party content need their own clearance. Not a general South Park TV licence.')
s('POSTPRESS','Return of COVID official announcement','https://southpark.cc.com/news/x6lqp2/the-exclusive-event-continues-south-park-post-covid-the-return-of-covid-is-coming-to-paramount-thursday-december-16','rights-holder editorial','2021 announcement identifies the two exclusive streaming events. Present-day availability may differ by territory.')
s('CARTMANCLIP','Cartman Joins NAMBLA baby Kenny clip page','https://southpark.cc.com/clips/152078/new-kenny','rights-holder clip page','Linked from the rebirth FAQ; availability and exact contents must be verified before use.')
s('S06CAT','Comedy Central season 6 catalog','https://southpark.cc.com/seasons/south-park/4kea2v/season-6','rights-holder catalog','Lists Jared E01, Asspen E02, Freak Strike E03, Fun With Veal E04 in this player.')
s('GOOBPLAYER','Goobacks official player','https://southpark.cc.com/episodes/n6dj9t/south-park-goobacks-season-8-ep-7','rights-holder catalog','Player E07; production code 0806. Listed as unavailable when searched; no playback checked.')
s('MOVIEHISTORY','South Park film: Kenny unhooded','https://southpark.wiki.gg/wiki/Kenny_McCormick','fan archive','Character article is a lead for film unhooded appearance; do not claim voice actor without primary corroboration.')
s('FREEHATCLIP','Free Hat fake re-release clip','https://southpark.cc.com/video-clips/e721lh/south-america-re-release-of-episode-1-south-park','rights-holder clip page','Official fake-re-release clip page; unavailable when retrieved, playback not checked.')
s('FREEHATGUIDE','Free Hat guide','https://southpark.cc.com/wiki/Free_Hat','rights-holder wiki','Describes fake pilot re-release commercial and live-action creator appearance.')
s('HANDGUIDE','Do the Handicapped Go to Hell? guide','https://southpark.cc.com/wiki/Do_the_Handicapped_Go_to_Hell%3F','rights-holder wiki','Describes Satan and Saddam reunion in the two-part 2000 TV story.')
s('UKTV','UK South Park viewing directory','https://www.justwatch.com/uk/tv-series/south-park','availability directory','Provider listings change; no clip reproduction licence and no guarantee particular episodes are available.')
s('UKPOST','UK Return of Covid viewing directory','https://www.justwatch.com/uk/movie/south-park-post-covid-the-return-of-covid','availability directory','Provider listings change; no footage reproduction licence.')
s('EGGSMARG','Margaritaville fan report','https://eeggs.com/items/1256.html','fan screenshot archive','Specific still available; its claim of an alien in every episode is false.')

for k,title,url,note in [
 ('EPCOW','Cow Days official player','https://southpark.cc.com/episodes/4xxqgo/south-america-cow-days-season-2-ep-13','Listed unavailable on retrieval; target limo not played.'),
 ('EPSPOOKY','Spookyfish official player','https://southpark.cc.com/episodes/973coq/south-america-spookyfish-season-2-ep-15','Listed unavailable on retrieval; target seam not played.'),
 ('EPELEPHANT','An Elephant Makes Love to a Pig official player','https://southpark.cc.com/episodes/2ly7rt/south-america-an-elephant-makes-love-to-a-pig-season-1-ep-5','Listed unavailable on retrieval; target cafeteria not played.'),
 ('EPCHER','Cherokee Hair Tampons official player','https://southpark.cc.com/episodes/dgwub0/south-america-cherokee-hair-tampons-season-4-ep-6','Player calls it E06; listed unavailable on retrieval.'),
 ('EPTWEEK','Tweek vs Craig official player','https://southpark.cc.com/episodes/7efemk/south-america-tweek-vs-craig-season-3-ep-5','Player E05; unavailable on retrieval.'),
 ('EPTOWELIE','Towelie official player','https://southpark.cc.com/episodes/l23dim/south-park-towelie-season-5-ep-7','Player E07; unavailable on retrieval. Paramount lists E08.'),
 ('EPMYST','Mysterion Rises official player','https://southpark.cc.com/episodes/2lhwyz/south-america-mysterion-rises-season-14-ep-12','Listed unavailable on retrieval.'),
 ('EP201','201 official player','https://southpark.cc.com/episodes/wrosbx/south-america-201-season-14-ep-6','Restricted; page says unavailable on retrieval. Do not seek unauthorized copies.'),
 ('EPSCOTT','Scott Tenorman Must Die official player','https://southpark.cc.com/episodes/yf32xo/south-america-scott-tenorman-must-die-season-5-ep-4','Listed unavailable on retrieval.'),
 ('EPFIX','The Big Fix official player','https://southpark.cc.com/episodes/m339tu/south-park-the-big-fix-season-25-ep-2','Listed unavailable on retrieval.'),
 ('EPGOTH','Goth Kids 3 official player','https://southpark.cc.com/episodes/ski9r6/south-park-goth-kids-3-dawn-of-the-posers-season-17-ep-4','Listed unavailable on retrieval.'),
 ('EPTWEEKX','Tweek x Craig official player','https://southpark.cc.com/episodes/x4lqr3/south-america-tweek-x-craig-season-19-ep-6','Listed unavailable on retrieval.'),
 ('EPLAND','Cartmanland official player','https://southpark.cc.com/episodes/zm98ei/south-america-cartmanland-season-5-ep-5','Listed unavailable on retrieval; player E05 versus Paramount E06.')]:
    s(k,title,url,'rights-holder catalog',note+' Link is a legal locator, not a licence; access can vary by location and date.')

ep('E201','201',E,14,6,'1406','Distribution restricted; listed unavailable on official player.',extra='E201')
ep('EBFF','Best Friends Forever',E,9,4,'0904',extra='BESTFRIENDS')
ep('EWAR','Make Love, Not Warcraft',E,10,8,'1008',extra='WARCRAFT')
ep('EAWESOM','AWESOM-O',E,8,5,'0802','Air/player E05; official wiki/production 0802.',extra='AWESOM')
ep('ESTAR',"Starvin' Marvin",E,1,8,'0109','Paramount/CC E08; official wiki/production 0109 E09.',extra='MOMSNAME')
ep('EGLUTEN','Gluten Free Ebola',E,18,2,'1802',extra='CISSY')
ep('EBLOODY','Bloody Mary',E,9,14,'0914',extra='GOTH')

# Explicit claim-level source assessment: "CONFIRMED" below refers to the cited
# documentary statement/revision or a visually inspected still, never playback.
def fact(i,title,category,claim,eps,evidence,srcs,scene,rating,why,*,status='STRONGLY SUPPORTED',confidence='MEDIUM',footage=None,limitations='Episode/game playback not independently inspected; verify the exact release and frame before use.'):
    add(i,title,category,claim,eps,evidence,srcs,status,confidence,scene,rating,why,footage=footage,notes=limitations)

fact('D058','Myth: every episode has a hidden Visitor','Myth checks','FALSE: the studio explicitly says Visitors are not hidden in every episode, despite the recurring gag.',['E101','ECOW'], 'The 2008 promotion and 2014 studio FAQ each expressly reject the universal claim.',['CONTEST08','COWFAQ'],'Compare pilot alien scenes with a source-card correction',9,'A popular myth makes a useful fact-check.',status='FALSE OR MISLEADING',confidence='HIGH',limitations='An official rejection is evidence against the blanket assertion; no exhaustive episode-by-episode census was performed.')
fact('D059','The seven-episode alien hunt in 2008','Production secrets','For a 2008 promotion the studio said it hid one alien in each of the first seven season-12 episodes.',['ETONSIL','ESUPERFUN'],'The contemporaneous rights-holder announcement makes this explicit.',['CONTEST08'],'2008 promotion announcement, then S12E01–E07 title cards',9,'A real treasure hunt with a sharply defined scope.',status='CONFIRMED',confidence='HIGH',limitations='Confirms what the studio announced, not an independent frame check in all seven episodes.')
fact('D060','The 2009 broadcast-only contest inserts','Production secrets','A separate 2009 contest put the weekly competition alien in the Wednesday Comedy Central broadcast, not the website version during the entry period.',['EDEADCELEB','EBUTTERSBITCH'],'The October 2009 contest announcement distinguishes broadcast and website versions.',['CONTEST09','CONTEST09B'],'Original promotion notice, with a 2009 television/web diagram',10,'Version differences explain why some viewers cannot reproduce a sighting.',status='CONFIRMED',confidence='HIGH',limitations='The announcement is contemporaneous; current streaming, discs and later versions have not been compared.')
fact('D061','A fan won an opening-credit likeness','Production secrets','The studio announced Matthew Klinner won the 2009 contest and that his likeness would appear in the 2010 season premiere opening.',['ESEXUAL'],'The pre-premiere studio announcement names him and gives the intended shot.',['WINNER','CONTEST09'],'2010 premiere opening credits, final moments; or a competition timeline',8,'Turns the alien hunt into a real-world payoff.',status='CONFIRMED',confidence='HIGH',limitations='Confirmed announcement and intended placement, not independent verification of the broadcast frame.')
fact('D062','Earth becomes an alien television show','Continuity quirks','In Cancelled, the Visitors explain that Earth is a reality show for an extraterrestrial network.',['ECANCEL','E101'],'The studio FAQ and the official clip description describe the premise and link it back to the pilot.',['COWFAQ','CLIPCANCEL','PILOT'],'The boys learn Earth is a TV show; compare the pilot abduction',8,'A six-season payoff to the original alien probe.',footage='CLIPCANCEL')
fact('D063','The intentional split-screen seam in Spookyfish','Production secrets','When the two Cartmans share a scene, a conspicuous central seam imitates old optical split-screen shots.',['ESPOOKY'],'The rights-holder guide calls the seam deliberate; a published fan still was visually inspected and shows a seam.',['SPOOKY','SPOOKYSTILL'],'Bus-stop scene with both Cartmans and the image seam',9,'An apparent animation error is a deliberate film-effects joke.',status='CONFIRMED',confidence='HIGH',footage='CLIPSPK',limitations='Confirmed at published-still level and by the studio guide; stream edition and exact frame not checked.')
fact('D064','The cafeteria scene made for the pilot','Production secrets','The studio’s historic guide says the cafeteria scene with the boys and Pip was cut from the pilot for time and used in An Elephant Makes Love to a Pig.',['E105','E101'],'A preserved rights-holder guide describes the cut and reuse.',['ELEPHANT','PILOT'],'S01E05 cafeteria scene with the boys and Pip',9,'The fifth episode contains material originally made for episode one.',footage='EPELEPHANT',limitations='Editable historical guide; original pilot cut and final episode were not independently played.')
fact('D065','Fluffy comes back years later','Character secrets','The studio guide says Cartman’s female pig Fluffy reappears in Cherokee Hair Tampons; a fan-hosted script places her in the hallway as Stan and Butters sneak in.',['E105','ECHER'],'The studio character and episode guides identify the return; the fan-hosted script and transcript describe Stan and Butters in the hallway.',['FLUFFY','CHEROKEE','CHEROKEESCRIPT','CHEROKEETRANS'],'S01E05 science fair/pig; S04E06 hallway outside Cartman’s room',9,'A minor season-one pet gets an easily missed return.',footage='EPCHER',limitations='Script and fan transcript provenance and independence are not established. They are leads, not proof of a particular released frame; the episode was not played.')
fact('D066','Myth: Fluffy is Kyle’s elephant','Myth checks','FALSE: Fluffy is Cartman’s female pig; Kyle owns the elephant.',['E105'],'The episode and character guides assign the two animals to different children.',['ELEPHANT','FLUFFY'],'Science project introduction, compare animal labels',8,'Prevents a common character mix-up.',status='FALSE OR MISLEADING',confidence='HIGH',footage='CLIPPIG')
fact('D067','The evil towel has a script-only name','Character secrets','The studio identifies the evil towel as Gary in the script and crew usage, while noting he is not named in the episode.',['ETOW'],'The official Towelie guide labels its “Evil Towel” production image and describes the script-only name.',['TOWELIE'],'Evil towel confrontation, then a clearly attributed Gary name card',9,'The name exists behind the scenes rather than in spoken dialogue.',footage='EPTOWELIE',limitations='The published production note was read; the script page and episode dialogue were not independently played or authenticated.')
fact('D068','Four animators stitched one Towelie shot','Production secrets','The Towelie guide says a long fight shot required versions from four animators to be stitched together because rendering was expensive.',['ETOW'],'Official behind-the-scenes production note and embedded production image describe the process.',['TOWELIE'],'Long fight scene near the end; illustrate four layers with original graphics',8,'A rough-looking cartoon could be technically demanding.',footage='EPTOWELIE')
fact('D069','Towelie advertises his own merchandise','Production secrets','The studio says the immediate Towelie T-shirt commercial was a joke about creating a character and selling merchandise at once.',['ETOW'],'Towelie guide quotes the creators and describes the in-episode commercial.',['TOWELIE'],'Live-action Towelie merchandise commercial within the episode',8,'The joke skewers merchandising while doing it.',footage='EPTOWELIE')
fact('D070','Craig’s gesture runs in the family','Character secrets','Craig’s parents and younger sister share his habit of raising a middle finger, according to the first family episode guide.',['ETWEEK'],'The studio guide’s character-debut section explicitly describes the whole family’s gesture.',['TWEEK'],'Craig asks his family about the fight',8,'One gesture turns into a family trait.',footage='CLIPCRAIG')
fact('D071','The Tolkien spelling retcon has a paper trail','Name changes','The Big Fix presents the character’s name as Tolkien; the official wiki’s earlier revision shows the name Token before its later change.',['EFIX'],'The official clip page describes Stan’s name realization, and the wiki revision diff visibly changes Token to Tolkien.',['BIGFIX','CLIPTOKEN','TOKIENOLD'],'Compare an original text timeline of the wiki diff with the name-reveal scene',10,'Historical revisions expose the joke behind the apparent memory test.',footage='CLIPTOKEN',limitations='The revision establishes this wiki change, not that all historical subtitles or episode copies were altered.')
fact('D072','Butters was kissed before his supposed first kiss','Continuity quirks','Rebecca kissed Butters in Hooked on Monkey Fonics, years before classmates describe him as never kissed in Butters’ Bottom Bitch.',['EHOOK','EBUTTERSBITCH'],'Both studio episode guides explicitly discuss the contradiction, including a production still.',['HOOKED','BUTTERS09','CLIPS13'],'1999 school dance; 2009 boys teasing Butters and subsequent kiss',9,'A documented continuity glitch across ten seasons.',footage='CLIPS13',limitations='Do not infer the characters’ private memory or consent; the guides describe a kiss and later dialogue.')
fact('D073','Myth: Kenny has died exactly 52 times today','Myth checks','MISLEADING: “52nd” is his mother’s line about repeated births in a 2000 episode, not a current official lifetime death tally.',['EPRE'],'The 2015 official baby-Kenny answer quotes the 2000 exchange; a separate 2014 count used a different tally.',['KENNYBABY','KENNYCOUNT'],'Parents discuss the new baby at the end of Cartman Joins NAMBLA',9,'A joke number is often repeated as present-day fact.',status='FALSE OR MISLEADING',confidence='HIGH',footage='CARTMANCLIP',limitations='The later tally is dated and methodology-dependent; no present-day count is asserted.')
fact('D074','Kenny’s rebirth predates Mysterion','Continuity quirks','The studio points to baby Kenny being reborn in Cartman Joins NAMBLA and again in the Coon trilogy ten years later.',['EPRE','ECOON'],'A 2015 rights-holder FAQ names both scenes and quotes the parents’ exchange.',['KENNYBABY'],'2000 McCormick birth scene; 2010 Coon vs. Coon & Friends rebirth',9,'A later explanation echoes a much earlier joke.',footage='CARTMANCLIP')
fact('D075','Mysterion’s memory rule has a counterexample','Continuity quirks','Mysterion describes people forgetting his deaths, but in Cartmanland Cartman acknowledges that Kenny dies all the time.',['EMYST','ELAND'],'The Mysterion guide describes the memory rule; the Cartmanland guide transcribes Cartman’s line.',['MYSTERION','CARTMANLAND'],'Mysterion explains his curse; Cartman reacts to the lawsuit',9,'South Park’s rules are funnier when they are not perfectly consistent.',footage='EPMYST',limitations='The earlier line is a counterexample to a universal interpretation, not proof the 2010 scene itself is wrong.')
fact('D076','The 2014 Kenny death count is a dated snapshot','Continuity quirks','A studio FAQ counted 97 deaths as of its 2014 count under its own rules; that number must not be presented as a current total.',['EKDIES','ERED'],'The official death-count article gives its dated methodology and total.',['KENNYCOUNT'],'Original counter graphic marked “2014 methodology only”',7,'A sourced number becomes misleading when its date is removed.',status='CONFIRMED',confidence='HIGH',limitations='This confirms a published historical tally, not the number of all deaths in every medium today.')
fact('D077','Kenny was absent after a longer death','Continuity quirks','Kenny Dies ends with a sustained absence; Kenny returns in Red Sleigh Down rather than instantly resetting in the next episode.',['EKDIES','ERED'],'The studio character profile describes Kenny’s death, spirit arc and return.',['KENNYPROFILE'],'Kenny Dies hospital; Red Sleigh Down final return',8,'The recurring death gag once became a season-long arc.')
fact('D078','The original paternity answer was later overturned','Continuity quirks','The 1998 answer named Liane as Cartman’s father; the show later retconned that explanation.',['EMOM1','EMOM2','E201'],'The official 2016 paternity FAQ explicitly describes both versions.',['DAD','CARTMOM2','E201'],'1998 hospital reveal followed by an original 2010 revision card',9,'A notorious cliffhanger had two incompatible answers.',limitations='Use the language as an in-show 1998 joke, not a claim about real intersex biology.')
fact('D079','Cartman and Scott share a father','Character secrets','201 reveals Jack Tenorman is Cartman’s father, making Scott his half-brother and retroactively changing the meaning of the chili scheme.',['E201','ESCOTT'],'The 201 guide and studio paternity FAQ identify the relationship; the earlier episode guide describes the shooting.',['E201','DAD','SCOTT'],'201 ginger lair revelation; Scott Tenorman chili reveal',10,'The 2010 reveal makes the 2001 revenge much darker.',footage='EP201',limitations='201 is restricted at the official player. Use an original family tree if clearance or legal access is unavailable.')
fact('D080','Myth: Cartman personally shot Scott’s parents','Myth checks','MISLEADING: Cartman arranged the events, but Farmer Denkins shot the Tenormans; Cartman then fed Scott chili made from their remains.',['ESCOTT','E201'],'The Scott Tenorman guide says Farmer Denkins gunned them down; the 201 guide describes the later relationship.',['SCOTT','E201'],'Chili festival reveal; show who performed each act with a labelled diagram',9,'A small wording change matters to the story.',status='FALSE OR MISLEADING',confidence='HIGH',footage='EPSCOTT')
fact('D081','Shelley is Stan’s older sister','Character secrets','Shelley (also spelled Shelly) is Stan’s older sister, not his mother, girlfriend, or Cartman’s sister.',['E105','ECATORGY'],'The official character guide states the relationship; the first family episode identifies her.',['SHELLEY','ELEPHANT'],'Marsh family introduction; Shelley babysits Cartman in Cat Orgy',7,'Correct family relationships prevent cascading script errors.')
fact('D082','Myth: Shelley permanently died in the present timeline','Myth checks','MISLEADING: Shelley dies in the original future of Post Covid; the sequel’s revised future shows her alive.',['POST','RETURN'],'The two official event guides describe the first future and its time-travel revision.',['POST','RETURN'],'Original future family explanation; revised-future closing sequence',9,'A bleak future is not the final or present-day timeline.',status='FALSE OR MISLEADING',confidence='HIGH',limitations='These are fictional future branches; do not generalize a future outcome to every episode.')
fact('D083','The blackout that delayed Goth Kids 3','Production secrets','A studio power outage prevented Goth Kids 3 from making its October 16, 2013 slot; it aired a week later.',['EGOTH'],'The production guide reports the missed deadline and new date; contemporary Variety reporting independently confirms the delay.',['GOTH','VARIETY'],'October 16→23 graphic; Gothic opening as a contextual locator',9,'A famously fast production schedule met a hard deadline.',status='CONFIRMED',confidence='HIGH',footage='EPGOTH',limitations='Confirms documented outage and delay; do not imply the blackout is visible in episode footage.')
fact('D084','A six-day episode documented day by day','Production secrets','The studio says Super Fun Time went from production on April 17, 2008 to broadcast on April 23, and published a day-by-day look.',['ESUPERFUN'],'The contemporaneous studio news item gives the dates and says the process took six days.',['SIXDAYS'],'Original animated calendar; Super Fun Time production context',8,'A concrete example of the show’s famously rapid workflow.',status='CONFIRMED',confidence='HIGH',limitations='The claim is specific to this episode; the source says many, not every, episode followed this schedule.')
fact('D085','Paper textures survived the switch to computers','Production secrets','The studio says the pilot’s construction-paper textures were scanned into a library for later digital animation, much of it in Maya.',['E101'],'The 2013 rights-holder FAQ describes the paper-to-digital transition and texture database.',['PAPER','PAPER2'],'Illustrate paper texture becoming a computer layer; pilot as context',9,'The cut-paper look persisted after production became digital.',status='CONFIRMED',confidence='HIGH',limitations='A 2013/2016 description of workflow; do not imply every current production tool or every pilot element is unchanged.')
fact('D086','Blizzard helped film the Warcraft episode','Production secrets','The studio says Blizzard staff helped record World of Warcraft sequences, including a large fight directed with around 20 players.',['EWAR'],'The 2015 official FAQ describes Blizzard’s participation and in-game filming.',['WARCRAFT'],'In-game battle scene; original production-flow graphic',9,'A televised animation sequence was staged inside a game.',status='CONFIRMED',confidence='HIGH',limitations='Confirms the studio’s account; gameplay footage and music require separate rights review.')
fact('D087','ChatGPT appears in a writing credit','Production secrets','The official Deep Learning guide credits Trey Parker and ChatGPT as writers; the episode also depicts students using the tool.',['EDEEP'],'The episode guide’s credit field and plot summary give the attribution.',['DEEP','CLIPAI'],'End credit text; Stan and Clyde discuss ChatGPT',8,'A story about AI also credits the tool.',footage='CLIPAI',limitations='Credit reported by the guide; precise contribution and on-screen credit were not independently verified.')
fact('D088','Satan’s death did not stick','Continuity quirks','Satan is fatally beaten by ManBearPig in 2018, yet appears again in the season-27 premiere in 2025.',['ECEREAL','ESERMON'],'Both official plot guides describe the earlier death and the later appearance.',['SATAN18','SATAN25','CLIPSATAN18'],'2018 street fight and 2025 White House scene',9,'A seven-year gap overturns any claim that his death was permanent.',footage='CLIPSATAN18',limitations='The guides describe appearances; the show does not need to provide an on-screen resurrection explanation.')
fact('D089','Tweek versus Craig became Tweek and Craig','Character secrets','The boys instigate a Tweek–Craig fight in 1999; in 2015 the series revisits the pair in a relationship storyline.',['ETWEEK','ETWEEKX'],'The early episode guide and 2015 press release identify both plots.',['TWEEK','CREEK','CREEKPRESS'],'1999 shop-class feud; 2015 school relationship scene',9,'A rivalry becomes a long-running relationship story.',footage='EPTWEEKX',limitations='Do not portray the 1999 fight as evidence that they were already a couple.')
fact('D090','The show invited real fan art for Tweek x Craig','Production secrets','Before Tweek x Craig aired, the studio solicited fan art; its guide lists fan-created pieces used in the episode.',['ETWEEKX'],'The press release requests fan art and the episode guide identifies participating pieces and artists.',['CREEKPRESS','CREEK'],'2015 school art-fair scenes or an original fan-art request graphic',9,'Fandom became part of the episode’s visual world.',status='CONFIRMED',confidence='HIGH',limitations='The call for submissions is confirmed. Individual artists’ works are not cleared for reuse.')
fact('D091','The goth kids finally get names','Name changes','The Goth Kids 3 guide identifies Tall Goth as Michael, Hair Flip as Pete, and Little Goth as Firkle; Henrietta was named earlier.',['EGOTH'],'The official behind-the-scenes section lists the names and earlier Henrietta episode.',['GOTH'],'Goth intro, then four independently typeset name tags',8,'Long-running background characters get specific identities.',footage='EPGOTH')
fact('D092','Goth Kids 3 had another draft title','Production secrets','The studio’s production guide shows a first-draft cover titled Posers From Beyond, instead of the final title.',['EGOTH'],'A rights-holder guide reproduces and describes the draft script cover.',['GOTH'],'Make an original title-card swap from draft to final',7,'A discarded title survives in production documentation.',status='CONFIRMED',confidence='HIGH',footage='EPGOTH',limitations='The guide’s published image and caption establish the draft title; no script pages are redistributed.')
fact('D093','Cthulhu appears as goth-room wall art','Visual callbacks','The Goth Kids 3 guide identifies a Cthulhu poster above the goth kids, referring back to the earlier Coon storyline.',['EGOTH','ECOON'],'Official production note labels the poster as an Easter egg.',['GOTH'],'Goth kids together with poster overhead',7,'A monster from a superhero arc becomes background decoration.',footage='EPGOTH')
fact('D094','Black Friday’s 3D-style opening','Production secrets','The Black Friday behind-the-scenes article discusses the work required to create its Game of Thrones-inspired opening.',['EBLACK'],'The rights-holder production article describes designing and producing the 2013 opening.',['BLACKFRIDAY'],'2013 Black Friday opening; original map-animation alternative',8,'A one-off title sequence has its own production story.',limitations='Opening and music require separate clearance; no claim that every asset is a physical miniature.')
fact('D095','AWESOM-O pays homage to a real robot','Production secrets','The studio identifies Cartman’s AWESOM-O robot as an homage to Honda’s ASIMO robot.',['EAWESOM'],'The rights-holder behind-the-scenes article explicitly identifies the robot homage.',['AWESOM'],'Cartman’s cardboard robot introduction; non-infringing text comparison',8,'A silly robot character points to a real robot.',status='CONFIRMED',confidence='HIGH',limitations='This confirms the studio’s stated inspiration; independently sourced robot imagery needs its own rights review.')
fact('D096','AWESOM-O nods to Ghost in the Shell','Visual callbacks','The studio identifies a shot in AWESOM-O as an homage to Ghost in the Shell.',['EAWESOM'],'The behind-the-scenes article describes the reference and provides production context.',['AWESOM'],'Robot scene, plus an original graphic describing the homage',7,'An early comedy episode sneaks in an anime reference.',limitations='Do not include anime footage without separate clearance; the studio note describes the reference.')
fact('D097','Randy appears before he is introduced as Stan’s dad','Character secrets','The studio’s early episode guide identifies Randy as a geologist in Volcano and says An Elephant Makes Love to a Pig subsequently presents him as Stan’s father.',['EVOL','E105'],'The historic guide makes the sequence explicit; catalog episode numbers for Volcano conflict.',['VOLCANO','ELEPHANT','P1'],'Volcano geologist; later Marsh family scene',8,'A background adult becomes a core parent.',limitations='Title and season are reliable, but Volcano’s E02/E03 numbering and date are disputed across sources.')
fact('D098','Jimmy’s family surname changed','Name changes','The studio says Jimmy’s family was previously called Swanson and is later called Valmer.',['EKRAZY'],'A 2014 rights-holder FAQ explicitly documents the surname change.',['PARENTS','DADSNAME'],'Jimmy’s parents in Krazy Kripples, then a names timeline',8,'A minor name change is officially acknowledged.',status='CONFIRMED',confidence='HIGH',limitations='The FAQ misdates Tweek Vs. Craig elsewhere; its explicit Swanson/Valmer statement is attributed to that FAQ.')
fact('D099','Butters’ dad was called Chris','Name changes','Butters’ father is identified as Stephen Stotch in the 2014 studio FAQ, which notes that earlier dialogue called him Chris.',['EBUTTERS5'],'The rights-holder FAQ identifies both names and an earlier episode.',['PARENTS'],'Butters’ family scenes; original Chris → Stephen card',8,'A familiar parent underwent a quiet naming change.',status='CONFIRMED',confidence='HIGH',limitations='Confirms what the studio FAQ reports; no claim that all dubbed versions use the same names.')
fact('D100','Kyle’s mother was once called Carol','Name changes','The Starvin’ Marvin guide notes that Cartman’s mother calls Kyle’s mother Carol; the character is subsequently known as Sheila.',['ESTAR'],'The official episode guide points out the early naming difference.',['MOMSNAME'],'Mothers’ conversation, then an original Carol → Sheila caption',8,'A throwaway line documents early character development.')
fact('D101','Mr. Kitty’s inconsistent sex is not fully explained','Continuity quirks','The studio acknowledges that Cartman’s cat appears female in Cat Orgy and male in Major Boobage, offering a guess rather than a definitive in-universe explanation.',['ECATORGY','EMAJOR'],'The 2014 studio FAQ explicitly compares the portrayals and labels its proposed explanation speculative.',['KITTY','CLIPCAT'],'1999 Kitty in heat; 2008 Major Boobage references',8,'The show’s cat is a continuity problem with an honest caveat.',limitations='The FAQ gives a biological guess rather than a definitive in-universe explanation; do not present that guess as established fact.')
fact('D102','Craig’s guinea pig has a name','Character secrets','The Tweek Vs. Craig guide identifies Craig’s pet guinea pig as Stripe, years before the game later shows a guinea pig with that name.',['ETWEEK','FRACT'],'The episode guide names the pet; the game guide notes a Stripe appearance and cautions it may not be the same animal.',['TWEEK','GAMES2'],'Craig’s family scene and a game capture of Stripe',8,'A small character detail returns across media.',limitations='Do not assume the 1999 and 2017 animals are the same individual; game continuity is distinct.')
fact('D103','Mr. Adler’s memories use live-action footage','Production secrets','The Tweek Vs. Craig guide says former writer Pam Brady performed in the live-action flashbacks as Adler’s fiancée.',['ETWEEK'],'The official behind-the-scenes section describes filming Brady for the flashbacks.',['TWEEK'],'Mr. Adler’s recurring fiancée flashbacks',8,'The cartoon briefly incorporates footage of an actual performer.',footage='EPTWEEK',limitations='Published behind-the-scenes claim; no independent footage playback or permission to reproduce Brady’s likeness.')
fact('D104','The giant guinea pigs are real animals','Production secrets','The Pandemic 2 guide describes the giant creatures as live-action guinea pigs wearing costumes, composited into the story.',['EPAN2'],'The studio episode synopsis explicitly describes the live-action animals.',['PAND2'],'Randy films the guinea-pig attack in the town',9,'An animated monster disaster uses real costumed guinea pigs.')
fact('D105','Kenny revisits the ride that killed him','Continuity quirks','In Best Friends Forever, Kenny rides the Mine Shaft while playing his PSP; the same ride killed him in Cartmanland.',['ELAND','EBFF'],'The two official guides name the rollercoaster death and the later revisit.',['CARTMANLAND','BESTFRIENDS'],'Cartmanland rollercoaster death; later PSP montage',9,'A quiet background callback puts Kenny back on a fatal ride.')
fact('D106','A Kenny episode won the show’s first Emmy','Production secrets','The studio guide says Best Friends Forever won the series’ first Emmy for Outstanding Animated Program.',['EBFF'],'The episode guide states the win and describes the PSP storyline.',['BESTFRIENDS','KENNYPROFILE'],'Kenny with PSP; independently designed award timeline',8,'An episode centered on Kenny made production history.',limitations='The rights-holder reports the award; avoid implying the trophy or ceremony footage is cleared.')
fact('D107','The movie’s Kenny appears without his hood','Film details','The feature film includes an unhooded Kenny appearance; do not automatically equate the film’s timeline with a TV episode.',['MOVIE'],'The film guide and character-reference page identify Kenny and the feature setting; the exact frame requires checking.',['FILM','MOVIEHISTORY'],'Film’s concluding goodbye / unhooded Kenny',8,'A rare clear look at a normally obscured character.',status='UNVERIFIED',confidence='LOW',footage='FILMUK',limitations='Fan character reference and unplayed film; exact scene and edition need direct verification before use.')
fact('D108','The pilot gets a fake re-release','Production secrets','Free Hat’s official clip index lists a satirical re-release of South Park’s first episode within the later episode.',['EFREE','E101'],'The official Free Hat guide describes a fake re-release commercial; the clip listing names the scene.',['FREEHATGUIDE','FREEHATCLIP','PILOT'],'Free Hat fictional re-release segment',8,'The show satirizes revisionism by revising its own pilot.',limitations='The linked clip index provides a scene description; video and exact modifications not independently played.')
fact('D109','Visitors abduct the New Kid in Stick of Truth','Game details','The Stick of Truth game’s New Kid is abducted by Visitors and escapes their ship.',['STICK','E101'],'The official game guide describes the abduction and the parallel with the pilot.',['GAMES1','PILOT'],'Game: New Kid wakes on the Visitor ship',8,'An interactive echo of Cartman’s first episode.',limitations='Game guide only; obtain lawful game access and check game capture rights and regional edits.')
fact('D110','Towelie hides in game loading screens','Game details','The official Stick of Truth guide lists Towelie among characters appearing as loading-screen Easter eggs.',['STICK','ETOW'],'The guide’s separate Easter Eggs section identifies loading-screen-only cameos.',['GAMES1'],'Game loading screens; seek the Towelie cameo',8,'A TV character becomes a game-only background treat.',limitations='Guide listing, not independently captured gameplay; loading appearance may vary by version.')
fact('D111','The destroyed mall links the two Ubisoft games','Game details','In Stick of Truth a Visitor ship crashes into South Park Mall; the Fractured but Whole guide describes the mall still being rebuilt.',['STICK','FRACT'],'Both game guides describe the crash and construction as a continuity nod.',['GAMES1','GAMES2'],'Stick of Truth ship crash; sequel’s under-construction mall',9,'A background building remembers the previous game.',limitations='Game continuity, not proof that the television timeline has the same mall destruction.')
fact('D112','A TV episode acts as a game prologue','Game details','The game guide describes Franchise Prequel as a television tie-in and prologue for The Fractured but Whole.',['EFRAN','FRACT'],'The TV and game guides identify the tie-in and prequel.',['FRANCHISE','GAMES2'],'Franchise Prequel superhero meeting; game opening',8,'An episode bridges directly into a game.',limitations='The official guide calls it a tie-in; do not assume the whole game is television canon.')
fact('D113','Terrance’s alleged game death and later TV appearances','Continuity quirks','The official game guide suggests Terrance Mephesto died in the Mecha-Streisand incident yet appeared in later TV backgrounds; a fan archive attributes the death account to game dialogue.',['FRACT','EMECH','ESCOTT'],'The official guide flags the continuity issue; the fan character archive describes the game dialogue and lists Scott Tenorman Must Die as a possible later appearance.',['GAMES2','TERRANCEFAN'],'Game: Mephesto’s lab dialogue; then check the alleged later TV background in Scott Tenorman Must Die',8,'Cross-media continuity may contradict a later appearance.',status='UNVERIFIED',confidence='LOW',limitations='Neither the game dialogue nor the specific later TV frame was played. Do not infer a resurrection or a single shared canon; the official guide passage does not identify a specific later episode.')
fact('D114','Snow Day changes the games’ presentation','Game details','The 2024 South Park: Snow Day! launch notice describes a 3D co-operative game.',['SNOW'],'The rights-holder launch announcement describes the game and its co-op format.',['SNOW'],'Official game trailer or lawfully recorded gameplay; capture permissions to review',7,'The franchise changes visual style across games.',status='CONFIRMED',confidence='HIGH',limitations='Confirms the launch announcement’s product description, not an exhaustive “first ever” claim.')
fact('D115','Adult Kenny became a physicist in one future','Specials','In the first Post Covid future, adult Kenny is a famous physicist whose death brings the old friends together.',['POST'],'The rights-holder event guide describes Kenny’s career, death and reunion.',['POST','POSTPRESS'],'Adult friends discuss Kenny at the wake',8,'A rare adult future reframes a familiar recurring death.',limitations='This is one future in a streaming event, not an assertion about present-day Kenny.')
fact('D116','Cartman’s two Post Covid futures','Specials','The original Post Covid future depicts Cartman with a wife and children; the revised future gives him a very different outcome.',['POST','RETURN'],'Both studio event guides describe his family and the changed ending.',['POST','RETURN'],'Original family introduction; revised-future closing montage',8,'The same time-travel fix helps some characters but costs Cartman.',limitations='Avoid reducing Jewish identity to a gag; identify both as fictional alternate outcomes.')
fact('D117','The 300th episode has a 300,000-dollar gag','Continuity quirks','Shots!!! celebrates a $300,000 Tegridy Farms milestone in the episode associated with the show’s 300th installment.',['ESHOTS'],'The episode guide’s plot and production sections describe the milestone.',['SHOTS'],'Randy’s Tegridy milestone advertisement / parade',8,'A round production number is mirrored inside the story.',limitations='Episode counts can differ when specials or excluded episodes are included; the in-story sum is the key detail.')
fact('D118','Randy’s Lorde reveal spans episodes','Continuity quirks','After Randy performs as Lorde in Gluten Free Ebola, The Cissy reveals that the show’s Lorde is Randy.',['EGLUTEN','ECISSY'],'The official episode synopsis and scene page explain the setup and reveal.',['CISSY','CLIPLO'],'Children’s party performance; Randy’s confession to Stan',8,'An apparent impersonation becomes the following episode’s reveal.',footage='CLIPLO',limitations='This refers to the show’s fictional character, not a claim about the real singer.')
fact('D119','The Gamesphere nods to the GameCube','Visual callbacks','The Towelie production guide identifies the Okama Gamesphere as a reference to Nintendo’s GameCube.',['ETOW'],'The studio guide labels the fictional game console and its inspiration.',['TOWELIE'],'Boys’ Gamesphere scene; original shapes-only comparison',8,'A familiar fictional console has a real-world design inspiration.',footage='EPTOWELIE')
fact('D120','Kenny’s ghost in the 2026 finale','Continuity quirks','The official City Endings clip page describes Kenny’s spirit appearing to the boys while they play a game.',['ECITY'],'The rights-holder clip description is dated November 25, 2026 and describes the spirit.',['WIKIUK','S29'],'City Endings: boys at Butters’ house; ghost appearance',8,'The recurring Kenny motif continues into the latest season.',footage='CLIPGHOST',limitations='Clip page reported the video unavailable; this is a metadata/description finding, not independent scene viewing.')
fact('D121','The goth intro replaces the usual lyrics','Production secrets','The studio guide says Goth Kids 3 was given a custom intro with changed lyrics.',['EGOTH'],'The guide reproduces a production lyric sheet; the official clip page describes the goth intro.',['GOTH','CLIPSHOW'],'Goth-specific opening sequence',8,'A one-off intro makes the supporting cast the stars.',limitations='Do not claim no other intro ever changed without a complete comparison; song/recording needs separate clearance.')
fact('D122','Chef’s tetherball returns for Butters','Visual callbacks','The Butters’ Bottom Bitch guide identifies the tetherball used on Butters as the one that killed Kenny in Mecha-Streisand.',['EBUTTERSBITCH','EMECH'],'The studio production note shows a still and explicitly identifies the earlier use.',['BUTTERS09'],'Schoolyard tetherball in 2009; earlier tetherball death',8,'A piece of playground equipment has a grim history.',limitations='The identity of the prop is the guide’s claim; the two episode versions have not been compared frame by frame.')
fact('D123','The official guide flags an old Kyle hair mismatch','Continuity quirks','The Hooked on Monkey Fonics guide notes that Kyle appears bald in a pretend-surgery scene, unlike later appearances showing his hair.',['EHOOK'],'The rights-holder guide notes the visual inconsistency and offers possible explanations.',['HOOKED'],'Kyle and Rebecca playing surgery, then a later unhatting',7,'A background character model creates a continuity puzzle.',limitations='The guide’s suggestion that hair was shaved is speculation, not established canon; verify both clips.')
fact('D124','Satan’s earlier film and TV relationship','Film details','The 1999 film and the two-part 2000 story both feature Satan and Saddam; the later guide describes their fraught reunion.',['MOVIE','EHAND','EPROBABLY'],'The film and Do the Handicapped Go to Hell guides identify the connection.',['FILM','HANDGUIDE'],'Film relationship scene; subsequent season-four Satan scenes',7,'A feature-film relationship carries into television continuity.',limitations='Film and TV scenes were not independently played; this describes the fictional relationship, not real history.')
fact('D125','A 2009 pageant image is not proof of today’s stream','Myth checks','MISLEADING: the observed pageant Visitor is documented in a contemporary contest image, but that does not prove the insert appears in today’s streaming editions.',['EDEADCELEB'],'A visible 2009 image and the contest rules establish a historical reference and contemporaneous website exclusion only.',['CONTESTSTILLS','CONTEST09','COWFAQ'],'2009 pageant still reference; original broadcast vs website comparison graphic',9,'Separates a real image from unsupported claims about modern cuts.',status='FALSE OR MISLEADING',confidence='HIGH',limitations='No current or archival episode playback comparison was performed; later versions are unknown.')

# Public distribution catalogs are *locators*, never grants of footage rights.
s('UKPOST1','UK Post Covid viewing directory','https://www.justwatch.com/uk/movie/south-park-post-covid','availability directory','UK provider listing; changes with time and territory; no reproduction permission.')
s('UBISTICK','Stick of Truth official store','https://www.ubisoft.com/en-gb/games/south-park-the-stick-of-truth','game publisher catalog','Official game product page; owning access is not a blanket capture/republication licence.')
s('UBIFRACT','Fractured but Whole official store','https://www.ubisoft.com/en-gb/games/south-park-the-fractured-but-whole','game publisher catalog','Official product listing, regional availability varies; not a licence for TV or third-party music.')
s('SNOWSTEAM','Snow Day! Steam product listing','https://store.steampowered.com/app/1214650/SOUTH_PARK_SNOW_DAY/','licensed game store','Steam product listing for the THQ Nordic game; retrieval encountered an age gate. Account, regional availability and terms vary; purchasing is not permission to republish gameplay.')
s('PARAMOUNT27','Sermon on the Mount licensed episode listing','https://www.paramountplus.com/shows/video/ZHo8g17D4TLelzXxoi3CS1afCu5Kisoc/','licensed streaming catalog','Paramount+ identifies S27E01. Subscription, region and reuse restrictions apply; playback not tested.')
s('CANCELGUIDE','Cancelled episode guide','https://southpark.cc.com/wiki/Cancelled','rights-holder wiki','Production code 0704; U.S. air order S07E01.')
s('AWESOMGUIDE','AWESOM-O episode guide','https://southpark.cc.com/wiki/AWESOM-O','rights-holder wiki','Production code 0802; U.S. air order S08E05.')

# Annotate direct episode/feature/game access. Each is a lawful-access lead;
# availability and release-specific frame details must be checked by the editor.
view_map={
    'ETOW':'P5','ECOW':'EPCOW','ESPOOKY':'EPSPOOKY','E105':'EPELEPHANT',
    'ECHER':'EPCHER','ETWEEK':'EPTWEEK','EFIX':'EPFIX','E201':'EP201',
    'ESCOTT':'EPSCOTT','EGOTH':'EPGOTH','EMYST':'EPMYST','ETWEEKX':'EPTWEEKX',
    'ELAND':'EPLAND','ESERMON':'PARAMOUNT27','MOVIE':'FILMUK','POST':'UKPOST1',
    'RETURN':'UKPOST','STICK':'UBISTICK','FRACT':'UBIFRACT','SNOW':'SNOWSTEAM',
    'EGOOB':'GOOBPLAYER',
}
for entry in episodes.values():
    v=view_map.get(entry['id'],'UKTV')
    entry['legal_access_url']=sources[v]['url']
    entry['legal_access_note']=sources[v]['assessment']
    entry['metadata_source_urls']=list(dict.fromkeys(entry['metadata_source_urls']))
episodes['ECANCEL']['metadata_source_urls'].append(sources['CANCELGUIDE']['url'])
episodes['EAWESOM']['metadata_source_urls'].append(sources['AWESOMGUIDE']['url'])
episodes['EGOOB']['metadata_source_urls'].append(sources['GOOBPLAYER']['url'])

# Add the specific independent fan page, rather than implying the hosted image is a licence.
for a in aliens:
    if a['id']=='A024':
        a['source_urls'].append(sources['EGGSMARG']['url'])
        f=next(f for f in facts if f['id']==a['discovery_id'])
        f['source_ids'].append('EGGSMARG')
        f['source_urls'].append(sources['EGGSMARG']['url'])
    a['confidence']=next(f['confidence'] for f in facts if f['id']==a['discovery_id'])
    a['legal_viewing_url']=episodes[a['media_id']]['legal_access_url']
    official_screenshot_pages={'A001':sources['TOWELIE']['url'],'A002':sources['COWFAQ']['url']}
    a['rights_holder_screenshot_page_url']=official_screenshot_pages.get(a['id'])
    a['rights_holder_screenshot_note']=(
        'Rights-holder page embeds the target reference; the raw image failed retrieval in this session. No reuse permission is implied.' if a['id']=='A001' else
        'Rights-holder page embeds the visually inspected limo still. No episode edition, timecode or reuse permission is implied.' if a['id']=='A002' else
        'No rights-holder target screenshot was identified or verified in this research. The third-party reference, if any, has unverified hosting authority.'
    )
    a['screenshot_access_note']='External reference only; availability, hosting authority and reuse permission are not guaranteed. No screenshot is stored in this repository.' if a['screenshot_reference_url'] else 'No target screenshot identified; null is intentional.'
    if not a['limitations']:
        a['limitations']='No rights-holder episode playback, release identification or exact timecode verified.'

best25=['D001','D002','D003','D004','D059','D060','D063','D064','D065','D067','D070','D071','D072','D074','D075','D079','D083','D085','D086','D088','D089','D090','D104','D105','D111']
segments=[
    ('Alien in a towel',['D001']),('The chauffeur',['D002']),('The movie money',['D003']),
    ('Two alien hunts, two rules',['D058','D059','D060']),('The deliberately bad seam',['D063']),
    ('A scene older than its episode',['D064']),('Fluffy’s return',['D065','D066']),
    ('Gary the evil towel',['D067']),('Craig’s family gesture',['D070']),
    ('Tolkien’s paper trail',['D071']),('Kenny’s inconsistent reset',['D073','D074','D075']),
    ('Cartman’s family tree',['D078','D079','D080']),('The deadline finally won',['D083']),
    ('Satan came back',['D088']),('Tweek versus Craig to Tweek and Craig',['D089','D090'])]
selected={fid:num for num,(_,ids) in enumerate(segments,1) for fid in ids}
assert len(best25)==25 and len(set(best25))==25 and len(segments)==15

for f in facts:
    p=episodes[f['media_ids'][0]]
    f['media_titles']=[episodes[i]['title'] for i in f['media_ids']]
    f['selected_for_episode_001_segment']=selected.get(f['id'])
    f['best_25']=f['id'] in best25
    footage=f['suggested_footage']
    if footage['viewing_url'] in (sources['TV']['url'], sources['GAMES1']['url'],sources['GAMES2']['url'],sources['SNOW']['url']):
        footage['viewing_url']=p['legal_access_url']
        footage['link_scope']='Access / catalog locator only; target shot, playback, edition and reuse permission not verified.'
    footage['timecode_basis']='No source episode, film or game playback inspected; null is intentional.'
    if not f['limitations']:
        f['limitations']='Specific source edition, playback and timecode not independently verified; public references are not a reuse licence.'

from collections import Counter
stats=Counter(f['status'] for f in facts)
alien_stats=Counter(a['verification_status'] for a in aliens)
status_order=['CONFIRMED','STRONGLY SUPPORTED','UNVERIFIED','FALSE OR MISLEADING']
status_definitions={
 'CONFIRMED':'Confirmed at the explicitly stated evidence level: inspected published still plus support, or a primary documentary statement/revision/announcement. Not a claim of episode playback, authenticated edition, or permission to reuse.',
 'STRONGLY SUPPORTED':'Specific source(s) substantially support the narrow claim, but an independent source-frame/edition or additional corroboration is missing. Attribute the source and verify footage.',
 'UNVERIFIED':'A specific lead exists but the target, interpretation, source image, or edition has not been sufficiently verified. Do not present as established in a finished video.',
 'FALSE OR MISLEADING':'The proposition identified as a myth is false, overgeneralized or unsupported by the cited evidence; the correction in the record is what may be used.'}

def dump_json(path,payload):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')

dump_json(D/'discoveries.json',{'schema_version':'1.0','research_as_of':AS_OF,'method':'Documentary research and selected publicly published stills only; no rights-holder episode playback or frame timecodes verified.','status_definitions':status_definitions,'status_counts':{k:stats.get(k,0) for k in status_order},'discoveries':facts})
dump_json(D/'episodes.json',{'schema_version':'1.0','research_as_of':AS_OF,'note':'Title and production code are more stable identifiers than platform episode numbers; null means unresolved or not applicable. Entries include films, specials, and games. Legal access links do not grant reuse rights.','episodes':list(episodes.values())})
dump_json(D/'aliens.json',{'schema_version':'1.0','research_as_of':AS_OF,'note':'Records are candidate sightings, not a complete census. CONFIRMED is still-level, never authenticated streaming-edition playback. Null timecodes and missing screenshot references are intentional.','status_counts':{k:alien_stats.get(k,0) for k in status_order},'aliens':aliens})
dump_json(D/'sources.json',{'schema_version':'1.0','research_as_of':AS_OF,'note':'Source and locator register. research_as_of is a cutoff, not a claim that every URL was fetched on that date. Individual retrieval dates were not logged; consult assessments and recheck. Published pages may be edited, restricted or unavailable; a link is not reuse permission.','sources':list(sources.values())})

R=ROOT/'research'
R.mkdir(exist_ok=True)
def write_doc(name,body): (R/name).write_text(body.rstrip()+'\n',encoding='utf-8')
def mdlink(label,url): return f'[{label}]({url})'
def media(f):
    names=[]
    for key in f['media_ids']:
        x=episodes[key]
        if x['season'] is not None:
            sn=f"S{x['season']:02d}"+(f"E{x['episode_number']:02d}" if x['episode_number'] is not None else ' / E unresolved')
            names.append(f"{x['title']} ({sn}, production {x['production_code'] or 'unknown'})")
        else: names.append(f"{x['title']} ({x['media_type']})")
    return '; '.join(names)
def source_links(f): return '; '.join(mdlink(i,sources[i]['url']) for i in f['source_ids'])
def fact_section(f):
    q=f['suggested_footage']
    return (f"### {f['id']} — {f['title']}\n\n"
            f"**Category:** {f['category']} · **Status:** {f['status']} · **Confidence:** {f['confidence']} · **Interest:** {f['interestingness']['score_out_of_10']}/10 — {f['interestingness']['reason']}\n\n"
            f"**Media:** {media(f)}.\n\n{f['explanation']}\n\n"
            f"**Evidence:** {f['evidence']} **Sources:** {source_links(f)}.\n\n"
            f"**Footage lead:** {q['scene_locator']}; [access locator]({q['viewing_url']}). Source timecode: **unknown**. {q['link_scope']}.\n\n"
            f"**Limit:** {f['limitations']}\n")
byid={f['id']:f for f in facts}

intro=("Research cut-off: **2026-11-28**. The database contains candidates, not a claim that every frame was watched. "
       "No episode, game or film playback, release edition, or episode timecode was verified; selected published stills were inspected. "
       "Confirmed is explicitly scoped to a documentary statement/revision or inspected still, not every visual premise of a finished edit. "
       "Editable rights-holder wikis are useful but imperfect; repeated fan captions may share one origin.\n\n")

counts='\n'.join(f"| {k} | {stats.get(k,0)} | {status_definitions[k]} |" for k in status_order)
index=('# Research index\n\n'+intro+
       f"## Coverage and counts\n\n**{len(facts)}** distinct candidate records: {len(aliens)} Visitor leads and {len(facts)-len(aliens)} other discoveries. "
       f"Media registry: {len(episodes)} entries across television, specials, film and games; {len(sources)} registered source/locator entries. "
       "This is a broad source-led investigation, **not an exhaustive watch of every season**. Counts classify the candidate claims, not unique episodes.\n\n"
       '| Status | Candidates | Interpretation |\n|---|---:|---|\n'+counts+'\n\n'
       f"Visitor subset: {alien_stats['CONFIRMED']} still-level confirmed, {alien_stats['STRONGLY SUPPORTED']} strongly supported, {alien_stats['UNVERIFIED']} unverified. "
       'Four observed published stills do **not** authenticate the currently available episode cuts.\n\n'
       '## How to use the files\n\n'
       '- [All discoveries (JSON)](../data/discoveries.json): explanations, evidence, source URLs, confidence, footage locator and rating for every candidate.\n'
       '- [Episode / media registry](../data/episodes.json): title, season, air-order number, production code, conflicting numbering and legal viewing locator.\n'
       '- [Hidden Visitors](hidden-aliens.md) and [alien JSON](../data/aliens.json): individual scenes, verification limits and external screenshot references.\n'
       '- [Confirmed and supported](confirmed-discoveries.md), [character](character-secrets.md), [continuity / myths](continuity-quirks.md), [production / games](production-secrets.md), [names](name-changes.md): fully documented thematic records.\n'
       '- [Source register](source-register.md) and [structured sources](../data/sources.json): source hierarchy, access conditions and caveats.\n'
       '- [Episode 001 full narration](../production/episode-001-video-outline.md), [research](../production/episode-001-research.md) and [footage list](../production/episode-001-footage-list.md).\n\n'
       '## Best 25 candidates for development\n\n'
       'Rank is editorial potential, not a measure of independent frame authentication. Scores are subjective /10.\n\n'
       '| Rank | ID | Candidate | Status | Score | Why |\n|---:|---|---|---|---:|---|\n')
for n,id in enumerate(best25,1):
    f=byid[id];index+=f"| {n} | {id} | {f['title']} | {f['status']} | {f['interestingness']['score_out_of_10']} | {f['interestingness']['reason']} |\n"
index+='\n## Selected 15 video beats\n\n'
for n,(label,ids) in enumerate(segments,1): index+=f"{n}. **{label}** — {', '.join(ids)}\n"
index+=('\n## Important editorial guardrails\n\n'
        '- No universal alien rule. In 2008 the promotion covered the first seven S12 episodes; in 2009 the contest alien was broadcast-only relative to the site **during that entry period**. Later editions remain unknown.\n'
        '- Kenny’s “52nd” is a 2000 in-story line; the 97 total is a dated 2014 episodes-only count under stated rules. Mysterion’s memory claim has an earlier counterexample.\n'
        '- Jack Tenorman is Cartman’s father in the 2010 retcon and Scott is his half-brother. Farmer Denkins shot Scott’s parents; Cartman orchestrated the plan and served the chili. The 1998 answer is superseded.\n'
        '- Shelley is Stan’s older sister; her death belongs to one Post Covid future and is undone in the revised future. Fluffy is Cartman’s female pig. Craig and Tweek fought in 1999 before their 2015 relationship story.\n'
        '- Film, streaming events and games are separate media, not invented TV episode numbers. Titles and production codes are safer identifiers than platform numbering.\n'
        '- Inability to inspect a frame is not permission to invent its timestamp. Null is intentional; all third-party footage, stills, music, artwork and character designs require a use-specific rights decision.\n\n'
        '## All candidates at a glance\n\n'
        '| ID | Title | Category | Media | Status |\n|---|---|---|---|---|\n')
for f in facts:
    index+=f"| {f['id']} | {f['title']} | {f['category']} | {media(f).replace('|','/')} | {f['status']} |\n"
write_doc('research-index.md',index)

confirmed='# Confirmed and strongly supported discoveries\n\n'+intro
for st in ('CONFIRMED','STRONGLY SUPPORTED'):
    subset=[f for f in facts if f['status']==st]
    confirmed+=f"## {st} — {len(subset)}\n\n"
    for f in subset: confirmed+=fact_section(f)+'\n'
write_doc('confirmed-discoveries.md',confirmed)

# Category files retain full records, including myth corrections and unresolved claims.
groups={
 'character-secrets.md':('Character secrets',{'Character secrets'}),
 'continuity-quirks.md':('Continuity, visual callbacks, film and specials',{'Continuity quirks','Myth checks','Visual callbacks','Film details','Specials'}),
 'production-secrets.md':('Production secrets and games',{'Production secrets','Game details'}),
 'name-changes.md':('Name changes and retcons',{'Name changes'})}
for filename,(title,cats) in groups.items():
    subset=[f for f in facts if f['category'] in cats]
    text=f'# {title}\n\n'+intro+f'{len(subset)} documented candidates. Status and confidence belong to the narrow claim, not to every footage frame.\n\n'
    for f in subset: text+=fact_section(f)+'\n'
    write_doc(filename,text)

hidden=('# Hidden Visitors — sighting database\n\n'+intro+
        f"**{len(aliens)} leads:** {alien_stats['CONFIRMED']} confirmed at published-still level; {alien_stats['STRONGLY SUPPORTED']} strongly supported; {alien_stats['UNVERIFIED']} unverified. "
        'There are no authenticated stream-specific timecodes in this dataset. A screenshot link is a research reference, not proof the hosting is licensed or an authorization to reuse the image. Only A001/A002 have identified rights-holder pages embedding the target images; the A001 raw image failed retrieval. For all other records, a rights-holder target screenshot is not established.\n\n'
        '## Version rules\n\n'
        '- The original series contains individual Visitor gags; there is no verified one-per-every-episode rule.\n'
        '- The **2008 S12 promotion** is a seven-episode contest; do not import the later contest’s broadcast exclusion.\n'
        '- The **2009 S13 contest** used Wednesday broadcast inserts and excluded the contest alien from the website during the entry period. Subsequent streaming/disc versions have not been compared.\n'
        '- “Regular episode / version not checked” is not proof the image is present in every version. A third-party screenshot can be shared across hosts and is not independent footage.\n\n')
for status,heading in (
    ('CONFIRMED','Confirmed at published-still level'),
    ('STRONGLY SUPPORTED','Strongly supported, not frame-verified'),
    ('UNVERIFIED','Possible / unverified sightings'),
):
    subset=[a for a in aliens if a['verification_status']==status]
    hidden+=f"## {heading} — {len(subset)}\n\n"
    for a in subset:
        f=byid[a['discovery_id']]
        screenshot=mdlink('external image/page reference',a['screenshot_reference_url']) if a['screenshot_reference_url'] else 'Not located / null'
        official_shot=mdlink('rights-holder target-image page',a['rights_holder_screenshot_page_url']) if a['rights_holder_screenshot_page_url'] else 'Not identified / null'
        hidden+=(f"### {a['id']} / {a['discovery_id']} — {f['title']}\n\n"
                 f"**Media:** {media(f)}. **Classification:** {a['classification']}. **Status:** {a['verification_status']} / {f['confidence']}. **Difficulty:** {a['difficulty']}.\n\n"
                 f"**Scene:** {a['scene_location']}. **Appearance:** {a['appearance']}\n\n"
                 f"**Approximate episode timestamp:** unknown (`null`); {a['timestamp_basis']}\n\n"
                 f"**Independent verification / evidence:** {a['independent_verification']} **Sources:** {source_links(f)}.\n\n"
                 f"**Screenshot reference:** {screenshot}. {a['screenshot_reference_rights']} {a['screenshot_access_note']}\n\n"
                 f"**Rights-holder screenshot page:** {official_shot}. {a['rights_holder_screenshot_note']}\n\n"
                 f"**Lawful-access locator:** [provider / catalog]({a['legal_viewing_url']}) (playback, edition and permission to reproduce unverified). **Limit:** {a['limitations']}\n\n")
write_doc('hidden-aliens.md',hidden)

register=('# Source register\n\n'+intro+
          '## Source hierarchy and limitations\n\n'
          '1. **Contemporaneous rights-holder announcements, staff statements and published revision histories** establish what was announced, stated or changed at that time.\n'
          '2. **Rights-holder episode/character/game guides** are specific and useful, but editable and occasionally use production order or contain errors; check release footage before locking a visual claim.\n'
          '3. **Independent contemporary reporting** helps corroborate production events; it does not authenticate every scene.\n'
          '4. **Fan archives, screenshots and scripts** are leads. Two posts of the same frame are not independent episode viewings. Provenance, public-hosting authority and copyright clearance were not established.\n'
          '5. **Catalogs and clip pages** locate lawful access, not a right to reproduce. Several pages reported video unavailable; UK/US availability and episode numbering differ.\n\n'
          'Every record below is a link and its assessment, not copied media. 2026-11-28 is the research cutoff, **not** a per-link access date: some links were used as locators without a separately logged fetch. Known retrieval errors or unavailable players are noted where observed; other availability is not guaranteed. Dynamic URLs, regional availability and terms may change. Copyright pages are guidance, not legal advice.\n\n'
          '## Registered sources and access locators\n\n')
for x in sources.values():
    register+=f"### {x['id']} — {x['title']}\n\n- **URL:** {x['url']}\n- **Type:** {x['source_type']}\n- **Assessment:** {x['assessment']}\n\n"
write_doc('source-register.md',register)
print(f'Built {len(facts)} discoveries, {len(aliens)} alien leads, {len(episodes)} media entries and {len(sources)} source entries.')
print('Status:',{k:stats.get(k,0) for k in status_order})
