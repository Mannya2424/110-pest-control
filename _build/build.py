"""Generates every page of 110pestcontrol.com (English + Spanish) and the sitemap.

  python3 _build/build.py          rebuild all pages after editing _build/content.py
  sh _build/3d/build.sh            rebuild js/stage.js after editing the 3D models (needs Node)
"""
import hashlib, html, json, os, re, sys, urllib.parse
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
from content import WDO_LIVE, UI, SERVICES, SHORT, PAGES, HOME, FINDER, FAQ, CHOICES, SERVICE_KEYS, PHONE  # noqa: E402
from scenes import cutaway  # noqa: E402
from legal import LEGAL, UPDATED, LLC, ADDR  # noqa: E402
PAGES.update(LEGAL)

SITE, TEL, SMS, MAIL = "https://110pestcontrol.com", "tel:+17863683883", "sms:+17863683883", "pestcontrol110@outlook.com"
LANGS = ("en", "es")
ALT = {"roach": ("3D model of a cockroach and two ants", "Modelo 3D de una cucaracha y dos hormigas"), "rat": ("3D model of a rat", "Modelo 3D de una rata"), "mosquito": ("3D model of a mosquito", "Modelo 3D de un mosquito"), "spider": ("3D model of a black widow spider", "Modelo 3D de una araña viuda negra"),
       "bedbug": ("3D model of a bed bug", "Modelo 3D de una chinche de cama"), "preventive": ("3D model of a house behind a red shield with a check mark", "Modelo 3D de una casa detrás de un escudo rojo con una marca de verificación"), "building": ("3D model of an apartment building with palm trees", "Modelo 3D de un edificio de apartamentos con palmeras"),
       "report": ("3D model of a checklist and a magnifying glass over termites in a wood beam", "Modelo 3D de una lista y una lupa sobre termitas en una viga de madera"), "ladybug": ("3D model of a red ladybug with black spots", "Modelo 3D de una mariquita roja con manchas negras")}
TOYS = ["roach", "rat", "mosquito", "spider", "bedbug", "preventive"]
WA = {l: "https://wa.me/17863683883?text=" + urllib.parse.quote(m) for l, m in
      {"en": "Hi! I'd like a free pest control quote.", "es": "¡Hola! Me gustaría un presupuesto gratis para control de plagas."}.items()}
T = {"en": {"co": "Company", "licn": "Florida license", "text": "Text us", "msg": "Prefer to message?", "call": "Call or text", "email": "Email", "mail": "Mailing address", "area": "Service area", "areav": "Broward &amp; Miami-Dade, plus Palm Beach to Key Largo",
            "form": ["Name", "Phone", "Email", "City or ZIP", "What do you need help with?", "What's going on?", "Send my quote request"], "opt": "optional", "req": "Fields marked optional can be left blank.",
            "agree": '110 Pest Control LLC may call, text or email me about this request. This doesn\'t sign me up for advertising. I\'ve read the <a href="/privacy/">privacy policy</a>.', "agreev": "Yes, contact me about this request (not advertising)", "lic": "Licensed &amp; insured · Florida License #JB500877",
            "rights": "All rights reserved.", "back": "Back to the homepage", "note": "Good to know", "nf_t": "Page not found", "nf_h": "Nothing hiding here.", "nf_p": "That page moved or never existed. Try the homepage, or call us at " + PHONE + "."},
     "es": {"co": "Compañía", "licn": "Licencia de Florida", "text": "Enviar texto", "msg": "¿Prefiere escribir?", "call": "Llamadas o textos", "email": "Correo electrónico", "mail": "Dirección postal", "area": "Área de servicio", "areav": "Broward y Miami-Dade, además de Palm Beach a Key Largo",
            "form": ["Nombre", "Teléfono", "Correo electrónico", "Ciudad o código postal", "¿Con qué necesita ayuda?", "¿Qué está pasando?", "Enviar mi solicitud"], "opt": "opcional", "req": "Los campos marcados como opcionales se pueden dejar en blanco.",
            "agree": '110 Pest Control LLC puede llamarme, enviarme textos o correos sobre esta solicitud. Esto no me suscribe a publicidad. He leído la <a href="/es/privacidad/">política de privacidad</a>.', "agreev": "Sí, contácteme sobre esta solicitud (sin publicidad)", "lic": "Con licencia y seguro · Licencia de Florida #JB500877",
            "rights": "Todos los derechos reservados.", "back": "Volver al inicio", "note": "Bueno saberlo"}}
