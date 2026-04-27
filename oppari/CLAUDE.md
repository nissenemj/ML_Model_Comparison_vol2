# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Projektin yleiskuvaus

TVT-insinööriopintojen opinnäytetyö: ML-pohjainen erikoissairaanhoidon (ESH) palvelutarpeen ennustaminen julkisilla terveysdatoilla.

## Keskeiset tiedostot

| Tiedosto | Kuvaus |
|----------|--------|
| `ESH_Palvelutarve_Final.ipynb` | **Päänotebook** - totuuslähde kaikille tuloksille |
| `thesis_final/docs/oppari_lab_final_v4.md` | Lopullinen opinnäytetyö (markdown) |
| `thesis_final/docs/oppari_lab_final_v4.docx` | Lopullinen opinnäytetyö (Word) |
| `thesis_final/docs/TRUTH_TABLE.md` | Kriittiset arvot notebookista |
| `outputs/tables/*.csv` | CV-tulokset, mallivertailu, HVA-ennusteet |

## Komennot

### Notebook-suoritus
```bash
# Suorita notebook ja tallenna HTML
jupyter nbconvert --to html --execute ESH_Palvelutarve_Final.ipynb

# Vain HTML ilman suoritusta (säilyttää aiemmat tulokset)
jupyter nbconvert --to html ESH_Palvelutarve_Final.ipynb
```

### Word-dokumentti markdownista
```bash
cd thesis_final/docs && python3 generate_word_v4.py
```

### Ympäristö
```bash
# Aktivoi venv
.venv\Scripts\activate  # Windows

# Riippuvuudet
pip install pandas numpy scikit-learn xgboost lightgbm statsmodels prophet tensorflow keras shap plotly matplotlib seaborn python-docx
```

## Slash-komennot

| Komento | Toiminto |
|---------|----------|
| `/fetch-data` | Hae data Sotkanet/Tilastokeskus API:sta |
| `/train-model` | Kouluta ja validoi malli |
| `/generate-report` | Luo analyysiraportti |
| `/thesis-section` | Kirjoita opinnäytetyön osio |

## Arkkitehtuuri

### Datan virtaus
```
Sotkanet API → data/raw/*.parquet → piirre-engineering →
→ Panel CV (5-fold) → mallivertailu → HVA-aggregointi → ennusteet
```

### Kriittiset arvot (muista nämä!)
- **Aineisto**: 396 kuntaa × 9 vuotta = 3 564 havaintoa, 8 mallinnuspiirrettä (7 raakaindikaattoria)
- **CV-foldit**: test years 2018, 2019, 2020, 2021, 2022 (EI 2023)
- **Paras malli**: Ridge Lag1 (R² = 0.498) > LSTM (0.426) > RandomForest (0.416)
- **Shuffle-placebo**: R² = -0.0015 (ei datavuotoa)
- **Friedman-testi**: χ² = 17.727, p = 0.038 (merkitsevä)
- **HVA-kattavuus**: 237/396 kuntaa (60%)

### Mallivertailun rakenne
- **Koe A**: Täysfeature-mallit (8 piirrettä) - LSTM voittaa
- **Koe B**: Sanity check (vain lag1) - Ridge(lag1) voittaa kaikki

## Datalähteet

| API | URL | Käyttö |
|-----|-----|--------|
| Sotkanet | `sotkanet.fi/rest/1.1/` | Terveysindikaattorit |
| Tilastokeskus | `pxdata.stat.fi/PxWeb/api/v1/` | Väestö, talous |

### Tärkeät indikaattorit
- **1257**: ESH somaattiset hoitojaksot /1000 as (kohdemuuttuja)
- **1560**: ESH vuodeosastohoitopäivät /1000 as
- **1253**: ESH avohoitokäynnit /1000 as
- **244**: Sairastavuusindeksi
- **127**: Väestö

## Koherenssivaatimus

Opinnäytetyön ja notebookin on oltava koherentteja. Jos muutat notebookia:
1. Päivitä `TRUTH_TABLE.md`
2. Tarkista vastaavat kohdat `oppari_lab_final_v4.md`:ssä
3. Päivitä tiivistelmä ja abstract tarvittaessa

## Agentit (.claude/agents/)

| Agentti | Rooli |
|---------|-------|
| data-engineer | API-integraatiot, ETL |
| ml-scientist | Mallinnus, validointi |
| healthcare-analyst | Domain-tulkinta |
| thesis-writer | Tieteellinen kirjoittaminen |

## Eettiset näkökohdat

- Vain julkista, aggregoitua dataa (CC BY 4.0)
- Ei yksilötason terveystietoja
- Mallin rajoitukset dokumentoitu (HVA 60% kattavuus)
