---
name: ui-testaus
description: "Testaa sovelluksen web-käyttöliittymän selaimella. Käytä kun käyttöliittymää on muutettu tai kun pyydetään testaamaan käyttöliittymä."
---

# UI-testauksen ohjeet

Testaa kivi-paperi-sakset-sovelluksen käyttöliittymää oikeassa selaimessa Playwright MCP:n avulla. Älä korvaa selain testausta pelkillä Flaskin test clientillä, HTTP-pyynnöillä tai lähdekoodin lukemisella.

## Sovelluksen käynnistys

Käynnistä sovellus projektikansiosta:

```bash
uv run python src/web_ui.py
```

Sovellus kuuntelee oletuksena osoitteessa `http://127.0.0.1:5001`. Jos portti 5001 on varattu, käynnistä sovellus vapaassa portissa ympäristömuuttujalla, esimerkiksi:

```bash
PORT=5017 uv run python src/web_ui.py
```

Avaa Playwright MCP:llä käynnissä olevan sovelluksen osoite. Jos sovellus ei käynnisty tai Playwright MCP ei ole käytettävissä, kerro rajoitteesta äläkä väitä selaintestausta tehdyksi.

## Testattavat tilanteet

Käy läpi molemmat vastustajavaihtoehdot:

- tavallinen tekoäly
- muistava tekoäly

Testaa vähintään seuraavat tilanteet selaimessa:

1. Etusivu avautuu ja pelin otsikko, moodivalinta, siirtopainikkeet, pistetilanne ja uuden pelin painike näkyvät.
2. Kivi-, paperi- ja saksisiirron voi tehdä. Käyttöliittymä näyttää molemmat siirrot, kierroksen tuloksen ja päivittää pistetilanteen oikein.
3. Molemmat pelimoodit toimivat ja moodin vaihtaminen aloittaa uuden pelin valitulla moodilla.
4. Peli ei pääty tilanteessa 3–2, vaan jatkuu. Peli päättyy, kun toisella pelaajalla on vähintään kolme voittoa ja vähintään kahden voiton johto (esimerkiksi 4–2); siirtopainikkeet poistuvat käytöstä.
5. Uuden pelin aloittaminen nollaa pisteet ja sallii siirrot uudelleen.
6. Virheellinen syöte, esimerkiksi muu merkki kuin `k`, `p` tai `s`, hylätään eikä muuta pistetilannetta. Jos käyttöliittymässä ei ole tapaa antaa virheellistä siirtoa, kokeile sovelluksen pelirajapintaa selaimen Playwright-kontekstista. Älä lisää käyttöliittymään testipainikkeita.
7. Tarkista selaimen konsoli ja verkko- tai palvelinvirheet testien aikana.

Älä oleta tekoälyn siirtoa tai tulosta, jos moodin toiminta tai siirtojen sarja ei ole varmistettu. Käytä tarvittaessa uuden pelin toimintoa tilan alustamiseen. Älä muuta lähde- tai testitiedostoja testauksen aikana.

## Tulosten raportointi

Raportoi testauksen jälkeen jokainen testattu tilanne listana tai taulukkona. Kirjaa kustakin:

- tilanne ja pelimoodi
- lopputulos: **LÄPÄISTY**, **HYLÄTTY** tai **EI TESTATTU**
- lyhyt havainto ja tarvittaessa selain- tai käyttöliittymänäkymästä saatu näyttö

Kerro lisäksi käytetty sovellusosoite ja yhteenveto läpäistyjen, hylättyjen ja testaamatta jääneiden tilanteiden määristä. Älä merkitse testaamatonta tilannetta läpäistyksi; selitä, jos testaus estyi tai tilannetta ei voitu toistaa luotettavasti.
