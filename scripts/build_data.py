"""Source of truth for the curated catalogue -> data/parties.json. Every row comes from the page in `source`."""
import json,os,re
G='https://www.therooftopguide.com/'; D='https://www.designmynight.com/london/'
BN=G+'rooftop-news/rooftop-bar-bangkok-new-years-eve.html'; BP=G+'rooftop-news/party-rooftops-in-bangkok'; NP=G+'new-york/party-rooftops-in-nyc'
DN=G+'dubai/rooftop-new-years-eve-dubai'; TA=G+'rooftop-bars-in-tel-aviv'; LN=G+'los-angeles/rooftop-new-years-eve-los-angeles'
NYE='2026-12-31'; ALL=[0,1,2,3,4,5,6]; o=[]
# days: 0=Sunday ... 6=Saturday
def p(id,city,title,venue,area,url,art,genre,floor=None,date=None,days=None,months=None,until=None,start=None,end=None,price=None,note='',source=None,cover=None):
    kind='event' if date else 'weekly' if days else 'venue'
    o.append(dict(id=id,city=city,title=title,venue=venue,area=area,floor=floor,kind=kind,date=date,days=days,months=months,until=until,start=start,end=end,price=price,genre=genre,note=note,url=url,source=source or url,art=art,cover=cover))
