# Terveysindikaattorit palvelutarpeen arviointiin

## THL Sotkanet - Keskeiset indikaattorit

### Väestö ja rakenne

| ID | Nimi | Yksikkö | Kuvaus |
|----|------|---------|--------|
| 127 | Väestö 31.12 | hlö | Kokonaisväestö |
| 181 | 65+ osuus | % | Vanhusväestön osuus |
| 175 | 0-14 osuus | % | Lasten osuus |
| 169 | Huoltosuhde | % | (0-14 + 65+) / 15-64 |
| 170 | Väestöennuste | hlö | Tilastokeskuksen ennuste |
| 178 | Muuttoliike | hlö | Nettomuutto |

### Sairastavuus

| ID | Nimi | Yksikkö | Tulkinta |
|----|------|---------|----------|
| 244 | Sairastavuusindeksi | indeksi | 100 = koko maa, ikävakioitu |
| 284 | Diabetes | % | Erityiskorvausoikeutetut |
| 417 | Mielenterveys ESH | /1000 | Erikoissairaanhoidon käynnit |
| 3127 | Sydän- ja verisuonitaudit | /1000 | Erikoishoitokäynnit |
| 3156 | Syöpätaudit | /1000 | Erikoishoitokäynnit |
| 286 | Verenpainetauti | % | Erityiskorvausoikeutetut |
| 285 | Astma | % | Erityiskorvausoikeutetut |

### Palvelujen käyttö - PTH

| ID | Nimi | Yksikkö | Kuvaus |
|----|------|---------|--------|
| 1552 | PTH avohoidon käynnit | /1000 | Kaikki avokäynnit |
| 3084 | Lääkärikäynnit | /1000 | PTH lääkäri |
| 3085 | Hoitajakäynnit | /1000 | PTH hoitaja |
| 3135 | Hammashoito | /1000 | Suun terveydenhuolto |

### Palvelujen käyttö - ESH

| ID | Nimi | Yksikkö | Kuvaus |
|----|------|---------|--------|
| 2846 | Somaattinen ESH | /1000 | Hoitojaksot |
| 3054 | ESH avokäynnit | /1000 | Poliklinikkakäynnit |
| 3210 | Päivystyskäynnit | /1000 | ESH päivystys |
| 2852 | Leikkaustoimenpiteet | /1000 | Kirurgia |
| 3055 | Psykiatria ESH | /1000 | Psyk. hoitojaksot |

### Sosioekonominen asema

| ID | Nimi | Yksikkö | Vaikutus |
|----|------|---------|----------|
| 181 | Työttömyysaste | % | Lisää palvelutarvetta |
| 3219 | Toimeentulotuki | % | Korkea = korkea tarve |
| 179 | Yksinasuvat | % | Vähemmän epävirallista hoivaa |
| 3089 | Koulutustaso | % | Matala = korkeampi tarve |

## Indikaattoreiden käyttö mallinnuksessa

### Feature-kategoriat

```python
FEATURE_CATEGORIES = {
    'demographic': [127, 181, 175, 169, 178],  # Väestö
    'morbidity': [244, 284, 417, 3127, 3156],  # Sairastavuus
    'socioeconomic': [181, 3219, 179, 3089],   # SES
    'service_use': [1552, 2846, 3054, 3210]    # Palvelut
}

TARGET_INDICATORS = {
    'esh_visits': 2846,      # ESH hoitojaksot
    'esh_outpatient': 3054,  # ESH avokäynnit
    'emergency': 3210        # Päivystyskäynnit
}
```

### Korrelaatiomatriisi (tyypilliset)

| | Sairastavuus | Työttömyys | Ikärakenne | ESH käyttö |
|---|---|---|---|---|
| Sairastavuus | 1.00 | 0.65 | 0.72 | 0.81 |
| Työttömyys | 0.65 | 1.00 | 0.45 | 0.58 |
| Ikärakenne | 0.72 | 0.45 | 1.00 | 0.75 |
| ESH käyttö | 0.81 | 0.58 | 0.75 | 1.00 |

## Alueelliset keskiarvot (2023)

### Hyvinvointialueet

| Alue | Sairastavuus | ESH käynnit | PTH käynnit |
|------|--------------|-------------|-------------|
| Uusimaa | 91 | 850 | 1200 |
| Varsinais-Suomi | 95 | 920 | 1350 |
| Pirkanmaa | 97 | 880 | 1280 |
| Pohjois-Savo | 112 | 1050 | 1500 |
| Pohjois-Karjala | 118 | 1100 | 1550 |
| Lappi | 108 | 950 | 1400 |
| **Koko maa** | **100** | **920** | **1320** |

### Alue-erot selittävinä tekijöinä

1. **Korkea sairastavuus (Itä-Suomi)**
   - Ikärakenne (vanhempi väestö)
   - Elintavat (tupakointi, alkoholi)
   - Sosioekonominen asema
   - Perimä

2. **Matala sairastavuus (Etelä-Suomi)**
   - Nuorempi väestö
   - Korkeampi koulutus
   - Parempi toimeentulo
   - Valikoiva muutto

## Aikasarjojen erityispiirteet

### Kausivaihtelu

```
ESH käynnit kuukausittain:
      +
     /|\
    / | \
   /  |  \
  /   |   \
-+----+----+--> kuukausi
 J F M A M J J A S O N D

Huiput: Talvi (infektiot), Kevät (elektiivinen)
Minimit: Kesä (lomat)
```

### Trendit

- **2015-2019**: Tasainen kasvu ~2%/v
- **2020-2021**: COVID-pudotus -15%
- **2022-2023**: Palautuminen, hoitovelka

### Rakenteelliset muutokset

| Vuosi | Muutos | Vaikutus dataan |
|-------|--------|-----------------|
| 2020 | COVID-pandemia | Jyrkkä pudotus |
| 2021 | Rokotukset | Palautuminen |
| 2023 | Hyvinvointialueet | Raportointitavan muutos |

## Tulkintaohjeet

### Mitä korkea sairastavuusindeksi kertoo?

- **>110**: Merkittävästi keskiarvoa korkeampi
- **100-110**: Lähellä keskiarvoa
- **<100**: Keskiarvoa matalampi

### ESH käytön tulkinta

Korkea ESH käyttö voi tarkoittaa:
1. Korkea palvelutarve (sairastavuus)
2. Hyvä saatavuus (lähellä sairaalaa)
3. PTH:n riittämättömyys (yliohjautuminen)
4. Hoitokäytäntöjen erot

### Varoitukset

- **Ecological fallacy**: Aluetaso ≠ yksilötaso
- **Tarjontaindusoitu kysyntä**: Saatavuus → käyttö
- **Raportointivirheet**: Eri alueet raportoivat eri tavoin
