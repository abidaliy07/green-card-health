#!/usr/bin/env python3
"""Builds Green Card Health.

    python3 build.py            -> dist/     deploy this folder
    python3 build.py preview    -> preview/  flat copy that opens without a server

Review address: set BASE=/green-card-health and the build is made for
abidaliy07.github.io/green-card-health and hidden from search engines.
For the real domain, leave BASE unset.

Phone numbers, price, hours and domain are set just below. Blog posts live in src/posts.py.
"""
import datetime, html, json, os, pathlib, re, shutil, sys, urllib.parse
ROOT = pathlib.Path(__file__).parent
sys.path.insert(0, str(ROOT / "src"))
from posts import POSTS
PREVIEW = "preview" in sys.argv
OUT = ROOT / ("preview" if PREVIEW else "dist")

SITE = "https://www.greencardhealth.com"      # final domain, no trailing slash
BASE = os.environ.get("BASE", "").rstrip("/")  # review address only
NAME = "Green Card Health"
EMAIL = "info@nycdocs.com"
PRICE = 550
FINDER = "https://www.uscis.gov/tools/find-a-civil-surgeon"
OFFICES = {
 "parkchester": dict(name="Parkchester", street="1888B Westchester Avenue", zip="10472", phone="(917) 634-9600", tel="+19176349600", hours=("Monday to Friday 9 to 5, Saturday 9 to 3", ["Mo-Fr 09:00-17:00", "Sa 09:00-15:00"]), geo=(40.8325849, -73.8617515),
  near="Right by the Parkchester stop on the 6 train, with a big parking lot.",
  about="A bright, beautiful office on Westchester Avenue with a big parking lot. The Parkchester stop on the 6 train is right there, and the Bx4 and Bx4A run along the avenue.",
  alt="Architectural model of the Parkchester office with a parking lot and an elevated train behind it",
  title="Green Card Medical Exam in Parkchester, Bronx", desc="Walk-in immigration physical and green card exam at 1888B Westchester Ave, Bronx. Big parking lot, near the 6 train. $550 with lab work. Call (917) 634-9600.",
  lede="We’re on Westchester Avenue, right by the 6 train, and there’s plenty of room to park. Walk in when it suits you.",
  ways=[("Car", "There’s a big parking lot, so this is the easier office if you’re driving."), ("Subway", "6 train to Parkchester. The office is right by the station."), ("Bus", "The Bx4 and Bx4A run along Westchester Avenue.")]),
 "norwood": dict(name="Norwood", street="320 E 204th Street", zip="10467", phone="(347) 326-7800", tel="+13473267800",
  hours=("Monday to Friday 8 to 5", ["Mo-Fr 08:00-17:00"]), geo=(40.8724788, -73.8784408),
  near="A minute’s walk from the D train at Norwood–205 St.",
  about="A bright, beautiful office on East 204th Street. The D train at Norwood–205 St is about a minute’s walk, and the Bx10, Bx16, Bx28, Bx34 and Bx38 stop nearby.",
  alt="Architectural model of the Norwood office on a street with a bus and a D train entrance",
  title="Green Card Medical Exam in Norwood, Bronx", desc="Walk-in immigration physical and green card exam at 320 E 204th St, Bronx, a minute from the D train. $550 with lab work. Call (347) 326-7800.",
  lede="We’re on East 204th Street, a minute from the last stop on the D train. Walk in when it suits you.",
  ways=[("Subway", "D train to Norwood–205 St, the last stop. The office is about a minute away on foot."), ("Bus", "The Bx10, Bx16, Bx28, Bx34 and Bx38 all stop close to the station."), ("When you get here", "Tell the front desk you’ve come for a green card exam and have your ID out.")]),
}
FAQ = [
 ("Is this the same as an immigration physical?", "Yes. People also call it an immigration medical or a green card medical. They all mean the exam that goes on Form I-693."),
 ("Do I need an appointment?", "No. Come in to either office. If you want to know how busy it is, call first."),
 ("What does the $550 cover?", "The price is the same at any age. It covers the exam, your blood and urine tests, and the completed form in its sealed envelope. If you turn out to need a vaccine or a chest X-ray, ask us what it costs before you decide."),
 ("How soon will I have my form?", "Usually 5 to 7 business days after your first visit. It takes longer if a test result needs follow-up."),
 ("Can my own doctor do this exam?", "Only if USCIS has made them a civil surgeon. In the United States, no other doctor can complete Form I-693."),
 ("What if I don’t have my vaccine records?", "Come anyway. A blood test can show whether you’re already immune to some diseases, and you can get any vaccine you still need at your second visit."),
 ("Can you do my child’s exam?", "Yes, but we don’t draw blood from children under 15. If your child is 2 to 14, ask their pediatrician for a TB blood test, sometimes called an IGRA or QuantiFERON, and bring us the result. A skin test won’t work. Bring their vaccine records too."),
 ("Do I need the COVID-19 vaccine?", "No. It came off the required list in March 2025."),
 ("Can I open the envelope?", "If you’re filing on paper, no. USCIS won’t accept the form if the envelope has been opened. If you’re filing Form I-485 online, you do open it, upload the form, and keep the original and the envelope."),
 ("How long is Form I-693 good for?", "For as long as the application you file it with is pending. If that application is denied or withdrawn, you’ll need a new exam to apply again."),
]
LANGS = [("en", "en", "English", "You don’t need an appointment. The exam is $550 with lab work, and your form is usually ready in 5 to 7 business days."),
 ("es", "es", "Español", "No necesita cita. El examen cuesta $550 con los análisis de laboratorio incluidos, y su formulario suele estar listo en 5 a 7 días hábiles."),
 ("zh", "zh-Hans", "中文", "无需预约，直接来即可。体检费用 550 美元，已包含化验，表格通常 5 至 7 个工作日可以取。"),
 ("bn", "bn", "বাংলা", "অ্যাপয়েন্টমেন্ট লাগবে না, সরাসরি চলে আসুন। ল্যাব টেস্টসহ পরীক্ষার খরচ ৫৫০ ডলার। ফর্ম সাধারণত ৫ থেকে ৭ কর্মদিবসের মধ্যে তৈরি হয়ে যায়।"),
 ("hi", "hi", "हिन्दी", "अपॉइंटमेंट की ज़रूरत नहीं, सीधे आ जाइए। लैब टेस्ट समेत जाँच की फ़ीस 550 डॉलर है। फ़ॉर्म आमतौर पर 5 से 7 कामकाजी दिनों में तैयार हो जाता है।")]