FIELDS = {"en": ["name", "phone", "email", "location", "pest", "message"], "es": ["nombre", "telefono", "email", "ubicacion", "plaga", "mensaje"]}


def read(p): return open(os.path.join(ROOT, p), encoding="utf-8").read()
def part(n): return read("_build/parts/" + n).strip()
def ver(p): return f"/{p}?v=" + hashlib.md5(open(os.path.join(ROOT, p), "rb").read()).hexdigest()[:8]
def write(path, s):
    f = os.path.join(ROOT, path.lstrip("/")); f += "index.html" if f.endswith("/") else ""
    os.makedirs(os.path.dirname(f), exist_ok=True); open(f, "w", encoding="utf-8").write(s)


ICON = {n: part(n + ".svg") for n in ("phone", "text", "wa", "fb", "ig")}
def svc(i, l): return PAGES["services"][l]["path"] + SERVICES[i][l]["slug"] + "/"
def url(k, l): return ("/" if l == "en" else "/es/") if k == "home" else svc(k, l) if isinstance(k, int) else PAGES[k][l]["path"]
def quote(l, key=None): return url("contact", l) + (f"?pest={key}" if key else "")
def toy(n, size=320, eager=False, alt=""): return f'<img src="/images/toys/{n}.webp" alt="{alt}" width="{size}" height="{size}"{"" if eager else " loading=\"lazy\""} decoding="async">'
def ul(items, c="ticks"): return f'<ul class="{c}">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"


def msg(l, label=True):
    return (f'<p class="msg-row">{"<span>" + T[l]["msg"] + "</span>" if label else ""}<a class="msg-btn" href="{SMS}">{ICON["text"]}{T[l]["text"]}</a>'
            f'<a class="msg-btn msg-wa" href="{WA[l]}" target="_blank" rel="noopener">{ICON["wa"]}WhatsApp</a></p>')


def header(l, key):
    t = UI[l]; home = url("home", l)
    nav = [(url("services", l), t["services"], "services"), (url("commercial", l), PAGES["commercial"][l]["nav"], "commercial"), *([(url("wdo", l), PAGES["wdo"][l]["nav"], "wdo")] if WDO_LIVE else []),
           (home + "#about", t["about"], ""), (home + "#faq", t["faq"], ""), (url("contact", l), t["contact"], "contact")]
    links = "".join(f'<a href="{u}"{" aria-current=\"page\"" if k and k == key else ""}>{n}</a>' for u, n, k in nav)
    lang = "".join(f'<a href="{url(key, x) if key != "404" else url("home", x)}" lang="{x}" hreflang="{x}"{" aria-current=\"true\"" if x == l else ""}>{x.upper()}</a>' for x in LANGS)
    return f'''<a class="skip" href="#main">{t["skip"]}</a>
<header class="site-header"><div class="wrap header-in">
  <a href="{home}" class="brand" aria-label="110 Pest Control Services"><img src="/images/logo-mark.png" alt="" width="60" height="48"><span><b>110 Pest</b><i>Control Services</i></span></a>
  <button class="menu-btn" type="button" aria-expanded="false" aria-controls="nav" aria-label="{t["menu"]}"><span></span><span></span></button>
  <nav class="nav" id="nav" aria-label="{t["menu"]}">{links}</nav>
  <div class="lang" role="group" aria-label="Language / Idioma">{lang}</div>
  <a class="btn btn-red head-call" href="{TEL}" aria-label="{t["call_now"]}">{ICON["phone"]}<span>{PHONE}</span></a>
</div></header>'''


