#!/usr/bin/env python3
"""Generator for the Gary's Car Craft demo (RGWebD).
Facts: /workspace/lead-mkti/notes.md (Google Business Profile, garyscarcraftfl.com, Facebook).
Run: python3 process.py (once) && python3 build.py -> writes /workspace/garyscarcraft-site"""
import json, shutil, html, math
from pathlib import Path
from PIL import Image
GEN=Path(__file__).parent; OUT=Path('/workspace/garyscarcraft-site')
REPO='garyscarcraft'; BASE=f'https://rgwebd.github.io/{REPO}/'
NAME="Gary's Car Craft"
PHONE='(904) 375-1456'; TEL='tel:+19043751456'
ADDR1='1212 Blanding Blvd #1'; CITY='Orange Park'; ST='FL'; ZIP='32065'
ADDR=f'{ADDR1}, {CITY}, {ST} {ZIP}'
GMAPS="https://www.google.com/maps/place/Gary's+Car+Craft/@30.1278832,-81.7914624,17z/data=!3m1!4b1!4m6!3m5!1s0x88e5c42fc9bd4883:0xe7b2f8ae5cf27f75"
DIRS='https://www.google.com/maps/dir/?api=1&destination=Gary%27s+Car+Craft+1212+Blanding+Blvd+Orange+Park+FL+32065'
MAPEMBED='https://www.google.com/maps?q=Gary%27s+Car+Craft,+1212+Blanding+Blvd+%231,+Orange+Park,+FL+32065&z=16&output=embed'
APPT='https://garyscarcraftfl.com/appointments/'
OLD='https://garyscarcraftfl.com/'
FB='https://www.facebook.com/GarysCarCraft1/'; YELP='https://www.yelp.com/biz/garys-car-craft-orange-park'
RATING='4.6'; RCOUNT=216
e=html.escape

# ---------------- assets ----------------
OUT.mkdir(parents=True,exist_ok=True)
for p in OUT.iterdir():
    if p.name in ('.git',): continue
    shutil.rmtree(p) if p.is_dir() else p.unlink()
A=OUT/'assets'; shutil.copytree(GEN/'assets'/'img',A/'img'); (A/'brand').mkdir()
for f in ['shield.png','shield-360.webp','shield-120.png','fav-16.png','fav-32.png','fav-512.png']: shutil.copy(GEN/'assets/brand'/f,A/'brand'/f)
shutil.copy(GEN/'assets/brand/favicon.ico',OUT/'favicon.ico'); shutil.copy(GEN/'assets/brand/fav-180.png',OUT/'apple-touch-icon.png')
shutil.copy(GEN/'src/styles.css',A/'styles.css'); shutil.copy(GEN/'src/script.js',A/'script.js')
(OUT/'.nojekyll').write_text('')
G=OUT/'generator'; G.mkdir(); (G/'src').mkdir()
for f in ['build.py','process.py','qa.py','shots.py','README.md']:
    if (GEN/f).exists(): shutil.copy(GEN/f,G/f)
for f in ['styles.css','script.js']: shutil.copy(GEN/'src'/f,G/'src'/f)
# OG image: hero photo + shield
og=Image.open(GEN/'assets/img/g06-1600.webp').convert('RGB').resize((1200,900)).crop((0,120,1200,750))
dk=Image.new('RGB',og.size,(8,10,9)); m=Image.linear_gradient('L').rotate(90).resize(og.size)
og=Image.composite(og,dk,m.point(lambda v:int(30+v*.8)))
sh=Image.open(GEN/'assets/brand/shield.png').convert('RGBA'); sh=sh.resize((round(sh.width*440/sh.height),440),Image.LANCZOS)
og=og.convert('RGBA'); og.alpha_composite(sh,(70,95)); og.convert('RGB').save(A/'og-image.jpg',quality=86)

def dims(n,w=1600): return Image.open(A/'img'/f'{n}-{w}.webp').size
def pic(n,alt=None,cls='',sizes='(max-width:900px) 100vw, 50vw',eager=False,attrs=''):
    alt=PH[n] if alt is None else alt
    w,h=dims(n); w8,_=dims(n,800)
    ld='fetchpriority="high"' if eager else 'loading="lazy"'
    return (f'<img src="assets/img/{n}-1600.webp" srcset="assets/img/{n}-800.webp {w8}w, assets/img/{n}-1600.webp {w}w" sizes="{sizes}" '
            f'width="{w}" height="{h}" alt="{e(alt)}" {ld} decoding="async"{(" class=\""+cls+"\"") if cls else ""} {attrs}>')

PH={ # every photo checked by eye; plates, a neighbour's sign and one background worker blurred in process.py
'g06':"Gary's Car Craft sign with the green G shield over a blue vintage Ford sedan and a MINI Cooper out front",
'g07':'White C7 Corvette Stingray parked outside the shop',
'g09':'Black 1960s Lincoln Continental with its rear-hinged doors open',
'g10':'Mercedes-Benz and Range Rover with hoods up in the service bays',
'g11':"The Gary's Car Craft building at dusk with customer cars lined up out front",
'g12':'Ford pickup up on jack stands while the crew works underneath',
'g14':'Open bay door with a Range Rover inside and a Volvo S60 waiting',
'g15':'Nissan 370Z NISMO up on a two-post lift',
'g16':'Range Rover Sport in the bay with a Mercedes SUV on the lift beside it',
'g19':'Orange Triumph Spitfire in the shop',
'g20':'Blue MINI Cooper S with bonnet stripes inside the shop',
'g21':'Green classic Triumph up on the lift showing its quad exhaust tips',
'g22':'Square-body Chevy C10 pickup with the engine bay opened up',
'g23':"Gray Nissan 370Z parked beside the Gary's Car Craft sign",
'g24':'Engine bay of a red MINI Cooper S opened up for repair',
'g25':'Engine on a stand being torn down, timing parts in a bin below',
'g26':'Honda CR-V on the lift for underbody work',
'g27':'Black Porsche Boxster with the front trunk open in the bay',
'g28':'Yellow MINI Cooper convertible on the lift with the bonnet up',
'g29':'Blue Ford F-150 parked between the lift posts',
'g30':'Bare engine block mounted on an engine stand',
'g32':'Silver Porsche 911 raised high on a lift',
'g33':'Red Ferrari 348 parked at the shop',
'g34':'Classic V8 engine bay with the air cleaner off and new parts laid out',
'g35':'Chromed small-block V8 in a yellow hot rod engine bay',
'g36':'Volkswagen up on the lift with the front end apart',
'g37':"Gary's Car Craft shop building on Blanding Blvd under the oak trees",
'g39':'BMW engine hanging from a shop crane during an engine swap',
'g40':'Replacement engine sitting on a wooden crate, ready to go in',
'g05':'Engine pulled from a Mazda on the lift, parts laid out on the floor',
}