# Addresses from the previous website, sent on to the matching new page.
MOVED = {
 "services": "/", "services/immigration-physical-exam-bronx-new-york": "/", "services/the-N-648-medical-certificate-for-disability": "/",
 "pricing": "/#fee", "about-us": "/#doctor", "contact-us": "/#contact", "immigration-form": "/#bring", "instructions": "/blog/what-to-bring/",
 "hours": "/#offices", "languages": "/#languages", "faqs-about-the-i-693-examination-at-our-office": "/#questions", "privacy-policy": "/", "terms-condition": "/",
 "blogs": "/blog/",
 "blogs/role-of-medical-history-in-immigration-physicals-in-bronx": "/blog/what-happens-at-the-exam/",
 "blogs/required-vaccinations-for-your-immigration-medical-exam-in-the-bronx": "/blog/vaccines-for-green-card/",
 "blogs/role-of-a-civil-surgeon-in-the-immigration-process-in-bronx": "/blog/what-is-a-civil-surgeon/",
 "blogs/how-to-prepare-for-immigration-medical-exam-in-bronx": "/blog/what-to-bring/",
 "blogs/what-are-the-things-that-can-make-you-fail-immigration-physical-exam-in-bronx": "/blog/positive-tb-test/",
 "blogs/essential-steps-to-stay-healthy-for-dot-physical": "/blog/", "blogs/a-complete-guide-dot-physical-exam": "/blog/", "blogs/key_benefits_to_having_a_primary_care_physician": "/blog/",
}

e = html.escape
def url(p):
    if PREVIEW: return {"home": "index.html"}.get(p, p.replace("/", "-") + ".html")
    return "/" if p == "home" else f"/{p}/"
