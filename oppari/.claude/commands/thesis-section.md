# /thesis-section - Kirjoita opinnäytetyön osio

Kirjoita tai muokkaa opinnäytetyön osio tieteellisellä tyylillä.

## Käyttö

```
/thesis-section [osio] [parametrit]
```

## Osiot

| Osio | Sisältö | Pituus |
|------|---------|--------|
| johdanto | Tausta, tavoitteet, rajaukset | 2-3 sivua |
| teoria | Teoreettinen viitekehys | 5-10 sivua |
| menetelmat | Aineisto ja menetelmät | 3-5 sivua |
| toteutus | Tekninen toteutus | 3-5 sivua |
| tulokset | Analyysin tulokset | 5-8 sivua |
| pohdinta | Tulkinta, rajoitukset | 3-5 sivua |
| yhteenveto | Tiivistelmä | 1 sivu |

## Parametrit

| Parametri | Arvot | Oletus |
|-----------|-------|--------|
| style | amk, yliopisto | amk |
| draft | true, false | true |
| references | true, false | true |

## Työnkulku

1. **Lue agent**: `view .claude/agents/thesis-writer.md`
2. **Hae konteksti**: Data, tulokset, aiemmat osiot
3. **Kirjoita luonnos**
4. **Tarkista tyyli**: Tieteellinen, AMK-muoto
5. **Lisää viitteet**
6. **Tallenna**

## Esimerkki

```
/thesis-section menetelmat
```

## Tulos

```
📝 Kirjoitetaan: 3. Aineisto ja menetelmät

## 3.1 Datalähteet

Tutkimuksen aineisto koottiin kolmesta julkisesta 
tietolähteestä (Taulukko 1). THL:n Sotkanet-palvelusta 
haettiin terveysindikaattorit vuosilta 2015–2023...

[Taulukko 1: Datalähteet]
| Lähde          | Sisältö              | n      |
|----------------|----------------------|--------|
| THL Sotkanet   | Terveysindikaattorit | 45 000 |
| Tilastokeskus  | Väestödata           | 15 000 |

## 3.2 Muuttujat

Kohdemuuttujana käytettiin erikoissairaanhoidon 
hoitojaksoja tuhatta asukasta kohden (Sotkanet ID 2846). 
Selittävinä muuttujina mallissa käytettiin...

[jatkuu...]

💾 Tallennettu: docs/luonnos_menetelmat_v1.md
📚 Viitteet: 12 lähdettä
⚠️  Tarkista: Taulukko 1 muotoilu
```

## Kirjoitusohje

### Tieteellinen tyyli

```markdown
✅ HYVÄ:
"Mallin suorituskyky osoittautui hyväksi validointiaineistossa 
(RMSE = 8.3%, R² = 0.81). Tulokset ovat linjassa aiempien 
tutkimusten kanssa (Korhonen ym., 2022)."

❌ VÄLTÄ:
"Malli toimi tosi hyvin ja sain hyviä tuloksia."
```

### Viittaaminen

```markdown
Tekstiviite:
- Korhonen (2022) tutki...
- ...aiemmassa tutkimuksessa (Korhonen, 2022).

Lähdeluettelo:
Korhonen, A. (2022). Terveydenhuollon palvelutarpeen 
  ennustaminen. Sosiaalilääketieteen aikakauslehti, 
  59(3), 234-248.
```

## Liitännäisyys muihin komentoihin

- `/generate-report` → Tulososion kuviot
- `/train-model` → Menetelmäosion mallikuvaukset
- `/fetch-data` → Aineisto-osion tiedot