def footer(l):
    t = UI[l]
    links = [(svc(i, l), SERVICES[i][l]["name"]) for i in range(6)] + ([(url("wdo", l), PAGES["wdo"][l]["nav"])] if WDO_LIVE else []) + [(url("commercial", l), PAGES["commercial"][l]["nav"]), (url("contact", l), t["contact"])]
    return f'''<footer class="site-footer"><div class="wrap foot-in">
  <img src="/images/logo-full.jpg" alt="110 Pest Control Services" class="foot-logo" width="900" height="774" loading="lazy">
  <div><p><strong>110 Pest Control Services</strong><br>{LLC}<br>{T[l]["lic"]}<br>{ADDR}</p>
    <p><a href="{TEL}">{PHONE}</a><br><a href="mailto:{MAIL}">{MAIL}</a></p>
    <p class="socials"><a href="https://www.facebook.com/share/1Erh5J9veK/" target="_blank" rel="noopener">{ICON["fb"]}Facebook</a><a href="https://www.instagram.com/110pestcontrol/" target="_blank" rel="noopener">{ICON["ig"]}Instagram</a></p></div>
  <nav class="foot-nav" aria-label="{t["services"]}">{"".join(f'<a href="{u}">{n}</a>' for u, n in links)}</nav>
  <nav class="foot-legal" aria-label="{t["legal"]}">{"".join(f'<a href="{url(k, l)}">{LEGAL[k][l]["nav"]}</a>' for k in LEGAL)}</nav>
  <p class="fine">© <span id="year">2026</span> {LLC}. {T[l]["rights"]}</p>
</div></footer>
<nav class="bar" aria-label="{t["contact"]}"><a href="{TEL}" class="bar-call">{t["mb_call"]}</a><a href="{WA[l]}" class="bar-wa" target="_blank" rel="noopener">WhatsApp</a><a href="{url("contact", l)}" class="bar-quote">{t["mb_quote"]}</a></nav>'''


def page(l, key, title, desc, body, ld=None, index=True, cls=""):
    u = {x: url(key, x) if key != "404" else "/404.html" for x in LANGS}
    e = html.escape
    alts = "".join(f'<link rel="alternate" hreflang="{h}" href="{SITE}{u[x]}">\n' for h, x in (("en", "en"), ("es", "es"), ("x-default", "en"))) if index else ""
    ldj = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>\n' for x in (ld or []))
    return f'''<!doctype html>
<html lang="{l}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta name="theme-color" content="#c4161c">
{'<link rel="canonical" href="' + SITE + u[l] + '">' if index else '<meta name="robots" content="noindex">'}
{alts}<meta property="og:type" content="website">
<meta property="og:url" content="{SITE}{u[l]}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="{SITE}/images/og-house.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/png" sizes="48x48" href="/images/icon-48.png">
<link rel="icon" type="image/png" sizes="96x96" href="/images/icon-96.png">
<link rel="icon" type="image/png" sizes="192x192" href="/images/icon-192.png">
<link rel="apple-touch-icon" href="/images/apple-touch-icon.png">
<link rel="preload" href="/fonts/archivo.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{ver("styles.css")}">
<script>(function(d){{d.classList.add('js');{"var c=document.createElement('canvas'),n=navigator.connection;if(c.getContext('webgl2')&&!matchMedia('(prefers-reduced-motion: reduce)').matches&&!(n&&n.saveData))d.classList.add('is3d')" if key == "home" else ""}}})(document.documentElement)</script>
<script src="{ver("js/site.js")}" defer></script>
{ldj}</head>
<body{f' class="{cls}"' if cls else ""}>
{header(l, key)}
<main id="main">
{body}
</main>
{footer(l)}
</body>
</html>
'''


