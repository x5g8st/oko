"""Generate the Hungarian OKO preview from a single public catalogue."""
from html import escape as e
from pathlib import Path
import json

root = Path(__file__).resolve().parents[1]
def write(name, content):
    (root/name).write_text(content.strip()+'\n', encoding='utf-8')
def page(prefix, title, description, body):
    p=prefix
    return f"""<!doctype html>
<html lang="hu"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex,nofollow"><meta name="description" content="{e(description)}">
<meta property="og:type" content="website"><meta property="og:locale" content="hu_HU"><meta property="og:title" content="{e(title)} | OKO"><meta property="og:description" content="{e(description)}">
<title>{e(title)} | OKO</title><link rel="stylesheet" href="{p}style.css"></head>
<body><a class="skip" href="#tartalom">Ugrás a tartalomra</a>
<header><div class="wrap top"><a class="brand" href="{p}index.html" aria-label="OKO kezdőlap"><span aria-hidden="true">◈</span> OKO</a><nav aria-label="Főmenü"><a href="{p}index.html#helyzetek">Helyzetek</a><a href="{p}allas.html">Álláskeresők</a></nav></div></header>
<main id="tartalom" class="wrap">{body}</main>
<footer><div class="wrap foot"><p><strong>OKO</strong><br>Magyarországi vállalati igényfelmérés · Előnézet</p><a href="{p}kapcsolat.html">Kapcsolat és adatkezelés</a></div></footer>
<script defer src="{p}app.js"></script></body></html>"""
def safety():
    return '<aside class="notice"><strong>Közvetlen élet-, tűz- vagy közveszélyben:</strong> hívja a <a href="tel:112">112</a>-t. Az OKO nem segélyszolgálat.</aside>'
rows = json.loads((root/'catalog.json').read_text(encoding='utf-8'))
assert len({r['id'] for r in rows})==len(rows)
assert all(r['allapot']=='egyedi egyeztetés' for r in rows), 'Different release state requires editorial approval and reviewed renderer'
byid={r['id']:r for r in rows}
assert all(set(r['kapcsolodo'])<=byid.keys() and r['id'] not in r['kapcsolodo'] for r in rows)
def tile(r,i):
    return f"""<li><a class="tile" href="helyzet/{e(r['id'])}.html"><span class="num" aria-hidden="true">{i:02}</span><h3>{e(r['helyzet'])}</h3><p>{e(r['rovid'])}</p><svg class="arrow" aria-hidden="true" viewBox="0 0 16 16" width="17" height="17"><path d="M4 12 12 4M5 4h7v7" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/></svg></a></li>"""
