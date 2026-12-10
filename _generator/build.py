#!/usr/bin/env python3
"""Isle of Palms Marine fast demo generator (RGWebD). python3 build.py <outdir>"""
import json, os, shutil, sys, html
OUT = sys.argv[1] if len(sys.argv) > 1 else '../site'
HERE = os.path.dirname(os.path.abspath(__file__))
BASE = 'https://rgwebd.github.io/isle-of-palms-fast-demo-1/'
CID = '14728007235972872979'
GBP = f'https://www.google.com/maps?cid={CID}'
MAP = f'https://www.google.com/maps?cid={CID}&output=embed'
DIR = 'https://www.google.com/maps/dir/?api=1&destination=Isle+Of+Palms+Marine+3265+US-17+Green+Cove+Springs+FL+32043'
FB = 'https://www.facebook.com/IsleOfPalmsOfOrangeParkInc'
PHONE, TEL = '(904) 215-0909', 'tel:+19042150909'
EMAIL = 'jason@isleofpalmsmarine.com'
NAME = 'Isle of Palms Marine'
ADDR = '3265 US Highway 17, Green Cove Springs, FL 32043'
e = html.escape

def ic(name):
    P = {
     'phone':'<path d="M6.6 10.8a15.1 15.1 0 0 0 6.6 6.6l2.2-2.2a1 1 0 0 1 1-.25 11.4 11.4 0 0 0 3.6.57 1 1 0 0 1 1 1V20a1 1 0 0 1-1 1A17 17 0 0 1 3 4a1 1 0 0 1 1-1h3.5a1 1 0 0 1 1 1c0 1.25.2 2.45.57 3.57a1 1 0 0 1-.25 1z" fill="currentColor"/>',
     'arrow':'<path d="M5 12h14M13 6l6 6-6 6" stroke="currentColor" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
     'pin':'<path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z" fill="none" stroke="currentColor" stroke-width="2"/><circle cx="12" cy="10" r="2.6" fill="currentColor"/>',
     'mail':'<rect x="3" y="5" width="18" height="14" rx="2" fill="none" stroke="currentColor" stroke-width="2"/><path d="m3 7 9 6 9-6" fill="none" stroke="currentColor" stroke-width="2"/>',
     'prev':'<path d="M15 5l-7 7 7 7" stroke="currentColor" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
     'next':'<path d="M9 5l7 7-7 7" stroke="currentColor" stroke-width="2.4" fill="none" stroke-linecap="round"/>',
     'wrench':'<path d="M14.7 6.3a4 4 0 0 0-5.4 5.1L3.6 17.1a1.8 1.8 0 0 0 2.6 2.6l5.7-5.7a4 4 0 0 0 5.1-5.4l-2.5 2.5-2.3-.4-.4-2.3z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
     'motor':'<path d="M8 3h8a3 3 0 0 1 3 3v5a2 2 0 0 1-2 2h-2l-1 5h-1l-1 3h-2v-8H8a3 3 0 0 1-3-3V6a3 3 0 0 1 3-3z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/><path d="M8 7h8" stroke="currentColor" stroke-width="1.8"/>',
     'drop':'<path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M9.5 14.5a2.5 2.5 0 0 0 2.5 2.5" stroke="currentColor" stroke-width="1.8" fill="none"/>',
     'prop':'<circle cx="12" cy="12" r="2.2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 9.8C10 6 11 3 13 3s2.5 3-1 6.8zM14 13.2c4.2.4 6.3 2.6 5.3 4.3s-4 1-5.9-3.4zM10 13.2c-2.2 3.6-5.2 4.3-6.2 2.6S5.8 12 10 13.2z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
     'sonar':'<rect x="3" y="4" width="18" height="13" rx="2" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M6 13c2-3 3 1 5-2s3 1 4-1 2 0 3-1M9 21h6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
     'hull':'<path d="M2 12h20l-3 6H6z M6 12V8h7l3 4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
     'spark':'<path d="M12 3l1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8zM19 16l.8 2.2L22 19l-2.2.8L19 22l-.8-2.2L16 19l2.2-.8z" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linejoin="round"/>',
     'box':'<path d="M3 7l9-4 9 4v10l-9 4-9-4z M3 7l9 4 9-4M12 11v10" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
     'horn':'<path d="M3 10v4h3l7 4V6L6 10z M16 9a4 4 0 0 1 0 6M18.5 6.5a7.5 7.5 0 0 1 0 11" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/>',
     'gauge':'<path d="M4 16a8 8 0 1 1 16 0" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M12 16l4-5" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/>',
    }
    return f'<svg viewBox="0 0 24 24" aria-hidden="true" class="i-{name}">{P[name]}</svg>'

def logo(light=False):
    t = '#F2EBDD' if light else '#0B1F33'
    s = '#FFC93C' if light else '#E4521A'
    cls = 'lw' if light else 'ld'
    return f'''<svg class="{cls}" viewBox="0 0 300 64" role="img" aria-label="{NAME}"><g transform="translate(4 4)">
<circle cx="28" cy="28" r="27" fill="{'#0C4A5E' if not light else 'rgba(255,255,255,.08)'}"/>
<path d="M4 40c6-3 12 3 18 0s12-3 18 0 10 2 14-1v5c-4 3-8 3-14 1s-12-1-18 1-12 1-18-1z" fill="#2EC4C0"/>
<path d="M29 41c1-9 0-17-3-24" stroke="#F2EBDD" stroke-width="3" fill="none" stroke-linecap="round"/>
<path d="M26 17c-5-5-12-5-16-1 5-1 10 0 16 1zM26 17c2-6 8-9 14-7-5 1-10 3-14 7zM26 17c6-2 12 0 15 5-5-2-10-3-15-5zM26 17c-6 0-11 4-12 9 3-4 7-7 12-9zM26 17c0-5-3-9-8-11 4 3 6 7 8 11z" fill="#3FA36B"/>
<circle cx="45" cy="13" r="4" fill="#FFC93C"/></g>
<text x="66" y="31" font-family="BigSh,Arial Narrow,sans-serif" font-weight="900" font-size="30" letter-spacing=".5" fill="{t}">ISLE OF PALMS</text>
<text x="67" y="52" font-family="Manrope,Arial,sans-serif" font-weight="800" font-size="11.5" letter-spacing="3.2" fill="{s}">MARINE · SERVICE &amp; SALES</text></svg>'''

NAV = [('index.html','Home'),('services.html','Services'),('repower.html','Repower'),('about.html','About'),('gallery.html','Gallery'),('reviews.html','Reviews'),('contact.html','Contact')]

def img(name, alt, w, h, cls='', lazy=True, full=None):
    l = ' loading="lazy" decoding="async"' if lazy else ''
    fd = f' data-full="assets/img/{full or name}"' if full is not None else ''
    c = f' class="{cls}"' if cls else ''
    return f'<img src="assets/img/{name}" alt="{e(alt)}" width="{w}" height="{h}"{l}{fd}{c}>'

SL = {  # portrait real FB photos 443x590
 'f90':('yamaha-f90.webp','New Yamaha outboard on a stand in the Isle of Palms Marine showroom'),
 'sho':('sho-vmax.webp','Yamaha V MAX SHO outboard in the showroom'),
 'y60':('yamaha-60.webp','Yamaha 60 outboard on a stand beside Mercury CSI award banners'),
 'row':('showroom-row.webp','Row of new Yamaha portable outboards in the showroom'),
}