c='tel-aviv'
p('tlv-silvester',c,'SILVESTER ROOFTOP 30+','מגדל התיכון','הארבעה 19','https://airdrop.co.il/silvester-rooftop','fireworks/coral','מיינסטרים',date=NYE,start='23:00',end='04:00',price='מ-₪109',note='מסיבת סילבסטר לקהל בוגר בהפקת Waves, על גג המגדל.')
p('tlv-haiku',c,'Haiku Skybar','Haiku Skybar','בן יהודה 1',TA+'/haiku-skybar','terrace/rose','לאונג׳',floor=18,note='סקיי-בר בהשראה יפנית עם נוף פנורמי וקהל גדול.')
p('tlv-mondo',c,'Mondo 2000','Mondo 2000','שוק לוינסקי',TA+'/mondo-2000','disco/petrol','קלאב',floor=5,note='מסעדה-מועדון וגג עם נוף של 360 מעלות על דרום העיר.')
p('tlv-poli',c,'Poli House Rooftop','Poli House','מרכז העיר','https://www.timeout.com/israel/bars/poli-house-hotel-bar','pool/blue','האוס, סול',note='בר בריכה על הגג, עם דיג׳יים מקומיים.')
p('tlv-paseo',c,'Paseo Rooftop','Paseo','הטיילת 6, ראשון לציון',TA+'/paseo-rooftop','sunset/coral','הופעות, DJ',note='משקאות בשקיעה וערבים עם הופעות ודיג׳יים.')
p('tlv-prince',c,'The Prince','The Prince','תל אביב','https://www.timeout.com/israel/nightlife/best-rooftop-bars-in-tel-aviv-and-jerusalem','leaves/jungle','DJ רזידנט',note='לאונג׳ עם דיג׳יי רזידנט ומרפסת גג מרווחת.')
c='bangkok'
p('bkk-tichuca-nye',c,'Tichuca: 6 Years of Rooftop Parties','Tichuca','T-One, Sukhumvit 40','https://www.timeout.com/bangkok/things-to-do/celebrate-six-years-of-rooftop-parties-on-the-46th-floor-of-t-one','jungle/jungle','טרופיקל האוס',floor=46,date=NYE,start='17:00',end='02:00',price='מ-฿4,500',note='מסיבת יום הולדת שש וספירה לאחור, עם שתייה חופשית לפי הכרטיס.')
p('bkk-abar',c,'Land of Dreams Countdown','ABar Rooftop','Marriott Marquis Queen’s Park','https://megatix.in.th/events/land-of-dreams-countdown-party-2027-abar-rooftop','fireworks/violet','DJ סטים',date=NYE,start='21:00',end='02:00',price='฿8,000',note='שתייה חופשית, מופעי ריקוד וזיקוקים.',source=BN)
p('bkk-pastel-nye',c,'Gatsby Countdown','Pastel Rooftop Bar','Sukhumvit 11','https://pastelbangkok.com','fireworks/gold','DJ ונגנים חיים',floor=22,date=NYE,start='22:00',price='฿3,500',note='כרטיס ספירה לאחור. יש גם חבילות ארוחה מ-17:00.',source=BN)
p('bkk-yao',c,'Runway to Midnight','YAO Rooftop Bar','Marriott The Surawongse',BN,'laser/rose','DJ, סקסופון',date=NYE,start='20:00',end='02:00',price='מ-฿12,000',note='גיל 20 ומעלה. שתייה חופשית וזיקוקים.')
p('bkk-alfresco',c,'NYE at Alfresco 64','Alfresco 64','State Tower, Bang Rak','https://megatix.in.th/events/2026-new-years-eve-at-alfresco64','fireworks/petrol','DJ',floor=64,date=NYE,start='17:00',price='מ-฿13,800++',note='דיג׳יים וזיקוקים מהשורה הראשונה.',source=BN)
p('bkk-sato',c,'Rooftop Countdown','Sato San','Moxy Ratchaprasong',BN,'disco/coral','DJ, ג׳אז',date=NYE,start='19:00',price='מ-฿9,500++',note='דיג׳יים, רקדנים ועמדות אוכל.')
p('bkk-seen',c,'The Celestial Empire','SEEN','Avani+ Riverside',BN,'fireworks/blue','DJ בינלאומי',date=NYE,start='19:00',end='00:30',price='מ-฿22,900++',note='ארוחה, שתייה חופשית וזיקוקים מעל הנהר.')
p('bkk-above',c,'Above Eleven','Above Eleven','Fraser Suites, Sukhumvit','https://aboveeleven.com/bangkok','leaves/petrol','DJ חי',floor=33,days=ALL,note='דיג׳יי בכל ערב, ולפעמים ג׳אז חי.',source=BP)
p('bkk-tulum',c,'Tulum Skybar','Tulum Skybar','Estella Ekkamai','https://tulum.asia','sunset/gold','ביטים, מופעי אש',floor=29,days=ALL,start='17:00',note='דיג׳יים ומופעי אש, עם האפי האוור בין 17:00 ל-19:00.',source=BP)
p('bkk-pastel',c,'Pastel Rooftop Bar','Pastel Rooftop Bar','Aira Hotel, Sukhumvit 11','https://pastelbangkok.com','dj/rose','DJ ונגנים חיים',floor=22,days=ALL,start='17:00',note='נגנים, רקדנים ודיג׳יים. ערבי הנושא מופיעים בלוח שלהם.',source=BP)
p('bkk-tichuca',c,'Tichuca','Tichuca','T-One, Sukhumvit 40','https://www.timeout.com/bangkok/bars/tichuca','jungle/violet','טרופיקל האוס',floor=46,note='עץ הלד המפורסם. בלי הזמנה מראש, והרחבה מתמלאת סביב 22:00.',source=BP)
p('bkk-aether',c,'ÆTHER','ÆTHER','Dusit Central Park, Silom','https://aetherbkk.com','laser/petrol','האוס',floor=44,note='רזידנטים ואורחים. חלק מהערבים בכרטיסים.',source=BP)
p('bkk-sin',c,'SIN Rooftop','SIN Rooftop Bar','Avani+ Riverside','https://sin.seenrooftopbangkok.com','disco/rose','DJ מקומי ובינלאומי',note='ליינאפ שבועי, ערבי נושא ורקדנים על הבר.',source=BP)
p('bkk-baryard',c,'Bar.Yard','Bar.Yard','Kimpton Maa-Lai',BP,'terrace/jungle','אפרו האוס',note='גינת גג עם אפרו האוס ודיג׳יים מוכרים.')
c='new-york'
p('nyc-230-nye',c,'New Year’s Eve 2027 at 230 Fifth','230 Fifth Rooftop','1150 Broadway, Manhattan','https://app.discotech.me/events/38195802-new-years-eve-2027-at-230-fifth-rooftop','fireworks/petrol','DJ',date=NYE,start='20:00',note='ריקודים, כיבוד והרמת כוסית מול האמפייר סטייט.')
p('nyc-empire',c,'NYE at The Empire Rooftop','Empire Hotel Rooftop','Lincoln Center','https://www.empirehotelnyc.com/calendar-of-events/new-years-eve-empire-rooftop','fireworks/gold','מסיבה',date=NYE,start='21:00',end='01:00',note='מסיבת סילבסטר על גג מלון Empire. מספר המקומות מוגבל.')
p('nyc-unlisted',c,'NYE 2027 @ Unlisted Rooftop','Unlisted Rooftop','225 Bowery','https://feverup.com/m/842790','fireworks/rose','מסיבה',date=NYE,start='21:00',end='02:00',note='ספירה לאחור מול קו הרקיע. הכניסה מ-225 Bowery.')
p('nyc-sandbar',c,'Ring in 2027 at Sandbar','Sandbar Rooftop','152 W 26th St','https://www.exploretock.com/sandbarrooftop/event/584886/ring-in-2027-at-sandbar-rooftops-new-years-eve-party-heated-nyc-rooftop','disco/blue','מסיבה',date=NYE,note='גג מחומם, מתחם Flurry Lounge וריקודים תחת הכוכבים.')
p('nyc-soluna',c,'SOLUNA Day Party','230 Fifth Rooftop','1150 Broadway, Manhattan','https://app.discotech.me/events/38277991-soluna-day-party-at-230-fifth-rooftop','sunset/coral','DJ חי',days=[0],start='15:00',end='22:00',note='כל יום ראשון, בכל מזג אוויר.')
p('nyc-afterwork',c,'Afterwork Fridays & Late Night','230 Fifth Rooftop','1150 Broadway, Manhattan','https://app.discotech.me/events/38276054','dj/petrol','DJ',days=[5],note='מתחיל כאפטר-וורק ונמשך ללילה.')
p('nyc-public',c,'The Roof at PUBLIC','PUBLIC Hotel','215 Chrystie St','https://www.publichotels.com/newyork/eat-and-drink/the-roof','laser/violet','DJ מקומי ובינלאומי',days=[4,5,6],note='דיג׳יים מחמישי עד שבת, בלאונג׳ ובמרפסת.',source=NP)
p('nyc-harriet',c,'Thursday Night Shift','Harriet’s Rooftop','60 Furman St, Brooklyn','https://www.1hotels.com/brooklyn-bridge/taste/harriets-rooftop','terrace/coral','DJ מקומי',days=[4],note='ליין חמישי עם דיג׳יים מקומיים מול מנהטן.',source=NP)
p('nyc-soltogether',c,'Sol Together','Harriet’s Rooftop','60 Furman St, Brooklyn','https://www.1hotels.com/brooklyn-bridge/taste/harriets-rooftop','sunset/rose','סדרת קיץ',days=[0],months=[5,6,7,8,9,10],note='סדרת ימי ראשון, ממאי עד אוקטובר.',source=NP)
p('nyc-lyra',c,'Lyra Rooftop Party','Magic Hour','Moxy Times Square','https://moxytimessquare.com/dining/magic-hour-rooftop-bar-lounge/','laser/coral','האוס, טק, אפרו',floor=18,days=[5,6],months=[6,7,8],start='22:00',note='שני אזורי מוזיקה בסופי השבוע של הקיץ.',source=NP)
p('nyc-azure',c,'Azure Day Party','Arlo Rooftop','96 Wythe Ave, Brooklyn','https://artrooftops.com/location/williamsburg/','pool/coral','האוס',days=[0],months=[4,5,6,7,8,9],note='מסיבת יום על הגג, עד השקיעה.',source=NP)
p('nyc-mercer',c,'Mercer Day Party','The Crown','50 Bowery','https://thecrownnyc.com','sunset/violet','האוס',days=[6],months=[6,7,8],note='כל שבת בקיץ, בשתי מרפסות גג.',source=NP)
p('nyc-elsewhere',c,'Elsewhere Rooftop','Elsewhere','Brooklyn','https://dice.fm/venue/elsewhere---rooftop-a2bq','disco/violet','אלקטרוני, אינדי',months=[6,7,8],note='ליינאפ מתחלף כמעט כל ערב בקיץ. כרטיסים ב-DICE.')
p('nyc-somewhere',c,'Somewhere Nowhere','Somewhere Nowhere NYC','112 W 25th St, Chelsea','https://linktr.ee/swnwnyc','leaves/rose','DJ מקומי ובינלאומי',floor=39,note='מועדון ולאונג׳ בקומה 38 וגג פתוח עם בריכה מעליו.',source=NP)
p('nyc-jimmy',c,'JIMMY SoHo','JIMMY','15 Thompson St','https://jimmysoho.com','pool/violet','מיקס רחב',note='דיג׳יים חיים, הכי עמוס בסופי שבוע.',source=NP)
c='london'
def ln(i,t,v,a,u,art,g,**k): p(i,c,t,v,a,D+u,art,g,date=NYE,**k)
p('ldn-mambo',c,'Café Mambo Ibiza NYE Rooftop Party','The Broadcaster','White City','https://ra.co/events/2572913','fireworks/coral','איביזה האוס',date=NYE,note='Café Mambo חוזר ללונדון, על גג מקורה עם נוף למערב העיר.')
ln('ldn-celavi-nye','The Midnight Experience','CÉ LA VI London','Paddington','restaurants/paddington/ce-la-vi/new-years-eve-2027-the-midnight-experience','laser/violet','האוס, פאנק, סול',floor=18,start='22:00',end='03:00',price='מ-£235',note='להקה חיה בקומה 17 ומסיבה בקומה 18.')
ln('ldn-lookout','Light Up 2027','The Lookout','City of London','whats-on/food-drink/new-years-eve-at-the-lookout-2026','fireworks/blue','מאש-אפ, DJ',floor=50,start='21:00',end='01:30',price='מ-£212',note='ספירה לאחור מגובה 50 קומות.')
ln('ldn-bridge-nye','Bottomless New Year’s Eve','London Bridge Rooftop','London Bridge','bars/london-bridge/london-bridge-rooftop/bottomless-new-years-eve-2027-including-drinks-champagne-food-djs-and-views','disco/coral','האוס, גראז׳, אלקטרו',price='מ-£10',note='גג מקורה ומחומם מול השארד. כמה שעות כניסה.')
ln('ldn-leicester','NYE at 1 Leicester Square','1 Leicester Square Rooftop','Leicester Square','bars/leicester-square/1-leicester-square-rooftop/new-years-eve-at-1-leicester-square-rooftop-canaps-countdown-fireworks-with-a-view','fireworks/rose','האוס, פופ, היפ-הופ',start='20:00',end='02:00',price='מ-£399',note='דיג׳יי, רחבה ונוף לזיקוקים של הלונדון איי.')
ln('ldn-jinbo','NYE at Jin Bo Law','Jin Bo Law','City of London','bars/city-of-london/jin-bo-law/new-years-eve-at-jin-bo-law-2026','dj/gold','DJ',start='19:00',end='03:00',price='מ-£132',note='ריקודים על הגג עד שלוש בבוקר.')
ln('ldn-14','NYE at 14 Stories','14 Stories','City of London','restaurants/city-of-london/14-stories/new-years-eve-at-14-stories-2','terrace/petrol','פופ, האוס, פאנק',price='מ-£54',note='כמה סוגי כרטיסים, לפי שעת כניסה.')
ln('ldn-coq','The Final Rooftop Party','Coq d’Argent','No.1 Poultry','bars/city-of-london/coq-dargent/new-years-eve-the-final-rooftop-party','sunset/gold','מסיבה',start='19:00',end='01:00',price='מ-£54',note='הסילבסטר האחרון על הגג הזה, לפני שהמסעדה עוברת מקום ב-2027.')
ln('ldn-flor-nye','NYE at Florattica','Florattica','Aldgate','bars/aldgate/florattica/new-years-eve-2026-at-florattica-rooftop-london','leaves/coral','לטיני, האוס',floor=11,start='19:00',end='02:00',price='מ-£106',note='לילה לטיני עם ריקודים וזיקוקים.')
ln('ldn-knot','Dressed to the Nines','12th Knot','South Bank','bars/south-london/12th-knot/new-years-eve-at-12th-knot','disco/gold','מאש-אפ',start='19:00',end='02:00',price='מ-£100',note='שמפניה, קוקטיילים ומוזיקה חיה.')
p('ldn-flor',c,'Florattica','Florattica','Aldgate',D+'bars/aldgate/florattica','leaves/jungle','לטיני, האוס',floor=11,days=[5,6],note='מוזיקה חיה וסטים של דיג׳יי בכל שישי ושבת.')
p('ldn-madison',c,'Madison','Madison','St Paul’s',D+'bars/st-pauls/madison-restaurant-bar-and-cafe','dj/blue','האוס, פופ',note='גג מול כיפת סנט פול.')
p('ldn-celavi',c,'CÉ LA VI London','CÉ LA VI London','Paddington',D+'restaurants/paddington/ce-la-vi','laser/rose','האוס, פאנק',floor=18,note='שתי קומות של מסעדה, בר ורחבה.')
p('ldn-bridge',c,'London Bridge Rooftop','London Bridge Rooftop','London Bridge',D+'bars/london-bridge/london-bridge-rooftop','terrace/violet','האוס, גראז׳',note='גג מקורה ומחומם מול השארד.')
c='dubai'
p('dxb-penthouse-nye',c,'The Show: New Year’s Eve','The Penthouse','FIVE Palm Jumeirah','https://www.thepenthouse.co/dubai/events/the-show-new-years-eve-at-the-penthouse-31122026','fireworks/violet','DJ בינלאומי',floor=16,date=NYE,start='20:00',price='מ-AED 1,500',note='הדליינר בינלאומי וזיקוקים, עד השעות הקטנות.',source=DN)
p('dxb-monkey-nye',c,'Rooftop Jungle NYE','Monkey Bar','25hours One Central','https://www.monkeybardubai.com/','jungle/jungle','DJ',date=NYE,start='21:00',price='AED 350',note='כניסה עם שני משקאות. מבוגרים בלבד.',source=DN)
p('dxb-mercury-nye',c,'NYE at Mercury','Mercury Rooftop','Four Seasons Jumeirah','https://www.mercurydubai.com/','fireworks/blue','DJ ACE',date=NYE,start='20:00',end='04:00',price='מ-AED 1,000',note='מינימום הזמנה בשולחנות הקוקטייל. DJ ACE מחצות.',source=DN)
p('dxb-aura',c,'NYE at AURA Skypool','AURA Skypool','The Palm Tower','https://auraskypool.com/experience/new-years-eve-2027/','pool/petrol','DJ, סקסופון, כינור',floor=50,date=NYE,start='20:00',end='01:00',price='מ-AED 2,000',note='מסיבה סביב הבריכה בקומה 50, בלי שחייה.',source=DN)
p('dxb-sobe',c,'Vibrant Miami NYE','SoBe','W Dubai, The Palm',DN,'sunset/rose','אפ-טמפו',date=NYE,start='20:00',end='03:00',price='מ-AED 750',note='אפטר פארטי אחרי חצות, בלי הזמנה מראש.')
p('dxb-above',c,'NYE Carnaval','Above Eleven Dubai','Marriott Palm Jumeirah',DN,'leaves/gold','DJ, סקסופון, להקה',date=NYE,start='20:00',end='02:00',price='מ-AED 1,611',note='אפטר פארטי למבוגרים עד 02:00.')
p('dxb-celavi',c,'She’s With Us','CÉ LA VI Dubai','Address Sky View','https://ma.to/event/shes-with-us-ce-la-vi-dubai-18-july-2026','laser/coral','DJ חי',days=[6],start='21:00',end='03:00',note='ליין שבת מול בורג׳ ח׳ליפה.')
p('dxb-skyline',c,'Skyline Saturdays','The Penthouse','FIVE Palm Jumeirah','https://ra.co/events/2544525','dj/violet','מלודיק האוס',floor=16,days=[6],start='22:00',end='04:00',note='ליין השבת של The Penthouse, עם אורחים מתחלפים.')
p('dxb-penthouse',c,'House at The Penthouse','The Penthouse','FIVE Palm Jumeirah','https://www.clubbable.com/Dubai/The-Penthouse?Length=10','laser/petrol','האוס',floor=16,days=[0,1,2,3,4,5],start='22:00',end='04:00',note='האוס על הגג בכל ימות השבוע.')
p('dxb-mercury',c,'Mercury Rooftop','Mercury Rooftop','Four Seasons Jumeirah','https://www.mercurydubai.com/','terrace/blue','DJ, כינור',days=[2,3,4,5,6],start='22:00',end='02:00',note='דיג׳יי בכל ערב משלישי עד שבת. הלוח מתעדכן.',source='https://eatapp.co/mercury-lounge-four-seasons-jumeirah-2')
p('dxb-nisi',c,'Nisi Friday Night Brunch','Paros','דובאי',G+'rooftop-news/party-rooftops-in-dubai','pool/gold','DJ חי',days=[5],note='מזטים ים-תיכוניים ודיג׳יי ליד בריכת הגג.')
p('dxb-monkey',c,'Monkey Business','Monkey Bar','25hours One Central','https://www.monkeybardubai.com/','jungle/coral','מעורב',days=[5],note='ליין שישי.',source='https://dubainight.com/events/2026-02-20/monkey-bar-monkey-business')
c='miami'
p('mia-ladies',c,'Ladies Night','Rosa Sky','115 SW 8th St, Brickell','https://www.exploretock.com/rosasky/','disco/rose','DJ',floor=22,days=[3],until='2026-12-30',start='19:00',end='23:00',note='כל יום רביעי, עד 30 בדצמבר. גיל 21 ומעלה.')
p('mia-rosa',c,'Rosa Sky','Rosa Sky','115 SW 8th St, Brickell','https://www.exploretock.com/rosasky/','laser/rose','DJ',floor=22,note='ערבי נושא וירח מלא על הגג. גיל 21 ומעלה.')
p('mia-astra',c,'Astra Rooftop','Astra','2121 NW 2nd Ave, Wynwood','https://ra.co/events/2376225','sunset/violet','אלקטרוני',note='גג פתוח בווינווד. אירח שבוע שלם ב-Miami Music Week.')
p('mia-mila',c,'MILA Lounge','MILA','Miami Beach','https://www.miamiandbeaches.com/event/miami-music-week-at-mila-lounge/38638','terrace/gold','אלקטרוני',note='לאונג׳ גג שעובר מארוחת ערב לסט של דיג׳יי.')
p('mia-clevel',c,'C-Level at Clevelander','Clevelander','Ocean Drive, South Beach','https://www.miamiandbeaches.com/event/kristina-sky-united-we-groove-miami/38609','pool/coral','פרוגרסיב, טכנו',note='מרפסת גג מעל Ocean Drive, הבית של סדרת United We Groove.')
c='barcelona'; BNYE=G+'barcelona/rooftop-new-years-eve-barcelona'
p('bcn-roof-nye',c,'NYE at The ROOF','The Barcelona EDITION','Ciutat Vella',BNYE,'fireworks/coral','DJ והופעות',floor=10,date=NYE,start='20:30',price='€290',note='ארוחה, הופעות ודיג׳יי על הגג.')
p('bcn-disco',c,'Disco House Rooftop Party','Hotel Negresco Princess','ברצלונה','https://ra.co/events/2399544','disco/coral','האוס, פאנקי סול',floor=7,price='כניסה חינם',note='סדרה שבועית עם דיג׳יי מקומי אחר בכל פעם. היום המדויק מופיע ב-RA.')
p('bcn-bridge',c,'BRIDGE Rooftop Series','Nobu Hotel','Sants','https://feverup.com/m/674462/en','sunset/petrol','DJ סטים',days=[5],note='סדרת שישי בשקיעה. בוחרים תאריך בעמוד הכרטיסים.')
p('bcn-alaire',c,'Terraza Alaire','Condes de Barcelona','Passeig de Gràcia 73','https://www.condesdebarcelona.com','terrace/dawn','הופעות, DJ',floor=8,months=[2,3,4,5,6,7,8,9,10,11,12],note='פתוח כל השנה חוץ מינואר.',source='https://irbarcelona.org/?p=41564')
c='berlin'; WK='https://www.visitberlin.de/en/calendar/nojs/2254949/2026/12'
p('ber-propaganda',c,'PROPAGANDA','Weekend Club','Alexanderstraße 7',WK,'disco/violet','פופ, R&B, האוס',floor=15,date='2026-12-30',start='22:00',note='קלאב ורופטופ, ערב לפני הסילבסטר.')
p('ber-nye',c,'NYE 2026/27: Rooftop over Berlin','Weekend Club','Alexanderstraße 7','https://ra.co/events/2475299','fireworks/petrol','היפ-הופ, לטיני, האוס, טכנו',floor=15,date=NYE,start='21:00',note='שתי רחבות וגג מול מגדל הטלוויזיה.')
p('ber-move',c,'WKND × MOVE ROOF','Weekend Club','Alexanderstraße 7','https://www.visitberlin.de/en/node/2297813','dj/petrol','האוס',floor=15,date='2027-01-22',note='ערב שישי בסדרת הפתיחה של 2027.')
p('ber-weekend',c,'Weekend Club','Weekend Club','Alexanderstraße 7',WK,'laser/blue','האוס, טכנו, היפ-הופ',floor=15,note='רוב האירועים בשישי ובשבת מ-22:00. התוכנית המלאה בקישור.')
p('ber-klunker',c,'Klunkerkranich','Klunkerkranich','Karl-Marx-Straße 66, Neukölln','https://klunkerkranich.org','leaves/coral','אלקטרוני, הופעות',days=[4,5,6,0],months=[3,4,5,6,7,8,9,10,11,12],start='16:00',note='גן תרבות על גג חניון, עם הופעות וערבי מועדון.',source='https://www.visitberlin.de/en/node/2261510')
p('ber-deck5',c,'Deck 5','Deck 5','ברלין',G+'rooftop-news/party-rooftops-in-berlin','sunset/dawn','ביץ׳ בר',months=[5,6,7,8,9],note='בר חוף על הגג, מאי עד ספטמבר.')
c='paris'; PJ='https://parisjetaime.com/article/meilleurs-rooftops-de-paris-a938'
p('par-perchoir',c,'Le Perchoir Ménilmontant','Le Perchoir','Ménilmontant',PJ,'terrace/coral','קוקטיילים ומוזיקה',days=[1,2,3,4,5,6],start='18:00',end='02:00',note='גג של מבנה תעשייה, מהפופולריים בעיר.')
p('par-mama',c,'Open Format at Mama Shelter','Mama Shelter','La Défense','https://www.outgoing.world/activity/eb007e31-4b9d-4c2d-9e4a-7b2cf2d5894a','dj/coral','אופן פורמט',note='סטים של דיג׳יי בבר הגג. כדאי לבדוק את הלוח של המלון.')
p('par-too',c,'TOO TacTac','TOO Hotel','65 Rue Bruneseau, 13e',PJ,'laser/petrol','DJ והופעות',note='בראנצ׳ים וערבי נושא בגובה, ליד הספרייה הלאומית.')
p('par-han',c,'Han Rooftop','Musée Guimet','16e','https://www.parisselectbook.com/en/?p=225665','leaves/rose','DJ סטים',months=[5,6,7,8,9],note='מרפסת קוריאנית מול אייפל. ב-2026 פעלה מאמצע מאי עד 12 בספטמבר.')
c='singapore'; S='https://sg.celavi.com/events/'
p('sin-elevate',c,'ELEVATE','CÉ LA VI Club Lounge','Marina Bay Sands',S+'elevate','laser/violet','DJ בינלאומי',floor=57,days=[6],start='22:00',end='03:00',note='ליין השבת, עם אורחים מהעולם.')
p('sin-groove',c,'Groove Room','CÉ LA VI Club Lounge','Marina Bay Sands',S+'groove-room','disco/gold','היפ-הופ, R&B',floor=57,days=[4],start='22:00',note='ליין חמישי עם הרזידנטים. גיל 18 ומעלה.')
p('sin-liquid',c,'Liquid Brunch','CÉ LA VI Club Lounge','Marina Bay Sands',S+'levi-oi','pool/dawn','ביטים וקוקטיילים',floor=57,days=[0],note='בראנץ׳ ראשון שמתגלגל למסיבה.')
p('sin-skybar',c,'Sky Bar Pres.','CÉ LA VI Sky Bar','Marina Bay Sands',S+'ce-la-vi-sky-bar-jason-t','sunset/blue','דיפ, פרוגרסיב, אפרו',floor=57,note='סדרת אורחים, בדרך כלל בשישי מ-22:00.')
c='istanbul'
p('ist-360',c,'Club 360','360 Istanbul','Mısır Apt, Beyoğlu','https://ra.co/events/2579719','laser/coral','טק האוס, האוס',floor=8,days=[5,6],start='22:00',end='04:00',note='אחרי ארוחת הערב המקום הופך למועדון, עם נוף לבוספורוס.',source='https://mesprestiges.com/en/istanbul/places/360-istanbul')
p('ist-vue',c,'Vue Rooftop','Vue Rooftop','Hyatt Regency Ataköy','https://www.hyattrestaurants.com/en/istanbul/restaurant/vue-rooftop-istanbul/events/dj-performance-at-vue-rooftop','terrace/violet','DJ',note='ערבי דיג׳יי מול ים מרמרה.')
c='los-angeles'
p('lax-harriet-nye',c,'NYE at Harriet’s','Harriet’s Rooftop','Sunset Blvd, West Hollywood',LN,'fireworks/rose','DJ חי',date=NYE,start='21:00',end='02:00',note='בר פתוח לחמש שעות ונוף פנורמי.')
p('lax-lumma',c,'House of Lumma NYE','White Rabbit Sky Lounge','West Hollywood',LN,'disco/petrol','מסיבה',date=NYE,note='במקום שהיה פעם Skybar. השעות והכרטיסים בקישור.')
p('lax-sunset',c,'Sunset Sessions','Golden Hour DTLA','1254 S Figueroa St','https://app.discotech.me/events/37985324-golden-fridays-at-golden-hour','sunset/coral','אנדרגראונד האוס',floor=8,days=[5],start='17:00',end='22:00',note='כל שישי, דיג׳יים עולים של LA.')
p('lax-proper',c,'Proper Sound Sessions','Cara Cara','Downtown LA Proper Hotel','https://www.properhotel.com/?p=73479','terrace/gold','DJ סטים',floor=15,days=[4],start='16:00',end='20:00',note='סטים שבועיים בשקיעה, עם קוקטיילים.')
p('lax-special',c,'Somewhere Special','Somewhere Special','929 S Broadway','https://www.ticketfairy.com/events-in-los-angeles/somewhere-special-los-angeles','pool/violet','פרוגרסיב, האוס',note='הגג של Ace Hotel לשעבר, עם מסיבות יום.')
p('lax-wet',c,'WET Deck','W Hollywood','6250 Hollywood Blvd','https://ra.co/events/2558533','pool/rose','מסיבות נושא',floor=12,note='בריכת גג בקומה 12, עם אירועי עונה.')
# Page whose preview picture belongs to this venue, for rows whose own link has no usable picture.
RB=G+'rooftop-bars-in-'
COVER={'tlv-prince':RB+'tel-aviv/the-prince','bkk-yao':RB+'bangkok/yao-rooftop-bar','bkk-sato':RB+'bangkok/sato-san-rooftop-bar','bkk-seen':RB+'bangkok/seen-restaurant-and-bar','bkk-baryard':RB+'bangkok/bar-yard',
 'dxb-sobe':RB+'dubai/sobe','dxb-nisi':RB+'dubai/paros','bcn-roof-nye':RB+'barcelona/the-roof-at-barcelona-edition','lax-harriet-nye':RB+'los-angeles/harriets-rooftop','lax-lumma':RB+'los-angeles/white-rabbit-sky-lounge',
 'par-perchoir':RB+'paris/le-perchoir-menilmontant','par-too':RB+'paris/too-tactac',
 'nyc-harriet':RB+'new-york/harriets-rooftop','nyc-soltogether':RB+'new-york/harriets-rooftop','nyc-lyra':RB+'new-york/magic-hour-rooftop-bar-and-lounge','nyc-somewhere':RB+'new-york/somewhere-nowhere-nyc','nyc-mercer':RB+'new-york/the-crown-nyc','nyc-sandbar':RB+'new-york/sandbar-rooftop',
 'bkk-tulum':RB+'bangkok/tulum-skybar','dxb-skyline':RB+'dubai/the-penthouse','dxb-penthouse':RB+'dubai/the-penthouse','dxb-monkey':RB+'dubai/monkey-bar-dubai','dxb-monkey-nye':RB+'dubai/monkey-bar-dubai',
 'mia-rosa':RB+'miami/rosa-sky-rooftop','mia-ladies':RB+'miami/rosa-sky-rooftop','mia-astra':RB+'miami/astra','ist-360':RB+'istanbul/360','ber-nye':RB+'berlin/house-of-weekend','ber-move':RB+'berlin/house-of-weekend',
 'bcn-alaire':RB+'barcelona/alaire-rooftop-bar','bcn-disco':RB+'barcelona/la-terrazza-at-hotel-negresco-princess','dxb-mercury':RB+'dubai/mercury-lounge','dxb-mercury-nye':RB+'dubai/mercury-lounge','sin-skybar':RB+'singapore/ce-la-vi-at-marina-bay-sands','sin-liquid':RB+'singapore/ce-la-vi-at-marina-bay-sands','lax-wet':RB+'los-angeles/wet-deck-at-w-hotel'}