# ---------------- data ----------------
REVIEWS=[ # Google reviews (positive only), first name + last initial, as shown on the listing; some trimmed with …
('Wendy H.','Amazing!!! Best people, best service, I feel like I am home. They take really great care of your vehicle. Super mechanic and owner Gary and Carmen his wife gives top notch customer service.'),
('Heidi M.','My car was having a minor quick fix kind of issue and staff at Gary’s were able to fit me in immediately and get my car fixed quickly. They are amazing and super friendly and I highly recommend!'),
('Paul A.','Gary’s knowledge and professional attitude makes it always positive experience on getting my car serviced. It turns a stressful scenario into knowing it is done and done right.'),
('Thad W.','I’m extremely pleased with Gary’s car craft and his staff. They are true professionals… they kept me informed about my car at all times.'),
('Mon J.','My 1999 Lincoln Town car sat for four years inoperable. I had it towed to Gary’s and in just a few days it was rolling again. The Staff was friendly and professional.'),
('Christopher S.','I had my son’s car towed to Gary because another repair place couldn’t fix it. Gary and his team did an outstanding job of diagnosing…'),
('Raymond B.','Gary and team did a fantastic job on our car… Pricing was completely fair and charged correctly for labor and parts needed.'),
('Tammy A.','I visited Gary’s Car Craft for the first time due to a friend’s referral and the service I received was phenomenal and thorough!'),
('Paul A.','I was more than satisfied with Gary’s Car Craft and Gary himself. His knowledge and professionalism was top line. I got an appointment way faster than I thought was possible.'),
('Arthur H.','Always a great place to get my car fixed. Very courteous and professional.'),
('Scott P.','Great work on my Camaro differential oil leak! Marc was great to work with.'),
]
ROLOG=[ # from the "Recently Serviced Vehicles" log on garyscarcraftfl.com (shop CRM feed), summarized in plain words
('2016 Volkswagen Tiguan','130,044 mi','May 2026',['130k-mile maintenance','Front & rear brakes','Oil lines replaced','Balance shaft chain','Water pump']),
('2017 BMW X3','111,547 mi','Apr 2026',['Oil & filter service']),
('2015 Nissan Altima','108,583 mi','Feb 2026',['Valve cover gasket']),
('2022 Mercedes-Benz E450','','Feb 2026',['Oil service']),
('2013 Ford F-150','165,826 mi','Feb 2026',['Installed customer-supplied front bumper','Oil service']),
('2014 BMW 328i','21,654 mi','Jan 2026',['Diagnostic']),
('2010 Acura RDX','147,728 mi','Jan 2026',['Brake calipers','Steering gear','Shocks & struts','Alignment']),
('2015 BMW 328i','176,896 mi','Dec 2025',['Battery & charging test','New battery, ECU programmed']),
('2017 Mercedes-Benz S63 AMG','71,178 mi','Dec 2025',['Full diagnostic scan','Wiring harness inspection','Heater valve']),
('2005 Chevrolet Corvette','71,149 mi','Dec 2025',['Installed customer-supplied parts']),
('2013 BMW 328i','80,349 mi','Dec 2025',['Valve cover gasket']),
('2017 Honda Accord','139,319 mi','Dec 2025',['Front rotors & pads','Rear brakes','Oil & filter']),
]
SVCS=[ # key, code, title, short, photo, desc, bullets
('engine','01','Check-engine light & diagnostics','diagnostics','g39',"When the check-engine light comes on, it’s hard not to feel annoyed or even worried. Gary’s scans the car, road-tests it when it can be driven, checks the charging and starting systems, then explains what they found and what they recommend before any work starts.",
 ['Computer diagnostic scan','Road test to verify the complaint','Charging & starting system tests','Clear recommendations before repairs']),
('repair','02','Engine repair & replacement','engine work','g40',"From gaskets and timing parts to complete engine swaps, the photos from their bays show engines on stands, on the crane and on the crate, ready to go back in.",
 ['Valve cover & oil leak repairs','Timing chains & water pumps','Engine teardown & replacement','Classic V8s to modern turbo engines']),
('brakes','03','Brakes','brakes','g36',"Rotors, pads, shoes and calipers for daily drivers and performance cars, with the brake system bled and hardware checked as part of the job.",
 ['Pads, rotors & shoes','Calipers','Brake fluid service','Brake hardware cleaned & adjusted']),
('ac','04','Heating & A/C','A/C','g10',"Florida heat is no joke. Gary’s handles A/C repair and heating problems, from weak cold air to a heater valve that won’t do its job.",
 ['A/C diagnosis & repair','Heater valves & heating','Cooling system work','Climate control checks']),
('electrical','05','Auto electrical, batteries & starters','electrical','g24',"Modern cars are rolling computers. Gary’s tests batteries and charging systems, replaces starters and batteries (programming the computer where the car needs it), and traces wiring problems.",
 ['Battery testing & replacement','Starters & charging systems','ECU programming after battery swaps','Wiring harness inspection']),
('suspension','06','Suspension, steering & alignment','suspension','g32',"Clunks, wander and uneven tire wear usually trace back to worn suspension or steering parts. Gary’s replaces shocks, struts and steering gear, then aligns the car.",
 ['Shocks & struts','Steering gear / rack and pinion','Wheel alignment','Clunks, wander & uneven tire wear checked']),
('exhaust','07','Exhaust','exhaust','g21',"If you’re worried about passing emissions, or you already know your exhaust isn’t what it should be, Gary’s handles exhaust work on everything from classic roadsters to modern trucks.",
 ['Exhaust leak repair','Emissions concerns','Pipes, mufflers & tips','Classic & import exhaust']),
('transmission','08','Transmission & drivetrain','drivetrain','g12',"Transmission service, differentials and driveline work. One Google reviewer’s Camaro differential oil leak was fixed here.",
 ['Transmission service','Differential leaks','Driveline & axle work','Truck repair']),
('maint','09','Maintenance & oil changes','maintenance','g15',"Regular, quality maintenance extends the life of your vehicle and gives you peace of mind. Oil changes, fluid services and mileage maintenance for European, Asian and domestic cars.",
 ['Oil & filter changes','Mileage-interval maintenance','Brake fluid changes','Installs customer-supplied parts (per their service log)']),
]
PINS={'engine':(88,57),'ac':(73.5,47),'electrical':(56,40),'brakes':(80,74),'suspension':(26,74),'transmission':(52,72),'exhaust':(8.5,73)}
EURO=['Alfa Romeo','Audi','BMW','Fiat','Jaguar','Land Rover','Mercedes-Benz','MINI','Porsche','Saab','Smart','Volvo','Volkswagen']
ASIA=['Acura','Honda','Hyundai','Infiniti','Isuzu','Kia','Lexus','Mazda','Mitsubishi','Nissan','Subaru','Suzuki','Toyota']
DOM=['American Motors','Buick','Cadillac','Chevrolet','Chrysler','Dodge','Ford','GMC','Hummer','Jeep','Lincoln','Mercury','Oldsmobile','Plymouth','Pontiac','RAM','Saturn']
NMAKES=len(EURO)+len(ASIA)+len(DOM)

# ---------------- icons ----------------
IC={
'phone':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1 1 .4 1.9.7 2.8a2 2 0 0 1-.5 2.1L8 9.9a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.8.7a2 2 0 0 1 1.7 2z"/></svg>',
'cal':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>',
'pin':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><path d="M21 10c0 7-9 13-9 13S3 17 3 10a9 9 0 0 1 18 0z"/><circle cx="12" cy="10" r="3"/></svg>',
'wrench':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M14.7 6.3a1 1 0 0 0 0 1.4l1.6 1.6a1 1 0 0 0 1.4 0l3.8-3.8a6 6 0 0 1-7.9 7.9l-6.9 6.9a2.1 2.1 0 0 1-3-3l6.9-6.9a6 6 0 0 1 7.9-7.9z"/></svg>',
'chat':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z"/></svg>',
'tag':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M20.6 13.4 13.4 20.6a2 2 0 0 1-2.8 0L2 12V2h10l8.6 8.6a2 2 0 0 1 0 2.8z"/><circle cx="7" cy="7" r="1.5"/></svg>',
'globe':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><circle cx="12" cy="12" r="10"/><path d="M2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20"/></svg>',
'wifi':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M5 12.6a10 10 0 0 1 14 0M8.5 16a5 5 0 0 1 7 0M2 8.8a15 15 0 0 1 20 0"/><circle cx="12" cy="20" r="1"/></svg>',
'cup':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M17 8h1a4 4 0 0 1 0 8h-1M3 8h14v9a4 4 0 0 1-4 4H7a4 4 0 0 1-4-4z"/><path d="M6 2v3M10 2v3M14 2v3"/></svg>',
'sofa':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"><path d="M4 11V8a3 3 0 0 1 3-3h10a3 3 0 0 1 3 3v3"/><path d="M2 13a2 2 0 0 1 4 0v2h12v-2a2 2 0 0 1 4 0v5H2z"/><path d="M5 18v2M19 18v2"/></svg>',
'key':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="7.5" cy="15.5" r="4.5"/><path d="m10.7 12.3 9.3-9.3M16 7l3 3M14 9l2 2"/></svg>',
'access':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><circle cx="12" cy="4" r="2"/><path d="M12 7v6h5l2 6M9 10a6 6 0 1 0 6 8"/></svg>',
'card':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="2" y="5" width="20" height="14" rx="2"/><path d="M2 10h20"/></svg>',
'park':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><rect x="3" y="3" width="18" height="18" rx="3"/><path d="M9 17V7h4a3 3 0 0 1 0 6H9"/></svg>',
'search':'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
}
def stars(r): return f'<span class="stars" role="img" aria-label="{r} out of 5 stars"><span style="width:{float(r)/5*100:.0f}%"></span></span>'

