# Studio Janerup

Portfolio- och beställningssida för keramik, byggd med Jekyll (temat Phantom från HTML5 UP) och publicerad på GitHub Pages. Merge/push till `main` deployar sidan via `.github/workflows/github-pages.yml`.

## Underhåll

| Jag vill … | Gör så här |
|---|---|
| Lägga till bilder i portfolion | Lägg `.jpg/.png/.webp` i `assets/images/portfolio/`. De dyker upp automatiskt (nyast först). |
| Ge en bild egen bildtext | Lägg en rad `filnamn.jpg: "Text"` i `_data/captions.yml`. |
| Lägga till en produkt | Skapa en fil i `_products/` (kopiera `kopp.md`). Fält: `title`, `price`, `order`, `available`, `image`. Beskrivning skrivs under front matter. |
| Markera en produkt som slutsåld | Sätt `available: false`. |
| Lägga till en ny sida i menyn | Skapa t.ex. `priser.md` med front matter nedan. Den hamnar automatiskt i menyn. |
| Byta e-post, titel, sociala medier | Redigera `_config.yml`. |
| Använda Tally som beställningsformulär | 1) Skapa ett formulär på tally.so. 2) Lägg till en **dold fält** (Hidden field) med namnet `produkt` så att vald produkt från butiken förifylls. 3) Klistra in formulärets ID (t.ex. `wMeXyz` från `tally.so/r/wMeXyz`) i `tally_form_id` i `_config.yml`. Tomt = enkelt inbyggt formulär som öppnar mejlprogrammet. |
| Ändra färger | `_sass/libs/_vars.scss` (`$palette`). Logotypens färger: kräm `#F5F1E6`, mörkbrun `#443B34`, lera `#C08A6B`. |

Front matter för en ny menysida:

```yaml
---
layout: page
title: Priser
nav-menu: true     # visa i menyn
nav-order: 6       # sortering i menyn (lägre = tidigare)
permalink: /priser/
description: Kort text under rubriken.
---
```

## Lokal förhandsvisning

```
docker run --rm -p 127.0.0.1:4000:4000 -v "${PWD}:/srv/jekyll" jekyll/jekyll:4 sh -c 'bundle install && jekyll serve --host 0.0.0.0 --destination /tmp/studiojanerup-site --force_polling'
```

Öppna http://localhost:4000/ när terminalen visar `Server running`. Lägg inte till `/studiojanerup/`: webbplatsen ligger på domänroten.

## Första gången

- Kontrollera `email` i `_config.yml` (skrivs aldrig ut som klartext i sidans HTML, mot spam) och att `url` är `https://studiojanerup.se` (`baseurl` är tom).
- Aktivera Pages i repot: Settings → Pages → Source: **GitHub Actions**, och under Custom domain: `studiojanerup.se` + Enforce HTTPS (filen `CNAME` finns redan).
- DNS hos domänleverantören: A-poster för `@` till 185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153 och en CNAME för `www` till `joeljanerup.github.io`.
- Ersätt exempelprodukterna i `_products/`.
- Originallogotypen (`1c7f4ce3-….jpg`) används inte av sidan. Webbversionerna ligger i `assets/images/`: `logo.svg` (hela logotypen, transparent), `emblem.svg` (bara kärlen, används i sidhuvudet), `favicon.svg`/`favicon.ico`/`favicon.png`, `apple-touch-icon.png` och `icon-512.png`.
- SVG-logotypen är skapad med `python scripts/make_logo_svg.py <jpg> <svg>` (kräver `pip install potracer pillow numpy`).

## SEO och synlighet

Redan inlagt: unika titlar och beskrivningar per sida, canonical-länkar, Open Graph/Twitter-kort med `og-image.png`, JSON-LD (LocalBusiness på alla sidor, Product-lista med pris på `/butik/`), `sitemap.xml`, `robots.txt` och `llms.txt` (för AI-verktyg).

Gör själv för bäst effekt:
- Skriv en riktig `description:` överst i varje sida du lägger till (ca 120–160 tecken).
- Ge bilderna beskrivande text i `_data/captions.yml` (används som alt-text), t.ex. "Handgjord kopp med blå glasyr".
- Skriv konkret text på sidan Om (var du finns, material, process) – både Google och AI-verktyg citerar sådant.
- Lägg till `image:` på produkter i `_products/` så att bilder följer med i produktdatan.
- Registrera sidan i Google Search Console och Bing Webmaster Tools och skicka in `sitemap.xml`.
- Länka till sidan från Instagram-bion. Eftersom sidan ligger på egen domän ligger `robots.txt` och `llms.txt` i domänens rot, där sökmotorer och AI-verktyg letar.
- Skriv ut ort/kontaktuppgifter i `_config.yml` när du vill synas lokalt.
