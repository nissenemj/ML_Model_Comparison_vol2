# /fetch-data - Datan haku API:sta

Hae uusin data julkisista rajapinnoista.

## Käyttö

```
/fetch-data [lähde] [parametrit]
```

## Parametrit

| Parametri | Arvot | Oletus |
|-----------|-------|--------|
| lähde | sotkanet, tilastokeskus, kela, all | all |
| vuodet | 2015-2023, custom | 2015-2023 |
| alueet | maakunnat, kunnat, hva | maakunnat |
| indikaattorit | lista ID:itä tai preset | preset |

## Preset-indikaattorit

```python
PRESETS = {
    'demographic': [127, 181, 175, 169],
    'morbidity': [244, 284, 417, 3127],
    'service_use': [1552, 2846, 3054, 3210],
    'socioeconomic': [181, 3219, 179, 3089]
}
```

## Työnkulku

1. **Lue skill**: `view skills/data-engineering/SKILL.md`
2. **Tarkista välimuisti**: `data/raw/*.parquet`
3. **Hae API:sta**: Retry-logiikalla
4. **Validoi**: Schema, arvoalueet
5. **Tallenna**: Parquet + metadata
6. **Raportoi**: Mitä haettiin, puutteet

## Esimerkki

```
/fetch-data sotkanet --vuodet 2018-2023 --indikaattorit demographic,morbidity
```

## Tulos

```
✅ Haettu 4 indikaattoria (Sotkanet)
   - Väestö (127): 19 aluetta × 6 vuotta = 114 havaintoa
   - 65+ osuus (181): 114 havaintoa
   - ...
   
💾 Tallennettu: data/raw/sotkanet_demographic_2024-01-15.parquet
⚠️  Puuttuvat: Kainuu 2018 (3 havaintoa)
```
