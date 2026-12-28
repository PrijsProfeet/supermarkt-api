# Receptregels naar schapproducten

**Nederlands** · [English](receptregels.en.md) · Terug naar de [README](../README.md).

Wil je weten wat de ingrediënten van een recept of een boodschappenlijst per keten kosten?
Stuur de regels in één verzoek. Je krijgt per regel per keten het product
dat er het best bij past, met de gewone schapprijs, plus twee alternatieven:

```bash
curl -X POST https://www.prijsprofeet.nl/api/v1/match/ingredients \
  -H "X-API-Key: $PRIJSPROFEET_KEY" -H "Content-Type: application/json" \
  -d '{"lines": ["2 uien", "500 g spaghetti", {"name": "tenen knoflook", "value": 4, "unitCode": "H87"}]}'
```

```json
{
  "country": "nl",
  "valid_until": "2026-11-06T04:30:00+01:00",
  "lines_counted": 3,
  "lines": [
    {
      "index": 0,
      "line": "2 uien",
      "status": "found",
      "optional": false,
      "interpreted": {"terms": ["uien"], "amount": {"value": 2.0, "unit": "stuk"}, "organic": false},
      "retailers": {
        "albert_heijn": [
          {"name": "AH Gele uien", "brand": "AH", "quantity": "3 stuks",
           "pack_size": {"value": 3.0, "unit": "stuk"}, "price": 0.89,
           "unit_price": 0.3, "unit": "stuk", "packs": 1, "line_price": 0.89,
           "shelf_id": "525847", "ean": "8718907615778", "product_url": "…", "image_url": "…"}
        ]
      }
    }
  ],
  "retailers": [
    {"retailer": "albert_heijn", "name": "Albert Heijn", "lines_found": 3, "lines_total": 3, "total_price": 2.72}
  ],
  "retailers_without_shelf_prices": ["lidl"]
}
```

Ingekort tot één regel en één keten; prijzen van 5 november 2026.

**Nederland en België.** Het werkt op beide winkels: `www.prijsprofeet.nl` geeft de
Nederlandse ketens, `www.prijsprofeet.be` de Belgische (`"country": "be"`, met onder meer
Colruyt, Albert Heijn (BE), Delhaize en Aldi (BE)). Op `www.prijsprofeet.be` mogen de
regels ook Frans zijn: stuur dan `"line_language": "fr"` mee (op `www.prijsprofeet.nl` geeft
dat een `422`).

**Duitsland.** Sinds 28 december 2026 werkt de route ook op `www.prijsprofeet.de`
(`"country": "de"`), met Aldi Nord, Aldi Süd en Globus. De regels zijn daar Duits
(`"500 g Mehl"`, `"1 Dose gehackte Tomaten"`); `line_language` hoef je niet mee te sturen.
Het is de enige betaalde route op de Duitse winkel, en een productfoto komt er alleen mee
als link naar de keten zelf.

**Gemeten.** Op blinde sets receptregels die we vooraf niet zagen, koos de route het juiste
hoofdproduct voor 94,5% van de Nederlandse, 93,8% van de Vlaamse en 93,4% [90,1–95,6%] van
de Franse regels, en op `www.prijsprofeet.de` voor 94,3% [90,2–96,7%] van de Duitse
regels (december 2026). Lees een totaal toch altijd naast `lines_found` en
`lines_total`.

**Regels zijn in de taal van de winkel.** Nederlands op `www.prijsprofeet.nl` en
`www.prijsprofeet.be`, Duits op `www.prijsprofeet.de`. Engelse regels kan de route nog niet
lezen, en Duitse alleen op de Duitse winkel: vertaal zulke regels eerst zelf, anders krijg
je vaak een verkeerd product. Een regel is tekst (`"500 g spaghetti"`, `"1 blik tomatenblokjes"`) of een object in de
vorm van schema.org `PropertyValue`: `name`, `value`, `unitCode`, plus optioneel `note`
(wordt niet doorzocht) en `optional`. Als `unitCode` gebruik je `GRM`, `KGM`, `MLT`, `LTR`
of `H87` (stuks), of de keukenmaten `el`, `tl` en `snufje`. Een andere maat zet je in de
naam met `H87`: `{"name": "tenen knoflook", "value": 4, "unitCode": "H87"}`. Een onbekende
`unitCode` geeft een `422` die de regel noemt.

