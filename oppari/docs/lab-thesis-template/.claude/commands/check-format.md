# /check-format - Tarkista LAB-muotoiluvaatimukset

Tarkista opinnäytetyön muotoilu LAB:n ohjeiden mukaisesti.

## Käyttö

```
/check-format [tiedosto]
```

## Tarkistettavat asiat

### Rakenne
- [ ] Kaikki pakolliset osiot mukana
- [ ] Otsikkotasoja max. 3 (2.1.1)
- [ ] Alalukuja vähintään 2 per taso
- [ ] Kappaleen pituus: 2+ virkettä

### Muotoilu
- [ ] LAB-pohja käytössä
- [ ] Fontti oikein (Times New Roman 12 / Arial 11)
- [ ] Riviväli 1.5
- [ ] Marginaalit LAB-pohjan mukaiset
- [ ] Tasaus molemmat reunat

### Otsikointi
- [ ] Ei pistettä otsikon numeron jälkeen
- [ ] Oikeat otsikkotyylit (LAB Heading 1/2/3)

### Taulukot ja kuviot
- [ ] Numero ja otsikko alapuolella
- [ ] Viitattu tekstissä ennen esiintymistä
- [ ] Lähde merkitty

### Luettelot
- [ ] Johdantolause ennen luetteloa
- [ ] Oikeat välimerkit

## Esimerkki

```
/check-format opinnaytetyo.docx
```

## Tulos

```
📋 LAB-muotoilutarkistus

✅ Rakenne: OK
   - Kaikki osiot löytyvät
   - Otsikkotasot kunnossa

⚠️ Muotoilu: 2 huomiota
   - Sivu 15: Kappaleessa vain 1 virke
   - Sivu 23: Puuttuva riviväli ennen luetteloa

✅ Viittaukset: OK
   - Taulukot ja kuviot numeroitu
   - Lähteet merkitty

❌ Korjattavaa: 1 virhe
   - Sivu 8: Otsikon 2.1 jälkeen puuttuu 2.2

📊 Yhteenveto: 1 virhe, 2 huomiota
```