BIZ = {"@context": "https://schema.org", "@type": "HomeAndConstructionBusiness", "@id": SITE + "/#business", "name": "110 Pest Control Services", "legalName": LLC, "telephone": "+1-786-368-3883", "email": MAIL,
       "image": SITE + "/images/logo-full.jpg", "url": SITE + "/", "address": {"@type": "PostalAddress", "addressLocality": "Hollywood", "addressRegion": "FL", "addressCountry": "US"},
       "areaServed": ["Broward County, FL", "Miami-Dade County, FL", "Palm Beach County, FL", "Key Largo, FL"], "knowsLanguage": ["en", "es"],
       "sameAs": ["https://www.facebook.com/share/1Erh5J9veK/", "https://www.instagram.com/110pestcontrol/"]}
def service_ld(name, u): return [{"@context": "https://schema.org", "@type": "Service", "name": name, "serviceType": "Pest control", "url": SITE + u, "areaServed": BIZ["areaServed"][:2] + ["South Florida"], "provider": {"@type": "HomeAndConstructionBusiness", "@id": BIZ["@id"], "name": BIZ["name"], "telephone": BIZ["telephone"], "url": BIZ["url"]}}]


def form(l):
    n, f = FIELDS[l], T[l]["form"]
    opts = "".join(f'<option data-key="{k}">{(a, b)[l == "es"]}</option>' for k, a, b in CHOICES)
    return f'''<form class="quote" action="https://formsubmit.co/{MAIL}" method="POST">
  <input type="hidden" name="_subject" value="{"New quote request from the website" if l == "en" else "Nueva solicitud de presupuesto (sitio en español)"}"><input type="hidden" name="_template" value="table"><input type="hidden" name="_next" value="{SITE}{url("thanks", l)}">
  <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  <p class="hint">{T[l]["req"]}</p>
  <label>{f[4]}<select name="{n[4]}">{opts}</select></label>
  <label>{f[0]}<input type="text" name="{n[0]}" autocomplete="name" required></label>
  <div class="row"><label>{f[1]}<input type="tel" name="{n[1]}" autocomplete="tel" required></label><label><span>{f[2]} <small>({T[l]["opt"]})</small></span><input type="email" name="{n[2]}" autocomplete="email"></label></div>
  <label><span>{f[3]} <small>({T[l]["opt"]})</small></span><input type="text" name="{n[3]}" autocomplete="postal-code"></label>
  <label><span>{f[5]} <small>({T[l]["opt"]})</small></span><textarea name="{n[5]}" rows="4"></textarea></label>
  <label class="agree"><input type="checkbox" name="{("consent", "consentimiento")[l == "es"]}" value="{T[l]["agreev"]}" required><span>{T[l]["agree"]}</span></label>
  <button type="submit" class="btn btn-red btn-lg">{f[6]}</button>
</form>'''


def contact(l, h="h2"):
    p, t = PAGES["contact"][l], T[l]
    return f'''<section class="contact" id="contact"><div class="wrap contact-in">
  <div><{h}>{p["h1"]}</{h}><p class="lead">{p["lead"]}</p>
    <a class="big-phone" href="{TEL}">{PHONE}</a>{msg(l, False)}
    <dl><dt>{t["email"]}</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd><dt>{t["area"]}</dt><dd>{t["areav"]}</dd><dt>{t["mail"]}</dt><dd>1801 Polk St. Unit #220476<br>Hollywood, FL 33022</dd><dt>{t["co"]}</dt><dd>{LLC}<br>{t["licn"]} #JB500877</dd></dl></div>
  {form(l)}
</div></section>'''


def tiles(l, skip=None, h="h3"):
    return '<ul class="tiles">' + "".join(f'<li><a href="{svc(i, l)}">{toy(TOYS[i])}<{h}>{SERVICES[i][l]["name"]}</{h}><p>{SHORT[l][i]}</p></a></li>' for i in range(6) if i != skip) + "</ul>"


def doors(l):
    return '<div class="doors">' + "".join(f'<a class="door door-{k}" href="{url(k, l)}">{toy(img, 520, alt=ALT[img][l == "es"])}<span><h3>{PAGES[k][l]["h1"]}</h3><p>{PAGES[k][l]["lead"]}</p><b>{UI[l]["learn_more"]} {PAGES[k][l]["short"]}</b></span></a>' for k, img in (("commercial", "building"), ("wdo", "report")) if k in PAGES) + "</div>"


