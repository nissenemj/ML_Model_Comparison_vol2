# /create-diagram - Luo tekninen kaavio

Luo tekninen kaavio TVT-opinnäytetyöhön.

## Käyttö

```
/create-diagram [tyyppi] [kuvaus]
```

## Kaaviotyypit

| Tyyppi | Kuvaus | Käyttö |
|--------|--------|--------|
| arkkitehtuuri | Järjestelmäarkkitehtuuri | Yleiskuva järjestelmästä |
| luokka | UML-luokkakaavio | Luokkien suhteet |
| sekvenssi | UML-sekvenssikaavio | Toimintakulku |
| er | ER-kaavio | Tietokantarakenne |
| vuokaavio | Prosessivuokaavio | Algoritmi/prosessi |
| komponentti | Komponenttikaavio | Moduulit ja rajapinnat |

## Esimerkit

### Arkkitehtuurikaavio
```
/create-diagram arkkitehtuuri --kerrokset "frontend,backend,database" --teknologiat "React,Node.js,PostgreSQL"
```

**Tulos:**
```
┌─────────────────────────────────────────────┐
│            KÄYTTÖLIITTYMÄ                    │
│               (React)                        │
└─────────────────────┬───────────────────────┘
                      │ REST API (JSON)
┌─────────────────────▼───────────────────────┐
│            PALVELINKERROS                    │
│              (Node.js)                       │
└─────────────────────┬───────────────────────┘
                      │ SQL
┌─────────────────────▼───────────────────────┐
│              TIETOKANTA                      │
│             (PostgreSQL)                     │
└─────────────────────────────────────────────┘

Kuvio X. Järjestelmän kolmikerrosarkkitehtuuri
```

### Luokkakaavio
```
/create-diagram luokka --luokat "User,Order,Product" --suhteet "User-1..*-Order,Order-*-Product"
```

**Tulos:**
```
┌────────────────┐       ┌────────────────┐
│     User       │       │     Order      │
├────────────────┤       ├────────────────┤
│ - id: int      │       │ - id: int      │
│ - username     │  1..* │ - userId: int  │
│ - email        │───────│ - total        │
├────────────────┤       ├────────────────┤
│ + login()      │       │ + calculate()  │
└────────────────┘       └───────┬────────┘
                                 │ *
                         ┌───────▼────────┐
                         │    Product     │
                         ├────────────────┤
                         │ - id: int      │
                         │ - name         │
                         │ - price        │
                         └────────────────┘

Kuvio X. Luokkakaavio: käyttäjä, tilaus ja tuote
```

### ER-kaavio
```
/create-diagram er --taulut "users,orders,products,order_items"
```

**Tulos:**
```
┌─────────┐       ┌─────────┐       ┌─────────┐
│  users  │       │ orders  │       │products │
├─────────┤       ├─────────┤       ├─────────┤
│ PK id   │───┐   │ PK id   │   ┌───│ PK id   │
│ username│   └──>│FK user_id   │   │ name    │
│ email   │       │ total   │   │   │ price   │
└─────────┘       └────┬────┘   │   └─────────┘
                       │        │
                  ┌────▼────┐   │
                  │order_   │   │
                  │items    │   │
                  ├─────────┤   │
                  │ PK id   │   │
                  │FK order_id  │
                  │FK product_id├───┘
                  │ quantity │
                  └─────────┘

Kuvio X. ER-kaavio: verkkokaupan tietokanta
```

### Sekvenssikaavio
```
/create-diagram sekvenssi --toimijat "Client,Server,Database" --viestit "login,query,response,token"
```

**Tulos:**
```
┌──────┐          ┌──────────┐          ┌──────────┐
│Client│          │  Server  │          │ Database │
└──┬───┘          └────┬─────┘          └────┬─────┘
   │                   │                     │
   │ POST /login       │                     │
   │──────────────────>│                     │
   │                   │ SELECT user         │
   │                   │────────────────────>│
   │                   │                     │
   │                   │ User data           │
   │                   │<────────────────────│
   │                   │                     │
   │ JWT token         │                     │
   │<──────────────────│                     │
   │                   │                     │

Kuvio X. Sekvenssikaavio: kirjautumisprosessi
```

## Työkalut

| Työkalu | Käyttö | Linkki |
|---------|--------|--------|
| draw.io | Kaikki kaaviot | diagrams.net |
| PlantUML | UML-kaaviot | plantuml.com |
| Mermaid | Markdown-kaaviot | mermaid.js.org |
| dbdiagram.io | ER-kaaviot | dbdiagram.io |

## Muotoiluohjeet

- Selkeä ja yksinkertainen
- Oikea numerointi: Kuvio X.
- Otsikko alapuolelle
- Riittävä resoluutio (300 dpi)
- Mustavalkoyhteensopivuus
