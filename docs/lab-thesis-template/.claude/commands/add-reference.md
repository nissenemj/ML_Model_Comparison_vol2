# /add-reference - Lisää lähdeviite

Lisää lähdeviite LAB:n viittausjärjestelmän mukaisesti.

## Käyttö

```
/add-reference [tyyppi] [tiedot]
```

## Lähdetyypit

| Tyyppi | Kuvaus |
|--------|--------|
| kirja | Painettu kirja |
| artikkeli | Tieteellinen artikkeli |
| verkko | Verkkosivusto |
| opinnaytetyo | Opinnäytetyö Theseuksessa |
| dokumentaatio | Tekninen dokumentaatio |
| laki | Laki tai asetus |

## Esimerkit

### Kirja
```
/add-reference kirja --tekija "Hirsjärvi, S., Remes, P. & Sajavaara, P." --vuosi 2009 --nimi "Tutki ja kirjoita" --paikka "Helsinki" --kustantaja "Tammi"
```

**Tulos:**
```
Tekstiviite: (Hirsjärvi ym. 2009, [sivu])

Lähdeluettelo:
Hirsjärvi, S., Remes, P. & Sajavaara, P. 2009. Tutki ja 
  kirjoita. Helsinki: Tammi.
```

### Verkkolähde
```
/add-reference verkko --tekija "THL" --vuosi 2023 --nimi "Terveysindikaattorit" --url "https://thl.fi/indikaattorit"
```

**Tulos:**
```
Tekstiviite: (THL 2023)

Lähdeluettelo:
THL. 2023. Terveysindikaattorit. Viitattu [pvm]. 
  Saatavissa https://thl.fi/indikaattorit
```

### Dokumentaatio (TVT)
```
/add-reference dokumentaatio --nimi "React" --vuosi 2024 --url "https://react.dev"
```

**Tulos:**
```
Tekstiviite: (React 2024)

Lähdeluettelo:
React. 2024. React Documentation. Viitattu [pvm]. 
  Saatavissa https://react.dev/
```

### Opinnäytetyö
```
/add-reference opinnaytetyo --tekija "Virtanen, M." --vuosi 2023 --nimi "Sovelluskehitys Reactilla" --koulu "LAB-ammattikorkeakoulu" --urn "URN:NBN:fi:amk-202304123456"
```

**Tulos:**
```
Tekstiviite: (Virtanen 2023)

Lähdeluettelo:
Virtanen, M. 2023. Sovelluskehitys Reactilla. LAB-
  ammattikorkeakoulu. Opinnäytetyö. Viitattu [pvm]. 
  Saatavissa https://urn.fi/URN:NBN:fi:amk-202304123456
```

### Laki
```
/add-reference laki --nimi "Tietosuojalaki" --numero "1050/2018"
```

**Tulos:**
```
Tekstiviite: (Tietosuojalaki 1050/2018, [pykälä] §)

Lähdeluettelo:
Tietosuojalaki 1050/2018.
```

## Parametrit

| Parametri | Pakollisuus | Kuvaus |
|-----------|-------------|--------|
| --tekija | Kyllä* | Tekijä(t) |
| --vuosi | Ei | Julkaisuvuosi |
| --nimi | Kyllä | Teoksen/artikkelin nimi |
| --paikka | Ei | Kustantajan paikka (kirja) |
| --kustantaja | Ei | Kustantaja (kirja) |
| --url | Ei | Verkko-osoite |
| --doi | Ei | DOI-tunniste |
| --lehti | Ei | Lehden nimi (artikkeli) |
| --koulu | Ei | Korkeakoulu (opinnäytetyö) |
| --urn | Ei | URN-tunniste |
| --numero | Ei | Lain numero |

*Tai organisaatio, jos tekijä tuntematon
