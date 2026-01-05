# Seminaarityö: ML-pohjainen palvelutarpeen arviointi erikoissairaanhoitoon

## Projektin yleiskuvaus

TVT-insinööriopintojen opinnäytetyö, jossa kehitetään koneoppimismallinnus erikoissairaanhoidon (ESH) palvelutarpeen ennustamiseen käyttäen julkisia terveysdatoja.

## Tavoitteet

1. **Datan keruu**: Automaattinen lataus THL Sotkanet, Tilastokeskus ja Kela API:sta
2. **Mallintaminen**: SARIMAX (aikasarja) + Gradient Boosting (ML) -mallien kehitys
3. **Ennustaminen**: PTH- ja ESH-palveluiden kysynnän ennustaminen alueittain
4. **Dokumentointi**: Tieteellinen raportointi opinnäytetyömuodossa

## Teknologiapino

| Kategoria | Teknologiat |
|-----------|-------------|
| Data | pandas, numpy, parquet, polars |
| ML | scikit-learn, statsmodels, xgboost |
| Visualisointi | plotly, matplotlib, seaborn |
| Ympäristö | Jupyter, Marimo, Python 3.11+ |
| Dokumentointi | LaTeX, Markdown, docx |

## Datalähteet

| API | Sisältö | Formaatti |
|-----|---------|-----------|
| THL Sotkanet | Terveysindikaattorit (1000+ mittaria) | JSON/CSV |
| Tilastokeskus PxWeb | Väestö, talous, koulutus | PX-Web API |
| Kela Avoindata | Sairausvakuutus, lääkekorvaukset | CSV/JSON |

## Projektirakenne

```
Seminaarityö/
├── CLAUDE.md              # Tämä tiedosto
├── .claude/
│   ├── agents/            # Erikoistuneet agentit
│   └── commands/          # Slash-komennot
├── skills/                # Taitopaketit
│   ├── data-engineering/  # Datan keruu ja käsittely
│   ├── ml-modeling/       # Koneoppimismallinnus
│   └── healthcare-domain/ # Terveydenhuollon domain
├── oppari/
│   ├── Oppari_Pipeline.ipynb
│   ├── marimo_app_runko.py
│   ├── data/
│   │   ├── raw/           # Parquet-välimuisti
│   │   └── processed/     # Käsitelty data
│   └── outputs/           # Kuvat, taulukot
└── docs/                  # Opinnäytetyödokumentit
```

## Agentit

| Agentti | Rooli |
|---------|-------|
| data-engineer | API-integraatiot, datan laatu, ETL-putket |
| ml-scientist | Mallinnus, validointi, hyperparametrit |
| healthcare-analyst | Terveydenhuollon domain, tulkinta |
| thesis-writer | Tieteellinen kirjoittaminen, rakenne |
| code-reviewer | Koodin laatu, testaus, dokumentointi |

## Komennot

| Komento | Toiminto |
|---------|----------|
| `/fetch-data` | Hae uusin data API:sta |
| `/train-model` | Kouluta ja validoi malli |
| `/generate-report` | Luo analyysiraportti |
| `/thesis-section` | Kirjoita opinnäytetyön osio |

## Laadunvarmistus

### Datan laatu
- Puuttuvien arvojen käsittely dokumentoitu
- Outlier-analyysi suoritettu
- Aikasarjojen stationaarisuus testattu

### Mallien validointi
- Train/test/validation split (70/15/15)
- Cross-validation aikasarjoille (TimeSeriesSplit)
- Metriikat: RMSE, MAE, MAPE, R²

### Tieteellinen laatu
- Toistettavuus (random seed, versiointi)
- Lähteiden merkitseminen
- Metodologian dokumentointi

## Eettiset näkökohdat

- Käytetään vain julkista, aggregoitua dataa
- Ei yksilötason terveystietoja
- Tulokset esitetään alueellisina keskiarvoina
- Mallin rajoitukset dokumentoidaan selkeästi

## Viitteet

- THL Sotkanet API: https://sotkanet.fi/sotkanet/fi/ohje/rajapinta
- Tilastokeskus API: https://stat.fi/tup/rajapintapalvelut/index.html
- Kela Avoindata: https://www.kela.fi/avoindata