def wo(keys, fields, labels=('Unit','Where','Next'), stamp='Service done right', no='Est. 2001', eager=True):
    imgs = ''.join(f'<img src="assets/img/{SL[k][0]}" alt="{e(SL[k][1])}" width="443" height="590" class="{"on" if i==0 else ""}" {"" if (i==0 and eager) else "loading=\"lazy\""}>' for i,k in enumerate(keys))
    dots = ''.join(f'<i class="{"on" if i==0 else ""}"></i>' for i in range(len(keys)))
    dl = ''.join(f'<dt>{labels[i]}</dt><dd data-f>{e(fields[0][i])}</dd>' for i in range(3))
    ctl = f'<div class="wo-ctl"><button type="button" data-a="prev" aria-label="Previous photo">{ic("prev")}</button><button type="button" data-a="next" aria-label="Next photo">{ic("next")}</button><div class="wo-dots" aria-hidden="true">{dots}</div></div>' if len(keys)>1 else ''
    return f'''<div class="wo" data-slides='{e(json.dumps(fields))}'><span class="wo-clip" aria-hidden="true"></span>
<div class="wo-paper"><div class="wo-top"><span>Service work order</span><span class="hand">{no}</span></div>
<div class="wo-win">{imgs}<span class="stampx" aria-hidden="true">{stamp}</span></div>
<dl class="wo-fields">{dl}</dl>{ctl}</div>
<a class="wo-foot" href="{TEL}"><span>Call the shop</span><b>{PHONE}</b></a></div>'''

def gauge(val=4.7, label='Google rating'):
    a = -120 + (val/5)*240
    ticks = ''.join(f'<line x1="60" y1="14" x2="60" y2="{22 if i%2==0 else 19}" stroke="#F2EBDD" stroke-width="2" transform="rotate({-120+i*24} 60 60)"/>' for i in range(11))
    return f'''<a class="gauge" href="{GBP}" target="_blank" rel="noopener" style="--a:{a}deg" aria-label="{val} stars on Google, open the Google listing">
<svg viewBox="0 0 120 120" aria-hidden="true"><circle cx="60" cy="60" r="56" fill="#072E40" stroke="#FFC93C" stroke-width="4"/>{ticks}
<path d="M 102.4 84.5 A 49 49 0 0 1 95.4 93.9" stroke="#FF6A2B" stroke-width="5" fill="none"/>
<g class="gn"><path d="M60 60 L58 58 L60 20 L62 58Z" fill="#FF6A2B"/></g><circle cx="60" cy="60" r="6" fill="#FFC93C"/>
<text x="60" y="84" text-anchor="middle" font-family="BigSh,sans-serif" font-weight="900" font-size="21" fill="#F2EBDD">{val}</text>
<text x="60" y="97" text-anchor="middle" font-family="Manrope,sans-serif" font-weight="800" font-size="7.5" letter-spacing="1.5" fill="#FFC93C">ON GOOGLE</text></svg></a>'''

def dial(v, label, frac, color='var(--orange)', s='', frm=0):
    a = -120 + frac*240
    ticks = ''.join(f'<line x1="60" y1="12" x2="60" y2="{20 if i%2==0 else 17}" stroke="#0B1F33" stroke-width="2" transform="rotate({-120+i*24} 60 60)"/>' for i in range(11))
    return f'''<div class="dial" style="--c:{color};--a:{a}deg" data-r><svg viewBox="0 0 120 84" aria-hidden="true"><path d="M 15 86 A 52 52 0 1 1 105 86" fill="none" stroke="#eef1f3" stroke-width="10"/>{ticks}<g class="dn"><path d="M60 60 L57.5 58 L60 16 L62.5 58Z" fill="{color}"/></g><circle cx="60" cy="60" r="7" fill="#0B1F33"/></svg>
<span class="num" data-v="{v}" data-s="{s}" data-from="{frm}">{v}{s}</span><small>{label}</small></div>'''

WAVES = '''<div class="waves" aria-hidden="true"><svg viewBox="0 0 2880 110" preserveAspectRatio="none"><path d="M0 60 C 240 20 480 100 720 60 S 1200 20 1440 60 S 1920 100 2160 60 S 2640 20 2880 60 V110 H0Z" fill="#FAF8F3"/></svg><svg viewBox="0 0 2880 110" preserveAspectRatio="none"><path d="M0 50 C 300 90 420 10 720 50 S 1140 90 1440 50 S 2040 10 2160 50 S 2580 90 2880 50 V110 H0Z" fill="#2EC4C0"/></svg></div>'''
def waves(fill='#FAF8F3'):
    return WAVES.replace('#FAF8F3', fill)

HOURS = [('Monday','8:00 AM – 5:00 PM',1),('Tuesday','8:00 AM – 5:00 PM',2),('Wednesday','8:00 AM – 5:00 PM',3),('Thursday','8:00 AM – 5:00 PM',4),('Friday','8:00 AM – 5:00 PM',5),('Saturday','Closed',6),('Sunday','Closed',0)]

REVIEWS = [
 ('Kimberly P.','Staff is very professional, courteous and knowledgeable. These guys are the real deal. We will always use Isle of Palms for both of our boats.','2018'),
 ('David R.','Excellent Certified Mercruiser maintenance. Very thorough to keep your boat running top notch.','2021'),
 ('James T.','Being a novice boat owner I really enjoyed the service and expert professionalism of this boat shop. The gentleman was very helpful each time I visited his store and walk me through some of the processes I needed to repair my boat engine. I will not hesitate ever again to use this location for purchasing Boat and Motor supplies.','2018'),
 ('Daniel T.','I called to find out how much warranty a motor had left that I was buying and you would have thought I was buying it from them, Rep went above and beyond to help me out, very much appreciated to.','2018'),
]

SERVICES = [
 ('maintenance','wrench','Service &amp; maintenance','Routine maintenance on Mercury, MerCruiser, Yamaha and Volvo Penta, done by factory-trained technicians so you get the most from your engine.'),
 ('diagnostics','gauge','Diagnose &amp; repair','Running issues found and fixed with factory diagnostic systems and the specialized tools today’s marine engines need.'),
 ('repower','motor','Repower','Ready for a new motor? New Yamaha and Mercury outboards, sold, rigged and backed by the shop that services them.'),
 ('injectors','drop','Fuel injector cleaning','Cleaning and flow testing that gets your injectors back into spec, so you don’t have to buy new ones.'),
 ('props','prop','The proper prop','Help finding the right propeller for how you run your boat, whether you fish or cruise.'),
 ('electronics','sonar','Electronics &amp; rigging','Installs for Garmin, Humminbird, Lowrance and Fusion electronics, Power-Pole anchors and trolling motors.'),
 ('fiberglass','hull','Fiberglass &amp; gelcoat','Fiberglass and gelcoat repairs to put the hull back in shape.'),
 ('detailing','spark','Detailing','Have your boat detailed while it’s in the shop.'),
 ('parts','box','Parts &amp; accessories','Parts, batteries, electronics and trailers. Ask, and we’ll order what you need.'),
]

FAQ = [
 ('What brands does Isle of Palms Marine work on?','We are an authorized Mercury, MerCruiser, Yamaha and Volvo Penta dealer, and our factory-trained technicians service all four.'),
 ('What are your hours?','Monday through Friday, 8:00 AM to 5:00 PM. We are closed Saturday and Sunday.'),
 ('Where is the shop?','3265 US Highway 17 in Green Cove Springs, FL 32043, about a mile south of Knights Marina.'),
 ('How do I schedule service?','Call us at (904) 215-0909 and we’ll help you set up an appointment, or stop by the shop during business hours.'),
 ('Can you repower my boat?','Yes. We sell new Yamaha and Mercury outboards and handle the repower. Call or send us your boat details for a quote.'),
 ('Do you clean fuel injectors?','Yes. We clean and flow test fuel injectors in Green Cove Springs, so you can often skip buying new ones.'),
 ('How long have you been in business?','We have been in operation since 2001, and our technicians have more than 85 years of combined experience.'),
]