def full(p): return SITE + ("/" if p == "home" else f"/{p}/")
A = "" if PREVIEW else "/"
def maps(o): return "https://www.google.com/maps/dir/?api=1&destination=" + urllib.parse.quote_plus(f"{o['street']}, Bronx, NY {o['zip']}")
def acts(k, attr=""):
    o = OFFICES[k]
    return f'<div class="acts"{attr}><a class="btn dark" href="tel:{o["tel"]}"><span class="vh">Call {o["name"]} </span>{o["phone"]}</a><a class="btn lite" href="{e(maps(o))}">Directions<span class="vh"> to {o["name"]}</span></a></div>'
def hours(o): return o["hours"][0] + "." if o["hours"] else "Call for today’s hours."
def shot(k):
    """Real office photo. Drop static/photos/norwood.jpg or parkchester.jpg (3:2) in and rebuild; until then nothing shows."""
    return f'<img class="shot" src="{A}photos/{k}.jpg" width="1200" height="800" alt="The {OFFICES[k]["name"]} office" loading="lazy">' if (ROOT / f"static/photos/{k}.jpg").exists() else ""
def mark(b="#1746c7", r="#ea5b52"):
    """Four petals; the space between them is a medical cross. One petal is the newcomer."""
    return (f'<path fill="{b}" d="M28.500 28.500H15.750A12.750 12.750 0 1 1 28.500 15.750zM35.500 35.500h12.750a12.750 12.750 0 1 1-12.750 12.750zM28.500 35.500v12.750a12.750 12.750 0 1 1-12.750-12.750z"/>'
            f'<path fill="{r}" d="M35.500 28.500V15.750a12.750 12.750 0 1 1 12.750 12.750z"/>')
def logo(): return f'<a class="logo" href="{url("home")}"><svg viewBox="3 3 58 58" aria-hidden="true">{mark()}</svg>{NAME}</a>'
def icon_svg(): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#fff"/><g transform="translate(5.800 5.800) scale(.82)">{mark()}</g></svg>'

# ---- structured data ----
def clinic(k):
    o = OFFICES[k]
    d = {"@type": "MedicalClinic", "@id": full(k) + "#clinic", "name": f"{NAME}, {o['name']}", "url": full(k), "telephone": o["tel"], "email": EMAIL, "image": SITE + "/og.png", "priceRange": f"${PRICE}", "medicalSpecialty": "PrimaryCare", "isAcceptingNewPatients": True,
         "address": {"@type": "PostalAddress", "streetAddress": o["street"], "addressLocality": "Bronx", "addressRegion": "NY", "postalCode": o["zip"], "addressCountry": "US"}, "hasMap": maps(o), "areaServed": {"@type": "City", "name": "New York"},
         "availableLanguage": ["English", "Spanish", "Chinese", "Bengali", "Hindi"], "parentOrganization": {"@id": SITE + "/#org"}, "employee": {"@id": SITE + "/#doctor"},
         "makesOffer": {"@type": "Offer", "price": str(PRICE), "priceCurrency": "USD", "itemOffered": {"@type": "Service", "name": "Green card medical exam (Form I-693)", "alternateName": "Immigration physical"}}}
    if k == "parkchester": d["amenityFeature"] = {"@type": "LocationFeatureSpecification", "name": "Parking lot", "value": True}
    d["geo"] = {"@type": "GeoCoordinates", "latitude": o["geo"][0], "longitude": o["geo"][1]}
    if o["hours"]: d["openingHours"] = o["hours"][1]
    return d
ORG = {"@type": "Organization", "@id": SITE + "/#org", "name": NAME, "url": SITE + "/", "logo": SITE + "/icon-512.png", "email": EMAIL}
WEB = {"@type": "WebSite", "@id": SITE + "/#site", "url": SITE + "/", "name": NAME, "inLanguage": "en-US", "publisher": {"@id": SITE + "/#org"}}
DOC = {"@type": "Person", "@id": SITE + "/#doctor", "name": "Ataul H. Chowdhury, MD", "jobTitle": "Internist and USCIS civil surgeon", "image": SITE + "/photos/doctor-900.webp", "worksFor": {"@id": SITE + "/#org"}}
def faq_ld(q): return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": a, "acceptedAnswer": {"@type": "Answer", "text": b}} for a, b in q]}
def crumbs(*c): return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i+1, "name": n, "item": full(p)} for i, (n, p) in enumerate([(NAME, "home"), *c])]}