def strip(l, text=None):
    t = UI[l]
    return f'<section class="strip"><div class="wrap"><p>{text or t["band"]}</p><div><a class="btn btn-white btn-lg" href="{TEL}">{t["band_btn"]}</a>{msg(l, False)}</div></div></section>'


def crumbs(l, items):
    t = UI[l]; tr = [(t["home"], url("home", l))] + items
    return f'<nav class="crumbs" aria-label="Breadcrumb">' + " <i>/</i> ".join(f'<a href="{u}">{n}</a>' if u else f'<span aria-current="page">{n}</span>' for n, u in tr) + "</nav>"


def hero(l, trail, h1, lead, img, cta, key):
    return f'''<section class="phero"><div class="wrap phero-in">
  <div>{crumbs(l, trail)}<h1>{h1}</h1><p class="lead">{lead}</p>
    <div class="cta"><a class="btn btn-red btn-lg" href="{TEL}">{UI[l]["call_now"]}</a><a class="btn btn-line btn-lg" href="{quote(l, key)}">{cta}</a></div>{msg(l)}</div>
  <div class="phero-art">{toy(img, 640, True, ALT[img][l == "es"])}</div>
</div></section>'''


def build_service(i, l):
    s, t = SERVICES[i][l], UI[l]
    steps = "".join(f"<li><h3>{a}</h3><p>{b}</p></li>" for a, b in t["steps"])
    body = hero(l, [(t["services"], url("services", l)), (s["name"], None)], s["h1"], s["intro"], TOYS[i], t["free_quote"], SERVICE_KEYS[i]) + f'''
<section class="sec"><div class="wrap two"><div><h2>{s.get("signs_title", t["signs"])}</h2>{ul(s["signs"], "ticks warn" if i != 5 else "ticks")}</div><div><h2>{s.get("tips_title", t["tips"])}</h2>{ul(s["tips"])}</div></div></section>
<section class="sec tint"><div class="wrap"><h2>{t["how_title"]}</h2><ol class="steps">{steps}</ol></div></section>
{strip(l)}
<section class="sec"><div class="wrap"><h2>{t["other"]}</h2>{tiles(l, i)}</div></section>'''
    write(svc(i, l), page(l, i, f'{s["h1"]} | 110 Pest Control', s["intro"].split(". ")[0].rstrip(".") + (f". Free estimates. Call {PHONE}." if l == "en" else f". Presupuestos gratis. Llame al {PHONE}."), body, service_ld(s["name"], svc(i, l))))


def build_focus(k, l):
    p, t = PAGES[k][l], UI[l]
    trail = [(t["services"], url("services", l)), (p["nav"], None)] if k == "wdo" else [(p["nav"], None)]
    body = hero(l, trail, p["h1"], p["lead"], {"wdo": "report", "commercial": "building"}[k], p["cta"], k) + f'''
<section class="sec"><div class="wrap two">{"".join(f"<div><h2>{h}</h2>{ul(x)}</div>" for h, x in p["blocks"])}</div></section>
<section class="aside"><div class="wrap"><h2>{p["aside_t"]}</h2><p>{p["aside"]}</p></div></section>
<section class="sec"><div class="wrap two"><div><h2>{p["order_t"]}</h2>{ul(p["order"], "nums")}<p><a class="btn btn-red btn-lg" href="{quote(l, k)}">{p["cta"]}</a></p></div><div class="note"><h3>{T[l]["note"]}</h3><p>{p["note"]}</p></div></div></section>
{strip(l, p["band"])}'''
    write(p["path"], page(l, k, p["title"], p["desc"], body, service_ld(p["h1"], p["path"])))


def build_services(l):
    p, t = PAGES["services"][l], UI[l]
    body = f'''<section class="phero slim"><div class="wrap">{crumbs(l, [(t["services"], None)])}<h1>{p["h1"]}</h1><p class="lead">{p["lead"]}</p></div></section>
<section class="sec tight"><div class="wrap">{tiles(l, h="h2")}</div></section><section class="sec tint"><div class="wrap"><h2>{HOME[l]["doors_h"]}</h2>{doors(l)}</div></section>{strip(l)}'''
    write(p["path"], page(l, "services", p["title"], p["desc"], body))


