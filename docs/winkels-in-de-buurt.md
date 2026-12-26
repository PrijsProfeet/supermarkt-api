# Winkels in de buurt (OpenStreetMap)

**Nederlands** · [English](winkels-in-de-buurt.en.md) · Terug naar de [README](../README.md).

`POST /api/v1/stores/search` geeft de supermarkten en drogisterijen rond een postcode,
dichtstbijzijnde eerst, met hun OpenStreetMap-id en adres. Gratis en zonder key, op elke
winkel (`www.prijsprofeet.nl`, `.be`, `.de`, `.fr`).

```bash
curl -s -X POST https://www.prijsprofeet.nl/api/v1/stores/search \
  -H 'Content-Type: application/json' \
  -d '{"postcode": "1012", "radius_km": 2, "type": "supermarket"}'
```

- `postcode`: alleen de cijfers. Of stuur `lat` en `lon`: die worden meteen het
  dichtstbijzijnde postcodemiddelpunt en worden nergens bewaard. De afstand is daarom
  altijd gemeten vanaf dat middelpunt.
- `radius_km` 0,5 tot 25 (standaard 5), `type` `supermarket`, `drugstore` of `all`.
  Maximaal 200 winkels per antwoord (`truncated`).
- `compared` zegt of we de prijzen van die keten vergelijken; dan staat de sleutel voor
  `retailer=` in `retailer`.

**Licentie.** De winkellijst komt uit OpenStreetMap en is een database onder de
[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), niet onder onze
API-voorwaarden. Je mag hem bewaren en delen, met de vermelding
"© OpenStreetMap-bijdragers" en onder dezelfde licentie voor wat je ervan afleidt. De
volledige lijst per land staat in [`winkellocaties/`](../winkellocaties/). Prijzen staan nooit
in dit antwoord.
