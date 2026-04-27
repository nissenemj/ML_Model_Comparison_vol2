# OPINNÄYTETYÖ: Viralliset dokumentit

**Päivitetty:** 2025-01-06
**Totuuslähde:** `notebooks/ESH_Palvelutarve_Final.ipynb`

---

## Kansiorakenne

```
thesis_final/
├── README.md                    # Tämä tiedosto
├── docs/                        # Opinnäytetyödokumentit
│   ├── oppari_lab_final_v2.md   # Pääasiakirja (korjattu Markdown)
│   ├── oppari_lab_final_v5.docx # Pääasiakirja (Word)
│   ├── tiivistelma.md           # Tiivistelmä (suomi)
│   ├── abstract.md              # Abstract (englanti)
│   ├── lyhenneluettelo.md       # Lyhenteet
│   ├── TRUTH_TABLE.md           # Viralliset luvut totuuslähteestä
│   ├── DATA_FLOW.md             # Datapipeline-dokumentaatio
│   ├── CORRECTIONS.md           # Tehdyt korjaukset
│   └── INTERPRETATIONS_FIXED.md # Korjatut tulkinnat
├── tables/                      # Tulostaulukot (CSV)
│   ├── model_summary_final.csv  # Mallien yhteenveto
│   ├── cv_results_final.csv     # CV-tulokset foldeittain
│   ├── sanity_checks_final.csv  # Validointikokeet
│   └── hva_forecasts_final.csv  # HVA-ennusteet 2024-2026
├── notebooks/                   # Totuuslähde
│   ├── ESH_Palvelutarve_Final.ipynb      # Pääanalyysi (Jupyter)
│   └── ESH_Palvelutarve_Final_report.html # HTML-raportti
└── figures/                     # Kuvat (tyhjä, kuvat notebookissa)
```

---

## Pääasiakirjat

| Tiedosto | Kuvaus | Status |
|----------|--------|--------|
| `oppari_lab_final_v4.md` | Korjattu Markdown-versio | **VIRALLINEN** |
| `oppari_lab_final_v5.docx` | Viimeisin Word-versio | Viimeisin |

---

## Keskeiset tulokset

### Mallivertailu (Koe A: 19 piirrettä)

| Sijoitus | Malli | R² | RMSE |
|----------|-------|-----|------|
| 1 | **LSTM** | 0.426 | 22.24 |
| 2 | RandomForest | 0.416 | 22.11 |
| 3 | Ridge | 0.405 | 22.57 |

### Sanity Check (Koe B: Lag1 only)

| Malli | R² | Huomautus |
|-------|-----|-----------|
| **Ridge Lag1** | **0.498** | PARAS KOKONAISUUDESSAAN |
| Naive Regional | 0.449 | Baseline |

### Tilastollinen testi

| Testi | Arvo | P-arvo | Johtopäätös |
|-------|------|--------|-------------|
| Friedman | χ² = 17.73 | 0.038 | **MERKITSEVÄ** (p < 0.05) |

---

## Kriittiset huomiot

1. **Totuuslähde**: Kaikki luvut tulevat `ESH_Palvelutarve_Final.ipynb` -notebookista
2. **HVA-coverage**: 60% kunnista mapattu (237/395)
3. **Mean reversion**: Ridge oppii (β<1), Naive EI opi (β=1)
4. **Paras malli**: Ridge Lag1 (R²=0.498), ei LSTM/RF

---

## Versiohistoria

| Versio | Päivämäärä | Muutokset |
|--------|------------|-----------|
| v2 | 2025-01-06 | Korjattu Friedman, mean reversion, mallijärjestys |
| v1 | 2025-01-05 | Alkuperäinen (sisälsi virheitä) |