def build_simple(l):
    p = PAGES["contact"][l]; write(p["path"], page(l, "contact", p["title"], p["desc"], contact(l, "h1")))
    p = PAGES["thanks"][l]
    write(p["path"], page(l, "thanks", p["title"], p["desc"], f'''<section class="phero"><div class="wrap phero-in"><div><h1>{p["h1"]}</h1><p class="lead">{p["lead"]}</p><div class="cta"><a class="btn btn-red btn-lg" href="{TEL}">{UI[l]["call_now"]}</a><a class="btn btn-line btn-lg" href="{url("home", l)}">{T[l]["back"]}</a></div></div><div class="phero-art">{toy("ladybug", 640, True, ALT["ladybug"][l == "es"])}</div></div></section>''', index=False))


def build_home(l):
    h, t = HOME[l], UI[l]
    pests, chips, spots = [], [], []
    pos = {"rat": (58, 27), "bed": (41, 54), "spider": (78.4, 42), "termite": (50.4, 78), "ant": (30, 89), "roach": (66, 87), "mosq": (93, 77)}
    for pid, target, qk, text in FINDER:
        n, where, line = text[l]
        go = f'<p class="pest-go"><a class="btn btn-lamp" href="{url(target, l)}">{t["learn_more"]} {n.lower()}</a><a href="{quote(l, qk)}">{t["free_quote"]}</a></p>' if target is not None else ""
        pests.append(f'<article class="pest" id="pest-{pid}" data-pest="{pid}"><h3>{n}</h3><p class="where">{where}</p><p>{line}</p>{go}</article>')
        chips.append(f'<button type="button" data-pick="{pid}" aria-pressed="false">{n}</button>')
        spots.append(f'<button type="button" tabindex="-1" aria-hidden="true" data-pick="{pid}" style="left:{pos[pid][0]}%;top:{pos[pid][1]}%"></button>')
    faq = "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q, a in FAQ[l])
    body = f'''<section class="stage" id="stage" data-labels='{html.escape(json.dumps({"on": h["lights_on"], "off": h["lights_off"], "pause": t["motion_off"], "play": t["motion_on"], "names": {f[0]: f[3][l][0] for f in FINDER}}, ensure_ascii=False), quote=True)}'>
  <div class="stage-view">
    <picture class="poster"><source media="(max-width:900px)" srcset="/images/hero-m.webp" width="780" height="1400"><img src="/images/hero.webp" alt="{h["scene"]}" width="1600" height="900" fetchpriority="high"></picture>
    <div class="tag" aria-hidden="true"></div>
    <button class="pause" type="button" hidden>{t["motion_off"]}</button>
  </div>
  <div class="hero-copy"><div class="wrap"><div class="hero-text">
    <h1>{h["h1"]}</h1><p class="lead">{h["lead"]}</p>
    <div class="cta"><a class="btn btn-red btn-lg" href="{TEL}" aria-label="{t["call_now"]}">{t["mb_call"]}<span class="num">{PHONE}</span></a><a class="btn btn-line btn-lg" href="#contact">{t["free_quote"]}</a></div>
    {msg(l)}{ul(h["trust"], "trust")}
  </div></div></div>
  <div class="find"><div class="wrap find-in">
    <div class="find-top"><h2>{h["find_h"]}</h2><p>{h["find_p"]}</p></div>
    <div class="cut">{cutaway()}{"".join(spots)}</div>
    <div class="find-panel" aria-live="polite">
      <article class="pest start on"><h3>{h["find_start_t"]}</h3><p>{h["find_start"]}</p></article>{"".join(pests)}
    </div>
    <div class="find-ctl"><div class="chips">{"".join(chips)}</div><div class="find-row"><button type="button" class="switch" aria-pressed="false">{h["lights_on"]}</button><p class="score"><b>0</b> {h["of"]} 7 {h["found"]}</p></div><a class="skip-find" href="#services">{h["skip"]}</a><p class="done" hidden>{h["find_done"]} <a href="#contact">{t["free_quote"]}</a></p></div>
  </div></div>
</section>
<section class="sec" id="services"><div class="wrap"><h2>{h["svc_h"]}</h2>{tiles(l)}</div></section>
<section class="sec tint"><div class="wrap"><h2>{h["doors_h"]}</h2>{doors(l)}</div></section>
<section class="about" id="about"><div class="wrap">
  <div class="over" role="img" aria-label="110%"><span class="over-bar"><i></i></span><b>110%</b></div>
  <div class="two"><div><h2>{h["about_h"]}</h2><p class="lead">{h["about_p"]}</p>{ul(h["about_list"])}<p>{h["about_team"]}</p></div>
  <div class="bug">{toy("ladybug", 560, alt=ALT["ladybug"][l == "es"])}<h3>{h["bug_h"]}</h3><p>{h["bug_p"]}</p></div></div>
</div></section>
<section class="sec" id="faq"><div class="wrap faq-in"><h2>{h["faq_h"]}</h2><div class="faq">{faq}</div></div></section>
<section class="area"><div class="wrap"><h2>{h["area_h"]}</h2><p>{h["area_p"]}</p>{ul(h["areas"], "areas")}</div></section>
{contact(l)}'''
    ld = [BIZ, {"@context": "https://schema.org", "@type": "WebSite", "name": "110 Pest Control Services", "alternateName": "110 Pest Control", "url": SITE + "/"},
          {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in FAQ[l]]}]
    write(url("home", l), page(l, "home", h["title"], h["desc"], body, ld, cls="home"))