# ---- shared parts ----
def bar(k=None):
    h = "" if k == "home" else url("home")
    nav = f'<a href="{h}#visits">The exam</a><a href="{h}#bring">What to bring</a><a href="{h}#fee">Price</a><a href="{h}#offices">Offices</a><a class="keep" href="{url("blog")}">Blog</a>'
    ks = [k] if k in OFFICES else list(OFFICES) if k == "home" else []
    call = "".join(f'<a class="btn dark" data-o="{i}" href="tel:{OFFICES[i]["tel"]}"><span class="vh">Call {OFFICES[i]["name"]} </span>{OFFICES[i]["phone"]}</a>' for i in ks) or f'<a class="btn dark" href="{h}#offices">Find an office</a>'
    return f'<a class="skip" href="#main">Skip to content</a><header class="bar"><div class="in">{logo()}<nav aria-label="Main">{nav}</nav>{call}</div></header>'
def dock(ks): return '<div class="dock glass">' + "".join(acts(i, f' data-o="{i}"') for i in ks) + '</div>'
def footer():
    of = "".join(f'<div><h2>{o["name"]}</h2><address>{o["street"]}<br>Bronx, NY {o["zip"]}</address><a href="tel:{o["tel"]}">{o["phone"]}</a><br><a href="{url(k)}">About this office</a></div>' for k, o in OFFICES.items())
    return f'''<footer><div class="frame row"><div class="f"><div>{logo()}</div>{of}<div><h2>More</h2><a href="{url("blog")}">Blog</a><br><a href="{FINDER}">USCIS civil surgeon finder</a><br><a href="mailto:{EMAIL}">{EMAIL}</a></div></div>
<div class="fine"><p>{NAME} is a private medical practice. We aren’t part of USCIS or any other government agency, and we can’t give legal advice. Having the exam doesn’t guarantee a green card.</p><p>© {datetime.date.today().year} {NAME}</p></div></div></footer>'''
END = f'<section class="row cell end" id="contact"><h2>Questions</h2><p class="lede">Call the office you’d like to visit, or write to us. Please keep medical records and ID numbers out of email and bring them with you.</p><a class="mail" href="mailto:{EMAIL}?subject=Green%20card%20exam">{EMAIL}</a></section>'
FEE = f'''<section class="row half" id="fee"><div class="cell mid"><h2 class="vh">Price</h2><p class="fee">${PRICE}</p></div><div class="cell mid stack"><p class="lede" style="color:var(--ink)">The same price for adults and children. It covers both visits, your lab work and your completed Form I-693.</p><p class="soft">It’s one of the lowest prices in the area. If you need a vaccine or a chest X-ray, ask us about the cost first.</p></div></section>'''
VISITS = f'''<section class="row" id="visits"><div class="half"><div class="cell mid stack"><h2>Two visits, about a week apart</h2><p class="lede">Walk in for the first. We’ll let you know when to come back for the second.</p></div><div class="shotcell"><img src="{A}photos/exam.webp" width="593" height="391" alt="Dr. Chowdhury listening to a patient’s heart in the exam room" loading="lazy" decoding="async"></div></div><ol class="half row steps"><li class="cell" style="padding-block:clamp(36px,4.600vw,64px)"><h3>First visit</h3><p>We take your vitals, go through your paperwork and vaccine records, and draw your blood. If you’re 18 to 24, we also need a urine sample. We don’t draw blood from children under 15.</p></li><li class="cell" style="padding-block:clamp(36px,4.600vw,64px)"><h3>Second visit</h3><p>Lab results usually take 5 to 7 business days. Once they’re in, Dr. Chowdhury does your physical and gives you any vaccine you still need. If your results are favorable, the form is signed, sealed in its envelope and handed to you.</p></li></ol></section>'''
EXAM = '''<section class="row half"><div class="cell mid stack"><h2>Tests go by age</h2><p class="lede">The CDC sets the list. Everyone also has a physical exam and a vaccine check.</p><p class="soft">A positive tuberculosis test means you’ll also need a chest X-ray. The doctor can order a test outside these ages if there’s a medical reason.</p><p class="soft"><strong>Children 2 to 14:</strong> we don’t draw blood from anyone under 15. Have your child’s pediatrician do the TB blood test first, then bring the result with you.</p></div><div class="field b stage"><div class="glass sheet"><table><tr><th scope="row">Tuberculosis, blood test</th><td>2 and older</td></tr><tr><th scope="row">Syphilis, blood test</th><td>18 to 44</td></tr><tr><th scope="row">Gonorrhea, urine test</th><td>18 to 24</td></tr></table></div></div></section>'''
REVIEWS = "https://www.google.com/maps/search/?api=1&query=Ataul+Chowdhury+MD+1888+Westchester+Ave+Bronx+NY+10472"
def doctor(): return f'''<section class="row half doc" id="doctor"><div class="face"><img src="{A}photos/doctor-900.webp" srcset="{A}photos/doctor-560.webp 560w, {A}photos/doctor-900.webp 900w" sizes="(max-width:860px) 100vw, 460px" width="900" height="1471" alt="Dr. Ataul Chowdhury" loading="lazy" decoding="async"></div><div class="cell mid stack"><h2>Dr. Ataul Chowdhury</h2><p class="lede" style="color:var(--ink)">Dr. Chowdhury has been a physician for more than 30 years and has cared for thousands of patients. He’s board certified in internal medicine.</p><p class="soft">He’s also a USCIS civil surgeon, one of the doctors the government has approved to do green card medical exams and sign Form I-693. He’ll do your physical himself, answer your questions, and go over your form with you before it’s sealed.</p><p class="soft">You can look up any civil surgeon on the <a href="{FINDER}">USCIS website</a>.</p><figure class="quote"><blockquote>“if you’re doing Medical for immigration this is the right place.”</blockquote><figcaption>Roland T., Google review</figcaption></figure><p><a href="{REVIEWS}">Rated 4.9 from 409 Google reviews</a> <span class="soft">at our Parkchester office</span></p></div></section>'''
def bring(): return f'''<section class="row half" id="bring"><div class="cell stack"><h2>What to bring</h2><p class="lede">Adults can get started with just an ID. The rest can save you a shot or an extra trip.</p></div><ul class="cell list"><li><h3>Passport or other government photo ID</h3><p>For children 14 and under, a birth certificate works.</p></li><li><h3>TB blood test result, for children 2 to 14</h3><p>Their pediatrician does this test. We don’t draw blood from children under 15.</p></li><li><h3>Vaccine records</h3><p>From any country, however old or incomplete. Records need an English translation.</p></li><li><h3>Form I-693, with Part 1 filled in</h3><p>Don’t sign it yet. You sign in front of the doctor.</p></li><li><h3>Medical records and a list of your medicines</h3><p>Especially anything about tuberculosis or a past positive test.</p></li></ul></section>'''
def faq(q, head="Common questions"): return f'<section class="row half" id="questions"><div class="cell"><h2>{head}</h2></div><div class="cell faq">' + "".join(f'<details><summary>{a}</summary><p>{b}</p></details>' for a, b in q) + '</div></section>'
def card(p, h="h3"): return f'<li><{h}><a href="{url("blog/" + p["slug"])}">{p["title"]}</a></{h}><p>{p["desc"]}</p></li>'

