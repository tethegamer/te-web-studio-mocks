import os, shutil, urllib.parse
ROOT='/workspace/leads/mock-sites'; SITE=ROOT+'/site'; CAND=ROOT+'/cand'
STUDIO="Te' Web Studio"   # placeholder studio name - change here and re-run
DAYS=["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]
def hours_rows(h):
    # h: list of 7 strings Mon..Sun; data-d uses JS getDay (Sun=0)
    out=""
    for i,d in enumerate(DAYS):
        jd=(i+1)%7
        cls=' class="closed"' if h[i]=="Closed" else ''
        out+=f'<tr data-d="{jd}"{cls}><th>{d}</th><td>{h[i]}</td></tr>'
    return out
def maps(name,addr): return "https://www.google.com/maps/search/?api=1&query="+urllib.parse.quote(f"{name} {addr}")
def tel(p): return "tel:+1"+"".join(c for c in p if c.isdigit())
JS="""<script>(function(){var d=new Date().getDay();document.querySelectorAll('tr[data-d]').forEach(function(r){if(+r.dataset.d===d)r.classList.add('today')})})();</script>"""
def head(title,desc,fonts,css):
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><meta name="robots" content="noindex,nofollow">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family={fonts}&display=swap" rel="stylesheet"><style>
*{{box-sizing:border-box;margin:0;padding:0}}html{{scroll-behavior:smooth}}img{{max-width:100%;display:block}}a{{color:inherit}}
.sample{{background:#111;color:#fff;font:12px/1.4 system-ui,sans-serif;text-align:center;padding:7px 10px}}
table{{border-collapse:collapse;width:100%}}
{css}</style></head><body>
<div class="sample">Sample design for {title.split(' | ')[0]} — not their official website. Concept by {STUDIO}.</div>"""
def foot(extra=""):
    return f"""<footer class="foot"><p>Sample design by <strong>{STUDIO}</strong> · Stock photos via Pexels (not the business's photos) · Hours, rating and contact info from public Google Maps listing — confirm before launch.</p>{extra}</footer>{JS}</body></html>"""

def photo(src,alt): return f'<img src="img/{src}" alt="{alt}" loading="lazy">'

SITES={}

# ---------- 1. BANGKOK DOWNTOWN ----------
n="Bangkok Downtown"; a="131 E Innes St, Salisbury, NC 28144"; p="(704) 603-6253"
h=["11 AM–2:30 PM, 4:30–9 PM","Closed","11 AM–2:30 PM, 4:30–9 PM","11 AM–2:30 PM, 4:30–9 PM","11 AM–2:30 PM, 4:30–10 PM","11 AM–2:30 PM, 4:30–10 PM","11 AM–2:30 PM, 4:30–9 PM"]
css="""body{font-family:'Inter',sans-serif;background:#0e1512;color:#eee9dd;line-height:1.6}
h1,h2,h3{font-family:'Playfair Display',serif;font-weight:600}
.hero{min-height:min(88vh,620px);display:flex;align-items:flex-end;background:linear-gradient(180deg,rgba(8,14,11,.35),rgba(8,14,11,.92)),url(img/hero.jpg) center/cover;padding:28px 22px 56px}
.hero .in{max-width:760px;margin:0 auto;width:100%}.eyebrow{letter-spacing:.28em;text-transform:uppercase;font-size:12px;color:#d4b46a}
.hero h1{font-size:clamp(40px,10vw,84px);line-height:1.02;margin:10px 0 14px}.hero p{max-width:520px;color:#d9d4c6}
.rate{display:inline-flex;gap:8px;align-items:center;margin:18px 0;border:1px solid #d4b46a66;border-radius:99px;padding:6px 14px;font-size:14px}.rate b{color:#d4b46a}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn{padding:14px 24px;border-radius:99px;text-decoration:none;font-weight:600;font-size:15px}
.gold{background:#d4b46a;color:#1a1408}.ghost{border:1px solid #d4b46a;color:#d4b46a}
section{padding:64px 22px}.wrap{max-width:980px;margin:0 auto}h2{font-size:clamp(28px,6vw,42px);margin-bottom:10px;color:#f4ecd6}
.lead{color:#b9b5a8;max-width:560px}.cards{display:grid;gap:16px;margin-top:28px}
.card{border:1px solid #2b3a31;background:#141e19;border-radius:16px;overflow:hidden}.card img{height:190px;width:100%;object-fit:cover}.card div{padding:18px}.card h3{font-size:22px;color:#d4b46a}
.card p{color:#b9b5a8;font-size:15px}.note{font-size:12px;color:#7f8a82;margin-top:14px}
.visit{background:#0a100d}.grid2{display:grid;gap:30px}
table th{text-align:left;font-weight:500;color:#b9b5a8;padding:10px 0;width:70px}table td{padding:10px 0;text-align:right}tr{border-bottom:1px solid #22302a}
tr.today{color:#d4b46a;font-weight:600}tr.closed td{color:#8a6f6f}
.mapbtn{margin-top:18px;display:inline-block}
.bar{position:fixed;bottom:0;left:0;right:0;display:flex;gap:1px;z-index:9}.bar a{flex:1;text-align:center;padding:15px;text-decoration:none;font-weight:700;background:#d4b46a;color:#1a1408}.bar a+a{background:#1d2a23;color:#d4b46a}
.foot{padding:28px 22px 90px;text-align:center;font-size:12px;color:#7f8a82;background:#070b09}
@media(min-width:760px){.cards{grid-template-columns:repeat(3,1fr)}.grid2{grid-template-columns:1fr 1fr}.bar{display:none}.foot{padding-bottom:28px}}"""
body=f"""<header class="hero"><div class="in"><div class="eyebrow">Downtown Salisbury · Thai &amp; Sushi</div><h1>{n}</h1>
<p>Asian fusion in the heart of Salisbury — pad Thai, curry and sushi rolls in a warm space with beer &amp; wine.</p>
<div class="rate"><b>★ 4.5</b> from 887 Google reviews</div>
<div class="btns"><a class="btn gold" href="{tel(p)}">Call {p}</a><a class="btn ghost" href="{maps(n,a)}">Get directions</a></div></div></header>
<section><div class="wrap"><h2>Come hungry</h2><p class="lead">Thai favorites and sushi under one roof. Sample menu layout below — your real dishes and prices go here.</p>
<div class="cards"><div class="card">{photo('a.jpg','Noodle dish, stock photo')}<div><h3>Thai Classics</h3><p>Pad Thai, curries and more. <em>(Sample section)</em></p></div></div>
<div class="card">{photo('b.jpg','Plated entree, stock photo')}<div><h3>Chef's Plates</h3><p>Entrées and house specialties. <em>(Sample section)</em></p></div></div>
<div class="card">{photo('c.jpg','Restaurant dining, stock photo')}<div><h3>Sushi Rolls</h3><p>Fresh rolls and sushi favorites. <em>(Sample section)</em></p></div></div></div>
<p class="note">Menu items shown are generic placeholders — only "pad Thai, curry &amp; sushi rolls" come from their public Google listing.</p></div></section>
<section class="visit"><div class="wrap grid2"><div><h2>Visit us</h2><p class="lead">{a}</p><p class="lead">Lunch and dinner service. Closed Tuesdays.</p>
<a class="btn gold mapbtn" href="{maps(n,a)}">Open in Google Maps</a></div><div><h2>Hours</h2><table>{hours_rows(h)}</table></div></div></section>
<nav class="bar"><a href="{tel(p)}">Call now</a><a href="{maps(n,a)}">Directions</a></nav>"""
SITES['bangkok-downtown']=dict(title=f"{n} | Sample website design",desc=f"Sample website design for {n}, Thai and sushi in downtown Salisbury, NC.",fonts="Inter:wght@400;500;600;700&family=Playfair+Display:wght@500;600",css=css,body=body,imgs={'hero.jpg':'p262978','a.jpg':'p2347311','b.jpg':'p1860208','c.jpg':'p3434523'})

# ---------- 2. STAG & DOE ----------
n="Stag & Doe"; a="1770 US-29, China Grove, NC 28023"; p="(704) 857-5080"
h=["Closed","Closed","11 AM–2 PM, 4–10 PM","11 AM–2 PM, 4–10 PM","11 AM–2 PM, 4–10 PM","11 AM–2 PM, 4–10 PM","11 AM–8:30 PM"]
css="""body{font-family:'Lora',serif;background:#f6efe1;color:#2c2118;line-height:1.65}
h1,h2,h3{font-family:'Alfa Slab One',serif;font-weight:400;letter-spacing:.01em}
.top{background:#2f4a36;color:#f6efe1;padding:14px 22px;display:flex;justify-content:space-between;align-items:center;font-family:'Alfa Slab One',serif}
.top a{background:#c4622d;color:#fff;text-decoration:none;padding:9px 16px;border-radius:6px;font-size:14px;font-family:'Lora',serif;font-weight:700}
.hero{display:grid;background:#2f4a36;color:#f6efe1}.hero .txt{padding:44px 22px}.hero img{height:300px;width:100%;object-fit:cover}
.hero h1{font-size:clamp(44px,12vw,92px);line-height:1;margin-bottom:14px}.hero p{max-width:460px;opacity:.9}
.badge{display:inline-block;margin:20px 0;border:2px dashed #e5b567;color:#e5b567;padding:10px 16px;border-radius:8px;font-weight:700}
.cta{display:flex;gap:12px;flex-wrap:wrap}.b{padding:14px 22px;border-radius:6px;font-weight:700;text-decoration:none}.o{background:#c4622d;color:#fff}.l{border:2px solid #f6efe1;color:#f6efe1}
section{padding:60px 22px}.wrap{max-width:960px;margin:0 auto}h2{font-size:clamp(28px,6vw,40px);color:#2f4a36;margin-bottom:12px}
.three{display:grid;gap:16px;margin-top:24px}.box{background:#fff;border:2px solid #2f4a36;border-radius:10px;padding:22px;box-shadow:6px 6px 0 #2f4a36}.box h3{font-size:20px;color:#c4622d;margin-bottom:6px}
.pic{display:grid;gap:12px;margin-top:30px}.pic img{height:230px;width:100%;object-fit:cover;border-radius:10px;border:2px solid #2f4a36}
.band{background:#e5d5b0}table th{text-align:left;padding:9px 0;width:70px}table td{text-align:right}tr{border-bottom:1px dotted #8a7550}tr.today{background:#fff3cf;font-weight:700}tr.closed td{color:#9a3d1f}
.g2{display:grid;gap:28px}.foot{background:#2c2118;color:#cbbd9c;padding:28px 22px 90px;text-align:center;font-size:12px}
.bar{position:fixed;bottom:0;left:0;right:0;display:flex;z-index:9}.bar a{flex:1;text-align:center;padding:15px;font-weight:700;text-decoration:none;background:#c4622d;color:#fff}.bar a+a{background:#2f4a36}
@media(min-width:760px){.hero{grid-template-columns:1.1fr 1fr}.hero img{height:100%}.three{grid-template-columns:repeat(3,1fr)}.pic{grid-template-columns:1fr 1fr}.g2{grid-template-columns:1fr 1fr}.bar{display:none}.foot{padding-bottom:28px}}"""
body=f"""<div class="top"><span>{n}</span><a href="{tel(p)}">Call</a></div>
<header class="hero"><div class="txt"><h1>{n}</h1><p>Sit-down dining in China Grove, North Carolina. Wednesday through Sunday — lunch, dinner and Sunday supper.</p>
<div class="badge">★ 4.5 · 776 Google reviews</div><div class="cta"><a class="b o" href="{tel(p)}">Call {p}</a><a class="b l" href="{maps(n,a)}">Directions</a></div></div>{photo('hero.jpg','Friends sharing a meal, stock photo')}</header>
<section><div class="wrap"><h2>Pull up a chair</h2><p>A one-page site that tells people who you are, what's on the table and when you're open — easy to read on any phone. <em>(Sample copy — your story goes here.)</em></p>
<div class="three"><div class="box"><h3>Lunch</h3><p>Wed–Sat, 11 AM–2 PM</p></div><div class="box"><h3>Dinner</h3><p>Wed–Sat, 4–10 PM</p></div><div class="box"><h3>Sunday</h3><p>11 AM–8:30 PM</p></div></div>
<div class="pic">{photo('a.jpg','Restaurant interior, stock photo')}{photo('b.jpg','Dining room, stock photo')}</div></div></section>
<section class="band"><div class="wrap g2"><div><h2>Find us</h2><p>{a}</p><p>Closed Monday &amp; Tuesday.</p><p style="margin-top:16px"><a class="b o" href="{maps(n,a)}">Open in Google Maps</a></p></div><div><h2>Hours</h2><table>{hours_rows(h)}</table></div></div></section>
<nav class="bar"><a href="{tel(p)}">Call now</a><a href="{maps(n,a)}">Directions</a></nav>"""
SITES['stag-and-doe']=dict(title=f"{n} | Sample website design",desc=f"Sample website design for {n} in China Grove, NC.",fonts="Alfa+Slab+One&family=Lora:wght@400;700",css=css,body=body,imgs={'hero.jpg':'p5638732','a.jpg':'p2290070','b.jpg':'p1126728'})

# ---------- 3. MR BURRITO ----------
n="Mr. Burrito Mexican Grill"; a="1127 S Cannon Blvd, Kannapolis, NC 28083"; p="(704) 925-8394"
h=["11 AM–9 PM","11 AM–9 PM","11 AM–9 PM","11 AM–9 PM","11 AM–10 PM","11 AM–10 PM","11 AM–9 PM"]
css="""body{font-family:'Poppins',sans-serif;background:#fff8e7;color:#1d1a16;line-height:1.55}
h1,h2,h3{font-family:'Fredoka',sans-serif;font-weight:700}
.hero{background:#e63b2e;color:#fff;position:relative;overflow:hidden;padding:40px 22px 90px}
.hero:after{content:"";position:absolute;left:0;right:0;bottom:-1px;height:60px;background:#fff8e7;clip-path:polygon(0 100%,100% 0,100% 100%)}
.hero .in{max-width:980px;margin:0 auto;display:grid;gap:26px;position:relative;z-index:1}
.tag{display:inline-block;background:#ffc93c;color:#1d1a16;font-weight:700;border-radius:99px;padding:6px 14px;font-size:13px;transform:rotate(-2deg)}
h1{font-size:clamp(42px,11vw,86px);line-height:.98;margin:12px 0}.hero p{max-width:440px}
.hero img{border-radius:22px;border:5px solid #ffc93c;transform:rotate(2deg);height:260px;width:100%;object-fit:cover;box-shadow:0 14px 0 #00000026}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin-top:20px}.btn{padding:15px 24px;border-radius:14px;text-decoration:none;font-weight:700;border:3px solid #1d1a16}.y{background:#ffc93c;color:#1d1a16}.w{background:#fff;color:#1d1a16}
.stars{margin-top:18px;font-weight:600}section{padding:56px 22px}.wrap{max-width:980px;margin:0 auto}h2{font-size:clamp(30px,7vw,46px);color:#e63b2e;margin-bottom:10px}
.tiles{display:grid;gap:14px;margin-top:22px}.tile{background:#fff;border:3px solid #1d1a16;border-radius:18px;padding:20px;box-shadow:6px 6px 0 #1d1a16}.tile h3{font-size:24px}.tile:nth-child(2){background:#bff0e0}.tile:nth-child(3){background:#ffe29a}
.ph{margin-top:26px}.ph img{height:230px;width:100%;object-fit:cover;border-radius:18px;border:3px solid #1d1a16}
.hrs{background:#0f7a68;color:#fff}.hrs h2{color:#ffc93c}.g2{display:grid;gap:26px}table th{text-align:left;padding:9px 0;width:70px}table td{text-align:right}tr{border-bottom:2px dashed #ffffff55}tr.today{background:#ffc93c;color:#1d1a16;font-weight:700}
.hrs .btn{margin-top:14px;display:inline-block}.foot{background:#1d1a16;color:#d8cfbd;padding:28px 22px 90px;text-align:center;font-size:12px}
.bar{position:fixed;bottom:0;left:0;right:0;display:flex;z-index:9}.bar a{flex:1;text-align:center;padding:16px;font-weight:700;text-decoration:none;background:#ffc93c;color:#1d1a16;border-top:3px solid #1d1a16}.bar a+a{background:#e63b2e;color:#fff}
@media(min-width:760px){.hero .in{grid-template-columns:1.1fr 1fr;align-items:center}.tiles{grid-template-columns:repeat(3,1fr)}.ph img{height:320px}.g2{grid-template-columns:1fr 1fr}.bar{display:none}.foot{padding-bottom:28px}}"""
body=f"""<header class="hero"><div class="in"><div><span class="tag">Kannapolis · Mexican Grill</span><h1>{n}</h1><p>Burritos, Mexican favorites and a whole lot of flavor — open 7 days a week on S Cannon Blvd.</p>
<div class="stars">★ 4.7 · 485 Google reviews</div><div class="btns"><a class="btn y" href="{tel(p)}">Call to order {p}</a><a class="btn w" href="{maps(n,a)}">Directions</a></div></div>{photo('hero.jpg','Burrito, stock photo')}</div></header>
<section><div class="wrap"><h2>What's cooking</h2><p>Sample menu sections — swap in your real items, prices and online-ordering link.</p>
<div class="tiles"><div class="tile"><h3>Burritos</h3><p>Big, loaded and made to order.</p></div><div class="tile"><h3>Tacos &amp; Plates</h3><p>Classic Mexican plates.</p></div><div class="tile"><h3>Sides &amp; Drinks</h3><p>Chips, salsa and more.</p></div></div>
<div class="ph">{photo('a.jpg','Fresh peppers and tomatoes, stock photo')}</div></div></section>
<section class="hrs"><div class="wrap g2"><div><h2>Hours</h2><table>{hours_rows(h)}</table></div><div><h2>Find us</h2><p>{a}</p><a class="btn y" href="{maps(n,a)}">Open in Google Maps</a></div></div></section>
<nav class="bar"><a href="{tel(p)}">Call to order</a><a href="{maps(n,a)}">Directions</a></nav>"""
SITES['mr-burrito']=dict(title=f"{n} | Sample website design",desc=f"Sample website design for {n} in Kannapolis, NC.",fonts="Fredoka:wght@500;700&family=Poppins:wght@400;600",css=css,body=body,imgs={'hero.jpg':'p461198','a.jpg':'p1565982'})

# ---------- 4. JIMMIE'S ----------
n="Jimmie's Restaurant"; a="614 US-29, China Grove, NC 28023"; p="(704) 857-1411"
h=["4 AM–2 PM"]*5+["4–11 AM","4 AM–2 PM"]
css="""body{font-family:'Nunito',sans-serif;background:#fffaf0;color:#222;line-height:1.6}
h1,h2{font-family:'Pacifico',cursive;font-weight:400}h3{font-family:'Nunito',sans-serif;font-weight:800}
.checks{height:14px;background:repeating-linear-gradient(90deg,#c8372d 0 20px,#fffaf0 20px 40px)}
.hero{text-align:center;padding:42px 22px 30px;background:#1f4b7a;color:#fffaf0}
.early{display:inline-block;background:#fffaf0;color:#c8372d;font-weight:800;border-radius:6px;padding:6px 14px;letter-spacing:.08em;text-transform:uppercase;font-size:13px}
.hero h1{font-size:clamp(46px,13vw,96px);line-height:1.05;margin:14px 0}.hero p{max-width:520px;margin:0 auto 18px}
.btns{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}.btn{padding:14px 24px;border-radius:99px;text-decoration:none;font-weight:800}.r{background:#c8372d;color:#fff}.c{background:#fffaf0;color:#1f4b7a}
.rating{margin-top:16px;font-weight:700}.pics{display:grid;gap:0}.pics img{height:230px;width:100%;object-fit:cover}
section{padding:54px 22px}.wrap{max-width:900px;margin:0 auto}h2{font-size:clamp(32px,8vw,48px);color:#c8372d;margin-bottom:10px}
.menu{display:grid;gap:14px;margin-top:22px}.dish{background:#fff;border:2px dashed #1f4b7a;border-radius:14px;padding:18px}.dish h3{color:#1f4b7a;font-size:20px}
.ticket{background:#fff;border:3px solid #1f4b7a;border-radius:16px;padding:22px;position:relative}.ticket:before{content:"";position:absolute;inset:6px;border:1px dashed #c8372d;border-radius:12px;pointer-events:none}
table th{text-align:left;padding:9px 0;width:70px;color:#1f4b7a}table td{text-align:right}tr{border-bottom:1px solid #eee}tr.today{background:#fff0c2;font-weight:800}
.g2{display:grid;gap:26px}.foot{background:#1f4b7a;color:#cdd9e8;padding:28px 22px 90px;text-align:center;font-size:12px}
.bar{position:fixed;bottom:0;left:0;right:0;display:flex;z-index:9}.bar a{flex:1;text-align:center;padding:16px;font-weight:800;text-decoration:none;background:#c8372d;color:#fff}.bar a+a{background:#fffaf0;color:#1f4b7a}
@media(min-width:760px){.pics{grid-template-columns:1fr 1fr 1fr}.menu{grid-template-columns:repeat(3,1fr)}.g2{grid-template-columns:1fr 1fr}.bar{display:none}.foot{padding-bottom:28px}}"""
body=f"""<div class="checks"></div><header class="hero"><span class="early">Opens at 4 AM · Breakfast spot</span><h1>{n}</h1>
<p>Early-morning breakfast and weekday lunch on US-29 in China Grove. Open seven days a week.</p>
<div class="btns"><a class="btn r" href="{tel(p)}">Call {p}</a><a class="btn c" href="{maps(n,a)}">Get directions</a></div><div class="rating">★ 4.5 · 364 Google reviews</div></header>
<div class="pics">{photo('a.jpg','Pancakes, stock photo')}{photo('b.jpg','Eggs and avocado toast, stock photo')}{photo('c.jpg','Coffee shop interior, stock photo')}</div>
<section><div class="wrap"><h2>Rise &amp; shine</h2><p>Sample menu sections — your real breakfast and lunch menu goes here.</p>
<div class="menu"><div class="dish"><h3>Breakfast</h3><p>Eggs, pancakes and morning favorites.</p></div><div class="dish"><h3>Lunch</h3><p>Weekday lunch plates.</p></div><div class="dish"><h3>Coffee &amp; Sides</h3><p>The little extras.</p></div></div></div></section>
<section style="background:#f2e8d0"><div class="wrap g2"><div class="ticket"><h2>Hours</h2><table>{hours_rows(h)}</table></div><div><h2>Come on by</h2><p>{a}</p><p style="margin:12px 0 18px">Doors open at 4 AM — early birds welcome.</p><a class="btn r" href="{maps(n,a)}">Open in Google Maps</a></div></div></section>
<div class="checks"></div><nav class="bar"><a href="{tel(p)}">Call now</a><a href="{maps(n,a)}">Directions</a></nav>"""
SITES['jimmies-restaurant']=dict(title=f"{n} | Sample website design",desc=f"Sample website design for {n}, breakfast in China Grove, NC.",fonts="Nunito:wght@400;700;800&family=Pacifico",css=css,body=body,imgs={'a.jpg':'p376464','b.jpg':'p566566','c.jpg':'p1126728'})

# ---------- 5. BRIAN'S GRILL ----------
n="Brian's Grill"; a="111 N Main St, China Grove, NC 28023"; p="(704) 857-2857"
h=["Closed","7 AM–2:45 PM","7 AM–2:45 PM","7 AM–2:45 PM","7 AM–2:45 PM","8 AM–2:45 PM","Closed"]
css="""body{font-family:'Roboto',sans-serif;background:#141414;color:#f2f2f2;line-height:1.55}
h1,h2,h3{font-family:'Oswald',sans-serif;text-transform:uppercase;letter-spacing:.02em;font-weight:700}
.hero{min-height:min(84vh,600px);display:flex;flex-direction:column;justify-content:space-between;background:linear-gradient(90deg,rgba(20,20,20,.95) 20%,rgba(20,20,20,.35)),url(img/hero.jpg) center/cover;padding:22px}
.nav{display:flex;justify-content:space-between;align-items:center;font-family:'Oswald',sans-serif;text-transform:uppercase;letter-spacing:.1em;color:#ffb81c}.nav a{background:#ffb81c;color:#141414;text-decoration:none;padding:9px 16px;font-weight:700}
.hero h1{font-size:clamp(54px,16vw,140px);line-height:.9;color:#fff;max-width:760px}.hero h1 span{color:#ffb81c}.hero p{max-width:420px;margin:16px 0;color:#ddd}
.pill{display:inline-block;border:2px solid #ffb81c;color:#ffb81c;padding:6px 12px;font-family:'Oswald',sans-serif;text-transform:uppercase;letter-spacing:.08em;font-size:14px}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin-top:18px}.btn{padding:14px 26px;text-decoration:none;font-family:'Oswald',sans-serif;text-transform:uppercase;letter-spacing:.08em;font-weight:700}.a{background:#ffb81c;color:#141414}.o{border:2px solid #fff;color:#fff}
.stats{display:grid;grid-template-columns:repeat(3,1fr);background:#ffb81c;color:#141414;text-align:center;padding:22px 8px}.stats b{display:block;font-family:'Oswald',sans-serif;font-size:clamp(24px,7vw,40px)}.stats span{font-size:12px;text-transform:uppercase;letter-spacing:.08em}
section{padding:56px 22px}.wrap{max-width:960px;margin:0 auto}h2{font-size:clamp(32px,8vw,52px);color:#ffb81c;margin-bottom:10px}
.split{display:grid;gap:22px}.split img{height:280px;width:100%;object-fit:cover}.items{display:grid;gap:12px;margin-top:20px}.item{border-left:5px solid #ffb81c;background:#1f1f1f;padding:16px 18px}.item h3{font-size:20px}
.light{background:#fff;color:#141414}.light h2{color:#141414}table th{text-align:left;padding:10px 0;width:70px;font-family:'Oswald',sans-serif;text-transform:uppercase}table td{text-align:right}tr{border-bottom:1px solid #ddd}tr.today{background:#ffb81c;font-weight:700}tr.closed td{color:#b3261e}
.g2{display:grid;gap:26px}.foot{background:#000;color:#999;padding:28px 22px 90px;text-align:center;font-size:12px}
.bar{position:fixed;bottom:0;left:0;right:0;display:flex;z-index:9}.bar a{flex:1;text-align:center;padding:16px;font-family:'Oswald',sans-serif;text-transform:uppercase;letter-spacing:.1em;font-weight:700;text-decoration:none;background:#ffb81c;color:#141414}.bar a+a{background:#fff}
@media(min-width:760px){.split{grid-template-columns:1fr 1fr;align-items:center}.items{grid-template-columns:1fr 1fr}.g2{grid-template-columns:1fr 1fr}.bar{display:none}.foot{padding-bottom:28px}}"""
body=f"""<header class="hero"><div class="nav"><span>China Grove, NC</span><a href="{tel(p)}">Call</a></div>
<div><span class="pill">Burgers · Breakfast · Lunch</span><h1>Brian's <span>Grill</span></h1><p>A downtown China Grove grill on N Main St. Open Tuesday through Saturday for breakfast and lunch.</p>
<div class="btns"><a class="btn a" href="{tel(p)}">Call {p}</a><a class="btn o" href="{maps(n,a)}">Directions</a></div></div></header>
<div class="stats"><div><b>4.7★</b><span>Google rating</span></div><div><b>360</b><span>Reviews</span></div><div><b>Tue–Sat</b><span>Open</span></div></div>
<section><div class="wrap split"><div><h2>On the grill</h2><p>Sample menu sections — your real burgers, sides and daily specials go here.</p>
<div class="items"><div class="item"><h3>Burgers</h3><p>Hand-built and hot off the flat top.</p></div><div class="item"><h3>Breakfast</h3><p>Start the day right.</p></div><div class="item"><h3>Sides &amp; Drinks</h3><p>Fries, shakes and more.</p></div></div></div>{photo('hero.jpg','Burger and fries, stock photo')}</div></section>
<section class="light"><div class="wrap g2"><div><h2>Hours</h2><table>{hours_rows(h)}</table></div><div><h2>Visit</h2><p>{a}</p><p style="margin:12px 0 18px">Closed Sunday &amp; Monday.</p>{photo('a.jpg','Cheeseburger, stock photo')}<p style="margin-top:16px"><a class="btn a" href="{maps(n,a)}">Open in Google Maps</a></p></div></div></section>
<nav class="bar"><a href="{tel(p)}">Call now</a><a href="{maps(n,a)}">Directions</a></nav>"""
SITES['brians-grill']=dict(title=f"{n} | Sample website design",desc=f"Sample website design for {n}, burgers in downtown China Grove, NC.",fonts="Oswald:wght@500;700&family=Roboto:wght@400;500",css=css,body=body,imgs={'hero.jpg':'p70497','a.jpg':'p1633578'})


# ---------- 6. DANNY'S PLACE ----------
n="Danny's Place"; a="603 W Main St, Rockwell, NC 28138"; p="(704) 279-7979"
h=["6 AM–9 PM","6 AM–9 PM","6 AM–9 PM","6 AM–9 PM","6 AM–9 PM","7 AM–9 PM","8 AM–9 PM"]
css="""body{font-family:'Source Sans 3',sans-serif;background:#fbf3e4;color:#1c1410;line-height:1.55}
h1,h2,h3{font-family:'Alfa Slab One',serif;font-weight:400}
.hero{min-height:min(88vh,620px);display:flex;align-items:flex-end;background:linear-gradient(180deg,rgba(40,10,8,.15),rgba(40,10,8,.88)),url(img/hero.jpg) center/cover;padding:28px 22px 56px;color:#fbf3e4}
.hero .in{max-width:760px;margin:0 auto;width:100%}.eyebrow{letter-spacing:.22em;text-transform:uppercase;font-size:12px;color:#e6b325}
.hero h1{font-size:clamp(42px,11vw,86px);line-height:.95;margin:10px 0 14px}.hero p{max-width:520px;color:#f3e4c8}
.rate{display:inline-flex;gap:8px;align-items:center;margin:16px 0;background:#8b1e1e;border-radius:4px;padding:6px 14px;font-size:14px;font-weight:600}.rate b{color:#e6b325}
.btns{display:flex;gap:12px;flex-wrap:wrap}.btn{padding:14px 24px;border-radius:4px;text-decoration:none;font-weight:700;font-size:15px}
.red{background:#8b1e1e;color:#fff}.ghost{border:2px solid #e6b325;color:#e6b325}
section{padding:64px 22px}.wrap{max-width:980px;margin:0 auto}h2{font-size:clamp(26px,5.5vw,40px);margin-bottom:10px;color:#8b1e1e}
.lead{color:#5c4a3a;max-width:560px}.cards{display:grid;gap:16px;margin-top:28px}
.card{background:#fff;border:1px solid #ead9c0;border-radius:8px;overflow:hidden;box-shadow:0 1px 0 #0001}.card img{height:190px;width:100%;object-fit:cover}.card div{padding:18px}.card h3{font-size:22px;color:#8b1e1e}
.card p{color:#5c4a3a;font-size:15px}.note{font-size:12px;color:#8a7460;margin-top:14px}
.visit{background:#2a1410;color:#fbf3e4}.visit h2{color:#e6b325}
.grid2{display:grid;gap:30px}
table th{text-align:left;font-weight:600;color:#c9b8a0;padding:10px 0;width:70px}table td{padding:10px 0;text-align:right}tr{border-bottom:1px solid #4a2a24}
tr.today{color:#e6b325;font-weight:700}tr.closed td{color:#c98989}
.bar{position:fixed;bottom:0;left:0;right:0;display:flex;gap:0;z-index:9}.bar a{flex:1;text-align:center;padding:15px;text-decoration:none;font-weight:700;background:#8b1e1e;color:#fff}.bar a+a{background:#e6b325;color:#1c1410}
.foot{padding:28px 22px 90px;text-align:center;font-size:12px;color:#8a7460;background:#f3e6d0}
@media(min-width:760px){.cards{grid-template-columns:repeat(3,1fr)}.grid2{grid-template-columns:1fr 1fr}.bar{display:none}.foot{padding-bottom:28px}}"""
body=f"""<header class="hero"><div class="in"><div class="eyebrow">Rockwell, NC · Pizza · Chicken · Subs</div><h1>Danny's Place</h1>
<p>A Rockwell regular for pizza, fried chicken, potato wedges and subs — open early, and open through 9 PM.</p>
<div class="rate"><b>★ 4.5</b> from 442 Google reviews</div>
<div class="btns"><a class="btn red" href="{tel(p)}">Call {p}</a><a class="btn ghost" href="{maps(n,a)}">Get directions</a></div></div></header>
<section><div class="wrap"><h2>What's on the counter</h2><p class="lead">Sample menu sections — your real pizza, chicken, wedges, subs and daily specials go here.</p>
<div class="cards"><div class="card">{photo('hero.jpg','Pizza slice, stock photo')}<div><h3>Pizza</h3><p>By the slice or the pie. <em>(Sample section)</em></p></div></div>
<div class="card">{photo('a.jpg','Fried chicken tenders, stock photo')}<div><h3>Chicken &amp; wedges</h3><p>The order locals keep coming back for. <em>(Sample section)</em></p></div></div>
<div class="card">{photo('b.jpg','Sub sandwich, stock photo')}<div><h3>Subs</h3><p>Grab-and-go or eat in. <em>(Sample section)</em></p></div></div></div>
<p class="note">Photos are stock images for this sample, not from Danny's Place. Dine-in and takeout.</p></div></section>
<section class="visit"><div class="wrap grid2"><div><h2>Hours</h2><table>{hours_rows(h)}</table></div>
<div><h2>Visit</h2><p>{a}</p><p style="margin:12px 0">Open every day — early mornings through 9 PM.</p>
<a class="btn red" href="{maps(n,a)}">Open in Google Maps</a></div></div></section>
<nav class="bar"><a href="{tel(p)}">Call now</a><a href="{maps(n,a)}">Directions</a></nav>"""
SITES['dannys-place']=dict(title=f"{n} | Sample website design",desc=f"Sample website design for {n}, pizza and chicken in Rockwell, NC.",fonts="Alfa+Slab+One&family=Source+Sans+3:wght@400;600;700",css=css,body=body,imgs={'hero.jpg':'p1653877','a.jpg':'p1059943','b.jpg':'p1603901'})

# ---------- 7. ROCKWELL CAFE ----------
n="Rockwell Cafe"; a="203 W Main St, Rockwell, NC 28138"; p="(704) 209-1048"
h=["6:30 AM–2:30 PM","Closed","6:30 AM–2:30 PM","6:30 AM–2:30 PM","6:30 AM–2:30 PM","6:30 AM–2:30 PM","6:30 AM–2:30 PM"]
css="""body{font-family:'Outfit',sans-serif;background:#f4efe6;color:#2a241c;line-height:1.6}
h1,h2,h3{font-family:'Fraunces',serif;font-weight:600}
.top{background:#3d5c4a;color:#f4efe6;padding:10px 22px;text-align:center;font-size:13px;letter-spacing:.04em}
.hero{display:grid;gap:0;background:#f4efe6}
.hero-copy{padding:36px 22px 28px}.hero-copy .in{max-width:520px;margin:0 auto}
.eyebrow{letter-spacing:.2em;text-transform:uppercase;font-size:11px;color:#3d5c4a;font-weight:600}
.hero h1{font-size:clamp(40px,9vw,68px);line-height:1.05;margin:10px 0 14px;color:#2a241c}
.hero p{color:#5a5146;max-width:460px}
.hero img{width:100%;height:min(52vh,420px);object-fit:cover}
.rate{margin:16px 0;font-size:14px}.rate b{color:#3d5c4a}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin-top:8px}.btn{padding:14px 22px;border-radius:999px;text-decoration:none;font-weight:600;font-size:15px}
.sage{background:#3d5c4a;color:#fff}.line{border:1.5px solid #3d5c4a;color:#3d5c4a}.gold{background:#e8c872;color:#2a241c}
section{padding:64px 22px}.wrap{max-width:980px;margin:0 auto}h2{font-size:clamp(28px,5.5vw,40px);margin-bottom:10px;color:#3d5c4a}
.lead{color:#5a5146;max-width:560px}
.menu{display:grid;gap:0;margin-top:28px;border-top:1px solid #d9d0c3}
.item{padding:20px 0;border-bottom:1px solid #d9d0c3}.item h3{font-size:22px;margin-bottom:4px}.item p{color:#5a5146}
.photos{display:grid;gap:12px;margin-top:28px}.photos img{width:100%;height:220px;object-fit:cover;border-radius:12px}
.visit{background:#3d5c4a;color:#f4efe6}.visit h2{color:#e8c872}
.grid2{display:grid;gap:30px}
table th{text-align:left;font-weight:500;color:#c9d6ce;padding:10px 0;width:70px}table td{padding:10px 0;text-align:right}tr{border-bottom:1px solid #4e705c}
tr.today{color:#e8c872;font-weight:700}tr.closed td{color:#e8b4b4}
.note{font-size:12px;color:#8a7f70;margin-top:16px}
.bar{position:fixed;bottom:0;left:0;right:0;display:flex;z-index:9}.bar a{flex:1;text-align:center;padding:15px;text-decoration:none;font-weight:700;background:#3d5c4a;color:#fff}.bar a+a{background:#e8c872;color:#2a241c}
.foot{padding:28px 22px 90px;text-align:center;font-size:12px;color:#8a7f70;background:#eae3d6}
@media(min-width:800px){.hero{grid-template-columns:1fr 1fr;align-items:stretch}.hero-copy{display:flex;align-items:center;padding:56px 40px}.hero img{height:100%;min-height:520px;max-height:620px}.photos{grid-template-columns:1fr 1fr}.grid2{grid-template-columns:1fr 1fr}.bar{display:none}.foot{padding-bottom:28px}}"""
body=f"""<div class="top">Breakfast &amp; lunch on W Main St · Closed Tuesday</div>
<header class="hero"><div class="hero-copy"><div class="in"><div class="eyebrow">Hometown cafe · Rockwell</div><h1>Rockwell Cafe</h1>
<p>Down-home breakfast and lunch — eggs and coffee in the morning, burgers and pit-cooked BBQ when lunch rolls around.</p>
<div class="rate"><b>★ 4.6</b> from 324 Google reviews</div>
<div class="btns"><a class="btn sage" href="{tel(p)}">Call {p}</a><a class="btn line" href="{maps(n,a)}">Get directions</a></div></div></div>
{photo('hero.jpg','Breakfast plate with eggs and toast, stock photo')}</header>
<section><div class="wrap"><h2>From the kitchen</h2><p class="lead">Sample menu sections — your real breakfast plates, lunch specials, BBQ and burgers go here.</p>
<div class="menu"><div class="item"><h3>Breakfast</h3><p>Morning plates, coffee and the usual sides. <em>(Sample section)</em></p></div>
<div class="item"><h3>Lunch</h3><p>Burgers, sandwiches and daily specials. <em>(Sample section)</em></p></div>
<div class="item"><h3>Pit-cooked BBQ</h3><p>Hometown BBQ and burgers. <em>(Sample section)</em></p></div></div>
<div class="photos">{photo('a.jpg','Cup of coffee, stock photo')}{photo('b.jpg','Cheeseburger, stock photo')}</div>
<p class="note">Photos are stock images for this sample, not from Rockwell Cafe. Dine-in, takeout and a drive-through window.</p></div></section>
<section class="visit"><div class="wrap grid2"><div><h2>Hours</h2><table>{hours_rows(h)}</table><p style="margin-top:14px">Closed Tuesday. Open 6:30 AM–2:30 PM the rest of the week.</p></div>
<div><h2>Visit</h2><p>{a}</p><p style="margin:14px 0 18px"></p>
<a class="btn gold" href="{maps(n,a)}">Open in Google Maps</a></div></div></section>
<nav class="bar"><a href="{tel(p)}">Call now</a><a href="{maps(n,a)}">Directions</a></nav>"""
SITES['rockwell-cafe']=dict(title=f"{n} | Sample website design",desc=f"Sample website design for {n}, a hometown breakfast and lunch cafe in Rockwell, NC.",fonts="Fraunces:wght@500;600;700&family=Outfit:wght@400;500;600;700",css=css,body=body,imgs={'hero.jpg':'p103124','a.jpg':'p312418','b.jpg':'p1556698'})

# ---------- 8. LITTLE'S 24 HOUR TRUCK & TRAILER REPAIR ----------
n="Little's 24 Hour Truck & Trailer Repair"; a="1845 N Cannon Blvd, Kannapolis, NC 28083"; p="(704) 967-7816"
h=["Open 24 hours","Open 24 hours","Open 24 hours","Open 24 hours","Open 24 hours","Open 24 hours","Open 24 hours"]
css="""body{font-family:'IBM Plex Sans',sans-serif;background:#0c0d0f;color:#e9edf1;line-height:1.55}
h1,h2,h3{font-family:'Teko',sans-serif;font-weight:600;letter-spacing:.02em}
.stripe{background:#ffb703;color:#111;text-align:center;font-weight:800;letter-spacing:.16em;text-transform:uppercase;font-size:13px;padding:8px 12px}
.hero{min-height:min(80vh,580px);display:flex;align-items:flex-end;background:linear-gradient(180deg,rgba(12,13,15,.25),rgba(12,13,15,.92)),url(img/hero.jpg) center/cover;padding:28px 22px 48px}
.hero .in{max-width:900px;margin:0 auto;width:100%}
.hero h1{font-size:clamp(42px,10vw,80px);line-height:.9;text-transform:uppercase;margin:6px 0 10px}
.hero h1 span{color:#ffb703}.hero p{max-width:540px;color:#c5cbd3}
.phone{display:inline-block;margin:18px 0 8px;font-family:'Teko',sans-serif;font-size:clamp(28px,7vw,48px);font-weight:600;color:#ffb703;text-decoration:none;letter-spacing:.04em}
.btns{display:flex;gap:12px;flex-wrap:wrap;margin-top:10px}.btn{padding:14px 24px;text-decoration:none;font-weight:700;font-size:15px;border-radius:2px}
.amber{background:#ffb703;color:#111}.ghost{border:2px solid #ffb703;color:#ffb703}
.stats{display:grid;grid-template-columns:repeat(3,1fr);background:#16181c;border-top:1px solid #2a2e34;border-bottom:1px solid #2a2e34}
.stats div{padding:18px 10px;text-align:center;border-right:1px solid #2a2e34}.stats div:last-child{border:0}
.stats b{display:block;font-family:'Teko',sans-serif;font-size:28px;color:#ffb703;line-height:1}.stats span{font-size:12px;color:#9aa3ad}
section{padding:64px 22px}.wrap{max-width:980px;margin:0 auto}h2{font-size:clamp(28px,6vw,44px);margin-bottom:10px;text-transform:uppercase}
.lead{color:#9aa3ad;max-width:560px}
.tiles{display:grid;gap:14px;margin-top:28px}
.tile{background:#16181c;border:1px solid #2a2e34;padding:22px}.tile h3{font-size:26px;color:#ffb703;margin-bottom:6px}.tile p{color:#9aa3ad;font-size:15px}
.split{display:grid;gap:28px;align-items:center}.split img{width:100%;height:260px;object-fit:cover;border:1px solid #2a2e34}
table th{text-align:left;font-weight:500;color:#9aa3ad;padding:10px 0;width:70px}table td{padding:10px 0;text-align:right}tr{border-bottom:1px solid #2a2e34}
tr.today{color:#ffb703;font-weight:700}
.note{font-size:12px;color:#6d737b;margin-top:14px}
.bar{position:fixed;bottom:0;left:0;right:0;display:flex;z-index:9}.bar a{flex:1;text-align:center;padding:15px;text-decoration:none;font-weight:800;background:#ffb703;color:#111;letter-spacing:.04em}.bar a+a{background:#16181c;color:#ffb703}
.foot{padding:28px 22px 90px;text-align:center;font-size:12px;color:#6d737b;background:#07080a}
@media(min-width:760px){.tiles{grid-template-columns:repeat(2,1fr)}.split{grid-template-columns:1.1fr .9fr}.bar{display:none}.foot{padding-bottom:28px}}"""
body=f"""<div class="stripe">Open 24 hours · 7 days a week</div>
<header class="hero"><div class="in"><div style="letter-spacing:.18em;text-transform:uppercase;font-size:12px;color:#ffb703;font-weight:700">Kannapolis, NC</div>
<h1>Little's <span>24 Hour</span><br>Truck &amp; Trailer Repair</h1>
<p>Breakdowns don't wait for business hours. Call for truck and trailer repair, tires, towing and roadside help — day or night.</p>
<a class="phone" href="{tel(p)}">{p}</a>
<div class="btns"><a class="btn amber" href="{tel(p)}">Call now — 24/7</a><a class="btn ghost" href="{maps(n,a)}">Get directions</a></div></div></header>
<div class="stats"><div><b>4.7★</b><span>Google rating</span></div><div><b>312</b><span>Reviews</span></div><div><b>24/7</b><span>Always open</span></div></div>
<section><div class="wrap"><h2>When you need us</h2><p class="lead">Sample service list — your real shop services and coverage area go here.</p>
<div class="tiles"><div class="tile"><h3>Truck repair</h3><p>Shop and mobile help so you can get back on the road.</p></div>
<div class="tile"><h3>Trailer repair</h3><p>Trailer work when a shop or a roadside call is what you need.</p></div>
<div class="tile"><h3>Tires</h3><p>Tire service for trucks and trailers, including after-hours calls.</p></div>
<div class="tile"><h3>Towing &amp; roadside</h3><p>24-hour roadside and towing when you're stuck.</p></div></div></div></section>
<section><div class="wrap split">{photo('a.jpg','Mechanic at work, stock photo')}<div><h2>Hours &amp; location</h2>
<table>{hours_rows(h)}</table>
<p style="margin:16px 0 8px">{a}</p>
<a class="btn amber" href="{maps(n,a)}">Open in Google Maps</a>
<p class="note">Photos are stock images for this sample, not from Little's.</p></div></div></section>
<nav class="bar"><a href="{tel(p)}">Call 24/7</a><a href="{maps(n,a)}">Directions</a></nav>"""
SITES['littles-truck-repair']=dict(title=f"{n} | Sample website design",desc=f"Sample website design for {n} in Kannapolis, NC — truck and trailer repair, open 24 hours.",fonts="Teko:wght@500;600;700&family=IBM+Plex+Sans:wght@400;500;600;700",css=css,body=body,imgs={'hero.jpg':'p2199293','a.jpg':'p4489749'})

# ---------- 9. CAROLINA CAR CARE ----------
n="Carolina Car Care"; a="720 Rainbow Dr, Kannapolis, NC 28081"; p="(704) 932-0158"
h=["8 AM–4 PM","8 AM–4 PM","8 AM–4 PM","8 AM–4 PM","8 AM–4 PM","Closed","Closed"]
css="""body{font-family:'Figtree',sans-serif;background:#eef1f4;color:#122033;line-height:1.55}
h1,h2,h3{font-family:'Chivo',sans-serif;font-weight:700}
.nav{display:flex;justify-content:space-between;align-items:center;gap:12px;padding:14px 22px;background:#0b1f3a;color:#fff}
.nav .brand{font-family:'Chivo',sans-serif;font-weight:800;letter-spacing:.04em;text-transform:uppercase;font-size:14px}
.nav a{color:#fff;text-decoration:none;background:#c0392b;padding:10px 16px;font-weight:700;font-size:14px;border-radius:4px;white-space:nowrap}
.hero{display:grid;background:#0b1f3a;color:#fff}
.hero img{width:100%;height:min(32vh,230px);object-fit:cover;object-position:center 30%}
.hero .in{padding:24px 22px 88px;max-width:640px}
.eyebrow{letter-spacing:.16em;text-transform:uppercase;font-size:11px;color:#9eb4c9;font-weight:700}
.hero h1{font-size:clamp(32px,8vw,56px);line-height:1.05;margin:8px 0 12px}
.hero p{color:#c5d0db;max-width:500px}
.rate{margin:16px 0;font-size:14px}.rate b{color:#f0c14b}
.btns{display:flex;gap:10px;flex-wrap:wrap;margin-top:8px}.btn{display:inline-block;padding:13px 18px;background:#c0392b;color:#fff;text-decoration:none;font-weight:700;border-radius:4px;margin-top:0;font-size:15px}
.btn.alt{background:transparent;border:1.5px solid #9eb4c9;color:#fff}
section{padding:64px 22px}.wrap{max-width:980px;margin:0 auto}h2{font-size:clamp(26px,5vw,36px);margin-bottom:10px;color:#0b1f3a}
.lead{color:#4a5a6a;max-width:560px}
.svcs{display:grid;gap:16px;margin-top:28px}
.svc{background:#fff;border-radius:10px;overflow:hidden;box-shadow:0 1px 3px #0001}.svc img{width:100%;height:180px;object-fit:cover}.svc div{padding:18px}.svc h3{font-size:20px;margin-bottom:6px}.svc p{color:#4a5a6a;font-size:15px}
.visit{background:#fff}.grid2{display:grid;gap:30px}
table th{text-align:left;font-weight:600;color:#4a5a6a;padding:10px 0;width:70px}table td{padding:10px 0;text-align:right}tr{border-bottom:1px solid #d7dee6}
tr.today{color:#c0392b;font-weight:700}tr.closed td{color:#a05a5a}
.note{font-size:12px;color:#6b7784;margin-top:14px}
.bar{position:fixed;bottom:0;left:0;right:0;display:flex;z-index:9}.bar a{flex:1;text-align:center;padding:15px;text-decoration:none;font-weight:700;background:#c0392b;color:#fff}.bar a+a{background:#0b1f3a;color:#fff}
.foot{padding:28px 22px 90px;text-align:center;font-size:12px;color:#6b7784;background:#e2e6eb}
@media(min-width:800px){.hero{grid-template-columns:.9fr 1.1fr;align-items:center}.hero img{height:100%;min-height:480px;max-height:620px;order:-1}.hero .in{padding:48px 40px}.svcs{grid-template-columns:repeat(3,1fr)}.grid2{grid-template-columns:1fr 1fr}.bar{display:none}.foot{padding-bottom:28px}.nav a{display:inline-block}}"""
body=f"""<div class="nav"><div class="brand">Carolina Car Care</div><a href="{tel(p)}">Call {p}</a></div>
<header class="hero">{photo('hero.jpg','Mechanic working in an auto shop, stock photo')}<div class="in"><div class="eyebrow">Kannapolis · Auto repair</div>
<h1>Exhaust, inspections &amp; honest auto repair</h1>
<p>A local shop on Rainbow Drive — custom and replacement exhaust, North Carolina state inspections, and everyday auto repair.</p>
<div class="rate"><b>★ 4.9</b> from 218 Google reviews</div>
<div class="btns"><a class="btn" href="{tel(p)}">Call {p}</a><a class="btn alt" href="{maps(n,a)}">Get directions</a></div></div></header>
<section><div class="wrap"><h2>What we work on</h2><p class="lead">Sample service list — your real services and any current specials go here.</p>
<div class="svcs"><div class="svc">{photo('a.jpg','Sparks during auto work, stock photo')}<div><h3>Exhaust systems</h3><p>Custom and replacement exhaust, mufflers and related work. <em>(Sample)</em></p></div></div>
<div class="svc">{photo('b.jpg','Car engine, stock photo')}<div><h3>NC inspections</h3><p>North Carolina state inspections. <em>(Sample)</em></p></div></div>
<div class="svc">{photo('hero.jpg','Auto shop work, stock photo')}<div><h3>Auto repair</h3><p>Brakes, tune-ups and general repairs. <em>(Sample)</em></p></div></div></div>
<p class="note">Photos are stock images for this sample, not from Carolina Car Care.</p></div></section>
<section class="visit"><div class="wrap grid2"><div><h2>Hours</h2><table>{hours_rows(h)}</table><p style="margin-top:14px">Open Monday–Friday, 8 AM–4 PM. Closed Saturday and Sunday.</p></div>
<div><h2>Visit</h2><p>{a}</p><a class="btn" href="{maps(n,a)}">Open in Google Maps</a></div></div></section>
<nav class="bar"><a href="{tel(p)}">Call now</a><a href="{maps(n,a)}">Directions</a></nav>"""
SITES['carolina-car-care']=dict(title=f"{n} | Sample website design",desc=f"Sample website design for {n}, auto repair and exhaust in Kannapolis, NC.",fonts="Chivo:wght@600;700;800&family=Figtree:wght@400;500;600;700",css=css,body=body,imgs={'hero.jpg':'p3807277','a.jpg':'p4489733','b.jpg':'p190574'})

# ---------- 10. E NAILS & SPA ----------
n="E Nails &amp; Spa"; a="1945 Jake Alexander Blvd W Ste 1, Salisbury, NC 28147"; p="(704) 431-4673"
h=["Closed","10 AM–7 PM","10 AM–7 PM","10 AM–7 PM","10 AM–7 PM","10 AM–7 PM","12–5 PM"]
css="""body{font-family:'Manrope',sans-serif;background:#fbf6f7;color:#3b1d2a;line-height:1.6}
h1,h2,h3{font-family:'Cormorant Garamond',serif;font-weight:600}
.hero{min-height:min(88vh,640px);display:flex;align-items:center;justify-content:center;text-align:center;background:linear-gradient(180deg,rgba(59,29,42,.25),rgba(59,29,42,.62)),url(img/hero.jpg) center/cover;padding:48px 22px;color:#fff}
.hero .in{max-width:640px}
.eyebrow{letter-spacing:.28em;text-transform:uppercase;font-size:11px;color:#e8d5c4}
.hero h1{font-size:clamp(48px,12vw,92px);line-height:.95;margin:12px 0 14px;font-weight:500}
.hero p{color:#f6e9ee;max-width:440px;margin:0 auto}
.rate{margin:18px 0;font-size:14px}.rate b{color:#e8d5c4}
.btn{display:inline-block;padding:14px 26px;border-radius:999px;text-decoration:none;font-weight:700;font-size:15px;background:#fff;color:#3b1d2a;margin:6px}
.btn.ghost{background:transparent;border:1px solid #fff;color:#fff}
section{padding:72px 22px}.wrap{max-width:980px;margin:0 auto;text-align:center}h2{font-size:clamp(30px,6vw,46px);margin-bottom:10px}
.lead{color:#6b4a58;max-width:520px;margin:0 auto}
.gallery{display:grid;gap:14px;margin:36px auto 0;text-align:left}
.gcard{background:#fff;border-radius:18px;overflow:hidden;box-shadow:0 8px 24px #3b1d2a0d}
.gcard img{width:100%;height:260px;object-fit:cover}.gcard div{padding:20px}.gcard h3{font-size:26px;margin-bottom:4px}.gcard p{color:#6b4a58;font-size:15px}
.visit{background:#3b1d2a;color:#f6e9ee}.visit h2{color:#e8d5c4}.visit .lead{color:#d9c4cc}
.grid2{display:grid;gap:30px;text-align:left;margin-top:28px}
table th{text-align:left;font-weight:500;color:#d9c4cc;padding:10px 0;width:70px}table td{padding:10px 0;text-align:right}tr{border-bottom:1px solid #5a3444}
tr.today{color:#e8d5c4;font-weight:700}tr.closed td{color:#c9899a}
.note{font-size:12px;color:#9a7a86;margin-top:16px}
.bar{position:fixed;bottom:0;left:0;right:0;display:flex;z-index:9}.bar a{flex:1;text-align:center;padding:15px;text-decoration:none;font-weight:700;background:#3b1d2a;color:#fff}.bar a+a{background:#e8d5c4;color:#3b1d2a}
.foot{padding:28px 22px 90px;text-align:center;font-size:12px;color:#9a7a86;background:#f3eaee}
@media(min-width:760px){.gallery{grid-template-columns:repeat(3,1fr)}.grid2{grid-template-columns:1fr 1fr}.bar{display:none}.foot{padding-bottom:28px}}"""
# display name with ampersand already encoded in n for HTML; plain name for maps/title
pn="E Nails & Spa"
body=f"""<header class="hero"><div class="in"><div class="eyebrow">Salisbury · Nail salon</div><h1>E Nails &amp; Spa</h1>
<p>Manicures, pedicures and a little time to yourself — a smaller salon that takes its time.</p>
<div class="rate"><b>★ 4.7</b> from 254 Google reviews</div>
<a class="btn" href="{tel(p)}">Call to book · {p}</a><a class="btn ghost" href="{maps(pn,a)}">Directions</a></div></header>
<section><div class="wrap"><h2>Services</h2><p class="lead">Sample service list — your real menu, pricing and any signature sets go here.</p>
<div class="gallery"><div class="gcard">{photo('a.jpg','Nail technician at work, stock photo')}<div><h3>Manicures &amp; gel</h3><p>Classic, gel and fills. <em>(Sample)</em></p></div></div>
<div class="gcard">{photo('b.jpg','Nail color choices, stock photo')}<div><h3>Color &amp; polish</h3><p>Shades, gel and classic polish. <em>(Sample)</em></p></div></div>
<div class="gcard">{photo('c.jpg','Manicure in progress, stock photo')}<div><h3>Pedicures, art &amp; waxing</h3><p>Pedicures, nail art and waxing. <em>(Sample)</em></p></div></div></div>
<p class="note">Photos are stock images for this sample, not from E Nails &amp; Spa.</p></div></section>
<section class="visit"><div class="wrap"><h2>Visit &amp; hours</h2><p class="lead">Closed Monday. Tuesday–Saturday 10 AM–7 PM, Sunday 12–5 PM.</p>
<div class="grid2"><div><table>{hours_rows(h)}</table></div>
<div><p>{a}</p><a class="btn" href="{tel(p)}" style="background:#e8d5c4">Call {p}</a><br>
<a class="btn ghost" href="{maps(pn,a)}" style="margin-top:12px">Open in Google Maps</a></div></div></div></section>
<nav class="bar"><a href="{tel(p)}">Call to book</a><a href="{maps(pn,a)}">Directions</a></nav>"""
SITES['e-nails-spa']=dict(title="E Nails & Spa | Sample website design",desc="Sample website design for E Nails & Spa, a nail salon in Salisbury, NC.",fonts="Cormorant+Garamond:wght@500;600;700&family=Manrope:wght@400;500;600;700",css=css,body=body,imgs={'hero.jpg':'p939836','a.jpg':'p3997376','b.jpg':'p3997380','c.jpg':'p3997391'})

if __name__=='__main__':
    for slug,s in SITES.items():
        d=f"{SITE}/{slug}"; os.makedirs(d+'/img',exist_ok=True)
        for out,src in s['imgs'].items(): shutil.copy(f"{CAND}/{src}.jpg",f"{d}/img/{out}")
        open(d+'/index.html','w').write(head(s['title'],s['desc'],s['fonts'],s['css'])+s['body']+foot())
        print('built',slug)
    links=''.join(f'<li style="margin:8px 0"><a href="{slug}/">{s["title"].split(" | ")[0]}</a></li>' for slug,s in SITES.items())
    open(SITE+'/index.html','w').write('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>Sample designs — '+STUDIO+'</title></head><body style="font-family:system-ui;padding:40px;max-width:640px;color:#222"><p style="background:#111;color:#fff;padding:8px 10px;text-align:center;font-size:13px">Sample designs only — not official websites. Concept by '+STUDIO+'.</p><h1 style="font-size:1.4rem;margin:24px 0 8px">Sample website designs</h1><ul style="padding-left:18px">'+links+'</ul></body></html>')
    open(SITE+'/robots.txt','w').write('User-agent: *\nDisallow: /\n')
