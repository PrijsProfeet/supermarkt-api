# Stores nearby (OpenStreetMap)

[Nederlands](winkels-in-de-buurt.md) · **English** · Back to the [README](../README.en.md).

`POST /api/v1/stores/search` returns the supermarkets and drugstores around a postcode,
nearest first, with their OpenStreetMap id and address. Free and keyless, on every
storefront (`www.prijsprofeet.nl`, `.be`, `.de`, `.fr`).

```bash
curl -s -X POST https://www.prijsprofeet.nl/api/v1/stores/search \
  -H 'Content-Type: application/json' \
  -d '{"postcode": "1012", "radius_km": 2, "type": "supermarket"}'
```

- `postcode`: digits only. Or send `lat` and `lon`: they become the nearest postcode
  centre at once and are never stored, so distances are always measured from that centre.
- `radius_km` 0.5 to 25 (default 5), `type` `supermarket`, `drugstore` or `all`. At most
  200 stores per answer (`truncated`).
- `compared` says whether we compare that chain's prices; then `retailer` holds the key
  for `retailer=`.

**Licence.** The store list comes from OpenStreetMap and is a database under the
[ODbL 1.0](https://opendatacommons.org/licenses/odbl/1-0/), not under our API terms. You
may store and share it, crediting "© OpenStreetMap contributors" and keeping what you
derive from it under the same licence. The full list per country is in
[`winkellocaties/`](../winkellocaties/). Prices are never part of this answer.
