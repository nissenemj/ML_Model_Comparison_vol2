---
name: healthcare-domain
description: Suomalaisen terveydenhuoltojärjestelmän domain-osaaminen palvelutarpeen arviointiin. Käytä kun tarvitset tietoa SOTE-rakenteesta, hyvinvointialueista, PTH/ESH-palveluista, terveysindikaattoreista tai alueellisista eroista.
---

# Healthcare Domain Skill

Suomalaisen terveydenhuollon palvelutarpeen arvioinnin domain-osaaminen.

## SOTE-rakenne (2023 alkaen)

```
                  Valtio (STM, THL)
                        │
    ┌───────────────────┴───────────────────┐
    │     21 Hyvinvointialuetta + HUS       │
    └───────────────────┬───────────────────┘
                        │
        ┌───────────────┼───────────────────┐
        ▼               ▼                   ▼
   ┌─────────┐    ┌─────────┐         ┌─────────┐
   │   PTH   │    │   ESH   │         │ Sosiaa- │
   │Perus-   │    │Erikois- │         │ lipal-  │
   │tervey-  │    │sairaan- │         │ velut   │
   │denhuolto│    │hoito    │         │         │
   └─────────┘    └─────────┘         └─────────┘
```

## Hyvinvointialueet

| Koodi | Alue | Väestö (2023) | Erityispiirteet |
|-------|------|---------------|-----------------|
| 01 | Helsinki | 1.5M | Erikoistunut, keskitetty |
| 02 | Vantaa-Kerava | 350k | Kasvava, nuori |
| 03 | Länsi-Uusimaa | 480k | Vauras, hajautunut |
| 04 | Keski-Uusimaa | 200k | Kasvava |
| 05 | Itä-Uusimaa | 100k | Kaksikielinen |
| ... | ... | ... | ... |
| 11 | Pohjois-Savo | 240k | Korkea sairastavuus |
| ... | ... | ... | ... |

## Palvelutarpeen mittarit

### Pääindikaattorit

| Mittari | Kuvaus | Lähde | Päivitys |
|---------|--------|-------|----------|
| THL Sairastavuusindeksi | Ikävakioitu, 100=maa | Sotkanet | Vuosittain |
| ESH käynnit/1000 as | Hoitojaksot | Sotkanet | Vuosittain |
| PTH käynnit/1000 as | Avohoidon käynnit | Sotkanet | Vuosittain |
| Päivystyskäynnit | ESH päivystys | Sotkanet | Vuosittain |

### Palvelutarpeen ajurit

Katso tarkemmin: [indicators.md](references/indicators.md)

## Alueelliset erot

| Alue | Sairastavuus | ESH käyttö | Erityispiirteet |
|------|--------------|------------|-----------------|
| Uusimaa | 91 (matala) | 85 | Paras saatavuus |
| Pohjois-Savo | 112 (korkea) | 105 | Ikääntyvä väestö |
| Lappi | 108 | 95 | Pitkät etäisyydet |

## Referenssit

- [indicators.md](references/indicators.md) - Indikaattoritaulukot
- [regional-codes.md](references/regional-codes.md) - Aluekoodistot
- [reform-timeline.md](references/reform-timeline.md) - SOTE-reformin vaikutukset