# ---------------- schema ----------------
HOURS_LD=[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:30"}]
def biz(full=False):
    b={"@context":"https://schema.org","@type":"AutoRepair","@id":BASE+"#business","name":NAME,"url":BASE,
       "image":[BASE+'assets/og-image.jpg',BASE+'assets/img/g06-1600.webp',BASE+'assets/img/g11-1600.webp'],"logo":BASE+'assets/brand/shield.png',
       "telephone":"+1-904-375-1456","description":"Family-owned independent auto repair shop in Orange Park, Florida, servicing European, Asian and domestic vehicles: diagnostics, engine repair, brakes, A/C, electrical, suspension, exhaust, transmission and maintenance.",
       "address":{"@type":"PostalAddress","streetAddress":ADDR1,"addressLocality":CITY,"addressRegion":ST,"postalCode":ZIP,"addressCountry":"US"},
       "geo":{"@type":"GeoCoordinates","latitude":30.1278832,"longitude":-81.7914624},
       "hasMap":GMAPS,"openingHoursSpecification":HOURS_LD,"areaServed":{"@type":"City","name":"Orange Park, FL"},
       "sameAs":[GMAPS,FB,YELP,OLD],"paymentAccepted":"Credit card, debit card, NFC mobile payments","foundingDate":"2014",
       "aggregateRating":{"@type":"AggregateRating","ratingValue":RATING,"reviewCount":str(RCOUNT),"bestRating":"5"},
       "amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n in ['Free WiFi','Refreshments','Waiting area','Key drop-off','Wheelchair-accessible entrance','On-site parking']],
       "knowsAbout":["European car repair","Asian car repair","Domestic car repair"]+[s[2] for s in SVCS],
       "brand":[{"@type":"Brand","name":m} for m in EURO+ASIA+DOM]}
    if full:
        b["review"]=[{"@type":"Review","author":{"@type":"Person","name":n},"reviewBody":t,"publisher":{"@type":"Organization","name":"Google"}} for n,t in REVIEWS]
        b["hasOfferCatalog"]={"@type":"OfferCatalog","name":"Auto repair services","itemListElement":[{"@type":"Offer","itemOffered":{"@type":"Service","name":s[2]}} for s in SVCS]}
    return b
def crumbs_ld(name,file): return {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":"Home","item":BASE},{"@type":"ListItem","position":2,"name":name,"item":BASE+file}]}
def ld(*objs): return ''.join(f'<script type="application/ld+json">{json.dumps(o,ensure_ascii=False)}</script>' for o in objs)

NAV=[('index.html','Home'),('services.html','Services'),('makes.html','Makes'),('specials.html','Specials'),('gallery.html','Gallery'),('reviews.html','Reviews'),('about.html','About'),('contact.html','Visit')]
FONTS='<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin><link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@100..125,500..900&family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;800&display=swap" rel="stylesheet">'
SHIELD_D='M0.115,0.045 Q0.5,-0.02 0.885,0.045 L0.9,0.11 Q0.95,0.15 1,0.16 Q1.01,0.5 0.86,0.74 Q0.72,0.93 0.5,1 Q0.28,0.93 0.14,0.74 Q-0.01,0.5 0,0.16 Q0.05,0.15 0.1,0.11 Z'
import re as _re
SHIELD_PX=_re.sub(r'(-?[\d.]+),(-?[\d.]+)',lambda m:f'{float(m.group(1))*561:.1f},{float(m.group(2))*673:.1f}',SHIELD_D)
SVGDEFS=f'<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs><clipPath id="shieldClip" clipPathUnits="objectBoundingBox"><path d="{SHIELD_D}"/></clipPath></defs></svg>'

def head(file,title,desc,img='assets/og-image.jpg',extra=''):
    url=BASE+('' if file=='index.html' else file)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><link rel="canonical" href="{url}"><meta name="theme-color" content="#0a0c0b">
<meta property="og:type" content="website"><meta property="og:site_name" content="{e(NAME)}"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{BASE}{img}">
<link rel="icon" href="favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="assets/brand/fav-32.png"><link rel="apple-touch-icon" href="apple-touch-icon.png">
{FONTS}<link rel="stylesheet" href="assets/styles.css">{extra}</head>'''

def header(file):
    links=''.join(f'<a href="{h}"{" aria-current=\"page\"" if h==file else ""}>{t}</a>' for h,t in NAV)
    mlinks=''.join(f'<a class="ml" href="{h}"{" aria-current=\"page\"" if h==file else ""}>{t}</a>' for h,t in NAV)
    return f'''<body><a class="skip" href="#main">Skip to content</a>{SVGDEFS}<div class="prog" aria-hidden="true"></div>
<header class="hdr"><div class="wrap bar"><a class="brand" href="index.html" aria-label="{e(NAME)} home"><img src="assets/brand/shield-120.png" width="100" height="120" alt=""><span><b>Gary’s Car Craft</b><small>Orange Park · FL</small></span></a>
<nav class="nav" aria-label="Main">{links}</nav><div class="ctas"><a class="btn ghost sm" href="{APPT}" rel="noopener">{IC['cal']}Book</a><a class="btn go sm" href="{TEL}">{IC['phone']}{PHONE}</a></div>
<button class="burger" aria-label="Menu" aria-expanded="false" aria-controls="mnav"><i></i><i></i><i></i></button></div></header>
<nav class="mnav" id="mnav" aria-label="Mobile">{mlinks}<div class="ctas"><a class="btn go" href="{TEL}">{IC['phone']}Call {PHONE}</a><a class="btn ghost" href="{APPT}" rel="noopener">{IC['cal']}Request appointment</a></div></nav>'''

def footer():
    pages=''.join(f'<li><a href="{h}">{t}</a></li>' for h,t in NAV)
    return f'''<footer class="ftr"><div class="wrap"><div class="fgrid">
<div><a class="brand" href="index.html"><img src="assets/brand/shield-120.png" width="100" height="120" alt="" loading="lazy"><span><b>Gary’s Car Craft</b><small>European · Asian · Domestic</small></span></a>
<p style="margin-top:18px;max-width:34ch">Family-owned auto repair in Orange Park, Florida. Call ahead and they’ll get you on the schedule.</p><p style="margin-top:14px"><span class="status"><i></i><span>Mon–Fri 8 AM–5:30 PM</span></span></p></div>
<div><h4>Pages</h4><ul>{pages}</ul></div>
<div><h4>Visit</h4><ul><li><a href="{DIRS}" rel="noopener">{ADDR1}<br>{CITY}, {ST} {ZIP}</a></li><li><a href="{TEL}">{PHONE}</a></li><li><a href="{APPT}" rel="noopener">Request an appointment</a></li></ul></div>
<div><h4>Hours</h4><ul><li>Mon–Fri: 8:00 AM – 5:30 PM</li><li>Saturday: Closed</li><li>Sunday: Closed</li></ul><h4 style="margin-top:22px">Find them on</h4><ul><li><a href="{GMAPS}" rel="noopener">Google ({RATING}★, {RCOUNT} reviews)</a></li><li><a href="{FB}" rel="noopener">Facebook</a></li><li><a href="{YELP}" rel="noopener">Yelp</a></li></ul></div>
</div><div class="legal"><span>© 2026 Gary’s Car Craft · {ADDR}</span><span>Design preview by <a href="https://github.com/RGWebD" rel="noopener">RGWebD</a> · real shop photos from their Google listing</span></div></div></footer>
<div class="mbar"><a class="btn go" href="{TEL}">{IC['phone']}Call</a><a class="btn ghost" href="{DIRS}" rel="noopener">{IC['pin']}Directions</a></div>
<div class="demo" role="note">Design preview by RGWebD <button aria-label="Dismiss">×</button></div>
<script src="assets/script.js" defer></script></body></html>'''

def phero(file,crumb,eyebrow,h1,lead,photo=None,word='',ctas=True,extra=''):
    right=f'<div class="pframe" data-r="zoom"><span class="corner" aria-hidden="true"></span>{pic(photo,eager=True)}</div>' if photo else ''
    cta=f'<div class="ctas"><a class="btn go mag" href="{TEL}">{IC["phone"]}Call {PHONE}</a><a class="btn ghost mag" href="{APPT}" rel="noopener">{IC["cal"]}Request appointment</a></div>' if ctas else ''
    return f'''<section class="phero{'' if photo else ' gfx'}"><div class="bgword" aria-hidden="true">{word}</div><div class="wrap pg"><div>
<nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span aria-current="page">{crumb}</span></nav>
<span class="eyebrow">{eyebrow}</span><h1>{h1}</h1><p class="lead" style="margin-bottom:28px">{lead}</p>{cta}{extra}</div>{right}</div></section>'''

def finish(title,lead,photo=None,word='Finish line'):
    bg=f'<div class="bg" data-par>{pic(photo,alt="",sizes="100vw")}</div>' if photo else f'<div class="gw" aria-hidden="true">{word}</div>'
    return f'''<section class="finish{'' if photo else ' gfx'}"><span class="line t" aria-hidden="true"></span>{bg}<div class="wrap" data-r>
<span class="eyebrow">Ready when you are</span><h2>{title}</h2><p class="lead">{lead}</p>
<div class="ctas"><a class="btn go xl mag" href="{TEL}">{IC['phone']}Call {PHONE}</a><a class="btn chromeb xl mag" href="{DIRS}" rel="noopener">{IC['pin']}Get directions</a></div></div><span class="line b" aria-hidden="true"></span></section>'''

def page(file,title,desc,body,lds=(),crumb=None):
    L=[biz(file=='index.html')]+list(lds)
    if crumb: L.append(crumbs_ld(crumb,file))
    (OUT/file).write_text(head(file,title,desc)+ld(*L)+header(file)+'<main id="main">'+body+'</main>'+footer())

def gauge(v,mx,lbl,dec=0,suffix='',chip=''):
    ticks=''
    for k in range(0,25):
        a=math.radians(-120+240*k/24-90); r1=88; r2=78 if k%4==0 else 82
        ticks+=f'<line class="tick{" mj" if k%4==0 else ""}" x1="{110+r1*math.cos(a):.1f}" y1="{110+r1*math.sin(a):.1f}" x2="{110+r2*math.cos(a):.1f}" y2="{110+r2*math.sin(a):.1f}"/>'
    def pt(deg,r=96): a=math.radians(deg-90); return f'{110+r*math.cos(a):.1f} {110+r*math.sin(a):.1f}'
    arc=f'M{pt(-120)} A96 96 0 1 1 {pt(120)}'
    red=f'M{pt(96)} A96 96 0 0 1 {pt(120)}'
    final=f'{v:.{dec}f}'
    return f'''<div class="gauge" data-r data-go="gauge" data-v="{v}" data-max="{mx}" data-dec="{dec}"><svg viewBox="0 0 220 175" aria-hidden="true">
<path class="arc" d="{arc}"/><path class="red" d="{red}"/><path class="val" d="{arc}" pathLength="1" stroke-dasharray="1" stroke-dashoffset="1" style="transition:stroke-dashoffset 2.2s cubic-bezier(.3,1,.4,1)"/>{ticks}
<g class="needle" style="transform:rotate(-120deg)"><path d="M106 112 L110 30 L114 112 Z"/></g><circle class="hub" cx="110" cy="110" r="11"/></svg>
<div class="read"><span class="num">{final}</span>{suffix}</div><div class="lbl">{lbl}</div>{chip}</div>'''

def odo(year,lbl,chip=''):
    cols=''.join(f'<span class="d"><span class="col" data-d="{c}">'+''.join(f'<b>{n}</b>' for n in range(10))+'</span></span>' for c in str(year))
    return f'<div class="gauge" data-r data-go="odo"><div class="odo" aria-hidden="true">{cols}</div><span class="sr">{year}</span><div class="lbl" style="margin-top:14px">{lbl}</div>{chip}</div>'

SITECHIP=f'<a class="chip" href="{OLD}" rel="noopener" title="Stated on garyscarcraftfl.com">From their site</a>'

def ro_ticket(i,r):
    car,mi,dt,items=r
    li=''.join(f'<li>{e(x)}</li>' for x in items)
    return f'<article class="ro" style="--rot:{(-1.2,0.8,-0.5,1.1)[i%4]}deg"><div class="hd"><span>RO · {dt.upper()}</span><b>GCC</b></div><div class="car">{e(car)}</div><div class="mi">{mi or "&nbsp;"}</div><ul>{li}</ul><span class="stamp" aria-hidden="true">DONE</span></article>'

def qcard(n,t,src='Google review'):
    return f'<figure class="q">{stars(5) if False else ""}<blockquote>“{e(t)}”</blockquote><figcaption><cite>{e(n)}<small>{src}</small></cite></figcaption></figure>'

# =============== HOME ===============
slides=[('g06','Out front on Blanding Blvd'),('g32','Porsche 911 up on the lift'),('g35','Chrome small-block, hot rod bay'),('g33','Ferrari 348 at the shop')]
slimg=''.join(pic(n,alt=PH[n],sizes='(max-width:900px) 78vw, 520px',eager=(k==0),attrs=f'data-cap="{e(c)}"') for k,(n,c) in enumerate(slides))
mq_items=['Check-engine diagnostics','Brakes','A/C & heating','Auto electrical','Batteries & starters','Suspension & steering','Alignment','Exhaust','Transmission','Engine repair','Oil changes','Maintenance']
mq=''.join(f'<span><i></i>{x}</span>' for x in mq_items)
home=f'''<div class="intro" role="dialog" aria-label="Intro"><div><div class="rig">{''.join('<div class="pod"><b></b><b></b></div>' for _ in range(5))}</div><div class="cap">Gary’s Car Craft · lights out</div></div><button class="skipi">Skip intro ✕</button></div>
<section class="hero"><div class="flag" aria-hidden="true"><canvas class="flagc"></canvas></div><div class="bgword" data-par aria-hidden="true">CAR CRAFT</div>
<div class="wrap hgrid"><div>
<span class="eyebrow">Independent auto repair · Orange Park, FL</span>
<h1><span class="l"><span>European.</span></span><span class="l"><span>Asian. Domestic.</span></span><span class="l"><span class="chrome">Crafted right.</span></span></h1>
<p class="lead">Gary’s Car Craft is a family-owned repair shop on Blanding Blvd. MINIs, BMWs and Porsches, classic Lincolns, F-150s: they diagnose it, explain it and fix it right the first time.</p>
<div class="ctas"><a class="btn go xl mag" href="{TEL}">{IC['phone']}Call {PHONE}</a><a class="btn ghost xl mag" href="{APPT}" rel="noopener">{IC['cal']}Request appointment</a></div>
<div class="trust"><a class="rt" href="{GMAPS}" rel="noopener" style="text-decoration:none">{RATING} {stars(RATING)} <em>{RCOUNT} Google reviews</em></a><span class="sep"></span><span class="status"><i></i><span>Mon–Fri 8 AM–5:30 PM</span></span></div>
</div>
<div class="shf"><span class="flagband" aria-hidden="true"></span><div class="clip">{slimg}</div>
<svg class="rim" viewBox="0 0 561 673" preserveAspectRatio="none" aria-hidden="true"><path pathLength="1" d="{SHIELD_PX}"/></svg>
<div class="cap" aria-live="polite"></div><img class="gbadge" src="assets/brand/shield-360.webp" width="300" height="360" alt="Gary’s Car Craft green G shield logo"></div>
</div></section>
<div class="mq" aria-label="Services"><div class="tr">{mq}{mq.replace('<span>','<span aria-hidden="true">')}</div></div>

<section class="sec"><div class="wrap"><div class="shead"><div><span class="eyebrow">Why Orange Park drivers come back</span><h2>Done right. <span class="neon">Explained straight.</span></h2></div><p>What their customers keep saying in reviews, and what the shop says it stands for.</p></div>
<div class="why">
<div class="card tilt" data-r><div class="ic">{IC['wrench']}</div><div class="num">01</div><h3>Fixed the first time</h3><p>Gary aims to get cars fixed correctly the first time, using high-quality parts.</p></div>
<div class="card tilt" data-r style="transition-delay:.08s"><div class="ic">{IC['chat']}</div><div class="num">02</div><h3>Kept in the loop</h3><p>“They kept me informed about my car at all times,” one reviewer wrote. You’ll get recommendations before repairs start.</p></div>
<div class="card tilt" data-r style="transition-delay:.16s"><div class="ic">{IC['tag']}</div><div class="num">03</div><h3>Fair pricing</h3><p>“Pricing was completely fair and charged correctly for labor and parts needed,” from a Google review.</p></div>
<div class="card tilt" data-r style="transition-delay:.24s"><div class="ic">{IC['globe']}</div><div class="num">04</div><h3>Euro, Asian &amp; domestic</h3><p>{NMAKES} makes on their list, from Alfa Romeo and Porsche to Lincoln and RAM.</p></div>
</div></div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><div class="shead"><div><span class="eyebrow">By the numbers</span><h2>The gauges <span class="neon">don’t lie.</span></h2></div></div>
<div class="gauges">{gauge(4.6,5,'Google rating',1,'<small>/5</small>')}{gauge(RCOUNT,250,'Google reviews')}{gauge(NMAKES,50,'Makes on their list')}{odo(2014,'Serving Orange Park since',SITECHIP)}</div></div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><div class="shead"><div><span class="eyebrow">Recently on the lift</span><h2>Real repair orders, <span class="neon">real cars.</span></h2></div><p>A sample of jobs from the shop’s own service log. Hover to pause.</p></div></div>
<div class="rolog" tabindex="0" aria-label="Recently serviced vehicles"><div class="tr">{''.join(ro_ticket(i,r) for i,r in enumerate(ROLOG))}<div style="display:contents" aria-hidden="true">{''.join(ro_ticket(i,r) for i,r in enumerate(ROLOG))}</div></div></div>
<div class="wrap"><p class="srcnote">From the “Recently Serviced Vehicles” log published on <a class="lnk" href="{OLD}" rel="noopener">garyscarcraftfl.com</a>, summarized in plain words.</p></div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><div class="shead"><div><span class="eyebrow">{RATING}★ from {RCOUNT} Google reviews</span><h2>Straight from <span class="neon">the driver’s seat.</span></h2></div><a class="btn ghost" href="reviews.html">Read more reviews →</a></div>
<div class="rvband">{qcard(*REVIEWS[0])}{qcard(*REVIEWS[4])}{qcard(*REVIEWS[6])}</div></div></section>

<section class="sec" style="padding-top:0"><div class="wrap"><div class="shead"><div><span class="eyebrow">Take a lap</span><h2>Explore <span class="neon">the shop.</span></h2></div></div>
<div class="teasers">
<a class="tz tilt" href="services.html" data-r>{pic('g10',sizes='(max-width:640px) 100vw, 25vw')}<span class="arr">→</span><div class="tx"><small>Services</small><h3>What they fix</h3><p>Diagnostics to engine swaps, with a tap-the-car service map.</p></div></a>
<a class="tz tilt" href="makes.html" data-r>{pic('g09',sizes='(max-width:640px) 100vw, 25vw')}<span class="arr">→</span><div class="tx"><small>Makes</small><h3>Is my car on the list?</h3><p>Search all {NMAKES} makes in one second.</p></div></a>
<a class="tz tilt" href="specials.html" data-r>{pic('g34',sizes='(max-width:640px) 100vw, 25vw')}<span class="arr">→</span><div class="tx"><small>Specials</small><h3>Up to $50 off</h3><p>Coupons on repairs over $300, $400 and $500.</p></div></a>
<a class="tz tilt" href="gallery.html" data-r>{pic('g19',sizes='(max-width:640px) 100vw, 25vw')}<span class="arr">→</span><div class="tx"><small>Gallery</small><h3>In the bays</h3><p>Porsches, MINIs, hot rods and classics.</p></div></a>
</div></div></section>
{finish('Bring it to the finish line.','Call the shop, tell them what it’s doing, and they’ll get you on the schedule. Mon–Fri, 8 AM to 5:30 PM.','g23')}'''
page('index.html',f"Gary's Car Craft | European, Asian & Domestic Auto Repair in Orange Park, FL",
 f"Family-owned auto repair on Blanding Blvd in Orange Park, FL. Diagnostics, brakes, A/C, electrical, engine and more for European, Asian and domestic cars. {RATING}★ from {RCOUNT} Google reviews. Call {PHONE}.",home)

# =============== SERVICES ===============
svdata={k:{'code':c,'t':t,'d':d,'short':s} for k,c,t,s,ph,d,b in SVCS}
pins=''.join(f'<button class="pin" style="--x:{PINS[k][0]}%;--y:{PINS[k][1]}%" data-sv="{k}" role="tab" aria-selected="false" aria-label="{e(svdata[k]["t"])}">{svdata[k]["code"]}</button>' for k in PINS)
chips=''.join(f'<button data-sv="{k}" role="tab" aria-selected="false">{e(svdata[k]["short"].capitalize())}</button>' for k in svdata)
carsvg='''<svg viewBox="0 0 1000 400" aria-hidden="true">
<line class="road" x1="0" y1="362" x2="1000" y2="362"/>
<path class="body draw" pathLength="1" d="M60,300 C52,262 70,238 128,228 L240,214 C300,168 360,128 452,120 L612,118 C684,121 734,160 792,206 L884,222 C932,232 952,258 948,292 L946,300 L870,300 A70,70 0 0 0 730,300 L330,300 A70,70 0 0 0 190,300 Z"/>
<path class="glass draw" pathLength="1" d="M300,212 C342,170 388,142 456,136 L522,136 L522,212 Z"/>
<path class="glass draw" pathLength="1" d="M540,136 L606,136 C654,139 692,170 736,210 L540,212 Z"/>
<path class="ln draw" pathLength="1" d="M530,214 L530,296 M300,250 L760,250 M880,238 C900,236 922,240 934,250 M62,252 L100,248"/>
<path class="ln draw" pathLength="1" d="M900,236 C918,234 936,240 944,252 L920,254 Z" style="fill:rgba(255,255,255,.5);stroke:#fff"/><path class="ln draw" pathLength="1" d="M58,246 L92,240 L94,262 L60,266 Z" style="fill:rgba(255,60,50,.55);stroke:#ff5a4d"/><path class="ln" d="M600,236 h26 M420,236 h26"/>
<circle class="whl" cx="260" cy="300" r="56"/><circle class="rim" cx="260" cy="300" r="34"/><circle class="rim" cx="260" cy="300" r="8"/>
<circle class="whl" cx="800" cy="300" r="56"/><circle class="rim" cx="800" cy="300" r="34"/><circle class="rim" cx="800" cy="300" r="8"/>
</svg>'''
rows=''
for k,c,t,s,ph,d,b in SVCS:
    li=''.join(f'<li>{e(x)}</li>' for x in b)
    rows+=f'<article class="srow" id="{k}"><div class="ph" data-r>{pic(ph)}<span class="tag">SVC-{c}</span></div><div data-r><div class="k">{c} / {len(SVCS):02d}</div><h2>{e(t)}</h2><p class="mut">{e(d)}</p><ul>{li}</ul></div></article>'
steps=[('Call or request','Call (904) 375-1456 or use their online appointment request. Quote-only requests are fine too.'),('Drop it off','Bring it by during business hours, or use the key drop-off.'),('Diagnosis','They inspect, scan and road-test, then advise you with recommendations.'),('The repair','Fixed correctly the first time with high-quality parts.'),('Back on the road','Pick it up and go. Questions are always welcome.')]
tl='<div class="tl"><span class="bar"></span>'+''.join(f'<div class="step" data-r><div class="dot">{i+1}</div><div><h3>{a}</h3><p>{b}</p></div></div>' for i,(a,b) in enumerate(steps))+'</div>'
amen=[('wifi','Free WiFi','In the waiting area'),('cup','Refreshments','While you wait'),('sofa','Waiting area','Stay while they work'),('key','Key drop-off','Drop off on your schedule'),('access','Wheelchair accessible','Entrance & restroom'),('park','On-site parking','Right out front'),('card','Cards & tap-to-pay','Credit, debit, NFC'),('cal','Appointments','Recommended; call ahead')]
amh=''.join(f'<div class="am" data-r>{IC[i]}<div>{a}<small>{b}</small></div></div>' for i,a,b in amen)
svc=phero('services.html','Services','Services','Every system. <span class="chrome">One shop.</span>',"From the check-engine light to a full engine swap. Here’s what Gary’s Car Craft handles for European, Asian and domestic cars and trucks.",'g14','SERVICE')+f'''
<section class="sec" style="padding-top:20px"><div class="wrap"><div class="shead"><div><span class="eyebrow">Where does it hurt?</span><h2>Tap the car.</h2></div><p>Pick a pin (or a chip) to see what Gary’s does for that part of your vehicle.</p></div>
<div class="carmap" data-r><div class="carbox" role="tablist" aria-label="Service areas">{carsvg}{pins}</div><div><div class="svpanel" aria-live="polite"></div><div class="svchips" role="tablist" aria-label="All services">{chips}</div></div></div>
<script type="application/json" id="svdata">{json.dumps(svdata,ensure_ascii=False)}</script></div></section>
<section class="sec" style="padding-top:0"><div class="wrap">{rows}</div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="shead"><div><span class="eyebrow">How a visit works</span><h2>From call <span class="neon">to keys back.</span></h2></div></div>{tl}</div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="shead"><div><span class="eyebrow">At the shop</span><h2>Wait in comfort.</h2></div><p>Amenities listed on their website and Google profile.</p></div><div class="amen">{amh}</div></div></section>
{finish('Not sure what it needs?','Describe the noise, the light or the smell. They’ll tell you the next step.','g29')}'''
page('services.html',"Auto Repair Services in Orange Park, FL | Gary's Car Craft",
 "Check-engine diagnostics, engine repair, brakes, heating & A/C, electrical, batteries, suspension, alignment, exhaust, transmission and maintenance at Gary's Car Craft, Orange Park FL.",svc,
 [{"@context":"https://schema.org","@type":"ItemList","name":"Services","itemListElement":[{"@type":"ListItem","position":i+1,"item":{"@type":"Service","name":s[2],"description":s[5],"provider":{"@id":BASE+"#business"},"url":BASE+"services.html#"+s[0]}} for i,s in enumerate(SVCS)]}],'Services')

# =============== MAKES ===============
tiles=''.join(f'<div class="mk" data-n="{e(m)}" data-g="{g}"><b>{e(m)}</b><small>{lab}</small></div>' for g,lab,L in [('eu','European',EURO),('as','Asian',ASIA),('do','Domestic',DOM)] for m in L)
spots=[('g27','Porsche'),('g20','MINI'),('g16','Land Rover'),('g07','Chevrolet'),('g26','Honda'),('g36','Volkswagen')]
sph=''.join(f'<figure class="sp" data-r>{pic(n,sizes="(max-width:640px) 100vw, 33vw")}<figcaption>{m}</figcaption></figure>' for n,m in spots)
mk=phero('makes.html','Makes','Makes we service','Is my car <span class="chrome">on the list?</span>',f"Gary’s Car Craft lists {NMAKES} makes it services: {len(EURO)} European, {len(ASIA)} Asian and {len(DOM)} domestic. Type yours below.",'g09','MAKES')+f'''
<section class="sec" style="padding-top:20px"><div class="wrap"><div class="finder" data-r>
<div class="fbar"><label class="fsearch"><span class="sr">Search makes</span>{IC['search']}<input id="mkq" type="search" placeholder="Try “BMW”, “Volvo” or “Chevy”" autocomplete="off"></label>
<div class="ftabs" role="group" aria-label="Filter by region"><button data-g="all" aria-pressed="true">All</button><button data-g="eu" aria-pressed="false">European</button><button data-g="as" aria-pressed="false">Asian</button><button data-g="do" aria-pressed="false">Domestic</button></div><span class="mcount"></span></div>
<div class="verdict" aria-live="polite"></div><div class="mgrid">{tiles}</div>
<p class="srcnote">List as published on <a class="lnk" href="{OLD}" rel="noopener">garyscarcraftfl.com</a> (“Vehicles Serviced”), grouped by region. Don’t see yours? Call and ask.</p></div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="shead"><div><span class="eyebrow">Spotted in the bays</span><h2>Real cars, <span class="neon">real makes.</span></h2></div><p>A few of the makes on the list, photographed at the shop.</p></div><div class="spot">{sph}</div></div></section>
{finish('Your make. Their bays.','Call with your year, make and model and they’ll tell you what they can do.','g28')}'''
page('makes.html',"Makes We Service: European, Asian & Domestic | Gary's Car Craft",
 f"Gary's Car Craft in Orange Park, FL services {NMAKES} makes including BMW, Mercedes-Benz, Porsche, MINI, Volvo, Toyota, Honda, Nissan, Ford, Chevrolet and Lincoln. Search the list.",mk,(),'Makes')

# =============== SPECIALS ===============
cps=''
for amt,minv in [(30,300),(40,400),(50,500)]:
    cps+=f'''<article class="cp" data-r><span class="hole t"></span><span class="hole b"></span><span class="stub" aria-hidden="true"></span><div class="body"><div class="off"><sup>$</sup>{amt}<span>OFF</span></div><h3>Any service or repair</h3><div class="min">over ${minv}</div><p class="fine">Certain restrictions apply. Cannot combine with other offers. See shop for details.</p><span class="exp">EXP 1/28/2027</span></div></article>'''
offers={"@context":"https://schema.org","@type":"OfferCatalog","name":"Gary's Car Craft coupons","itemListElement":[{"@type":"Offer","name":f"${a} off any service or repair over ${m}","description":"Certain restrictions apply. Cannot combine with other offers.","validThrough":"2027-01-28","seller":{"@id":BASE+"#business"}} for a,m in [(30,300),(40,400),(50,500)]]}
spc=phero('specials.html','Specials','Specials','Save up to <span class="chrome">$50.</span>',"Three coupons from Gary’s Car Craft, good on any service or repair over $300, $400 or $500. Mention the coupon when you call.",'g35','SAVE')+f'''
<section class="sec" style="padding-top:20px"><div class="wrap"><div class="coupons">{cps}</div>
<p class="srcnote" style="text-align:center">Coupons as published on <a class="lnk" href="{OLD}specials/" rel="noopener">their website</a>. Expire 1/28/2027. Certain restrictions apply; cannot combine with other offers; see shop for details.</p></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="shead"><div><span class="eyebrow">Coupon calculator</span><h2>Which one <span class="neon">fits?</span></h2></div><p>Enter an estimate you already have and see which coupon it qualifies for.</p></div>
<div class="calc" data-r><div><label for="amt">Your repair estimate</label><div class="amt"><span>$</span><input id="amt" type="number" min="0" max="3000" step="10" value="450" inputmode="numeric"></div><input id="amtr" type="range" min="0" max="1200" step="10" value="450" aria-label="Repair estimate slider"></div>
<div class="out" aria-live="polite"><label>Coupon value</label><div class="big">−$40</div><p class="msg"></p><p style="margin-top:10px;font-size:12px">Example math only. Final pricing and coupon eligibility are set by the shop.</p></div></div></div></section>
{finish('Got an estimate? Put a coupon on it.','Call to book and mention the coupon that fits your repair.',None,'Save $50')}'''
page('specials.html',"Auto Repair Coupons: Up to $50 Off | Gary's Car Craft, Orange Park FL",
 "Save $30, $40 or $50 on any service or repair over $300, $400 or $500 at Gary's Car Craft in Orange Park, FL. Coupons expire 1/28/2027; restrictions apply.",spc,[offers],'Specials')

# =============== GALLERY ===============
GAL=[('ex','g33'),('ex','g07'),('ex','g32'),('ex','g27'),('ex','g15'),('ex','g23'),
     ('cl','g09'),('cl','g19'),('cl','g21'),('cl','g22'),('cl','g34'),('cl','g35'),('cl','g06'),
     ('en','g39'),('en','g40'),('en','g25'),('en','g30'),('en','g05'),('en','g24'),
     ('ba','g10'),('ba','g16'),('ba','g14'),('ba','g26'),('ba','g36'),('ba','g28'),('ba','g20'),('ba','g29'),('ba','g12'),
     ('sh','g11'),('sh','g37')]
order=[0,6,13,19,1,7,28,14,20,2,8,15,21,3,9,29,16,22,4,10,17,23,5,11,18,24,12,25,26,27]
gi=''.join(f'<button class="gi" data-c="{GAL[i][0]}" data-full="assets/img/{GAL[i][1]}-1600.webp">{pic(GAL[i][1],sizes="(max-width:640px) 100vw, 33vw")}<span>{e(PH[GAL[i][1]])}</span></button>' for i in order)
gal=phero('gallery.html','Gallery','Gallery','Straight from <span class="chrome">the bays.</span>',f"{len(GAL)} real photos from the shop: exotics, classics, engine work and everyday drivers. Plates blurred for privacy.",None,'GALLERY',ctas=False)+f'''
<section class="sec" style="padding-top:10px"><div class="wrap"><div class="gfil" role="group" aria-label="Filter photos"><button data-f="all" aria-pressed="true">All ({len(GAL)})</button><button data-f="ex" aria-pressed="false">Exotics &amp; sports</button><button data-f="cl" aria-pressed="false">Classics &amp; hot rods</button><button data-f="en" aria-pressed="false">Engine work</button><button data-f="ba" aria-pressed="false">In the bays</button><button data-f="sh" aria-pressed="false">The shop</button></div>
<div class="ggrid">{gi}</div></div></section>
<div class="tlb" hidden role="dialog" aria-modal="true" aria-label="Photo viewer"><button class="x" aria-label="Close">✕</button><button class="pv" aria-label="Previous">←</button><img alt=""><button class="nx" aria-label="Next">→</button><p></p></div>
{finish('Want your car in the next photo?','Call the shop and get it on the schedule.',None,'Your car')}'''
page('gallery.html',"Photo Gallery | Gary's Car Craft, Orange Park FL",
 "Photos from Gary's Car Craft in Orange Park, FL: Porsches, a Ferrari, MINIs, classic Lincolns and Triumphs, hot rods, engine swaps and everyday repairs.",gal,(),'Gallery')

# =============== REVIEWS ===============
slides=''.join(f'<div class="sl">{qcard(n,t)}</div>' for n,t in REVIEWS)
rv=phero('reviews.html','Reviews','Reviews',f'{RATING} stars. <span class="chrome">{RCOUNT} reviews.</span>',"What Orange Park drivers say about Gary’s Car Craft on Google, quoted word for word (trimmed where you see …).",'g20','REVIEWS')+f'''
<section class="sec" style="padding-top:20px"><div class="wrap">
<div class="rbig" data-r><div class="n">{RATING}</div><div>{stars(RATING)}<p class="mut" style="margin-top:6px">Average from {RCOUNT} reviews on Google</p></div><a class="btn go" href="{GMAPS}" rel="noopener" style="margin-left:auto">See all on Google →</a></div>
<div class="car3" aria-roledescription="carousel" aria-label="Customer reviews"><div class="trk">{slides}</div></div>
<div class="cnav"><button class="cprev" aria-label="Previous reviews">←</button><button class="cnext" aria-label="Next reviews">→</button><div class="cdots" aria-hidden="true"></div></div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="shead"><div><span class="eyebrow">What comes up again and again</span><h2>Common <span class="neon">threads.</span></h2></div></div>
<div class="vals"><div class="card tilt" data-r><h3>Knowledgeable</h3><p>“Gary’s knowledge and professional attitude makes it always positive experience.” Paul A.</p></div><div class="card tilt" data-r><h3>Fast to fit you in</h3><p>“I got an appointment way faster than I thought was possible.” Paul A.</p></div><div class="card tilt" data-r><h3>Fixes the tough ones</h3><p>“Another repair place couldn’t fix it. Gary and his team did an outstanding job of diagnosing.” Christopher S.</p></div></div></div></section>
{finish('Add your car to the story.','Call the shop and see why drivers keep coming back.','g37')}'''
page('reviews.html',f"Reviews: {RATING}★ from {RCOUNT} Google Reviews | Gary's Car Craft",
 f"Read real Google reviews of Gary's Car Craft in Orange Park, FL: {RATING} stars from {RCOUNT} reviews. Knowledgeable, friendly, fair pricing.",rv,(),'Reviews')

# =============== ABOUT ===============
ab=phero('about.html','About','About the shop','Family-owned. <span class="chrome">Car-obsessed.</span>',"A neighborhood repair shop on Blanding Blvd that treats a 1999 Town Car and a Porsche 911 with the same care.",'g11','ABOUT')+f'''
<section class="sec" style="padding-top:30px"><div class="wrap story"><div data-r>
<span class="eyebrow">The story</span><h2 style="margin:14px 0 22px">Built on <span class="neon">know-how.</span></h2>
<p>Gary’s Car Craft is a family-owned auto repair shop in Orange Park, Florida, delivering quality, affordable car care to the community. It’s been serving Orange Park and the surrounding area since 2014. {SITECHIP}</p>
<p>Owner Gary Wilkins has worked in the European and Asian automotive industries for more than 40 years, and works on domestic vehicles too. His goal is simple: get the car fixed correctly the first time, with high-quality parts. {SITECHIP}</p>
<p>Customers notice. “Best people, best service, I feel like I am home,” wrote one. Another had a Lincoln Town Car that sat for four years; a few days at Gary’s and it was rolling again.</p>
<div class="ctas" style="margin-top:26px"><a class="btn go mag" href="{TEL}">{IC['phone']}Call {PHONE}</a><a class="btn ghost mag" href="contact.html">Visit the shop →</a></div></div>
<div class="collage" data-par data-r="zoom"><figure class="c1">{pic('g06',sizes='(max-width:900px) 60vw, 30vw')}<figcaption>The sign out front</figcaption></figure><figure class="c2">{pic('g39',sizes='(max-width:900px) 50vw, 25vw')}<figcaption>Engine swap day</figcaption></figure><figure class="c3">{pic('g22',sizes='(max-width:900px) 50vw, 25vw')}<figcaption>Square-body Chevy</figcaption></figure></div>
</div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="shead"><div><span class="eyebrow">What they stand for</span><h2>Expertise. Service. <span class="neon">Value.</span></h2></div><p>In their words: expertise, customer service, affordability, convenience and quality.</p></div>
<div class="vals"><div class="card tilt" data-r><div class="ic">{IC['wrench']}</div><h3>Latest tools</h3><p>The shop is equipped with up-to-date tools and equipment to properly service modern vehicles.</p></div>
<div class="card tilt" data-r><div class="ic">{IC['chat']}</div><h3>Friendly &amp; informed</h3><p>A friendly, knowledgeable staff that answers questions and keeps you informed through the whole repair.</p></div>
<div class="card tilt" data-r><div class="ic">{IC['tag']}</div><h3>Affordable</h3><p>Reliable, high-quality repairs at fair prices, plus coupons on larger jobs.</p></div></div></div></section>
{finish('Come meet the crew.','Stop by Blanding Blvd Monday through Friday, or call ahead to book.','g16')}'''
page('about.html',"About Gary's Car Craft | Family-Owned Auto Repair in Orange Park, FL",
 "Gary's Car Craft is a family-owned auto repair shop in Orange Park, FL, serving the area since 2014. Owner Gary Wilkins brings decades of European and Asian automotive experience.",ab,(),'About')

# =============== CONTACT ===============
FAQ=[('Do I need an appointment?','Appointments are recommended. Call (904) 375-1456 or use their online appointment request form. You can also request a quote only.'),
('What are your hours?','Monday to Friday, 8:00 AM to 5:30 PM. Closed Saturday and Sunday.'),
('Where are you located?',f'{ADDR}, on Blanding Blvd in Orange Park, with on-site parking.'),
('What kinds of cars do you work on?',f'European, Asian and domestic vehicles: {NMAKES} makes are on their list, including BMW, Mercedes-Benz, Porsche, MINI, Volvo, Toyota, Honda, Nissan, Ford, Chevrolet and Lincoln.'),
('Can I wait while my car is serviced?','Yes. There is a waiting area with free WiFi and refreshments. Key drop-off is also available.'),
('Will you install parts I bought myself?','Their service log shows installs of customer-supplied parts. Call to confirm for your specific part.'),
('How can I pay?','Credit cards, debit cards and NFC mobile payments are accepted.'),
('Is the shop wheelchair accessible?','Yes. Google lists a wheelchair-accessible entrance, parking lot and restroom.')]
faqh=''.join(f'<details data-r><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in FAQ)
rowsH=''.join(f'<tr data-d="{d}"><td>{n}</td><td>{h}</td></tr>' for d,n,h in [(1,'Monday','8:00 AM – 5:30 PM'),(2,'Tuesday','8:00 AM – 5:30 PM'),(3,'Wednesday','8:00 AM – 5:30 PM'),(4,'Thursday','8:00 AM – 5:30 PM'),(5,'Friday','8:00 AM – 5:30 PM'),(6,'Saturday','Closed'),(0,'Sunday','Closed')])
ct=phero('contact.html','Visit','Visit &amp; contact','Pull in. <span class="chrome">We’ve got it.</span>',f"{ADDR}. Open Monday to Friday, 8 AM to 5:30 PM.",'g37','VISIT',extra='<p style="margin-top:22px"><span class="status"><i></i><span>Mon–Fri 8 AM–5:30 PM</span></span></p>')+f'''
<section class="sec" style="padding-top:20px"><div class="wrap visit">
<div class="map" data-r><iframe src="{MAPEMBED}" title="Map to Gary's Car Craft" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div>
<div class="infob" data-r><h3>Call the shop</h3><a class="bigtel" href="{TEL}">{PHONE}</a>
<div class="ctas"><a class="btn go" href="{TEL}">{IC['phone']}Call now</a><a class="btn ghost" href="{DIRS}" rel="noopener">{IC['pin']}Directions</a><a class="btn ghost" href="{APPT}" rel="noopener">{IC['cal']}Request appointment</a></div>
<h3>Address</h3><p>{ADDR1}<br>{CITY}, {ST} {ZIP}</p>
<h3>Hours</h3><table class="hours">{rowsH}</table><p class="mut" style="font-size:13px;margin-top:10px">Holiday hours may vary. Call ahead.</p></div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap"><div class="shead"><div><span class="eyebrow">Good to know</span><h2>Questions, <span class="neon">answered.</span></h2></div></div><div class="faq">{faqh}</div></div></section>
{finish('See you on Blanding Blvd.','Call ahead and they’ll have a spot ready.',None,'Orange Park')}'''
faqld={"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}
page('contact.html',"Visit & Contact | Gary's Car Craft, 1212 Blanding Blvd, Orange Park FL",
 f"Find Gary's Car Craft at {ADDR}. Call {PHONE}. Open Mon–Fri 8 AM–5:30 PM. Map, directions, hours and FAQ.",ct,[faqld],'Visit')

# =============== 404 ===============
nf=head('404.html',"Page not found | Gary's Car Craft","That page took a wrong turn.").replace('href="assets/',f'href="/{REPO}/assets/').replace('href="favicon.ico"',f'href="/{REPO}/favicon.ico"').replace('href="apple-touch-icon.png"',f'href="/{REPO}/apple-touch-icon.png"')
(OUT/'404.html').write_text(nf+f'''<body><main class="nf"><div><img src="/{REPO}/assets/brand/shield-360.webp" width="150" height="180" alt="Gary’s Car Craft shield" style="margin:0 auto 20px;width:150px"><h1 class="chrome">404</h1><p class="lead" style="margin:10px auto 28px">Wrong turn. This page isn’t in the shop.</p><div class="ctas" style="justify-content:center"><a class="btn go" href="/{REPO}/">Back to home</a><a class="btn ghost" href="{TEL}">Call {PHONE}</a></div></div></main></body></html>''')

# =============== sitemap / robots / llms ===============
(OUT/'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if h=="index.html" else h}</loc><lastmod>2026-11-29</lastmod></url>' for h,_ in NAV)+'</urlset>\n')
(OUT/'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}sitemap.xml\n')
svl='\n'.join(f'- {s[2]}: {s[5]}' for s in SVCS)
rol='\n'.join(f'- {c} ({d}): {", ".join(i)}' for c,m,d,i in ROLOG)
(OUT/'llms.txt').write_text(f'''# Gary's Car Craft

> Family-owned independent auto repair shop in Orange Park, Florida, servicing European, Asian and domestic vehicles.

- Address: {ADDR}
- Phone: {PHONE}
- Hours: Monday-Friday 8:00 AM-5:30 PM; closed Saturday and Sunday (holiday hours may vary)
- Google rating: {RATING} out of 5 from {RCOUNT} reviews
- Online appointment request: {APPT}
- In business since 2014 and owner Gary Wilkins (40+ years European & Asian automotive experience): as stated on the shop's website, garyscarcraftfl.com
- Amenities: free WiFi, refreshments, waiting area, key drop-off, wheelchair-accessible entrance and restroom, on-site parking
- Payments: credit, debit, NFC mobile
- Google Maps: {GMAPS}
- Facebook: {FB}

## Services
{svl}

## Makes serviced ({NMAKES})
- European: {", ".join(EURO)}
- Asian: {", ".join(ASIA)}
- Domestic: {", ".join(DOM)}

## Coupons (expire 1/28/2027; restrictions apply; cannot combine)
- $30 off any service or repair over $300
- $40 off any service or repair over $400
- $50 off any service or repair over $500

## Recent work (from the shop's published service log)
{rol}

## Pages
- Home: {BASE}
''' + '\n'.join(f'- {t}: {BASE}{h}' for h,t in NAV[1:]) + '\n\nThis is a design preview built by RGWebD from public information.\n')
print('built',len(list(OUT.glob('*.html'))),'pages')
