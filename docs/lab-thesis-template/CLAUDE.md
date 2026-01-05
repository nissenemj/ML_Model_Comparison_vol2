# LAB-ammattikorkeakoulu: Opinnäytetyön kirjoitusohje (TVT-insinööri)

## Yleiskuvaus

Tieto- ja viestintätekniikan (TVT) insinööriopinnäytetyön kirjoitusohje LAB-ammattikorkeakoulun vaatimusten mukaisesti. 15 opintopisteen laajuinen opinnäytetyö, joka tallennetaan Theseus-järjestelmään.

## Opinnäytetyön tyypit

| Tyyppi | Kuvaus | TVT-esimerkki |
|--------|--------|---------------|
| **Tutkimuksellinen** | Tiedon tuottaminen tutkimusmenetelmin | ML-mallin kehitys, tietoturva-analyysi |
| **Toiminnallinen** | Konkreettinen tuotos/sovellus | Web-sovellus, IoT-järjestelmä |
| **Yhdistelmä** | Molemmat elementit | Järjestelmä + sen evaluointi |

## Opinnäytetyön rakenne (LAB-ohje)

```
1. Nimiösivu (LAB-pohja)
2. Tiivistelmä (1 sivu, suomeksi)
3. Abstract (1 sivu, englanniksi)
4. Sisällysluettelo
5. Lyhenneluettelo / Käsitteet (tarvittaessa)

6. JOHDANTO
   - Tausta ja motivaatio
   - Tavoite ja tutkimuskysymykset
   - Rajaukset
   - Työn rakenne

7. TIETOPERUSTA / TEOREETTINEN VIITEKEHYS
   - Aiheeseen liittyvä teoria
   - Aiemmat tutkimukset
   - Käytetyt teknologiat/menetelmät

8. AINEISTO JA MENETELMÄT / TOTEUTUS
   - Tutkimusmenetelmät tai kehitysmenetelmät
   - Käytetyt työkalut ja teknologiat
   - Aineiston keruu

9. TULOKSET / TOTEUTETTU JÄRJESTELMÄ
   - Saavutetut tulokset
   - Toteutettu järjestelmä/sovellus
   - Testaus ja validointi

10. YHTEENVETO JA POHDINTA
    - Tavoitteiden saavuttaminen
    - Johtopäätökset
    - Rajoitukset
    - Jatkokehitysideat

LÄHTEET
LIITTEET (tarvittaessa)
```

## TVT-spesifit vaatimukset

### Tekninen dokumentaatio
- Arkkitehtuurikuvaukset
- Luokka- ja sekvenssikaaviot (UML)
- Tietokantakaaviot (ER)
- API-dokumentaatio

### Koodilistat
- Vain olennaiset koodinpätkät tekstiin
- Laajemmat koodit liitteisiin
- Syntaksiväritys suositeltavaa

### Kuvakaappaukset
- Käyttöliittymät
- Testauksen tulokset
- Järjestelmän toiminta

## Arviointikriteerit (LAB)

| Kriteeri | Sisältö |
|----------|---------|
| **Aiheen valinta ja tavoitteet** | Ajankohtaisuus, rajaus, tavoitteiden selkeys |
| **Tietoperusta ja lähteet** | Monipuolisuus, ajankohtaisuus, kriittisyys |
| **Toteutus ja menetelmät** | Menetelmän sopivuus, aineiston laatu |
| **Tulokset ja johtopäätökset** | Havainnollisuus, yhteys tavoitteisiin |
| **Asiantuntijuus ja prosessi** | Itsenäisyys, eettisyys, yhteistyö |
| **Raportointi ja kieliasu** | Rakenne, asiatyyli, viittaukset |

## Agentit

| Agentti | Rooli |
|---------|-------|
| **thesis-structure** | Rakenne ja jäsentely LAB-ohjeen mukaan |
| **lab-style-guide** | LAB:n kirjoitustyyli ja muotoilu |
| **references-expert** | Viittaukset ja lähdeluettelo |
| **tvt-technical** | Tekninen dokumentaatio (UML, koodi, arkkitehtuuri) |
| **quality-checker** | Laadunvarmistus ja arviointikriteerit |

## Komennot

| Komento | Toiminto |
|---------|----------|
| `/write-section` | Kirjoita opinnäytetyön osio |
| `/check-format` | Tarkista LAB-muotoiluvaatimukset |
| `/add-reference` | Lisää lähdeviite oikein |
| `/create-diagram` | Luo tekninen kaavio (UML, ER) |

## LAB-muotoiluvaatimukset

### Fontti ja asettelu
- Kirjasinlaji: Times New Roman tai Arial
- Leipäteksti: 12 pt, riviväli 1.5
- Marginaalit: LAB-pohjan mukaiset
- Tasaus: molemmat reunat

### Otsikointi
- 3 otsikkotasoa maksimissaan
- Ei pistettä otsikon numeron perään
- Alalukuja vähintään 2 (3.1 → 3.2)

### Taulukot ja kuviot
- Numero ja otsikko ALAPUOLELLE
- Viittaus tekstissä ennen esiintymistä
- Lähde sulkeissa otsikon jälkeen

## Viittausjärjestelmä (LAB)

### Tekstiviite
```
(Tekijä vuosi, sivu)
(Hirsjärvi ym. 2009, 43–45)
(Juholin 2016a; Juholin 2016b)
```

### Lähdeluettelo
```
Hirsjärvi, S., Remes, P. & Sajavaara, P. 2009. Tutki ja 
  kirjoita. 15. uudistettu painos. Helsinki: Tammi.

Vihtonen, J. 2016. Artikkelin otsikko. Organisaatio. 
  Viitattu 30.1.2020. Saatavissa http://www.example.com
```

## Prosessin vaiheet

```
┌─────────────────┐
│  SUUNNITTELU    │ 5 op
│  - Aihe         │
│  - Ohjaaja      │
│  - Suunnitelma  │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  TOTEUTUS       │ 5 op
│  - Tietoperusta │
│  - Kehitys/     │
│    tutkimus     │
└────────┬────────┘
         │
         ▼
┌─────────────────┐
│  VIIMEISTELY    │ 5 op
│  - Raportointi  │
│  - Turnitin     │
│  - Kypsyysnäyte │
│  - Theseus      │
└─────────────────┘
```

## Eettiset näkökohdat

- TENK:n hyvä tieteellinen käytäntö
- Tietosuojailmoitus (GDPR)
- Tutkimusluvat tarvittaessa
- Tekijänoikeudet (Creative Commons)

## Julkaiseminen

1. **Turnitin-tarkastus** (plagiaatintunnistus)
2. **Kypsyysnäyte** (essee, tiedote tai artikkeli)
3. **Theseus-tallennus** (PDF, max 512 MB)
4. **Arviointi** (ohjaaja + toinen arvioija)

## Linkit

- LAB opinnäytetyöohje: https://elab.lab.fi
- Theseus: https://www.theseus.fi
- LAB kirjasto: https://kirjasto.lab.fi
