# Winkellocaties · Store locations

De supermarkten en drogisterijen per land die achter
[`POST /api/v1/stores/search`](https://www.prijsprofeet.nl/docs) staan, als één bestand per land:
`stores_osm_nl.json`, `stores_osm_be.json`, `stores_osm_de.json`, `stores_osm_fr.json`.

*The supermarkets and drugstores per country behind `POST /api/v1/stores/search`, one file
per country.*

## Licentie · Licence

© OpenStreetMap-bijdragers · © OpenStreetMap contributors.
Deze bestanden zijn afgeleid uit [OpenStreetMap](https://www.openstreetmap.org/copyright)
en vallen onder de [Open Database License 1.0](https://opendatacommons.org/licenses/odbl/1-0/)
(ODbL). Je mag ze gebruiken, delen en bewerken, mits je OpenStreetMap vermeldt en wat je
ervan afleidt onder dezelfde licentie aanbiedt. De API-voorwaarden van PrijsProfeet gelden
niet voor deze bestanden.

*These files are derived from OpenStreetMap and licensed under the ODbL 1.0. You may use,
share and adapt them, provided you credit OpenStreetMap and offer what you derive under the
same licence. PrijsProfeet's API terms do not apply to these files.*

## Vorm · Format

```json
{
  "source": "© OpenStreetMap-bijdragers",
  "license": "ODbL-1.0",
  "country": "nl",
  "extract_date": "2026-12-23",
  "fields": ["osm_id", "chain", "brand", "name", "shop", "lat", "lon",
             "street", "housenumber", "postcode", "city"],
  "stores": [["node/4453950325", "albert_heijn", null, "Albert Heijn", "supermarket",
              52.3728, 4.8902, "Nieuwezijds Voorburgwal", "226", "1012RR", "Amsterdam"], ...]
}
```

- `osm_id`: het object in OpenStreetMap (`node/…`, `way/…`, `relation/…`).
- `chain`: de ketensleutel van PrijsProfeet voor een keten die we volgen, anders `null`.
- `brand`: de naam van een keten die we niet vergelijken (zoals Kruidvat of Edeka), anders `null`.
- `name`: de naam van de winkel in OSM. `shop`: `supermarket`, `convenience` of `chemist`.
- `lat`/`lon` op 4 decimalen (~11 m). Het adres zoals het in OSM staat; niet elke winkel heeft er een.
- Een winkel die in OSM als punt én als gebouw staat, telt één keer.

Gebouwd met `scripts/maintenance/build_store_locations.py` uit de
[Geofabrik](https://download.geofabrik.de/)-extracten en maandelijks ververst.
Een fout in een winkel herstel je het best in OpenStreetMap zelf; de volgende verversing neemt
het over.