**Hoe we rekenen.** Bij een gewicht, volume of aantal kiezen we de verpakking die het
dichtst bij de gevraagde hoeveelheid ligt, naar boven afgerond op hele verpakkingen
(`packs`). Een keukenmaat (`el`, `teen`, `takje`, `snufje`) zegt niets over wat je koopt:
dan nemen we één keer de kleinste verpakking, en `amount` is `null`. "4 tenen knoflook" is
dus één verpakking knoflook. Zonder het woord "tenen" lezen we 4 stuks knoflook.

**Lopende acties.** Loopt er op het gekozen artikel een actie, dan staat die ernaast in een
blok `promo`, en heeft elke keten naast `total_price` (altijd de schapprijs) een tweede
totaal `promo_total`, plus `lines_with_promo`. De keuze van het product verandert er niet
door. Alleen acties die voor iedereen gelden en goedkoper zijn dan de schapprijs: een
klantenkaartprijs en een actie alleen online tellen niet mee. Een meerkoop ("1+1 gratis",
"3 voor € 5") telt alleen voor volle bundels; koopt de regel er minder, dan staat het blok
er met `applied: false` en zeggen `multi_buy_quantity` en `multi_buy_price` wat het bij dat
aantal kost. Een combinatie over regels heen rekenen we niet mee (`promo_group_id` staat
erbij), en ketens zonder schapprijzen staan er ook met hun acties niet in. `valid_until`
valt niet na het einde van de eerst aflopende actie.

**Is deze verpakking groter dan ik nodig heb?** Dat beslis je zelf, met `pack_size`: de
verpakkingsmaat als getal, in dezelfde eenheid als `interpreted.amount`, en `null` als de
keten geen leesbare maat noemt. Deel hem door de gevraagde hoeveelheid en kies je eigen
drempel. Wij zetten er geen vlaggetje bij, en dat is een meting: over 1.643 door
testpartners beoordeelde producten is een verpakking bij 55% minstens twee keer de
gevraagde hoeveelheid, en negen van de tien keer is dat gewoon de normale verpakking — een
liter zonnebloemolie voor 15 ml koop je nu eenmaal zo. Een waarschuwing van ons zou dus bij
meer dan de helft van je regels staan en meestal onterecht zijn.

**Een vorm die een apparaat vraagt valt af.** Een regel om koffie of espresso levert geen
capsules, cups of pads, en geen kant-en-klare koffie met melk of suiker; gemalen koffie,
oploskoffie en bonen blijven, en een blikje zonder suiker en zonder melk ook. Vraagt de
regel zelf om die vorm ("20 koffiecapsules"), dan krijg je hem wel. Zo werkt het ook voor
brood: een regel om brood levert geen stokbrood of broodje, tenzij je dat vraagt.

**Het totaal** per keten is de som van `line_price` over de gevonden regels. Lees het altijd
naast `lines_found` van `lines_total`: een totaal over 7 van 12 regels is geen mandjesprijs.
Optionele regels en wat niet te koop is (`"status": "not_for_sale"`, zoals kraanwater) tellen
niet mee. Ketens zonder schapprijzen staan in `retailers_without_shelf_prices`.

**Limieten.** Hooguit 50 regels per verzoek en 10.000 verschillende regels per key per
dag. Staat dezelfde regel twee keer in één verzoek, dan telt hij één keer; in het antwoord
en het totaal staat hij twee keer. Of je regels in één verzoek stuurt of los, voor de
daglimiet maakt het niet uit. In één verzoek is wel sneller, en de limiet per minuut telt
verzoeken.

**Cachen.** De prijzen worden elke nacht ververst. Een antwoord blijft geldig tot
`valid_until`: cache het tot dan, per recept. Zo betaal je per recept en niet per bezoeker.

**Privacy.** Een lijst kan iets over iemand zeggen. Stuur de regels alleen in de body,
vanaf je server. We bewaren ze niet en ze staan in geen enkele log. We tellen alleen het
aantal.

Voor Pro en Business, en voor een Pro-proef, zonder aanmelding. Met een gratis key geeft de
route een `403`.