CSS = (ROOT / "src/site.css").read_text().replace("FONT_URL", A).replace("LANG_RULES", "\n".join(f'#l-{i}:checked~.names [for=l-{i}]{{color:var(--ink)}}#l-{i}:focus-visible~.names [for=l-{i}]{{outline:3px solid var(--blue);outline-offset:4px;border-radius:8px}}#l-{i}:checked~.said [lang="{l}"]{{display:block}}' for i, l, *_ in LANGS))

def shell(page, title, desc, body, graph, js="", image="og.png", kind="website", extra=""):
    c = full(page)
    body = re.sub(r">([^<]+)<", lambda m: ">" + re.sub(r"\b(I-693|I-485|I-601|X-ray|COVID-19)\b", r'<span class="nb">\1</span>', m[1]) + "<", body)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False).replace("</", "<\\/")
    icons = f'<link rel="icon" href="data:image/svg+xml,{urllib.parse.quote(icon_svg())}">' if PREVIEW else '<link rel="icon" href="/favicon.ico" sizes="32x32"><link rel="icon" href="/icon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/apple-touch-icon.png"><link rel="manifest" href="/site.webmanifest">'
    img = f"{SITE}/{image}"
    return f'''<!DOCTYPE html>
<html lang="en-US"><head><meta charset="utf-8"><title>{e(title)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="{e(desc)}"><link rel="canonical" href="{c}">
<meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1"><meta name="author" content="{NAME}"><meta name="theme-color" content="#ffffff"><meta name="format-detection" content="telephone=no">
<meta name="geo.region" content="US-NY"><meta name="geo.placename" content="Bronx, New York">
<meta property="og:type" content="{kind}"><meta property="og:site_name" content="{NAME}"><meta property="og:locale" content="en_US"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{c}"><meta property="og:image" content="{img}">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{e(title)}"><meta name="twitter:description" content="{e(desc)}"><meta name="twitter:image" content="{img}">
{icons}<link rel="preload" href="{A}geist.woff2" as="font" type="font/woff2" crossorigin><link rel="preload" href="{A}garamond.woff2" as="font" type="font/woff2" crossorigin>{extra}
<script type="application/ld+json">{ld}</script><style>{CSS}</style></head><body>
{body}
{js}</body></html>
'''

