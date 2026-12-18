# OKO – vállalati igényfelmérés

Magyarországra szánt, statikus B2B előnézet. A látogató a problémájából indul, az adott helyzet oldalán pontosít és több kapcsolódó feladatot jelölhet meg, majd letölthet egy böngészőben előállított összefoglalót.

## Futtatás

Python 3, nincs külső futásidejű függőség:

    python3 scripts/build.py
    python3 -m http.server 8000 --bind 127.0.0.1

Ezután: http://127.0.0.1:8000. Az `index.html` közvetlenül is megnyitható. A katalógus az egyetlen szerkesztési forrás; módosítás után generálja újra és commitolja a HTML-t. A hét eredeti URL megmaradt, négy új helyzetoldal került melléjük.

## Mit tud és mit nem?

- Az összefoglaló helyben készül; nincs szerveroldali adatfogadás, e-mail, mérőkód, ajánlatadás vagy megrendelés.
- A kapcsolódó jelölések munkameneten belül visszaállhatnak. A mezők tartalmát az alkalmazás nem írja a böngésző tárolójába.
- JavaScript nélkül a teljes probléma- és szolgáltatásnavigáció olvasható; az összefoglaló készítése nem aktív.
- Az álláskeresés és a vállalati igényfelmérés külön útvonal. Közvetlen élet-, tűz- vagy közveszély: 112. Nincs OKO-ügyelet.
- A szakági témák egyeztetési lehetőségek. Nincs névvel vállalt szolgáltató, kész ajánlat, igazolt biztosítási hatókör, SLA vagy nemzetközi kapacitás.
- A HTML-előnézet noindex; ez nem hozzáférés-védelem. A nyilvános forrásba tilos személyes adatot, belső auditot vagy hozzáférési adatot tenni.

## Élesítés előtt

1. Igazolni kell minden publikált szolgáltatáshoz a tényleges szerződő vállalkozást, a szolgáltatási területet, a jogosultságot és az állításokhoz tartozó nyilvános bizonyítékot. A munkaerő-kölcsönzés nem azonos a közvetítéssel.
2. Jóvá kell hagyni az adatkezelési tájékoztatót, a fogadócsatornát, a hozzáféréseket és a megőrzési időt. A későbbi szerveroldal feladata a validáció, visszaélésvédelem és idempotencia. Sikeres beküldést csak igazolt fogadás után szabad megjeleníteni.
3. Stabil éles domain és jóváhagyott állítások esetén adható hozzá canonical, sitemap és valódi szolgáltatóhoz kötött strukturált adat. EN/DE útvonalak csak ellenőrzött fordítással, külföldi szolgáltatás csak igazolt vállalással.
4. Mobil- és asztali végponttól végpontig tartó teszt után, jóváhagyással kapcsolható be a beküldés és az indexelés.

## Arculati szabály

A VIPACH szerkesztett arányai adják a ritmust (1160 px-es fő sín, 64 karakter körüli szövegmérték, fluid serif címsor, sans-serif felületi tipográfia, vékony elválasztók, 60 px-es fejléc). Kiindulás: a VIPACH `css/style.css`, `css/spontan-editorial.css` és `css/public-links.css` állományai az `a7a75bc` revízióban. A sötétkék, acélszürke és sárgaréz paletta, valamint a vektoros műszaki rajz az OKO-hoz készült; nem VIPACH márkaeszköz. A főoldal, a helyzetoldalak és az űrlap ugyanazt a helyi CSS-t használják.
