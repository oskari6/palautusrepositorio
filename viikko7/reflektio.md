# Miten tekoälyn käyttösi muuttui kurssin aikana?

Käytin kurssin alussa tekoälyä yksittäisten ongelmien ratkaisuun pääasiassa. Kun kurssi eteni ja enemmän materiaalia tuli sen käytöstä, opin tarkentamaan tehtäviä ja kuvaamaan sille paremmin millaisia tuloksia tavoittelen. Esim viikko 7 kivi-paperi-sakset projektissa kun pyysin silti käyttöliittymä vaiheittain ja sen jälkeen yksikkö testejä käyttöliittymälle. Huomasin ainakin sen että tekoälystä on entien hyötyä kun tehtävä rajataan hyvin tarkasti ja muutokset tarkistaa aina itse. En ajattele ehkä enää valmis ratkaisu tulisi automaattisesti tekoälyltä mutta että se on enemmänkin työväline jonka toteutusta pitää arvioida ja ymmärtää.

# Missä tekoäly auttoi eniten, ja missä siitä oli haittaa?

Tekoäly auttoi paljon siinä miten pääsee alkuun nopeasti ja tekemään selkeästi rajattuja muutoksia. viikko7 tehtävien kanssa varsinkin mcp:n kanssa siitä oli hyötyä ymmärtämään se mistä oli väärinkäsitystä aikaisemmin ja automaatiotestien kirjoittamisesta. Docstringit hoitua erittäin helposti ja vaivatta, tai muutamien pienien muutoksien validointi koodin ylläpidettävyyden näkökulmasta. Esim kovakoodattu salainen arvo.

Haittaa oli kun ei otettu huomioon heti koko sovelluksen tilaa tai sen olemassa olevaa rakennetta. Esim selainpelissä uudelleen lataus päättyneen pelin jälkeen toi vaikeuksia. Vaikka napit olivat oiklein niin eivät ne toimineet. Tämä muistuttaa siitä että yksittäinen muutos ei takaa onnistunutta kokonaisuutta.

# Mitkä kurssilla opituista ohjelmistotuotannon käytänteistä ovat mielestäsi tärkeimpiä agentteja käytettäessä?

Minusta tärkeimpiä ovat rakenne sovelluksesta, toistettavuuden välttämäinen ja testaus. Vastuiden jakaminen on myös oleellinen osa. Silloin kun koodi on ymmärrettävää ja jaettu osiin, riippuvuudet ovat selkeitä ja dokumentoitu niin agentinkin on helpompi työskennellä ja tehdä muutoksia. Esim pelin yhteinen kulku on yhdessä paikassa jotta eri pelimuodot eivät sisällä samaa koodia montaa kertaa.

# Minkälaiset pelisäännöt tekoälyn käytölle sopisit miniprojektisi tiimin kanssa, tai tulevassa työpaikassasi?

Sopisin sen ainakin että salaisuuksia ei anneta tekoälylle tai salasanoja. Muukin luottamuksellinen tieto tulisi pitää sen pääsyltä. Tehtävien tarkka rajaus ja muutoksien tarkistus ennen kun ne commitataan. Aina pitäisi pystyä selittämään mitä muutos tekee ja miksi. Tekoälyn tuottama koodi ei voi vain hyväksyä kun se näyttää toimivan. Sopisin myös siitä että testeillä varmistetaa oikeat validit käyttötapuakset ja virhetilanteet. Agentin tekemä iso muutos niin vaikutukset pitää verifioida kattavasti. Arkkitehtuuri pitäisi olla enemmän kehittäjän vastuulla ja päätettävissä, mutta siinäkin voi tutkia hyötyjä ja haittoja tekoälyn avulla, mutta se ei ole kokonaan tekoäly johtoinen päätös. Myös koko tiimin on hyvä arvioida lopuksi onko päätös sopiva.

# Miten tekoälyn käyttö vaikutti siihen, kuinka paljon keskustelitte koodista ja ratkaisuista tiimin kanssa?

Tekoälyn käyttö voi aiheuttaa sen ettei keskustelua käydä tiimin sisällä niin paljon kuin ilman sitä. Jos tulokset ja muutokset hyväksytään yksin agentilta niin ei jää tilaa lisäkeskusteluille. Ylläpitoa ei tällöin oteta välttämättä huomioon tarpeeksi hyvin. Tekoäly pitäisi olla keskustelun tukena ja sen pitäisi nostaa kysymyksiä esim siitä miten yksinkertaista tai monimutkaista jokin on. Onko toistoa liikaa tai testit riittävän kattavat joka tilanteessa. Tiimin tulee aina ymmärtää sovitut ratkaisut ja pystyä myös jatkaa niiden kehittämistä jos joku tiimistä lähtee pois työpaikasta.