def head(page, title, desc, crumbs=None, extra_ld=None, dark=True):
    url = BASE + ('' if page=='index.html' else page)
    ld = [{
      "@context":"https://schema.org","@type":["AutoRepair","LocalBusiness"],"additionalType":"https://en.wikipedia.org/wiki/Boat_dealership",
      "@id":BASE+"#business","name":NAME,"alternateName":["Isle of Palms Marine Service & Sales","Isle of Palms of Orange Park, Inc."],
      "url":BASE,"telephone":"+1-904-215-0909","email":EMAIL,"image":BASE+"assets/og.jpg","logo":BASE+"assets/logo.svg",
      "address":{"@type":"PostalAddress","streetAddress":"3265 US Highway 17","addressLocality":"Green Cove Springs","addressRegion":"FL","postalCode":"32043","addressCountry":"US"},
      "geo":{"@type":"GeoCoordinates","latitude":30.0231637,"longitude":-81.7047477},"hasMap":GBP,
      "openingHoursSpecification":[{"@type":"OpeningHoursSpecification","dayOfWeek":["Monday","Tuesday","Wednesday","Thursday","Friday"],"opens":"08:00","closes":"17:00"}],
      "foundingDate":"2001","sameAs":[GBP,FB],"priceRange":"$$",
      "makesOffer":[{"@type":"Offer","itemOffered":{"@type":"Service","name":html.unescape(s[2])}} for s in SERVICES],
      "brand":[{"@type":"Brand","name":b} for b in ["Mercury","MerCruiser","Yamaha","Volvo Penta"]],
      "review":[{"@type":"Review","author":{"@type":"Person","name":r[0]},"reviewBody":r[1],"datePublished":r[2],"publisher":{"@type":"Organization","name":"Yelp"}} for r in REVIEWS[:3]]
    }]
    if crumbs:
        ld.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+(u if u!='index.html' else '')} for i,(u,n) in enumerate(crumbs)]})
    if extra_ld: ld += extra_ld
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="noindex,nofollow">
<link rel="canonical" href="{url}"><meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}assets/og.jpg"><meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#072E40"><link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/bigsh.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="assets/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/style.css">
<script type="application/ld+json">{json.dumps(ld if len(ld)>1 else ld[0], ensure_ascii=False)}</script></head>
<body class="{'on-dark' if dark else ''}"><a class="skip" href="#main">Skip to content</a><div class="prog" aria-hidden="true"><i></i><b></b></div>'''

def header(page):
    links = ''.join(f'<a href="{u}"{" aria-current=\"page\"" if u==page else ""}>{n}</a>' for u,n in NAV)
    return f'''<header class="hdr"><div class="wrap"><a class="brand" href="index.html" aria-label="{NAME} home">{logo()}{logo(True)}</a>
<nav class="nav" aria-label="Main">{links}</nav><div class="hdr-cta"><a class="btn sm" href="{TEL}">{ic("phone")}{PHONE}</a></div>
<button class="burger" aria-expanded="false" aria-controls="mnav" aria-label="Open menu"><span></span><span></span></button></div></header>
<div class="mnav" id="mnav" aria-hidden="true"><nav class="mnav-links" aria-label="Mobile">{links}</nav><div class="ctas"><a class="btn" href="{TEL}">{ic("phone")}Call {PHONE}</a><a class="btn buoy" href="{DIR}" target="_blank" rel="noopener">{ic("pin")}Directions</a></div></div>'''

def footer(on_sand=False):
    pages = ''.join(f'<li><a href="{u}">{n}</a></li>' for u,n in NAV)
    hrs = '<li>Monday–Friday: 8 AM – 5 PM</li><li>Saturday &amp; Sunday: Closed</li>'
    return f'''<footer class="ftr{' on-sand' if on_sand else ''}"><div class="wrap"><div class="fgrid">
<div><a class="brand" href="index.html" aria-label="{NAME} home">{logo(True)}</a><p style="margin-top:18px">Factory-trained marine service and sales in Green Cove Springs since 2001. Authorized Mercury, MerCruiser, Yamaha and Volvo Penta dealer.</p>
<p>{ADDR}<br><a class="ph" href="{TEL}">{PHONE}</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></p></div>
<div><h4>Pages</h4><ul>{pages}<li><a href="contact.html#faq">FAQ</a></li></ul></div>
<div><h4>Hours</h4><ul>{hrs}</ul><p class="st" style="margin-top:14px"><i></i><span>Hours</span></p></div>
<div><h4>Find us</h4><ul><li><a href="{GBP}" target="_blank" rel="noopener">Google Business Profile</a></li><li><a href="{DIR}" target="_blank" rel="noopener">Driving directions</a></li><li><a href="{FB}" target="_blank" rel="noopener">Facebook</a></li></ul></div>
</div><div class="fbot"><span>© 2026 {NAME} · Green Cove Springs, FL</span><button class="horn" type="button" aria-label="Sound the horn">{ic("horn")} Sound the horn</button></div></div></footer>
<div class="mbar"><a class="btn" href="{TEL}">{ic("phone")}Call</a><a class="btn buoy" href="{DIR}" target="_blank" rel="noopener">{ic("pin")}Directions</a></div>
<div class="demo" role="note">Design preview by <a href="https://rgwebd.com/" target="_blank" rel="noopener">RGWebD</a><button type="button" aria-label="Dismiss preview note">×</button></div>
<script src="assets/site.js" defer></script></body></html>'''

TACH = '''<div class="intro" hidden><div class="tach"><svg viewBox="0 0 200 140" aria-hidden="true"><path d="M 20 140 A 90 90 0 1 1 180 140" fill="none" stroke="rgba(242,235,221,.25)" stroke-width="10"/><path d="M 166 52 A 90 90 0 0 1 180 140" fill="none" stroke="#FF6A2B" stroke-width="10"/>''' + ''.join(f'<text x="{100+72*__import__("math").sin(__import__("math").radians(-120+i*40)):.1f}" y="{100-72*__import__("math").cos(__import__("math").radians(-120+i*40))+4:.1f}" text-anchor="middle" font-family="BigSh,sans-serif" font-weight="800" font-size="14" fill="#F2EBDD">{i}</text>' for i in range(7)) + '''<g class="ndl"><path d="M100 100 L96 96 L100 22 L104 96Z" fill="#FFC93C"/></g><circle cx="100" cy="100" r="9" fill="#FFC93C"/><text x="100" y="132" text-anchor="middle" font-family="Manrope,sans-serif" font-weight="800" font-size="9" letter-spacing="2" fill="#2EC4C0">RPM ×1000</text></svg><b>Isle of Palms Marine</b><small>Service done right</small></div><span class="fill" aria-hidden="true"></span><button class="intro-skip" type="button">Skip intro</button></div>'''

def sh(kick, h2, lead=None, c=False):
    return f'<div class="sh{" c" if c else ""}" data-r><p class="kick">{kick}</p><h2>{h2}</h2>{f"<p class=lead>{lead}</p>" if lead else ""}</div>'

def tags(items):
    out=[]
    cols=['var(--orange)','var(--aqua)','var(--palm)','var(--buoy)']
    for i,(slug,icn,t,d) in enumerate(items):
        out.append(f'<a class="tag" href="services.html#{slug}" style="--c:{cols[i%4]};--d:{i%3}" data-r><span class="no">Tag {i+1:02d}</span>{ic(icn).replace("<svg","<svg class=\"ic\"",1)}<h3>{t}</h3><p>{d}</p><span class="go2">Details {ic("arrow")}</span></a>')
    return '<div class="tags">'+''.join(out)+'</div>'

def logs(revs):
    rs=['-1.5deg','1.2deg','-.6deg','1.6deg']
    return '<div class="logs">'+''.join(f'<figure class="log" data-h="Log entry · {r[2]}" style="--r:{rs[i%4]}" data-r><blockquote>“{e(r[1])}”</blockquote><figcaption><b>{e(r[0])}</b> · Yelp review</figcaption></figure>' for i,r in enumerate(revs))+'</div>'

BUOY = '<svg class="buoyi" viewBox="0 0 58 70" aria-hidden="true"><circle class="glow" cx="29" cy="10" r="9" fill="#FFC93C" opacity=".9"/><circle class="glow" cx="29" cy="10" r="16" fill="#FFC93C" opacity=".25"/><path d="M22 14h14l4 34H18z" fill="#FF6A2B"/><path d="M20 30h18v6H20z" fill="#fff"/><rect x="12" y="48" width="34" height="8" rx="3" fill="#F2EBDD"/><path d="M4 62c6-4 12 4 18 0s12-4 18 0 10 3 14 0" stroke="#2EC4C0" stroke-width="3" fill="none"/></svg>'

def course():
    steps=[('Call or stop by','Tell us what the boat is doing. Call (904) 215-0909 or come by the shop.'),
           ('Book it in','We set up an appointment that gets you in and out efficiently.'),
           ('Diagnose','Factory-trained techs, factory diagnostic systems and the right tools.'),
           ('Fix it right','Repair, maintenance or repower, done right the first time.'),
           ('Back on the water','Pick up your boat and get back to fishing or cruising.')]
    lis=''.join(f'<li>{BUOY}<small>Marker {i+1}</small><h3>{t}</h3><p>{d}</p></li>' for i,(t,d) in enumerate(steps))
    return f'<div class="course"><svg class="line" viewBox="0 0 1000 60" preserveAspectRatio="none" aria-hidden="true"><path d="M100 20 C 200 60 300 -10 400 25 S 600 55 700 20 S 850 -5 900 25" vector-effect="non-scaling-stroke"/></svg><ol>{lis}</ol></div>'

def cta(word='Outboard'):
    nums=''.join(f'<text x="{100+78*__import__("math").sin(__import__("math").radians(i*30)):.1f}" y="{100-78*__import__("math").cos(__import__("math").radians(i*30))+6:.1f}" text-anchor="middle" font-family="BigSh,sans-serif" font-weight="800" font-size="17" fill="#0B1F33">{i if i else 12}</text>' for i in range(12))
    return f'''<section class="cta" aria-labelledby="cta-h"><span class="big" aria-hidden="true">{word}</span><div class="wrap cta-grid">