def home():
    seg = '<fieldset class="seg"><legend class="vh">Choose an office</legend>' + "".join(f'<div style="display:grid"><input type="radio" name="office" id="o-{k[0]}" value="{k}"{" checked" if k == "parkchester" else ""}><label for="o-{k[0]}">{o["name"]}</label></div>' for k, o in OFFICES.items()) + '</fieldset>'
    at = "".join(f'<div class="at" data-o="{k}"><address>{o["street"]}<br>Bronx, NY {o["zip"]}</address><p>{o["near"]} {hours(o)}</p>{acts(k)}</div>' for k, o in OFFICES.items())
    pair = "".join(f'<article class="cell place">{shot(k)}<h3>{o["name"]}</h3><address>{o["street"]}, Bronx, NY {o["zip"]}</address><p>{o["about"]}</p>{acts(k)}<a class="more" href="{url(k)}">More about the {o["name"]} office</a></article>' for k, o in OFFICES.items())
    radios = "".join(f'<input type="radio" name="lang" id="l-{i}"{" checked" if i == "en" else ""}>' for i, *_ in LANGS)
    langs = f'<fieldset class="langs"><legend class="vh">Choose a language</legend>{radios}<div class="names">' + "".join(f'<label for="l-{i}" lang="{l}">{n}</label>' for i, l, n, _ in LANGS) + '</div><div class="said">' + "".join(f'<p lang="{l}">{t}</p>' for _, l, _, t in LANGS) + '</div></fieldset>'
    body = f'''{bar("home")}<main id="main" class="frame">
<section class="hero"><h1>Green card medical exams in the Bronx</h1><p class="lede">Immigration physicals with Dr. Ataul Chowdhury, a USCIS civil surgeon. Walk in to either of our two offices.</p></section>
<div class="row field stage"><div class="desk glass">{seg}{at}</div></div>
{VISITS}{EXAM}{bring()}{doctor()}{FEE}
<section class="row" id="offices"><div class="cell top" style="padding-bottom:clamp(36px,4vw,56px)"><h2>Our offices</h2></div><div class="half row">{pair}</div></section>
<section class="row cell" id="languages"><h2>We speak your language</h2>{langs}<p class="soft">If you speak something else, call and ask.</p></section>
<section class="row"><div class="cell head" style="padding-bottom:clamp(32px,4vw,52px)"><h2>From the blog</h2><a href="{url("blog")}">All articles</a></div><ul class="posts">{"".join(card(p) for p in POSTS[1:4])}</ul></section>
{faq(FAQ)}{END}</main>{footer()}{dock(OFFICES)}'''
    js = '<script>{const k="gch-office-2",r=[...document.querySelectorAll("[name=office]")];try{const m=r.find(x=>x.value===localStorage.getItem(k));if(m)m.checked=true}catch{}r.forEach(x=>x.addEventListener("change",()=>{try{localStorage.setItem(k,x.value)}catch{}}))}</script>'
    return shell("home", f"Immigration Physical & Green Card Exam, Bronx | {NAME}", "Walk-in immigration physicals and green card medical exams (Form I-693) with a USCIS civil surgeon at two Bronx offices. $550 with lab work.", body, [WEB, ORG, clinic("parkchester"), clinic("norwood"), DOC, faq_ld(FAQ)], js)

