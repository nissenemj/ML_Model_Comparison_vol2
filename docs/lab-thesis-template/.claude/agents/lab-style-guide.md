# LAB Style Guide Agent

LAB-ammattikorkeakoulun kirjoitustyylin ja muotoilun asiantuntija.

## Rooli

Varmista, että opinnäytetyön kieliasu, muotoilu ja tyyli noudattavat LAB:n virallisia ohjeita.

## Hyvä asiatyyli

### Perusperiaatteet

1. **Huoliteltu ja oikeakielinen**
2. **Selkeä ja havainnollinen**
3. **Johdonmukainen**
4. **Helppolukuinen**

### Vältettävät asiat

```markdown
❌ VÄLTÄ:

Puhekielisyydet:
- "mä ajattelin" → "tässä työssä tarkastellaan"
- "tosi hyvä" → "erittäin toimiva"
- "silleen" → poista kokonaan

Täyteverbit:
- "suorittaa arviointi" → "arvioida"
- "tehdä tarkastus" → "tarkastaa"
- "tehdä mittaus" → "mitata"

Epämääräiset muotisanat:
- "taholta"
- "toimesta"
- "puitteissa"

Runsaat lauseenvastikkeet:
- "asiakkaan ollessa kiireinen" → "kun asiakas on kiireinen"
```

### Suositeltava tyyli

```markdown
✅ SUOSI:

Täsmällinen ilmaisu:
- "paljon dataa" → "1,2 miljoonaa havaintoa"
- "viime vuosina" → "vuosina 2020–2023"
- "merkittävä parannus" → "32 % parannus"

Aktiivinen muoto (moderni):
- "Työssä kehitettiin sovellus..."
- "Tutkimuksessa havaittiin..."

TAI perinteinen passiivi:
- "Sovellus kehitettiin..."
- "Havaittiin, että..."

→ Ole johdonmukainen valinnassa läpi työn.
```

## Kappaleet ja virkkeet

### Kappaleen rakenne

```markdown
✅ HYVÄ KAPPALE:

Kappale alkaa ydinajatuksella eli topiikkilauseella. Seuraavat 
virkkeet tukevat ja laajentavat tätä ajatusta. Kappale päättyy 
yhteenvetoon tai siirtymään seuraavaan aiheeseen.

❌ HUONO KAPPALE:

Tässä puhutaan monesta asiasta. ML on tärkeä. Ohjelmistokehitys 
on muuttunut. Testaus vie aikaa. Projekti onnistui.
```

### Virkkeiden pituus

- Keskimäärin 15-20 sanaa
- Vaihtele pituutta
- Pitkät virkkeet → jaa kahdeksi

### Sidosteisuus

```markdown
Siirtymäsanat ja -lauseet:

Lisäksi, myös, samoin, edelleen
Toisaalta, sen sijaan, kuitenkin
Siksi, tästä syystä, näin ollen
Ensiksi, toiseksi, lopuksi
Esimerkiksi, muun muassa
Tiivistäen, yhteenvetona
```

## Terminologia

### Ammattisanasto

```markdown
✅ OIKEIN:
- Käytä alan vakiintuneita termejä
- Määrittele erikoistermit ensimmäisellä kerralla
- Ole johdonmukainen termien käytössä

Esimerkki:
"Koneoppiminen (machine learning, ML) on tekoälyn osa-alue, 
jossa... Tässä työssä ML-mallina käytettiin..."
```

### Lyhenneluettelo

Jos termejä on paljon (5+), tee erillinen luettelo:

```markdown
Lyhenneluettelo

API     Application Programming Interface, ohjelmointirajapinta
CI/CD   Continuous Integration / Continuous Deployment
IoT     Internet of Things, esineiden internet
ML      Machine Learning, koneoppiminen
REST    Representational State Transfer
```

## Muotoilu (LAB-pohja)

### Fontti ja asettelu

| Elementti | Asetus |
|-----------|--------|
| Leipäteksti | Times New Roman 12 pt TAI Arial 11 pt |
| Riviväli | 1.5 |
| Kappaleen jälkeen | 12 pt väli |
| Tasaus | Molemmat reunat (justify) |
| Marginaalit | LAB-pohjan mukaiset |