<div class="clock" aria-label="Shop clock, Eastern time"><svg viewBox="0 0 200 200" aria-hidden="true">{nums}<line class="hh" x1="100" y1="100" x2="100" y2="58" stroke="#0B1F33" stroke-width="6" stroke-linecap="round"/><line class="mm" x1="100" y1="100" x2="100" y2="38" stroke="#0B1F33" stroke-width="4" stroke-linecap="round"/><line class="ss" x1="100" y1="112" x2="100" y2="34" stroke="#E4521A" stroke-width="2"/><circle cx="100" cy="100" r="6" fill="#E4521A"/></svg><p class="st"><i></i><span>Mon–Fri 8–5</span></p></div>
<div><p class="kick" style="color:var(--ink)">Shop hours · Mon–Fri 8 AM – 5 PM</p><h2 id="cta-h">Let’s get you back <span class="acc">on the water.</span></h2><p class="lead">Call the shop to set up service, ask about a repower or check on parts. Or stop by on US-17 in Green Cove Springs.</p>
<div class="ctas"><a class="btn ink" href="{TEL}">{ic("phone")}Call {PHONE}</a><a class="btn ghost" href="{DIR}" target="_blank" rel="noopener">{ic("pin")}Get directions</a></div></div></div></section>'''

def phero(title_html, lead, crumbs, prop='', wave='#FAF8F3'):
    cr=' / '.join(f'<a href="{u}">{n}</a>' if i<len(crumbs)-1 else f'<span aria-current="page">{n}</span>' for i,(u,n) in enumerate(crumbs))
    return f'''<section class="phero"><canvas class="sea" aria-hidden="true"></canvas><div class="wrap hero-grid"><div><nav class="crumbs" aria-label="Breadcrumb">{cr}</nav><p class="kick">{NAME} · Green Cove Springs</p><h1>{title_html}</h1><p class="lead">{lead}</p>
<div class="ctas"><a class="btn buoy" href="{TEL}">{ic("phone")}Call {PHONE}</a><a class="btn ghost" href="repower.html">Repower quote {ic("arrow")}</a></div></div><div>{prop}</div></div>{waves(wave)}</section>'''

def write(name, s):
    open(os.path.join(OUT,name),'w').write(s)

# ---------------- pages
def home():
    slides=[['Yamaha F-series four-stroke','Our Green Cove Springs showroom','Ask about a repower'],
            ['Yamaha V MAX SHO','On the showroom floor','Call for a quote'],
            ['Yamaha 60','Next to our Mercury CSI banners','Rig it on your boat'],
            ['Yamaha portables','Lined up in the showroom','Small motors, too']]
    h = head('index.html', f'{NAME} | Boat Repair, Service & Repower in Green Cove Springs, FL',
        'Factory-trained boat motor service, repair and repowers in Green Cove Springs, FL since 2001. Authorized Mercury, MerCruiser, Yamaha and Volvo Penta dealer. Call (904) 215-0909.',
        extra_ld=[{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ[:4]]}])
    body = f'''{TACH}{header('index.html')}<main id="main">