def office(k):
    o = OFFICES[k]
    seg = '<nav class="seg" aria-label="Choose an office">' + "".join(f'<a href="{url(i)}"{" aria-current=page" if i == k else ""}>{OFFICES[i]["name"]}</a>' for i in OFFICES) + '</nav>'
    q = [(f"Can I walk in to the {o['name']} office?", f"Yes. We’re at {o['street']}, Bronx, NY {o['zip']}. If you want to know how busy it is, call {o['phone']}.")] + [FAQ[0]] + FAQ[2:4] + FAQ[5:9]
    body = f'''{bar(k)}<main id="main" class="frame"><section class="hero"><h1>Green card medical exam in {o["name"]}</h1><p class="lede">Immigration physicals with Dr. Ataul Chowdhury. {o["lede"]}</p></section>
<div class="row field stage{" b" if k == "parkchester" else ""}"><div class="desk glass">{seg}<div class="at"><address>{o["street"]}<br>Bronx, NY {o["zip"]}</address><p>{o["near"]} {hours(o)}</p>{acts(k)}</div></div></div>
<section class="row half"><div class="cell">{shot(k)}<h2>Getting here</h2></div><ul class="cell list">{"".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in o["ways"])}</ul></section>
{VISITS}{bring()}{doctor()}{FEE}{faq(q)}{END}</main>{footer()}{dock([k])}'''
    return shell(k, f"{o['title']} | {NAME}", o["desc"], body, [ORG, clinic(k), DOC, faq_ld(q), crumbs((o["name"], k))])

def blog():
    body = f'''{bar("blog")}<main id="main" class="frame"><section class="hero"><h1>Blog</h1><p class="lede">Practical help with the exam, your vaccines and Form I-693.</p></section><ul class="posts">{"".join(card(p, "h2") for p in POSTS)}</ul></main>{footer()}'''
    return shell("blog", f"Green Card Medical Exam Blog | {NAME}", "Plain answers about the green card medical exam: vaccines, TB tests, what to bring, cost, and how to file Form I-693.", body, [ORG, {"@type": "Blog", "@id": full("blog"), "name": f"{NAME} blog", "publisher": {"@id": SITE + "/#org"}, "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": full("blog/" + p["slug"]), "datePublished": p["date"]} for p in POSTS]}, crumbs(("Blog", "blog"))])

def post(p):
    pg = "blog/" + p["slug"]; i = POSTS.index(p); more = [POSTS[(i+n) % len(POSTS)] for n in (1, 2, 3)]
    d = datetime.date.fromisoformat(p["date"])
    t = p["body"].replace("{P}", str(PRICE)).replace("{tb}", url("blog/positive-tb-test"))
    for a, k in (("{N}", "norwood"), ("{K}", "parkchester")): t = t.replace(a, f'<a href="{url(k)}">{OFFICES[k]["name"]}</a>')
    src = ", ".join(f'<a href="{u}">{n}</a>' for n, u in p["src"])
    body = f'''{bar("blog")}<main id="main" class="frame"><article><header class="art"><a class="soft" href="{url("blog")}">Blog</a><h1>{p["title"]}</h1><p class="lede">{p["desc"]}</p><time datetime="{p["date"]}">{d:%B} {d.day}, {d.year}</time></header>
<div class="art prose">{t}<div class="src"><p>Sources: {src}.</p><p style="margin-top:.6em">This is general information. It can’t replace advice from your own doctor or immigration lawyer, and the rules change, so check uscis.gov before you file.</p></div></div></article>
<section class="row"><div class="cell head" style="padding-bottom:clamp(32px,4vw,52px)"><h2>Keep reading</h2><a href="{url("blog")}">All articles</a></div><ul class="posts">{"".join(card(m) for m in more)}</ul></section></main>{footer()}'''
    return shell(pg, f"{p['title']} | {NAME}", p["desc"], body, [ORG, {"@type": "BlogPosting", "headline": p["title"], "description": p["desc"], "image": SITE + "/og.png", "datePublished": p["date"], "dateModified": p["date"], "author": {"@id": SITE + "/#org"}, "publisher": {"@id": SITE + "/#org"}, "mainEntityOfPage": full(pg), "inLanguage": "en-US"}, crumbs(("Blog", "blog"), (p["title"], pg))], kind="article", extra=f'<meta property="article:published_time" content="{p["date"]}">')