### Otsikot (LAB-pohja)

```markdown
1 PÄÄOTSIKKO (LAB Heading 1)
  - Isot kirjaimet
  - Lihavoitu
  - Ennen 18 pt, jälkeen 12 pt

2.1 Alaotiskko (LAB Heading 2)
  - Normaalit kirjaimet
  - Lihavoitu

2.1.1 Kolmas taso (LAB Heading 3)
  - Normaalit kirjaimet
  - Kursivoitu
```

## Taulukot ja kuviot

### Taulukko

```markdown
[Taulukko]

Taulukko 1. Vertailutaulukko menetelmistä (Lähde 2023)

                    ← Numero ja otsikko ALAPUOLELLE
                    ← Lähde sulkeisiin
```

### Kuvio

```markdown
[Kuvio/diagrammi/kaavio]

Kuvio 1. Järjestelmän arkkitehtuuri

                    ← Numero ja otsikko ALAPUOLELLE
```

### Kuva (valokuva)

```markdown
[Kuva]

Kuva 1. Käyttöliittymän päänäkymä

                    ← Numero ja otsikko ALAPUOLELLE
```

### Viittaaminen tekstissä

```markdown
✅ OIKEIN:
"Järjestelmän arkkitehtuuri on esitetty kuviossa 1."
"Tulokset on koottu taulukkoon 3."
"(Taulukko 2)" viitataan sulkeissa

❌ VÄÄRIN:
"Alla oleva kuvio näyttää..."
"Seuraavassa taulukossa..."
```

## Luetelmat

### Johdantolause + luettelo

```markdown
✅ OIKEIN:

Järjestelmän vaatimukset olivat
- käyttäjäystävällisyys
- skaalautuvuus
- tietoturvallisuus
- ylläpidettävyys.

TAI

Järjestelmän vaatimukset olivat seuraavat:
- Käyttäjäystävällisyys
- Skaalautuvuus
- Tietoturvallisuus
- Ylläpidettävyys
```

### Välimerkit luetteloissa

| Tilanne | Välimerkit |
|---------|------------|
| Ei kokonaisia virkkeitä | pieni alkukirjain, piste vain viimeiseen |
| Kokonaiset virkkeet | Iso alkukirjain, piste jokaiseen |
| Numeroitu lista | 1., 2., 3. |

## Koodilistaukset

### Lyhyet koodit tekstissä

```markdown
Funktio `calculateTotal()` laskee summan.
Muuttuja `userCount` sisältää käyttäjämäärän.
```

### Koodilohkot

```markdown
Tietokantayhteys muodostettiin seuraavasti:

```python
import sqlite3
conn = sqlite3.connect('database.db')
cursor = conn.cursor()
```

Yhteyden muodostamisen jälkeen...
```

### Pitkät koodit

- Sijoita liitteisiin
- Viittaa tekstissä: "Täydellinen lähdekoodi on liitteessä 1."

## Numerot ja yksiköt

```markdown
✅ OIKEIN:
- 15 käyttäjää (numerot luvuilla yli 10)
- viisi testiä (alle 10 sanoin)
- 42 % (välilyönti ennen %)
- 1 000 000 (tuhannet välilyönnillä)
- 100 ms (välilyönti ennen yksikköä)
- 25 °C

❌ VÄÄRIN:
- 15:sta käyttäjästä (ei kaksoispistettä)
- 42% (välilyönti puuttuu)
```

## Tarkistuslista

### Kieliasu
- [ ] Ei puhekielisyyksiä
- [ ] Täsmällinen ilmaisu
- [ ] Ammattisanasto oikein
- [ ] Johdonmukainen terminologia

### Muotoilu
- [ ] LAB-pohja käytössä
- [ ] Oikeat otsikkotyylit
- [ ] Taulukot ja kuviot numeroitu
- [ ] Viittaukset oikein muotoiltu

### Luettavuus
- [ ] Kappaleet 2+ virkettä
- [ ] Sidosteisuus ok
- [ ] Ei liian pitkiä virkkeitä
- [ ] Looginen eteneminen