<section class="hero"><canvas class="sea" aria-hidden="true"></canvas><div class="wrap hero-grid"><div>
<p class="kick">Boat repair · service · repower · since 2001</p>
<h1><span class="l">Service</span><span class="l"><span class="ul">done right</span> <span class="acc">on US-17.</span></span></h1>
<p class="lead">Factory-trained technicians with <em>85+ years of combined experience</em> keeping Green Cove Springs boaters on the water. Authorized <em>Mercury, MerCruiser, Yamaha and Volvo Penta</em> dealer.</p>
<div class="ctas"><a class="btn buoy" href="{TEL}">{ic("phone")}Call {PHONE}</a><a class="btn ghost" href="repower.html">Plan a repower {ic("arrow")}</a></div>
<div class="gline">{gauge()}<p class="gnote"><b>Mercury CSI Award–winning</b> service team, customer nominated. Open Monday to Friday, 8 to 5.</p></div>
</div><div>{wo(['f90','sho','y60','row'], slides)}</div></div>{waves('#F2EBDD')}</section>
<section class="flagband sand" aria-label="Brands we sell and service"><div class="flags" aria-hidden="true">{''.join(f'<i class="f{(i%8)+1}"></i>' for i in range(80))}</div>
<div class="mq" aria-hidden="true">{''.join('<span>Mercury</span><span>repowers</span><span>MerCruiser</span><span>tune-ups</span><span>Yamaha</span><span>props</span><span>Volvo Penta</span><span>electronics</span>' for _ in range(2))}</div>
<p class="sr">Authorized Mercury, MerCruiser, Yamaha and Volvo Penta dealer for repowers, tune-ups, props and electronics.</p></section>
<section class="sec sand"><div class="wrap split"><div class="collage" aria-label="Photos of the shop">
<figure class="snap tape" data-r>{img('storefront-800.webp','The Isle of Palms Marine service and sales building with roll-up bay doors on US-17',800,600)}<figcaption>The shop on US-17</figcaption></figure>
<figure class="snap" data-r style="--d:1">{img('powerhead.webp','Outboard powerhead in the showroom',206,206)}<figcaption>Under the cowling</figcaption></figure>
<figure class="snap tape" data-r style="--d:2">{img('front-door.webp','Front door of the store with posted hours and phone number',206,206)}<figcaption>Come on in</figcaption></figure></div>
<div data-r><p class="kick">Who we are</p><h2>Boaters, <span class="acc">fixing boats.</span></h2>
<h3 style="font-size:1.4rem;text-transform:none;font-family:var(--fb);font-weight:800;line-height:1.3">What is Isle of Palms Marine?</h3>
<p class="lead">Isle of Palms Marine is a full-service boat shop and authorized Mercury, MerCruiser, Yamaha and Volvo Penta dealer in Green Cove Springs, Florida. We’ve been in operation since 2001.</p>
<p>We’re boating enthusiasts too, and we know your priority is getting out on the water. Our sales, service and parts teams take care of you from choosing a motor to maintaining it for years. Many of our customers have been with us since our very first year.</p>
<a class="btn ink" href="about.html">Our story {ic("arrow")}</a></div></div>
<div class="wrap"><div class="dials">{dial(2001,'Open since',.82,'var(--orange)',frm=1980)}{dial(85,'Years combined experience',.72,'var(--aqua)',s='+')}{dial(4,'Engine brands we’re authorized for',.6,'var(--palm)')}{dial(4.7,'Stars on Google',.94,'var(--buoy)')}</div></div></section>
<section class="sec chart"><div class="wrap">{sh('What we do','Every job gets <span class="acc">a tag.</span>','Maintenance, repairs, repowers and rigging from one shop. Pick a tag to see the details.')}{tags(SERVICES[:6])}
<p style="margin-top:34px" data-r><a class="btn ink" href="services.html">All services {ic("arrow")}</a></p></div></section>
<section class="sec seab"><div class="wrap">{sh('How service works','From the dock <span class="acc">to the water.</span>','Five markers between a boat that won’t cooperate and a day on the St. Johns.')}{course()}</div></section>
<section class="sec"><div class="wrap">{sh('From the logbook','Boaters say it <span class="acc">best.</span>')}<div class="rating-big" data-r><b>4.7</b><div><strong>Stars on Google</strong><br><a href="{GBP}" target="_blank" rel="noopener">Read our reviews on Google {ic("arrow").replace("<svg","<svg style=\"width:16px;height:16px;vertical-align:-3px\"",1)}</a></div></div>{logs(REVIEWS[:3])}
<p style="margin-top:34px;text-align:center" data-r><a class="btn ink" href="reviews.html">Read the log {ic("arrow")}</a></p></div></section>
{cta('Outboard')}</main>'''
    write('index.html', h+body+footer())

def services():
    h = head('services.html', f'Boat Repair & Marine Services in Green Cove Springs, FL | {NAME}',
        'Outboard and sterndrive maintenance, diagnostics, repowers, fuel injector cleaning, props, electronics installs, fiberglass and gelcoat repair, detailing and parts in Green Cove Springs, FL.',
        crumbs=[('index.html','Home'),('services.html','Services')],
        extra_ld=[{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in [FAQ[0],FAQ[3],FAQ[5]]]}])
    # ---- services body: dark "logbook" feature rows (no card grid)
    def pills(items): return '<ul class="pl">'+''.join(f'<li>{x}</li>' for x in items)+'</ul>'
    def ticks2(items): return '<ul class="tk">'+''.join(f'<li>{x}</li>' for x in items)+'</ul>'
    BOOK=f'<a class="pill" href="contact.html">Book a service {ic("arrow")}</a>'
    def row(n, sid, kick, title, lead, body, photo, alt, rev=False, extra=None):
        ph = f'<figure class="fr-ph"><span class="fr-no">Log {n:02d}</span><img src="assets/img/{photo}-600.webp" srcset="assets/img/{photo}-600.webp 600w, assets/img/{photo}.webp 1000w" sizes="(max-width:900px) 92vw, 560px" alt="{e(alt)}" width="1000" height="750" loading="lazy" decoding="async"></figure>'
        tx = f'<div class="fr-tx"><p class="lk">{kick}</p><h2>{title}</h2><p class="fr-lead">{lead}</p>{body}<div class="fr-act">{BOOK if extra is None else extra}</div></div>'
        return f'<article class="fr{" rev" if rev else ""}" id="{sid}" data-r>{ph}{tx}</article>'
    rows = ''.join([
      row(1,'maintenance','Log entry · Maintenance','Service &amp; maintenance','Routine maintenance on Mercury, MerCruiser, Yamaha and Volvo Penta engines, done by factory-trained technicians.',
          '<p>Our highly trained technicians keep your engine in great working order for years, whether your goal is fishing or cruising. Give us a call and we’ll get you in and out of the shop efficiently, so you can get back to the water.</p>'+pills(['Mercury','MerCruiser','Yamaha','Volvo Penta']),
          'svc-maint','Yamaha outboard on a stand in the Isle of Palms Marine showroom'),
      row(2,'diagnostics','Log entry · Diagnostics','Diagnose &amp; repair','Running issues found and fixed with factory diagnostic systems and the specialized tools today’s marine engines need.',
          '<p>You can’t do the right job on today’s sophisticated marine engines without the proper equipment. We call it the Three T’s: <strong>Talent, Technique and Tools</strong>.</p>'+ticks2(['Ongoing investment in Mercury’s specialized equipment, including its Computer Diagnostic System and diagnostic software.','Every Mercury tool is inventoried on a point-of-use visual indexing system that takes up nearly half a wall in our shop, so the right tool is always within reach.']),
          'svc-diag','Mercury special-tool board with each tool labeled by powerhead and gear housing',rev=True,extra=''),
      row(3,'repower','Log entry · Repower','Repower','Ready for a new motor? New Yamaha and Mercury outboards, sold, rigged and backed by the shop that services them.',
          '<p>Our sales, financing, service and parts teams help with everything from choosing the right motor to ongoing maintenance and customization. We carry new and pre-owned inventory.</p>',
          'svc-repower','New Mercury Pro XS outboard in the Isle of Palms Marine showroom',
          extra=f'{BOOK}<a class="pill ghost" href="repower.html">Build a repower quote</a>'),
      row(4,'injectors','Log entry · Fuel system','Fuel injector cleaning &amp; flow testing','Cleaning and flow testing that gets your injectors back into spec, so you don’t have to buy new ones.',
          '<p>Even a slight buildup of deposits can restrict fuel flow or disrupt the spray pattern. Worn or dirty nozzles create “streamers” of liquid fuel that burn poorly and can cause hesitation, emissions and performance problems.</p>'+ticks2(['Tested for spray uniformity, angle and pattern.','Rotation speed and pulse width varied to simulate real running conditions.','Top-supply injectors can be reverse flushed to clean the injector and filter completely.','Leak tested to spec, then flow tested at idle, intermediate and high speed.']),
          'svc-inj','Outboard powerhead opened up for service with wiring and orange connectors visible',rev=True,extra=''),
      row(5,'props','Log entry · Propellers','The proper prop','Help finding the right propeller for how you run your boat, whether you fish or cruise.',
          '<p>It’s hard to overstate how much the right propeller matters, whether you’re a tournament angler or a weekend cruiser. Your propeller is where power becomes performance. We’ll help you understand the basics of prop design and pick the one that suits how you run your boat.</p>',
          'svc-prop','Pair of stainless steel boat propellers on display in the shop'),
      row(6,'electronics','Log entry · Rigging','Electronics &amp; rigging','Installs for Garmin, Humminbird, Lowrance and Fusion electronics, Power-Pole anchors and trolling motors.',
          '<p>We’re an authorized Power-Pole warranty and service center and an authorized dealer for Lowrance, Humminbird and Minn Kota.</p>'+pills(['Garmin','Humminbird','Lowrance','Fusion','Power-Pole','Minn Kota']),
          'svc-elec','Boaters at the helm of a center-console boat on the water',rev=True,extra=''),
    ])
    shop = '<article class="fr" id="shop" data-r><figure class="fr-ph"><span class="fr-no">Log 07</span><img src="assets/img/storefront-800.webp" alt="Isle of Palms Marine storefront on US Highway 17" width="800" height="600" loading="lazy" decoding="async"></figure>' \
      '<div class="fr-tx"><p class="lk">Log entry · While you’re here</p><h2>Hull, shine &amp; parts</h2><p class="fr-lead">A few more things we take care of while your boat is in the shop.</p>' \
      '<dl class="fl"><div id="fiberglass"><dt>Fiberglass &amp; gelcoat</dt><dd>Dings, cracks and chips can be repaired while your boat is in for service. Ask us to take a look.</dd></div>' \
      '<div id="detailing"><dt>Detailing</dt><dd>Have your boat detailed while it’s with us, so it comes back looking as good as it runs.</dd></div>' \
      '<div id="parts"><dt>Parts &amp; accessories</dt><dd>Parts, batteries, electronics and trailers. We carry parts and accessories and order what we don’t have on hand. We sell Interstate Batteries (sales and warranty replacement) and Costa, and can order Road King, Continental and Magic Tilt trailers. Call for a quote.</dd></div></dl>' \
      '<div class="fr-act">' + BOOK + '</div></div></article>'
    jump = ''.join(f'<a href="#{sid}">{lbl}</a>' for sid,lbl in [('maintenance','Maintenance'),('diagnostics','Diagnostics'),('repower','Repower'),('injectors','Fuel injectors'),('props','Props'),('electronics','Electronics'),('fiberglass','Fiberglass'),('detailing','Detailing'),('parts','Parts')])
    brands = ''.join(f'<li style="--c:{c}"><b>{b}</b></li>' for b,c in [('Mercury','#e8eef2'),('MerCruiser','#ff8a4f'),('Yamaha','#7fb0ff'),('Volvo Penta','#2EC4C0')])
    slides=[['Yamaha 60','In the showroom','Service it here, too']]
    body=f'''{header('services.html')}<main id="main">{phero('Marine <span class="acc">services.</span>','A full-service boat shop for Mercury, MerCruiser, Yamaha and Volvo Penta engines: maintenance, diagnostics, repowers, rigging and repairs.',[('index.html','Home'),('services.html','Services')],wo(['y60'],slides,stamp='Factory trained'),wave='#061B2A')}
