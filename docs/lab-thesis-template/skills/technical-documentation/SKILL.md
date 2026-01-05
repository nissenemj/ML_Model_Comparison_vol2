---
name: technical-documentation
description: TVT-opinnäytetyön tekninen dokumentaatio. Käytä kun tarvitset ohjeita arkkitehtuurikuvauksiin, UML-kaavioihin, API-dokumentaatioon, koodiesimerkkeihin tai testausdokumentaatioon.
---

# Technical Documentation Skill

TVT-opinnäytetyön teknisen dokumentaation taitopaketti.

## Arkkitehtuurikuvaus

```
┌─────────────────────────────────────────────┐
│            KÄYTTÖLIITTYMÄ                    │
│           (React, TypeScript)                │
└─────────────────────┬───────────────────────┘
                      │ REST API
┌─────────────────────▼───────────────────────┐
│             PALVELINKERROS                   │
│            (Node.js, Express)                │
└─────────────────────┬───────────────────────┘
                      │ SQL
┌─────────────────────▼───────────────────────┐
│               TIETOKANTA                     │
│              (PostgreSQL)                    │
└─────────────────────────────────────────────┘

Kuvio X. Järjestelmän arkkitehtuuri
```

## UML-kaaviot

### Luokkakaavio
```
┌────────────────────┐
│       User         │
├────────────────────┤
│ - id: int          │
│ - username: string │
├────────────────────┤
│ + login(): boolean │
└────────────────────┘
```

### Sekvenssikaavio
```
Client → Server: POST /login
Server → Database: SELECT user
Database → Server: User data
Server → Client: JWT token
```

## ER-kaavio

```
┌─────────┐       ┌─────────┐
│  users  │       │ orders  │
├─────────┤       ├─────────┤
│ PK id   │───┐   │ PK id   │
│ username│   └──>│ FK user_id
│ email   │       │ total   │
└─────────┘       └─────────┘
```

## API-dokumentaatio

| Endpoint | Metodi | Kuvaus |
|----------|--------|--------|
| /api/users | GET | Listaa käyttäjät |
| /api/users/{id} | GET | Hae käyttäjä |
| /api/users | POST | Luo käyttäjä |

## Koodiesimerkit

```typescript
// Lyhyt esimerkki tekstiin
interface User {
  id: number;
  username: string;
}
```

Pitkät koodit → Liitteisiin

## Testausdokumentaatio

| Moduuli | Rivit | Kattavuus |
|---------|-------|-----------|
| auth | 250 | 92 % |
| users | 180 | 85 % |
| **Yhteensä** | **430** | **88 %** |

## Referenssit

- [uml-examples.md](references/uml-examples.md) - UML-esimerkit
- [api-template.md](references/api-template.md) - API-dokumentaatiomalli
