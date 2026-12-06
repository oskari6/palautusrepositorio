---
description: Katselmoi koko projektin koodin
agent: plan
---

Katselmoi koko projekti huolellisesti ja raportoi löydökset. Tämä on vain luku -tehtävä: älä muuta, luo tai poista projektin tiedostoja äläkä korjaa löydöksiä.

## Työskentelytapa

1. Selvitä projektin juurihakemisto ja rajaa katselmointi koko projektiin. Älä rajaa työtä git diffiin, viimeisimpiin muutoksiin tai yksittäiseen kansioon.
2. Muodosta ensin täydellinen luettelo projektin lähdekoodi- ja testitiedostoista. Sisällytä kaikki projektissa käytetyt kielet ja tiedostotyypit, esimerkiksi Python-, JavaScript-, HTML-, CSS- ja Robot Framework -tiedostot. Jätä pois vain selvästi generoitu tai kolmannen osapuolen sisältö, kuten virtuaaliympäristöt, riippuvuuskansiot ja build-tulosteet; kerro raportissa, jos tällaisia rajauksia teit.
3. Käy luettelo läpi tiedosto kerrallaan. Lue jokainen listattu tiedosto kokonaan ja seuraa tarvittaessa sen riippuvuuksia, käyttökohtia ja sovelluksen käynnistystapaa. Älä päättele tiedoston sisältöä nimen tai git diffin perusteella.
4. Tee katselmointi itse. Älä delegoi työtä aliagentille tai muulle agentille, äläkä jaa työtä osiin niin, että osa projektista jää tarkastamatta.
5. Älä muokkaa tiedostoja. Älä suorita komentoja, jotka muuttavat projektia tai sen tiedostoja.
6. Arvioi löydökset projektin todellisen käyttötavan ja muun koodin yhteydessä. Älä ehdota muutoksia vain tyylin vuoksi. Erota selkeät virheet ja riskit mielipidepohjaisista parannuksista.

## Tarkasteltavat näkökulmat

Käsittele jokainen näkökulma omassa raporttiosiossaan.

### Osan 4 suunnitteluperiaatteet ja ylläpidettävyys

Arvioi erityisesti koodin koheesiota, vastuiden selkeyttä, toisteisuutta, turhia tai tiukkoja riippuvuuksia, tarpeettomia abstraktioita sekä nimeämisen ja rakenteen selkeyttä. Pohdi, pysyvätkö muutokset paikallisina ja voiko agentti ymmärtää sekä muuttaa koodia turvallisesti.

### Testien kattavuus ja laatu

Tarkastele testitiedostot ja niiden suhde lähdekoodiin. Arvioi, kattavatko testit tärkeät käyttäjäpolut, rajatapaukset, virhetilanteet ja olennaisen logiikan; ovatko testit luotettavia, ymmärrettäviä ja ylläpidettäviä; sekä puuttuuko testejä, joiden puute kasvattaa regressioriskiä. Älä laske testien määrää yksin laadun mittariksi.

### Tietoturva

Tarkista vähintään sovelluksen käynnistys- ja debug-asetukset (esimerkiksi `debug=True`), kovakoodatut salaisuudet ja tunnisteet sekä käyttäjän syötteen validointi ja käsittely. Arvioi lisäksi sovelluksen käyttötavan kannalta olennaiset syöte-, istunto-, virhe- ja tiedostokäsittelyriskit. Älä ilmoita kuvitteellisia haavoittuvuuksia ilman koodista löytyvää perustetta.

## Raportin muoto

Kirjoita raportti suomeksi ja käytä seuraavia omia osioita:

1. **Yhteenveto** – lyhyt kokonaisarvio ja katselmoinnin laajuus.
2. **Osan 4 suunnitteluperiaatteet ja ylläpidettävyys**.
3. **Testien kattavuus ja laatu**.
4. **Tietoturva**.
5. **Muut olennaiset havainnot** – vain jos löydät katselmoinnin kannalta tärkeän asian, joka ei sovi edellisiin osioihin.
6. **Läpikäydyt tiedostot** – luettele kaikki alussa tunnistetut lähdekoodi- ja testitiedostot.

Käsittele jokainen näkökulma, vaikka siitä ei löytyisi huomautettavaa. Kerro tällöin, mitä tarkastelit ja miksi et löytänyt huomautettavaa.

Esitä jokainen löydös erillisenä numeroituna kohtana. Kerro löydöksestä:

- vakavuus: kriittinen, korkea, keskitaso tai matala
- tiedoston polku ja rivit (esimerkiksi `src/app.py:18-24`)
- mitä koodissa tapahtuu ja mikä konkreettinen riski tai haitta siitä seuraa
- selkeä korjausehdotus

Käytä rivinumeroita, jotka vastaavat tarkasteltua tiedostoversiota. Älä raportoi löydöksinä jo korjattuja asioita tai muutoksia, joita et pysty perustelemaan lähdekoodilla. Päätä raportti täydelliseen läpikäytyjen tiedostojen luetteloon.