<div class="svx"><section class="svx-in"><div class="wrap"><div class="svx-head" data-r><p class="lk">What we do</p><h2>One shop. Every service.</h2><p class="svx-lead">We perform routine maintenance, troubleshoot and fix running issues, repower, install electronics, Power-Poles and trolling motors, find the right prop, repair fiberglass and gelcoat, and detail boats.</p><p class="jump" aria-label="Jump to a service">{jump}</p></div>
<div class="rows">{rows}{shop}</div></div></section>
<section class="svx-br" aria-label="Authorized brands"><div class="wrap"><p class="lk">Authorized dealer and service</p><ul>{brands}</ul></div></section>
<section class="svx-cta" aria-labelledby="cta-h"><div class="wrap" data-r><p class="lk">Final waypoint · Dock here</p><h2 id="cta-h">Get back on the water.</h2><p class="svx-lead">Call the shop to set up service, ask about a repower or check on parts. Or stop by on US-17 in Green Cove Springs, Monday to Friday, 8 AM to 5 PM.</p>
<div class="fr-act"><a class="pill" href="{TEL}">{ic("phone")}Call {PHONE}</a><a class="pill ghost" href="contact.html">Request service</a><a class="pill ghost" href="{DIR}" target="_blank" rel="noopener">{ic("pin")}Get directions</a></div></div></section></div></main>'''
    write('services.html', head and h+body+footer())

def repower():
    h = head('repower.html', f'Outboard Repowers in Green Cove Springs, FL | Yamaha & Mercury | {NAME}',
        'Repower your boat with a new Yamaha or Mercury outboard from Isle of Palms Marine in Green Cove Springs, FL. Build your quote request and email it to the shop.',
        crumbs=[('index.html','Home'),('repower.html','Repower')])
    slides=[['Yamaha V MAX SHO','Showroom floor','Ask for a quote'],['Yamaha portables','Showroom floor','Small motors, too'],['Yamaha F-series','Showroom floor','Rigged by our techs']]
    body=f'''{header('repower.html')}<main id="main">{phero('Time to <span class="acc">repower?</span>','New Yamaha and Mercury outboards, sold, rigged and serviced by the same factory-trained team. Tell us about your boat and we’ll put together a quote.',[('index.html','Home'),('repower.html','Repower')],wo(['sho','row','f90'],slides,stamp='Repower'))}
<section class="sec"><div class="wrap"><div class="sh" data-r><p class="kick">Repower quote builder</p><h2>Build your <span class="acc">quote request.</span></h2><p class="lead">Pick a brand and horsepower, add your boat, and we’ll open an email to the shop with everything filled in. Nothing is sent until you hit send in your own email app.</p></div>
<form class="rb" id="rb" data-email="{EMAIL}" novalidate><div class="rb-form" data-r>
<fieldset><legend>Brand</legend><div class="seg">{''.join(f'<label><input type="radio" name="brand" value="{b}"{" checked" if b=="Yamaha" else ""}><span>{b}</span></label>' for b in ['Yamaha','Mercury','Not sure yet'])}</div></fieldset>
<fieldset><label class="l" for="hp">Horsepower</label><div class="hpv" id="hpv" aria-live="polite">150 HP</div><input type="range" id="hp" min="5" max="450" step="5" value="150"></fieldset>
<fieldset><legend>Shaft length</legend><div class="seg">{''.join(f'<label><input type="radio" name="shaft" value="{b}"><span>{b}</span></label>' for b in ['15 in','20 in','25 in','30 in','Not sure'])}</div></fieldset>
<fieldset><legend>Controls</legend><div class="seg">{''.join(f'<label><input type="radio" name="ctrl" value="{b}"><span>{b}</span></label>' for b in ['Mechanical','Digital','Not sure'])}</div></fieldset>
<fieldset><label class="l" for="boat">Your boat (make, model, year)</label><input type="text" id="boat" autocomplete="off"></fieldset>
<div class="two"><fieldset><label class="l" for="nm">Name</label><input type="text" id="nm" autocomplete="name"></fieldset><fieldset><label class="l" for="ph">Phone</label><input type="tel" id="ph" autocomplete="tel"></fieldset></div>
<fieldset><label class="l" for="msg">Anything else?</label><textarea id="msg" rows="3"></textarea></fieldset>
<div class="ctas"><a class="btn" id="send" href="mailto:{EMAIL}">{ic("mail")}Email my request</a><a class="btn ink" href="{TEL}">{ic("phone")}Or call</a></div>
<p class="note-s">Opens your email app with a pre-filled message to {EMAIL}. Prefer to talk? Call {PHONE}.</p></div>
<div class="rb-viz" data-r><p class="kick">Your new motor</p><svg viewBox="0 0 160 260" aria-hidden="true"><path class="cow" d="M40 20h80a22 22 0 0 1 22 22v52a14 14 0 0 1-14 14H32a14 14 0 0 1-14-14V42a22 22 0 0 1 22-22z" fill="#2a2f36"/><path d="M30 60h100" stroke="#FFC93C" stroke-width="4"/><path d="M58 108h44l-6 96H64z" fill="#3a4450"/><path d="M50 196h60l-8 22H58z" fill="#2a2f36"/><path d="M80 218v22" stroke="#9fb0bd" stroke-width="5"/><path d="M80 240c-14-12-28-6-30 2 10-2 20 0 30-2zm0 0c14-12 28-6 30 2-10-2-20 0-30-2z" fill="#9fb0bd"/><path d="M0 250c20-8 40 8 60 0s40-8 60 0 30 6 40 0" stroke="#2EC4C0" stroke-width="4" fill="none"/></svg>
<dl class="rb-sum"><dt>Brand</dt><dd id="s-b"></dd><dt>Power</dt><dd id="s-h"></dd><dt>Shaft</dt><dd id="s-s"></dd><dt>Controls</dt><dd id="s-c"></dd></dl></div></form></div></section>
<section class="sec sand"><div class="wrap split"><div data-r><p class="kick">Why repower with us</p><h2>Sold here. <span class="acc">Serviced here.</span></h2><ul class="ticks"><li>Authorized Yamaha and Mercury sales, plus MerCruiser and Volvo Penta service.</li><li>New and pre-owned inventory.</li><li>Sales, financing, service and parts teams under one roof.</li><li>Factory-trained technicians with 85+ years of combined experience.</li><li>Mercury CSI Award–winning service team.</li></ul></div>
<div class="faq" data-r>{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in [FAQ[4],FAQ[0],FAQ[3]])}</div></div></section>
{cta('Repower')}</main>'''
    write('repower.html', h+body+footer())

def about():
    h = head('about.html', f'About {NAME} | Green Cove Springs Boat Shop Since 2001',
        'Isle of Palms Marine has served Green Cove Springs boaters since 2001 with factory-trained technicians, 85+ years of combined experience and a Mercury CSI Award–winning service team.',
        crumbs=[('index.html','Home'),('about.html','About')])
    slides=[['Yamaha F-series','Showroom','Since 2001']]
    body=f'''{header('about.html')}<main id="main">{phero('Since <span class="acc">2001.</span>','A Green Cove Springs boat shop built on long-term relationships, factory training and the right tools for the job.',[('index.html','Home'),('about.html','About')],wo(['f90'],slides,stamp='Est. 2001'))}
