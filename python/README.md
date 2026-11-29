# prijsprofeet

Dunne Python-client voor de [PrijsProfeet API](https://www.prijsprofeet.nl/supermarkt-aanbiedingen-api/):
aanbiedingen en schapprijzen van supermarkten in Nederland, België en Duitsland.

```bash
pip install prijsprofeet
```

```python
from prijsprofeet import PrijsProfeet

with PrijsProfeet(user_agent="MijnApp/1.0 (jij@voorbeeld.nl)") as pp:
    data = pp.search("koffie", promotion_status="active", page_size=10)
    for p in data["results"]:
        print(p["retailer"], p["price"], p["name"])
```

- **Geen key nodig** voor `search`, `product`, `products`, `categories` en `top_deals`.
  Een gratis key vraag je aan op de API-pagina; zet hem in `PRIJSPROFEET_API_KEY` of geef
  `api_key=` mee. `match_ean` en `shelf_prices` vragen een betaald plan.
- **`user_agent` is optioneel**: zonder stuurt de client `prijsprofeet-python/<versie>`. Geef
  er zelf een met je contactadres mee: zonder key is dat de enige manier waarop we je bereiken
  bij een breaking change. Zet er geen `bot`, `crawler`, `spider` of `slurp` in.
- **`country="nl" | "be" | "de"`** kiest de winkel: elke host levert alleen de ketens van
  zijn eigen land.
- Antwoorden zijn gewone dicts, zodat een nieuw veld je code niet breekt. Alleen
  `promotion_status` `active` (en `shelf`, de gewone prijs) is vandaag betaalbaar.
- Fouten: `RateLimited` (met `retry_after`), `KeyRequired` (401/403), `Unavailable` (503, geen
  lege uitslag), en `PrijsProfeetError` als basis.

Gebruik van de data valt onder de [API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden),
inclusief de bronvermelding (art. 6).
