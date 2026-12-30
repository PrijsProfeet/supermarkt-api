# MCP-connector

**Nederlands** · [English](mcp.en.md) · Terug naar de [README](../README.md).

Naast de REST-API is er een **MCP-server** voor AI-assistenten en agents. Zoeken werkt
zonder key en zonder registratie; voor `price_recipe` is buiten Claude en ChatGPT een
[gratis key](https://www.prijsprofeet.nl/api#gratis-key) nodig.

| | |
|---|---|
| Nederland | `https://www.prijsprofeet.nl/api/v1/mcp` |
| België | `https://www.prijsprofeet.be/api/v1/mcp` |
| Duitsland | `https://www.prijsprofeet.de/api/v1/mcp` |
| Transport | Streamable HTTP, alleen POST (een GET geeft een `405`) |
| Authenticatie | niet nodig om te zoeken; voor `price_recipe` een API-key (`X-API-Key`), behalve in Claude en ChatGPT |

Het land komt uit de host, net als bij de API. Bouw je een agent of assistent erop? Het
adres, een voorbeeldaanroep en de grens met de API staan op
[prijsprofeet.nl/agents](https://www.prijsprofeet.nl/agents/). Wie hem als gebruiker in
Claude of ChatGPT wil toevoegen: de stappen staan op
[prijsprofeet.nl/chatgpt-en-claude](https://www.prijsprofeet.nl/chatgpt-en-claude/), en
hij staat in de directory van Claude (Nederland, België en Duitsland) en ChatGPT
(Nederland en België).

**Zo voeg je hem toe** (Nederland; vervang het adres voor België of Duitsland):

```bash
# Claude Code
claude mcp add --transport http prijsprofeet https://www.prijsprofeet.nl/api/v1/mcp
```

```json
// Cursor: .cursor/mcp.json (of ~/.cursor/mcp.json)
{ "mcpServers": { "prijsprofeet": { "url": "https://www.prijsprofeet.nl/api/v1/mcp" } } }
```

Doet je agent veel aanroepen, stuur dan je [gratis API-key](https://www.prijsprofeet.nl/api#gratis-key)
mee. Je krijgt een eigen daglimiet en deelt die niet met andere agents; het gebruik staat
in je [API-account](https://www.prijsprofeet.nl/api-account/) onder `/mcp`.

```bash
claude mcp add --transport http prijsprofeet https://www.prijsprofeet.nl/api/v1/mcp \
  --header "X-API-Key: JOUW_KEY"
```

In Claude en ChatGPT voeg je hem als gebruiker toe via de directory. Bij ChatGPT is dat
geen one-liner: de app wordt alleen gebruikt als je hem in het gesprek kiest (@PrijsProfeet).

**Waar hij voor is.** De connector beantwoordt de vraag van een gebruiker: waar een
product deze week in de aanbieding is, waar het nu het goedkoopst is, wat het normaal
kost. Het antwoord is korte tekst met een link naar de pagina waar het vandaan komt,
geen ruwe rijen, geen EAN's en geen volledige prijsreeksen. **Bouw je een eigen product
of app, gebruik dan de [REST-API](../README.md#beginnen)**; de connector is geen sleutelloze weg
naar dezelfde data.

**Tools**

| Tool | Wat |
|---|---|
| `search` | Zoek op product- of merknaam. Geeft merkpagina's en producten, elk met een `id`. Een EAN als zoekterm wordt niet aangenomen. |
| `fetch` | Haal een resultaat op met zijn `id`. |
| `show_products` | Dezelfde producten als kaarten met foto, voor clients die een widget tonen. Alleen Nederland en België. |
| `price_recipe` | De ingrediënten van een recept, per supermarkt het totaal met hoeveel ingrediënten gevonden zijn. Hooguit 20 regels per aanroep, alleen Nederland, België en Duitsland. Regels in het Nederlands, in België ook in het Frans, in Duitsland in het Duits. Buiten Claude en ChatGPT is een key nodig. |

| Id | Geeft |
|---|---|
| `merk:{slug}` | De aanbiedingen van een merk, eerst de lopende, dan de komende, elk goedkoopste eerst |
| `merk:{slug}:{n}` | Pagina `n` daarvan; het antwoord noemt het id van de volgende pagina zolang er meer zijn |
| `product:{id}` | Prijs, geldigheid, laagste actieprijs van de afgelopen zes maanden, en de prijs bij andere supermarkten |
| `schap:{zoekterm}` | Per supermarkt de goedkoopste gewone prijs, ook zonder actie |

Gebruik de id's die `search` teruggeeft; zelf samenstellen werkt, maar de vorm kan
veranderen. Een afgelopen actie geeft een antwoord dat zegt dat ze voorbij is (met de
gewone prijs als de keten die nog rekent), een onbekend id een foutmelding.

**Supermarkten kiezen.** Geef bij `price_recipe`, of bij `fetch` met een `schap:`-id, het
argument `retailers` mee: hooguit zes namen, bijvoorbeeld `["Albert Heijn", "Jumbo"]`. Zonder
dit argument toont `schap:` de zes goedkoopste supermarkten, en `price_recipe` de producten
van de drie goedkoopste. Een naam die we niet kennen, en een gekozen supermarkt zonder gewone
prijs, staan als zin in het antwoord.

**Limieten.** Zonder key geldt een daglimiet per afzender, binnen een daglimiet die alle
agents van derden delen. Met een key heb je een eigen daglimiet, naar je plan. Is een
limiet op, dan zegt het antwoord dat en wat je kunt doen.

**Bronvermelding.** Elk antwoord bevat een bronregel met link; laat die staan als je
het antwoord aan een gebruiker toont. De
[API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden) gelden ook hier.