<section class="sec"><div class="wrap split"><div data-r><p class="kick">Our story</p><h2>Long-term <span class="acc">relationships.</span></h2>
<p class="lead">Isle of Palms Marine is an authorized Mercury, MerCruiser, Yamaha and Volvo Penta dealership serving the Green Cove Springs area. We’ve been in operation since 2001, and we’re happy to still have customers from our very first year.</p>
<p>We carry new and pre-owned inventory. When you’re ready to invest in a new motor, our friendly and knowledgeable sales, financing, service and parts teams make sure your experience is outstanding, from helping you choose to ongoing maintenance and customization.</p>
<p>We value the chance to build a long-term relationship with every customer, and we do it by giving you the best customer service we can.</p></div>
<div class="collage" aria-label="Shop photos"><figure class="snap tape" data-r>{img('storefront-800.webp','The Isle of Palms Marine building on US-17',800,600)}<figcaption>3265 US-17</figcaption></figure><figure class="snap" data-r style="--d:1">{img('yamaha-2stroke.webp','Yamaha outboard in front of Mercury CSI award banners',206,206)}<figcaption>CSI winners</figcaption></figure><figure class="snap tape" data-r style="--d:2">{img('front-door.webp','Store entrance with hours on the door',206,206)}<figcaption>Mon–Fri 8 to 5</figcaption></figure></div></div></section>
<section class="sec seab"><div class="wrap">{sh('The Three T’s','Talent. Technique. <span class="acc">Tools.</span>')}
<div class="tags">{''.join(f'<div class="tag" style="--c:{c}" data-r><span class="no">{n}</span><h3>{t}</h3><p>{d}</p></div>' for n,t,d,c in [('T 01','Talent','Factory-trained technicians with more than 85 years of combined experience.','var(--orange)'),('T 02','Technique','A Mercury CSI Award–winning, customer-nominated service team.','var(--aqua)'),('T 03','Tools','Factory diagnostic systems and a point-of-use tool wall that covers nearly half the shop.','var(--palm)')])}</div></div></section>
<section class="sec sand"><div class="wrap"><div class="dials" style="margin-top:0">{dial(2001,'Open since',.82,'var(--orange)',frm=1980)}{dial(85,'Years combined experience',.72,'var(--aqua)',s='+')}{dial(4,'Engine brands we’re authorized for',.6,'var(--palm)')}{dial(4.7,'Stars on Google',.94,'var(--buoy)')}</div></div></section>
{cta('Since 2001')}</main>'''
    write('about.html', h+body+footer())

def gallery():
    h = head('gallery.html', f'Photo Gallery | {NAME}, Green Cove Springs, FL',
        'Photos from the Isle of Palms Marine showroom and service bays in Green Cove Springs, FL: new Yamaha and Mercury outboards, open powerheads, Mercury CSI banners and the shop on US-17.',
        crumbs=[('index.html','Home'),('gallery.html','Gallery')])
    G=[('showroom','yamaha-f90.webp','New Yamaha outboard on a stand',443,590,'Yamaha F-series','-1deg',None),
       ('storefront','storefront-1333.webp','The Isle of Palms Marine building on US-17',1333,1000,'The shop on US-17','1deg',None),
       ('shop','powerhead-side.webp','Outboard powerhead with the cowling removed, side view',825,1100,'Under the cowling','-.6deg','powerhead-side-600.webp'),
       ('showroom','sho-vmax.webp','Yamaha V MAX SHO outboard',443,590,'V MAX SHO','.6deg',None),
       ('showroom','mercury-proxs.webp','Mercury Pro XS outboard on display',1080,1080,'Mercury Pro XS','-.8deg','mercury-proxs-600.webp'),
       ('shop','powerhead.webp','Outboard powerhead',206,206,'Powerhead detail','1.2deg',None),
       ('showroom','yamaha-fourstroke-window.webp','Yamaha four-stroke outboard on a red stand by the showroom window',825,1100,'Yamaha four-stroke','1deg','yamaha-fourstroke-window-600.webp'),
       ('storefront','front-door.webp','Store entrance with posted hours',206,206,'Front door','-1.2deg',None),
       ('showroom','mercury-showroom-rows.webp','Rows of Mercury outboards lined up across the showroom',825,1100,'Mercury rows','.7deg','mercury-showroom-rows-600.webp'),
       ('showroom','showroom-row.webp','Yamaha portable outboards lined up',443,590,'Portables in a row','-.8deg',None),
       ('shop','powerhead-front.webp','Open outboard powerhead showing wiring and components',825,1100,'Open for service','-1deg','powerhead-front-600.webp'),
       ('showroom','yamaha-60.webp','Yamaha 60 with Mercury CSI banners behind',443,590,'Yamaha 60','-.4deg',None),
       ('showroom','mercury-portable-row.webp','Four Mercury portable outboards, 2.5 to 6 hp, on a display rack',1080,1080,'Portable Mercurys','.5deg','mercury-portable-row-600.webp'),
       ('showroom','yamaha-portables-rack.webp','Yamaha portable outboards on a blue rack under CSI award banners',825,1100,'Portable Yamahas','-1deg','yamaha-portables-rack-600.webp'),
       ('shop','powerhead-wiring.webp','Outboard powerhead close-up with wiring and electrical components',825,1100,'Wiring and components','.9deg','powerhead-wiring-600.webp'),
       ('showroom','proxs-pair.webp','Two Mercury Pro XS outboards on red stands in the showroom',825,1100,'Pro XS pair','-1.1deg','proxs-pair-600.webp'),
       ('showroom','yamaha-2stroke.webp','Yamaha outboard with CSI award banners',206,206,'CSI banners','.8deg',None),
       ('showroom','showroom-floor.webp','Wide view of the showroom floor with outboards on stands',825,1100,'The showroom floor','1.2deg','showroom-floor-600.webp'),
       ('showroom','mercury-portables.webp','Three Mercury portable outboards, 25, 20 and 15 hp',825,1100,'Mercury portables','-.5deg','mercury-portables-600.webp')]
    def gfig(c,f,alt,w,hh,cap,r,small):
        ss=f' srcset="assets/img/{small} 600w, assets/img/{f} {w}w" sizes="(max-width:520px) 92vw, (max-width:900px) 46vw, 380px"' if small else ''
        return f'<figure data-c="{c}" style="--r:{r}" data-r><button type="button" aria-label="Open photo: {e(cap)}">{img(f,alt,w,hh,full=f).replace(">",ss+">",1)}</button><figcaption>{cap}</figcaption></figure>'
    figs=''.join(gfig(*g) for g in G)
    body=f'''{header('gallery.html')}<main id="main">{phero('Shop <span class="acc">photos.</span>','New Yamaha and Mercury outboards on the showroom floor, open powerheads in the service bay, our Mercury CSI banners and the shop on US-17.',[('index.html','Home'),('gallery.html','Gallery')],gauge())}
