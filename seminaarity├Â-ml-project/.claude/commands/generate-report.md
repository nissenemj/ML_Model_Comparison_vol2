# /generate-report - Luo analyysiraportti

Generoi visualisoinnit ja analyysiraportti.

## Käyttö

```
/generate-report [tyyppi] [parametrit]
```

## Raportityypit

| Tyyppi | Sisältö | Käyttö |
|--------|---------|--------|
| eda | Kuvaileva analyysi | Datan ymmärrys |
| validation | Mallin validointi | Tulosten esitys |
| forecast | Ennusteet | Palvelutarpeen ennusteet |
| comparison | Aluevertailu | Hyvinvointialueet |

## Parametrit

| Parametri | Arvot | Oletus |
|-----------|-------|--------|
| format | pdf, html, markdown | markdown |
| figures | true, false | true |
| detailed | true, false | false |

## Työnkulku

1. **Lataa data/tulokset**
2. **Generoi visualisoinnit** (Plotly/Matplotlib)
3. **Laske statistiikat**
4. **Kokoa raportti**
5. **Tallenna** outputs-kansioon

## EDA-raportti

```
/generate-report eda
```

Sisältö:
- Aikasarjakuvaajat
- Korrelaatiomatriisi
- Alueelliset jakaumat
- Puuttuvien arvojen analyysi
- Outlier-tunnistus

## Validointiraportti

```
/generate-report validation --model gradient_boost_esh
```

Sisältö:
- Metriikat (taulukko)
- Ennuste vs. toteutunut (kuvaaja)
- Residuaalit
- Feature importance
- CV-tulokset

## Ennusteraportti

```
/generate-report forecast --horizon 12 --regions all
```

Sisältö:
- Ennusteet alueittain
- Luottamusvälit
- Trendianalyysi
- Riskialueet

## Tulos

```
📊 Generoidaan: EDA-raportti

📈 Kuvaajat:
   ✅ time_series_esh.png
   ✅ correlation_matrix.png
   ✅ regional_boxplot.png
   ✅ missing_values_heatmap.png

📋 Statistiikat:
   - Havaintoja: 2,280
   - Ajanjaksoja: 9 vuotta × 12 kk
   - Alueita: 21
   - Puuttuvia: 2.3%

💾 Tallennettu:
   - outputs/eda_report_20240115.md
   - outputs/figures/
     ├── time_series_esh.png
     ├── correlation_matrix.png
     └── ...
```

## Visualisointistandardit

```python
# Projektin yhtenäinen tyyli
PLOT_STYLE = {
    'figure.figsize': (12, 6),
    'font.size': 12,
    'axes.titlesize': 14,
    'axes.labelsize': 12
}

COLORS = {
    'primary': '#2563eb',
    'secondary': '#64748b',
    'success': '#22c55e',
    'warning': '#f59e0b',
    'danger': '#ef4444'
}
```