SHARED={BN,BP,NP,DN,TA,LN,BNYE,PJ,G+'rooftop-news/party-rooftops-in-dubai',G+'rooftop-news/party-rooftops-in-berlin'}
# Links whose picture is a flyer for one past night, which would mislead here.
FLYER={'mia-clevel'}
for x in o: x['cover']=None if x['id'] in FLYER else x['cover'] or COVER.get(x['id']) or (None if x['url'] in SHARED else x['url'])
# Coordinates (c) OpenStreetMap contributors, ODbL. Third value True = approximate.
GEO={('tel-aviv','מגדל התיכון'):(32.07046,34.78685),('tel-aviv','Haiku Skybar'):(32.07373,34.7665,True),('tel-aviv','Mondo 2000'):(32.05971,34.77257,True),('tel-aviv','Poli House'):(32.06923,34.77036),('tel-aviv','Paseo'):(31.99874,34.73295),('tel-aviv','The Prince'):(32.0673,34.7701),
('bangkok','Tichuca'):(13.72223,100.58053),('bangkok','ABar Rooftop'):(13.73026,100.56571),('bangkok','Pastel Rooftop Bar'):(13.74265,100.55685),('bangkok','YAO Rooftop Bar'):(13.72769,100.52217),('bangkok','Alfresco 64'):(13.72129,100.51687),('bangkok','Sato San'):(13.74145,100.54113,True),('bangkok','SEEN'):(13.70502,100.49137),('bangkok','SIN Rooftop Bar'):(13.70502,100.49137),('bangkok','Above Eleven'):(13.74562,100.5566),('bangkok','Tulum Skybar'):(13.74015,100.58956,True),('bangkok','ÆTHER'):(13.72832,100.53781),('bangkok','Bar.Yard'):(13.73766,100.54352),
('new-york','230 Fifth Rooftop'):(40.74394,-73.98813),('new-york','Empire Hotel Rooftop'):(40.77134,-73.9826),('new-york','Unlisted Rooftop'):(40.72191,-73.99292),('new-york','Sandbar Rooftop'):(40.74563,-73.99375),('new-york','PUBLIC Hotel'):(40.72307,-73.99201),('new-york','Harriet’s Rooftop'):(40.70226,-73.99555),('new-york','Magic Hour'):(40.75223,-73.98926),('new-york','Arlo Rooftop'):(40.72162,-73.95883),('new-york','The Crown'):(40.71595,-73.99674),('new-york','Elsewhere'):(40.70948,-73.92324),('new-york','Somewhere Nowhere NYC'):(40.74431,-73.99274),('new-york','JIMMY'):(40.72244,-74.00482),
('london','The Broadcaster'):(51.50987,-0.22478),('london','CÉ LA VI London'):(51.5164,-0.17489),('london','The Lookout'):(51.51381,-0.08357),('london','London Bridge Rooftop'):(51.50611,-0.08695),('london','1 Leicester Square Rooftop'):(51.51081,-0.13092),('london','Jin Bo Law'):(51.51419,-0.07595),('london','14 Stories'):(51.51226,-0.08082),('london','Coq d’Argent'):(51.51335,-0.09085),('london','Florattica'):(51.51293,-0.07529),('london','12th Knot'):(51.50797,-0.10684),('london','Madison'):(51.51386,-0.09505),
('dubai','The Penthouse'):(25.10411,55.14847),('dubai','Monkey Bar'):(25.21948,55.28398),('dubai','Mercury Rooftop'):(25.20217,55.23969),('dubai','AURA Skypool'):(25.11387,55.13997),('dubai','SoBe'):(25.10747,55.11127),('dubai','Above Eleven Dubai'):(25.1066,55.14565),('dubai','CÉ LA VI Dubai'):(25.20121,55.27027),('dubai','Paros'):(25.08039,55.15418),
('miami','Rosa Sky'):(25.76683,-80.196),('miami','Astra'):(25.79722,-80.19873),('miami','MILA'):(25.79014,-80.13667),('miami','Clevelander'):(25.78065,-80.13104),
('barcelona','The Barcelona EDITION'):(41.38601,2.17784),('barcelona','Hotel Negresco Princess'):(41.39056,2.17262),('barcelona','Nobu Hotel'):(41.37966,2.14253),('barcelona','Condes de Barcelona'):(41.39348,2.16245),
('berlin','Weekend Club'):(52.52308,13.41658),('berlin','Klunkerkranich'):(52.48196,13.43277),('berlin','Deck 5'):(52.54947,13.41603),
('paris','Le Perchoir'):(48.86542,2.38197),('paris','Mama Shelter'):(48.88572,2.24941),('paris','TOO Hotel'):(48.82532,2.38249),('paris','Musée Guimet'):(48.86538,2.29359),
('singapore','CÉ LA VI Club Lounge'):(1.2837,103.86072),('singapore','CÉ LA VI Sky Bar'):(1.2837,103.86072),('istanbul','360 Istanbul'):(41.03269,28.97685),('istanbul','Vue Rooftop'):(40.97499,28.8567),
('los-angeles','Harriet’s Rooftop'):(34.09412,-118.37563),('los-angeles','White Rabbit Sky Lounge'):(34.09438,-118.37437),('los-angeles','Golden Hour DTLA'):(34.04118,-118.2674),('los-angeles','Cara Cara'):(34.03931,-118.25888),('los-angeles','Somewhere Special'):(34.04187,-118.25701),('los-angeles','W Hollywood'):(34.10096,-118.32593)}
for x in o:
    g=GEO[(x['city'],x['venue'])]; x['lat'],x['lon'],x['approx']=g[0],g[1],len(g)>2
assert len({x['id'] for x in o})==len(o)
for x in o: x['checked']='2026-12-24'
json.dump(o,open(os.path.join(os.path.dirname(__file__),'../data/parties.json'),'w'),ensure_ascii=False,indent=1); print(len(o))