<section class="sec"><div class="wrap"><div class="filters" role="group" aria-label="Filter photos">{''.join(f'<button type="button" data-c="{c}" aria-pressed="{"true" if c=="all" else "false"}">{n}</button>' for c,n in [('all','All'),('showroom','Showroom'),('shop','Service bay'),('storefront','Storefront')])}</div><div class="gal">{figs}</div></div></section>
<div class="tlb" hidden role="dialog" aria-modal="true" aria-label="Photo viewer"><figure><img alt=""><figcaption></figcaption></figure><button class="x" type="button" aria-label="Close">×</button><button class="pv" type="button" aria-label="Previous">‹</button><button class="nx" type="button" aria-label="Next">›</button></div>
{cta('Showroom')}</main>'''
    write('gallery.html', h+body+footer())

def reviews():
    h = head('reviews.html', f'Reviews | {NAME}, Green Cove Springs, FL',
        'What boaters say about Isle of Palms Marine in Green Cove Springs: 4.7 stars on Google and reviews about professional, knowledgeable and honest marine service.',
        crumbs=[('index.html','Home'),('reviews.html','Reviews')])
    slides=[['Yamaha 60','Showroom','Leave us a review']]
    body=f'''{header('reviews.html')}<main id="main">{phero('The <span class="acc">logbook.</span>','Rated 4.7 stars on Google. Here’s what boaters have written about our team.',[('index.html','Home'),('reviews.html','Reviews')],gauge())}
<section class="sec"><div class="wrap"><div class="rating-big" data-r><b>4.7</b><div><strong>Stars on Google</strong><br><a href="{GBP}" target="_blank" rel="noopener">See all reviews on our Google Business Profile {ic("arrow").replace("<svg","<svg style=\"width:16px;height:16px;vertical-align:-3px\"",1)}</a></div></div>{logs(REVIEWS)}</div></section>
{cta('Thank you')}</main>'''
    write('reviews.html', h+body+footer())

def contact():
    h = head('contact.html', f'Contact & Hours | {NAME}, 3265 US-17, Green Cove Springs, FL',
        'Call Isle of Palms Marine at (904) 215-0909 or visit 3265 US Highway 17, Green Cove Springs, FL 32043. Open Monday to Friday, 8 AM to 5 PM.',
        crumbs=[('index.html','Home'),('contact.html','Contact')],
        extra_ld=[{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}])
    rows=''.join(f'<tr data-d="{d}"><td>{n}</td><td>{t}</td></tr>' for n,t,d in HOURS)
    body=f'''{header('contact.html')}<main id="main">{phero('Come <span class="acc">see us.</span>','Call the shop, send an email or stop by on US-17 in Green Cove Springs, about a mile south of Knights Marina.',[('index.html','Home'),('contact.html','Contact')],wo(['row'],[['Your boat','3265 US-17','Call (904) 215-0909']],stamp='Open M–F'))}
<section class="sec"><div class="wrap cgrid"><div class="card" data-r><p class="kick">How do I reach Isle of Palms Marine?</p><h2 style="font-size:clamp(2rem,4vw,3rem)">Call, email <span class="acc">or visit.</span></h2>
<p class="lead">Call <a href="{TEL}"><strong>{PHONE}</strong></a> to set up service or ask about a repower. We’re open Monday to Friday, 8 AM to 5 PM.</p>
<p>{ic("pin").replace("<svg","<svg style=\"width:20px;height:20px;vertical-align:-4px\"",1)} {ADDR}<br>{ic("mail").replace("<svg","<svg style=\"width:20px;height:20px;vertical-align:-4px\"",1)} <a href="mailto:{EMAIL}">{EMAIL}</a></p>
<p class="st"><i></i><span>Hours</span></p><table class="hours"><tbody>{rows}</tbody></table>
<div class="ctas" style="margin-top:22px"><a class="btn" href="{TEL}">{ic("phone")}Call the shop</a><a class="btn ink" href="{DIR}" target="_blank" rel="noopener">{ic("pin")}Directions</a></div>
<p style="margin-top:18px">Rated 4.7 on Google. <a href="{GBP}" target="_blank" rel="noopener">See our Google Business Profile</a>.</p></div>
<div data-r style="--d:1"><iframe class="map" src="{MAP}" title="Map to {NAME}" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div></div></section>
<section class="sec sand" id="faq"><div class="wrap">{sh('FAQ','Good <span class="acc">questions.</span>')}<div class="faq" data-r>{''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in FAQ)}</div></div></section>
{cta('Ahoy')}</main>'''
    write('contact.html', h+body+footer(True))

def nf():
    h=head('404.html', f'Page not found | {NAME}','That page drifted off. Head back to Isle of Palms Marine.',dark=False)
    body=f'''{header('')}<main id="main"><section class="sec nf"><div class="wrap"><b>404</b><h1>This page <span class="acc">drifted off.</span></h1><p class="lead" style="margin:0 auto 24px">Let’s get you back to the dock.</p><div class="ctas" style="justify-content:center"><a class="btn" href="index.html">Back home {ic("arrow")}</a><a class="btn ink" href="{TEL}">{ic("phone")}{PHONE}</a></div></div></section></main>'''
    write('404.html', h+body+footer())

def extras():
    open(os.path.join(OUT,'assets/logo.svg'),'w').write(logo().replace('class="ld" ','xmlns="http://www.w3.org/2000/svg" '))
    open(os.path.join(OUT,'assets/favicon.svg'),'w').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><circle cx="32" cy="32" r="31" fill="#0C4A5E"/><path d="M6 44c6-3 12 3 18 0s12-3 18 0 12 3 16 0v6c-4 3-10 3-16 1s-12-1-18 1-12 1-18-1z" fill="#2EC4C0"/><path d="M33 45c1-9 0-17-3-24" stroke="#F2EBDD" stroke-width="3.5" fill="none" stroke-linecap="round"/><path d="M30 21c-5-5-13-5-17-1 5-1 11 0 17 1zm0 0c2-6 9-9 15-7-5 1-11 3-15 7zm0 0c6-2 13 0 16 5-5-2-11-3-16-5zm0 0c-6 0-12 4-13 9 3-4 8-7 13-9z" fill="#3FA36B"/></svg>')
    urls=['','services.html','repower.html','about.html','gallery.html','reviews.html','contact.html']
    open(os.path.join(OUT,'sitemap.xml'),'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{u}</loc><lastmod>2026-12-10</lastmod></url>' for u in urls)+'</urlset>\n')
    open(os.path.join(OUT,'robots.txt'),'w').write(f'# Design preview: pages carry noindex until launch\nUser-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n')
    svc='\n'.join(f'- {html.unescape(t)}: {d}' for s,i,t,d in SERVICES)
    faq='\n'.join(f'Q: {q}\nA: {a}\n' for q,a in FAQ)
    open(os.path.join(OUT,'llms.txt'),'w').write(f'''# {NAME}

> Full-service boat repair shop and authorized Mercury, MerCruiser, Yamaha and Volvo Penta dealer in Green Cove Springs, Florida, in operation since 2001.

- Address: {ADDR}
- Phone: {PHONE}
- Email: {EMAIL}
- Hours: Monday–Friday 8:00 AM–5:00 PM; closed Saturday and Sunday
- Google Business Profile: {GBP}
- Facebook: {FB}
- Rating: 4.7 stars on Google

## Services
{svc}

## Pages
- [Home]({BASE})
- [Services]({BASE}services.html)
- [Repower]({BASE}repower.html)
- [About]({BASE}about.html)
- [Gallery]({BASE}gallery.html)
- [Reviews]({BASE}reviews.html)
- [Contact and FAQ]({BASE}contact.html)

## FAQ
{faq}''')
    open(os.path.join(OUT,'.nojekyll'),'w').write('')

if __name__=='__main__':
    os.makedirs(os.path.join(OUT,'assets'),exist_ok=True)
    for f in ['style.css','site.js']: shutil.copy(os.path.join(HERE,f),os.path.join(OUT,'assets',f))
    home(); services(); repower(); about(); gallery(); reviews(); contact(); nf(); extras()
    print('built',OUT)