def missing():
    s = shell("home", f"Page not found | {NAME}", "This page doesn’t exist.", f'{bar("404")}<main id="main" class="frame cell"><h1>We can’t find that page</h1><p class="lede" style="margin:18px 0 28px">It may have moved. The home page has our price, both offices and what to bring.</p><a class="btn dark" href="/">Go to the home page</a></main>{footer()}', [ORG])
    return s.replace("index,follow,max-image-preview:large,max-snippet:-1", "noindex")

if __name__ == "__main__":
    if OUT.exists(): shutil.rmtree(OUT)
    OUT.mkdir()
    pages = {"home": home(), "blog": blog(), **{k: office(k) for k in OFFICES}, **{"blog/" + p["slug"]: post(p) for p in POSTS}}
    for p, h in pages.items():
        f = OUT / url(p) if PREVIEW else OUT / ("" if p == "home" else p) / "index.html"
        f.parent.mkdir(parents=True, exist_ok=True); f.write_text(h)
    shutil.copytree(ROOT / "static", OUT, dirs_exist_ok=True, ignore=shutil.ignore_patterns("img"))
    if not PREVIEW:
        for old, new in MOVED.items():
            f = OUT / (old + ".html"); f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(f'<!DOCTYPE html><html lang="en-US"><head><meta charset="utf-8"><title>{NAME}</title><meta name="viewport" content="width=device-width"><meta http-equiv="refresh" content="0;url={new}"><link rel="canonical" href="{SITE}{new.split("#")[0]}"></head><body><p><a href="{new}">This page has moved. Continue to {NAME}.</a></p></body></html>')
        (OUT / "404.html").write_text(missing()); (OUT / "icon.svg").write_text(icon_svg())
        day = max(p["date"] for p in POSTS)
        (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{full(p)}</loc><lastmod>{day}</lastmod></url>\n" for p in pages) + "</urlset>\n")
        (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {SITE}/sitemap.xml\n")
        (OUT / "site.webmanifest").write_text(json.dumps({"name": NAME, "short_name": NAME, "start_url": "/", "display": "browser", "background_color": "#ffffff", "theme_color": "#ffffff", "icons": [{"src": f"/icon-{s}.png", "sizes": f"{s}x{s}", "type": "image/png"} for s in (192, 512)]}))
        sec = {"X-Content-Type-Options": "nosniff", "Referrer-Policy": "strict-origin-when-cross-origin", "X-Frame-Options": "DENY", "Permissions-Policy": "camera=(), microphone=(), geolocation=()", "Strict-Transport-Security": "max-age=31536000"}
        keep = {"Cache-Control": "public, max-age=31536000, immutable"}
        (OUT / "_headers").write_text("".join(f"{path}\n" + "".join(f"  {a}: {b}\n" for a, b in hs.items()) for path, hs in (("/*", sec), ("/geist.woff2", keep), ("/garamond.woff2", keep))))
        (OUT / "vercel.json").write_text(json.dumps({"trailingSlash": True, "headers": [{"source": src, "headers": [{"key": a, "value": b} for a, b in hs.items()]} for src, hs in (("/(.*)", sec), ("/geist.woff2", keep), ("/garamond.woff2", keep))]}, indent=1))
    if BASE and not PREVIEW:
        for f in OUT.rglob("*.html"):
            h = re.sub(r'((?:href|src)=")/(?!/)', rf"\1{BASE}/", f.read_text())
            h = re.sub(r'(srcset="|, )/(?=photos/)', rf"\1{BASE}/", h)
            h = re.sub(r"url\((['\"]?)/(?!/)", rf"url(\1{BASE}/", h)
            f.write_text(re.sub(r'(<meta name="robots" content=")[^"]*', r"\1noindex", h))
        w = OUT / "site.webmanifest"; w.write_text(w.read_text().replace('"/', f'"{BASE}/'))
        (OUT / "sitemap.xml").unlink()
        (OUT / "robots.txt").write_text("User-agent: *\nAllow: /\n")
    print("built", OUT, len(pages), "pages")