def build_legal(k, l):
    p, t = PAGES[k][l], UI[l]
    def block(x): return "<ul class=\"dots\">" + "".join(f"<li>{i}</li>" for i in x) + "</ul>" if isinstance(x, list) else f"<p>{x}</p>"
    secs = "".join(f"<h2>{h}</h2>" + "".join(block(b) for b in bs) for h, bs in p["s"])
    body = f'''<section class="phero slim"><div class="wrap">{crumbs(l, [(p["nav"], None)])}<h1>{p["h1"]}</h1><p class="lead">{p["lead"]}</p></div></section>
<section class="sec tight"><div class="wrap legal"><p class="updated">{t["updated"]} {UPDATED[l]}</p>{secs}</div></section>'''
    write(p["path"], page(l, k, f'{p["nav"]} | 110 Pest Control Services', p["desc"], body))


def sitemap():
    keys = ["home", "services", *range(6), *(["wdo"] if WDO_LIVE else []), "commercial", "contact", *LEGAL]; out = []
    for k in keys:
        alt = "".join(f'    <xhtml:link rel="alternate" hreflang="{x}" href="{SITE}{url(k, x)}"/>\n' for x in LANGS)
        out += [f"  <url>\n    <loc>{SITE}{url(k, l)}</loc>\n{alt}  </url>" for l in LANGS]
    write("/sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n' + "\n".join(out) + "\n</urlset>\n")
    return len(out)


for l in LANGS:
    build_home(l); build_services(l); build_simple(l)
    for i in range(6): build_service(i, l)
    for k in ("wdo", "commercial"):
        if k in PAGES: build_focus(k, l)
    for k in LEGAL: build_legal(k, l)
t = T["en"]
write("/404.html", page("en", "404", t["nf_t"] + " | 110 Pest Control Services", t["nf_t"], f'<section class="phero"><div class="wrap phero-in"><div><h1>{t["nf_h"]}</h1><p class="lead">{t["nf_p"]}</p><div class="cta"><a class="btn btn-red btn-lg" href="/">{t["back"]}</a><a class="btn btn-line btn-lg" href="/es/" lang="es">En español</a></div></div><div class="phero-art">{toy("roach", 640, True, ALT["roach"][0])}</div></div></section>', index=False))
print("pages in sitemap:", sitemap())