cards=''.join(tile(r,i) for i,r in enumerate(rows,1) if r.get('kiemelt'))
write('index.html',page('', 'Mi akadályozza a munkát a telephelyén?', 'Telephelyi műszaki problémák, karbantartás, felújítás és munkaerőigény. Válasszon helyzetet, és állítsa össze az egyeztetési összefoglalót.',f"""
<section class="hero"><p class="eyebrow">01 / VÁLLALATI IGÉNYFELMÉRÉS</p><h1>Mi akadályozza a munkát a telephelyén?</h1><p class="lead">Nem kell tudnia, melyik szakembert hívja. Válassza ki, mi történik, és az OKO segít összerakni, mit kell tisztázni az első egyeztetéshez.</p><div class="actions"><a class="button" href="#helyzetek">Kiválasztom a helyzetet <span aria-hidden="true">↓</span></a><a class="button secondary" href="helyzet/kar.html">Sürgős műszaki gondom van</a></div></section>
{safety()}
<section id="helyzetek" class="section"><p class="eyebrow">02 / KIINDULÓ HELYZET</p><h2>Válassza ki, mi okoz gondot</h2><p>A következő lépésben több kapcsolódó feladatot is megjelölhet.</p><ul class="grid">{cards}</ul></section>
<section class="section process"><p class="eyebrow">03 / HOGYAN MŰKÖDIK?</p><h2>A helyzettől az egyeztetésig</h2><ol><li><strong>Válasszon</strong><br>Induljon abból, amit most tapasztal.</li><li><strong>Pontosítson</strong><br>Jelölje a helyszínt, a határidőt és a kapcsolódó igényeket.</li><li><strong>Vigye magával</strong><br>Mentse a rövid összefoglalót. Az előnézet nem küldi el.</li></ol></section>"""))
def situation(r):
    rid=r['id']
    related=''.join(f'<label class="choice"><input type="checkbox" name="related" value="{e(x)}" '+('data-default="true" checked ' if rid=='beazas' and x in ('kar','teto') else '')+f'><span>{e(byid[x]["helyzet"])}</span></label>' for x in r['kapcsolodo'])
    parts=''.join(f'<li>{e(x)}</li>' for x in r['lehetosegek'])
    caution=e(r['korlat'])
    question=e(r['kerdes'])
    extra=''.join(f'<option>{e(x)}</option>' for x in r['valaszok'])
    return f"""
<div class="crumb"><a href="../index.html#helyzetek">← Összes helyzet</a></div>
<section class="hero compact"><p class="eyebrow">01 / {e(r['csoport'].upper())}</p><h1>{e(r['helyzet'])}</h1><p class="lead">{e(r['rovid'])}</p><a class="button" href="#pontositas">Pontosítom az igényt <span aria-hidden="true">↓</span></a></section>
{safety()}
<section class="section"><p class="eyebrow">02 / LEHETSÉGES IRÁNYOK</p><h2>Mit érdemes egyeztetni?</h2><ul class="list">{parts}</ul><p class="fine">{caution}</p></section>
<section class="section" id="pontositas"><p class="eyebrow">03 / RÖVID IGÉNYFELMÉRÉS</p><h2>Mi fontos ennél a munkánál?</h2>
<p>Az összefoglaló az Ön böngészőjében készül. Ne írjon be személyes vagy bizalmas adatot.</p>
<noscript><p>Az interaktív összefoglalóhoz JavaScript szükséges. A fenti pontokat böngészőből is kinyomtathatja.</p></noscript>
<form hidden data-brief data-id="{e(rid)}" data-title="{e(r['helyzet'])}" data-next="{e(r['kovetkezo'])}">
<fieldset><legend>Kapcsolódó feladatok <small>(opcionális)</small></legend><div class="choices">{related}</div></fieldset>
<fieldset><legend>A helyzet részletei</legend><div class="fields">
<label>Település <small>(utca és házszám nélkül)</small><input type="text" name="city" required maxlength="80" autocomplete="off"></label>
<label>Telephely típusa<select name="place" required><option value="">Válasszon</option><option>Gyár vagy üzem</option><option>Raktár vagy logisztikai központ</option><option>Iroda vagy intézmény</option><option>Szálloda vagy prémium ingatlan</option><option>Egyéb</option></select></label>
<label>Mikor lenne rá szükség?<select name="timing" required><option value="">Válasszon</option><option>Minél hamarabb</option><option>Egy héten belül</option><option>Néhány héten belül</option><option>Előre tervezhető</option></select></label>
<label>{question}<select name="detail" required><option value="">Válasszon</option>{extra}<option>Még nem tudom</option></select></label>
</div><label>Rövid helyzetleírás <small>(opcionális)</small><textarea name="notes" rows="3" maxlength="700" autocomplete="off"></textarea></label></fieldset>
<button class="button" type="submit">Összefoglaló készítése <span aria-hidden="true">→</span></button>
</form>
<section id="eredmeny" class="brief" aria-labelledby="brief-title" hidden><h3 id="brief-title" tabindex="-1">Az egyeztetés összefoglalója</h3><p>Nem ajánlat és nem megrendelés. Az OKO nem küldi tovább.</p><dl id="details"></dl><p id="route"></p><div class="actions"><button type="button" class="button" id="download">Letöltés (.txt)</button><a href="#pontositas">Módosítom a válaszaimat</a></div></section></section>"""
for r in rows:
    write('helyzet/'+r['id']+'.html',page('../', r['helyzet'],r['rovid'],situation(r)))
write('allas.html',page('', 'Álláskeresők','Az álláskeresés és a vállalati igényfelmérés külön útvonal.',"""<section class="hero compact"><p class="eyebrow">KÜLÖN ÚTVONAL</p><h1>Állást keres?</h1><p class="lead">Az OKO vállalati igényfelmérője nem állásjelentkezési felület. Itt nem kérünk önéletrajzot; ezen az előnézeten nincs aktív jelentkezési csatorna.</p><a class="button" href="index.html">Vissza a kezdőlapra</a></section>"""))
write('kapcsolat.html',page('', 'Kapcsolat és adatkezelés','Az OKO előnézet adatkezeléséről és a kapcsolatfelvétel állapotáról.',"""<section class="hero compact"><p class="eyebrow">ELŐNÉZET / ÁTLÁTHATÓSÁG</p><h1>Kapcsolat és adatkezelés</h1><p class="lead">Az OKO ezen a felületen nem fogad ajánlatkérést, jelentkezést vagy sürgősségi bejelentést.</p></section><section class="section"><h2>Mi történik a beírt adatokkal?</h2><p>A válaszokból a böngésző állít össze egy letölthető szöveget. Az alkalmazásnak nincs beküldési végpontja és nincs benne marketingmérés. A kapcsolódó feladatok jelölése a böngészőlap munkamenetében megmaradhat; a beírt szöveget és a többi választ az OKO nem menti oda.</p><p>Az aktív ajánlatkérés csak az illetékes vállalkozás, az adatkezelési tájékoztató és a valódi fogadócsatorna jóváhagyása után kapcsolható be.</p></section>"""))
