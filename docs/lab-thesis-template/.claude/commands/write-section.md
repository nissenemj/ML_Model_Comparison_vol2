# /write-section - Kirjoita opinnäytetyön osio

Kirjoita LAB-opinnäytetyön osio LAB:n ohjeiden mukaisesti.

## Käyttö

```
/write-section [osio] [parametrit]
```

## Osiot

| Osio | Kuvaus |
|------|--------|
| tiivistelma | Suomenkielinen tiivistelmä |
| abstract | Englanninkielinen tiivistelmä |
| johdanto | Tausta, tavoite, rajaus, rakenne |
| tietoperusta | Teoreettinen viitekehys |
| menetelmat | Käytetyt menetelmät ja teknologiat |
| toteutus | Tekninen toteutus |
| tulokset | Saavutetut tulokset |
| pohdinta | Yhteenveto ja pohdinta |

## Työnkulku

1. **Lue agentit**: 
   - `thesis-structure.md` (rakenne)
   - `lab-style-guide.md` (tyyli)
   
2. **Tarkista vaatimukset**:
   - Sisältövaatimukset osiolle
   - Pituussuositus
   
3. **Kirjoita osio**:
   - LAB:n asiatyylillä
   - Oikeat viittaukset
   
4. **Tarkista laatu**:
   - `quality-checker.md` kriteerit

## Esimerkki

```
/write-section johdanto --aihe "ML-pohjainen ennustemalli" --toimeksiantaja "Yritys Oy"
```

## Tulos

```markdown
1 JOHDANTO

Koneoppiminen on noussut keskeiseksi teknologiaksi yritysten 
päätöksenteossa. Erityisesti ennustemallit mahdollistavat 
datalähtöisen suunnittelun...

Opinnäytetyön toimeksiantajana toimii Yritys Oy, joka on 
erikoistunut [toimialaan]...

Työn tavoitteena on kehittää koneoppimismalli, joka ennustaa 
[mitä]. Työ vastaa seuraaviin tutkimuskysymyksiin:
1. Miten [kysymys]?
2. Millainen [kysymys]?

Työ rajataan koskemaan [rajaus]...

Luvussa 2 käsitellään työn teoreettista viitekehystä...
```
