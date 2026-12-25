# Supermarkt-API

**Nederlands** · [English](README.en.md)

Wekelijkse **supermarktaanbiedingen van meer dan twintig Nederlandse en Belgische
ketens**, en van Aldi Süd, Aldi Nord, Netto en Denns in Duitsland, via één REST-API, elke nacht ververst. Dit is
de publieke documentatie, OpenAPI-specificatie en voorbeeldcode bij de API van [PrijsProfeet](https://www.prijsprofeet.nl).

Geen enkele Nederlandse of Belgische supermarkt biedt een officiële publieke API. Deze wel — en
het grootste deel ervan werkt **zonder key en zonder registratie**.

```bash
curl -H 'User-Agent: MijnApp/1.0 (jij@voorbeeld.nl)' \
  'https://www.prijsprofeet.nl/api/v1/search?q=koffie&page_size=5'
```

Belgische aanbiedingen haal je met dezelfde API en dezelfde key bij
`https://www.prijsprofeet.be/api/v1/…`: de host bepaalt het land. Duitse aanbiedingen
staan op `https://www.prijsprofeet.de/api/v1/…`, voorlopig van Aldi Süd, Aldi Nord, Netto en Denns (zie
[Ketens](#ketens)).

> **Wijzigingen volgen?** Zet deze repo op *Watch → Releases* — de knop rechtsboven,
> dan **Custom → Releases**. Je krijgt één release per week met alle wijzigingen uit het
> [changelog](CHANGELOG.md), en meteen een release als je iets moet doen (**Actie nodig**).

**Inhoud:** [Wat dit is](#wat-dit-is--en-wat-het-niet-is) ·
[Ketens](#ketens) · [Beginnen](#beginnen) ·
[Gratis, Pro en Business](#gratis-pro-en-business) ·
[Welk endpoint voor welke vraag](#welk-endpoint-voor-welke-vraag) · [Limieten](#limieten) ·
[User-Agent](#noem-jezelf-in-je-user-agent) · [OpenAPI](#openapi) · [MCP](#mcp-connector) · [Datasets](#datasets) · [Bèta](#bèta) · [Datafouten melden](#datafouten-melden) ·
[Wijzigingen](#wijzigingen) · [Vragen](#vragen-en-problemen) · [Voorwaarden](#voorwaarden)

## Wat dit is — en wat het niet is

**Wel:** de promoties die deze week (en soms volgende week) lopen. Per product de
prijs, de van-prijs, de kortingsmechaniek, de geldigheidsdatum, de keten, een
categorie, dieetlabels en waar beschikbaar de EAN.

**Niet, op de gratis laag:** een volledig assortiment. Wat niet in de aanbieding is,
zit in de gratis endpoints niet. Bouw je een receptenapp of een boodschappenlijst-app,
reken daar dan op: van een willekeurig recept vind je meestal maar een deel van de
ingrediënten terug, en dat deel verschilt per week en per keten. Dit is de
belangrijkste reden dat een integratie tegenvalt, dus liever hier dan na twee weken
bouwen. De **reguliere prijs van het hele assortiment** (ook wat niet in de actie is)
staat in `GET /api/v1/shelf-prices`, en dat is een betaald endpoint: zie
[Gratis, Pro en Business](#gratis-pro-en-business).

## Ketens

**Nederland** (`www.prijsprofeet.nl/api/v1`): Albert Heijn · Aldi · Amazing Oriental ·
Boni · Boon's Markt · Coop · Dagwinkel · DekaMarkt · Dirk · Ekoplaza · Gewoon Coop ·
Hoogvliet · Jumbo · Lidl · MCD · Nettorama · PLUS · Poiesz · SPAR · Vomar

**België** (`www.prijsprofeet.be/api/v1`): Albert Heijn · Aldi · Bio-Planet · Carrefour ·
Colruyt · Delhaize · Intermarché · Jumbo · Lidl · Spar

**Duitsland** (`www.prijsprofeet.de/api/v1`): Aldi Süd, Aldi Nord, Netto (Scottie) en Denns BioMarkt.
Duitsland levert per keten: noem precies één keten in `retailer=aldi_sued`, `aldi_nord`,
`netto_de` of `denns` op `/search`, `/products` of `/products/changes`, of gebruik
`/products/retailer/{keten}`. Aldi Nord, Netto en Denns vragen een gratis `X-API-Key`, Aldi Süd
niet. Andere routes en vragen zonder die keten geven een 403. Een productfoto komt alleen mee als link naar de keten zelf. De pagina voor
ontwikkelaars staat op [prijsprofeet.de/en/api](https://www.prijsprofeet.de/en/api) (Engels).

EAN-dekking verschilt per keten en is geen detail als je op product wilt koppelen.
Bij de meeste ketens staat er vrijwel altijd een EAN op een aanbieding. Bij een paar
publiceert de keten er zelf geen; daar koppelen we op naam, merk en verpakking, met de
foutmarge die daarbij hoort, en waar ook het merk ontbreekt koppelen we niet. Welke keten
waar valt verandert als een keten van bron wisselt, dus dat staat hier bewust niet: het
staat **gemeten** op
[prijsprofeet.nl](https://www.prijsprofeet.nl/supermarkt-aanbiedingen-api/#ketens) en
[prijsprofeet.be](https://www.prijsprofeet.be/supermarkt-aanbiedingen-api/#ketens), inclusief
de datum van de meting en welke ketens een reguliere schapprijs leveren.

## Beginnen

Geen key nodig voor zoeken, producten, aanbiedingen, categorieën en filterstatistieken:

| Endpoint | Doet |
|---|---|
| `GET /api/v1/search?q=` | Zoeken (fuzzy), gefilterd op categorie of dieetlabel |
| `GET /api/v1/products` | Bulk ophalen, pagineerbaar |
| `GET /api/v1/products/changes?cursor=` | Alleen wat er sinds je vorige sync veranderde: nieuw, gewijzigd of verdwenen |
| `GET /api/v1/products/{id}` | Eén product, volledig |
| `GET /api/v1/deals/top?retailer=` | Topaanbiedingen, gegroepeerd per merk, optioneel per keten |
| `GET /api/v1/categories` | De categorieën, in groepen |
| `GET /api/v1/retailers` | De supermarkten van deze winkel, met de sleutel die `retailer=` verwacht |

De volledige lijst staat in [`openapi.json`](openapi.json); werkende voorbeelden in
[`examples/`](examples/), zonder dependencies:

| Voorbeeld | Laat zien |
|---|---|
| [`zoeken.py`](examples/zoeken.py) | `/search`, en alleen tonen wat vandaag loopt |
| [`aanbiedingen_per_keten.py`](examples/aanbiedingen_per_keten.py) | `/deals/top` voor één keten |
| [`product_detail.py`](examples/product_detail.py) | `/products/{id}` en waarom je op EAN koppelt |
| [`matching.py`](examples/matching.py) | `/match/*` (Pro en Business), met de veldnamen en de `min(price)`-valkuil |
Roep de API aan vanaf je server. Vanuit de browser op een ander domein lukt het niet:
de API stuurt geen CORS-headers voor andere sites, en een key hoort ook niet in de browser.

⚠️ **Let op `promotion_status`.** Er zijn vier waarden:

| Waarde | Betekent |
|---|---|
| `active` | de aanbieding loopt nu |
| `upcoming` | de aanbieding begint pas volgende week |
| `shelf` | geen aanbieding: de reguliere prijs die de keten vandaag rekent |
| `historical` | de laatste prijs die wij bij die keten zagen, maximaal 60 dagen oud |

Wie blind de laagste prijs pakt, toont een prijs die vandaag niet bestaat. Filter
erop, of gebruik `?current_only=true` waar dat wordt aangeboden. `shelf` komt alleen
voor in de respons van `/api/v1/match/*` en heeft geen van/voor-prijs en geen
`valid_from`/`valid_until`.

## Gratis, Pro en Business

| Plan | Key | Wat je krijgt |
|---|---|---|
| **Gratis, zonder key** | geen | Zoeken, producten, aanbiedingen, categorieën, de change feed en de voorspelling. Limieten per IP. |
| **Gratis, met key** | [zelf ophalen](https://www.prijsprofeet.nl/api#gratis-key), in een minuut | Dezelfde endpoints, met een ruimere limiet op je key in plaats van op je IP. |
| **Pro** | op aanvraag, 14 dagen gratis te proberen | Alles uit Gratis, plus EAN-matching over ketens (`/match/*`), schapprijzen van het hele assortiment (`/shelf-prices`) en prijsgeschiedenis (`/products/{id}/price-history`). Geen bronvermelding verplicht. |
| **Business** | op aanvraag, jaarcontract | Alles uit Pro, plus de schapprijsreeks (`/shelf-prices/history`), huismerk-equivalenten (`/private-label-equivalents`), de hoogste limiet en een SLA van 99,5%. |

Prijzen staan op [prijsprofeet.nl/api](https://www.prijsprofeet.nl/api); hier zouden
ze verouderen.

**Gratis mag ook commercieel**, met of zonder key, zolang je PrijsProfeet zichtbaar
vermeldt (zie [Bronvermelding](#bronvermelding) en de
[API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden)). Een key kost niets en
vraagt geen mailwisseling: je vult op [/api](https://www.prijsprofeet.nl/api#gratis-key)
je adres in, klikt de link in de mail aan en je key staat op je scherm.

Een keten die deze week niets promoot valt in een match niet weg: die krijgt zijn
reguliere schapprijs mee (`promotion_status: "shelf"`) in plaats van de laatste prijs
die wij er zagen. Welke ketens een schapprijs leveren, staat
[per keten gemeten](https://www.prijsprofeet.nl/supermarkt-aanbiedingen-api/#ketens).

### Bronvermelding

Op Gratis en tijdens een proef vermeld je PrijsProfeet met een link, op elk scherm
waar onze data staat. Kies het fragment bij de data die je gebruikt en de taal van je
product; dit is genoeg:

```html
<!-- Nederlandse data -->
Aanbiedingen via <a href="https://www.prijsprofeet.nl">PrijsProfeet</a>

<!-- Belgische data, Nederlandstalig product -->
Promoties via <a href="https://www.prijsprofeet.be">PrijsProfeet</a>

<!-- Belgische data, Franstalig product -->
Promotions via <a href="https://www.prijsprofeet.be/fr/">PrijsProfeet</a>
```

Dezelfde fragmenten, met een kopieerknop, staan in
[je API-account](https://www.prijsprofeet.nl/api-account/#bronvermelding). Staat je
product online, dan zetten we het graag op
[Gebouwd met PrijsProfeet](https://www.prijsprofeet.nl/gebouwd-met-prijsprofeet/), met
een gewone link naar je site.

## Welk endpoint voor welke vraag

Bouw je een boodschappenplanner of prijsvergelijker, dan zit het antwoord vaak in een
veld of endpoint dat je niet meteen verwacht. Dit zijn de vragen die we het vaakst
terugzien.

Achter elk endpoint staat in welke plannen het zit (zie
[Gratis, Pro en Business](#gratis-pro-en-business)). Een hoger plan heeft alles van een
lager plan.

| Vraag | Waar | Let op |
|---|---|---|
| Welke acties lopen er, allemaal? | `GET /api/v1/products/promotional/all`, eventueel met `?retailer=` (alle plannen) | `total` is het aantal acties, niet de grootte van deze pagina: blader met `page` tot je ze allemaal hebt (`page_size` maximaal 100). `/search` sorteert op relevantie en is bedoeld om te zoeken, niet om een volledige lijst op te halen. |
| Hoe houd ik mijn kopie actueel zonder elke nacht alles op te halen? | `GET /api/v1/products/changes` (alle plannen) | Vraag eerst een startcursor op (aanroep zonder `cursor`), synchroniseer dan één keer volledig via `/api/v1/products`, en haal daarna alleen de wijzigingen op: `upsert` vervangt de rij met die `product_id`, `delete` haalt hem weg. Bewaar de `cursor` uit elk antwoord en vraag meteen opnieuw zolang `has_more` waar is. Een wijziging staat er binnen ongeveer tien minuten in en blijft 30 dagen bewaard; een oudere cursor geeft een `410` en dan synchroniseer je opnieuw volledig. Gratis, ook zonder key. |
| Wat kost een product buiten de actie? | `GET /api/v1/shelf-prices`, of de `"shelf"`-rijen in `/match/ean/{ean}` (beide Pro en Business) | Niet elke keten publiceert een reguliere prijs; welke wel, staat [per keten gemeten](https://www.prijsprofeet.nl/supermarkt-aanbiedingen-api/#ketens). |
| Wat betaal ik bij een actie op meer stuks? | `multi_buy_quantity` en `multi_buy_price` op elke actierij (alle plannen) | `multi_buy_price` is het bedrag aan de kassa. `price` is de prijs per stuk, afgerond op de cent, dus vermenigvuldigen kan een cent afwijken. Bij Aldi (NL) is `price` zelf al het bundeltotaal. |
| Mag ik varianten van één actie combineren? | `promo_group_id`; `GET /api/v1/products?promo_group_id=…` geeft alle deelnemers (alle plannen) | `promo_group_mixable` is alleen `true` of `false` als de keten het zelf zegt. `null` betekent "niet vermeld", niet "nee". |
| Geldt deze prijs nog in de winkel? | `valid_from`/`valid_until`, `extracted_at`, `valid_until_estimated`, `in_store_only`/`online_only`, `loyalty_price` (alle plannen) | `valid_until` is de actieperiode, `extracted_at` wanneer wij de actie het laatst zagen. `valid_until_estimated: true` betekent dat wij de einddatum hebben ingeschat, omdat de keten er geen noemt. Een ledenprijs staat in `loyalty_price`, nooit in `price`. Op een schaprij: `price_changed_at` zegt sinds wanneer de prijs geldt. |
| Is dit hetzelfde product bij een andere keten? | `GET /api/v1/match/ean/{ean}` (Pro en Business), met `?current_only=true` voor wat je vandaag kunt kopen; voorbeeld in [`matching.py`](examples/matching.py) | Eén EAN kan bij een keten meerdere verpakkingen dekken: vergelijk ook `quantity` en `unit_price`. |
| Wat kostte dit product eerder, en komt het terug in de actie? | `GET /api/v1/products/{id}/price-history` (Pro en Business), `GET /api/v1/products/{id}/forecast` (alle plannen) | De geschiedenis is een reeks per actieweek. Geeft `/forecast` `null`, dan zegt de header `X-Forecast-Reason` waarom. |
| Welke producten vallen in een categorie, ook buiten de actie? | `GET /api/v1/shelf-prices?category=zuivel-eieren` (Pro en Business) | Alleen op `www.prijsprofeet.nl`. De categorieën staan in `GET /api/v1/categories`; combineer met `retailer` voor één keten. Voor alleen aanbiedingen: `GET /api/v1/search?category=…` (alle plannen). |
| Hoe bewoog de reguliere prijs? | `GET /api/v1/shelf-prices/history` (Business) | Elke prijsbeweging per product, sinds we die keten volgen (de eerste sinds september 2026). |
| Welk huismerk is hetzelfde als dat van een andere keten? | `GET /api/v1/private-label-equivalents` (Business) | Waar geen barcode ze koppelt: zelfde product én zelfde verpakking. |
| Wat kost dit recept bij elke keten? | `POST /api/v1/match/ingredients` (bèta; Pro en Business) | Zie [Receptregels naar schapproducten](#receptregels-naar-schapproducten). Lees het totaal per keten altijd naast `lines_found` en `lines_total`. |
| Welke supermarkten en drogisterijen liggen er in de buurt? | `POST /api/v1/stores/search` (gratis, zonder key) | Uit OpenStreetMap, onder de ODbL en niet onder onze voorwaarden. Zie [Winkels in de buurt](#winkels-in-de-buurt-openstreetmap). |
| Is dit product teruggeroepen? | `GET /api/v1/recalls` (gratis, zonder key) | Nederland en Frankrijk. Geen melding betekent niet dat een product veilig is. Zie [Terugroepacties](#terugroepacties). |
| Hoeveel van mijn limiet heb ik gebruikt? | `GET /api/v1/partner/usage` (elke key) | Ook per dag, en te zien in je [API-account](https://www.prijsprofeet.nl/api-account/). |
| Welke velden staan alleen op productdetail? | `GET /api/v1/products/{id}` (alle plannen) | `retailer_category`, `nutriscore` en `discount_percentage` staan niet in de zoekresultaten. `nutriscore` staat sinds 2026-11-18 ook op `/shelf-prices`. |

## Limieten

| | Limiet |
|---|---|
| Zonder key | 30/min op bulk-endpoints, 120/min op zoeken en detail (maximaal 200 productdetails en 500 zoekopdrachten op een kale EAN per dag) |
| Gratis key | 150/min, over alle endpoints samen |
| Pro / proef | 300/min |
| Business | 1.000/min |

Een gratis key is dus altijd ruimer dan helemaal geen key. Dat is bewust: wie zich
identificeert hoort er niet op achteruit te gaan. Een `429` draagt `Retry-After`.

Klopt je key niet (onbekend of ingetrokken), dan behandelen we een verzoek op een gratis
endpoint als een verzoek zonder key, met de lagere limieten, en het antwoord draagt de
header `X-PrijsProfeet-Notice`. Zie je ineens 429's, kijk dan eerst daarnaar. Een endpoint
dat een key vraagt geeft bij een foute key een `403`. Kan je key door een storing bij ons
niet worden opgezocht, dan krijg je een `503` met `Retry-After`.

## Noem jezelf in je User-Agent

Niet verplicht, wel netjes — en zonder key is het de enige manier waarop we je kunnen
bereiken bij een breaking change:

```
MijnApp/1.0 (+https://mijn-site.nl)
MijnApp/1.0 (jij@voorbeeld.nl)
```

⚠️ **Zet er geen `bot`, `crawler`, `spider` of `slurp` in.** Verzoeken *zonder* key met
zo'n User-Agent kunnen een `403` krijgen. Dat is anti-scrapebescherming, geen storing. Met een
key geldt de blokkade niet.

## OpenAPI

[`openapi.json`](openapi.json) is de complete specificatie (OpenAPI 3.1)
en is geschikt voor codegeneratie. [`openapi.en.json`](openapi.en.json) is dezelfde
specificatie met Engelse beschrijvingen:

```bash
npx @openapitools/openapi-generator-cli generate \
  -i https://raw.githubusercontent.com/PrijsProfeet/supermarkt-api/main/openapi.json \
  -g python -o ./client
```

Python? Er is een dunne client: `pip install prijsprofeet`, zie [`python/`](python/).

Postman en Bruno importeren dezelfde spec rechtstreeks (Import, dan de URL van
`openapi.json` hierboven); een aparte collectie is er niet, die zou kunnen verouderen.

Er is ook een browsbare Swagger-UI op
[prijsprofeet.nl/docs](https://www.prijsprofeet.nl/docs) (Engels:
[/docs/en](https://www.prijsprofeet.nl/docs/en)), maar die is alleen in een
browser te openen — geautomatiseerde clients worden daar geblokkeerd. **Dit bestand is
de enige kopie die je machinaal kunt ophalen.**

## MCP-connector

Naast de REST-API is er een **MCP-server** voor AI-assistenten en agents. Hij werkt zonder key
en zonder registratie.

| | |
|---|---|
| Nederland | `https://www.prijsprofeet.nl/api/v1/mcp` |
| België | `https://www.prijsprofeet.be/api/v1/mcp` |
| Duitsland | `https://www.prijsprofeet.de/api/v1/mcp` |
| Transport | Streamable HTTP, alleen POST (een GET geeft een `405`) |
| Authenticatie | niet nodig; een API-key (`X-API-Key`) mag |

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
of app, gebruik dan de [REST-API](#beginnen)**; de connector is geen sleutelloze weg
naar dezelfde data.

**Tools**

| Tool | Wat |
|---|---|
| `search` | Zoek op product- of merknaam. Geeft merkpagina's en producten, elk met een `id`. Een EAN als zoekterm wordt niet aangenomen. |
| `fetch` | Haal een resultaat op met zijn `id`. |
| `show_products` | Dezelfde producten als kaarten met foto, voor clients die een widget tonen. Alleen Nederland en België. |
| `price_recipe` (bèta) | De ingrediënten van een recept, per supermarkt het totaal met hoeveel ingrediënten gevonden zijn. Hooguit 20 regels per aanroep, alleen Nederland en België. |

| Id | Geeft |
|---|---|
| `merk:{slug}` | De aanbiedingen van een merk, eerst de lopende, dan de komende, elk goedkoopste eerst |
| `merk:{slug}:{n}` | Pagina `n` daarvan; het antwoord noemt het id van de volgende pagina zolang er meer zijn |
| `product:{id}` | Prijs, geldigheid, laagste actieprijs van de afgelopen zes maanden, en de prijs bij andere supermarkten |
| `schap:{zoekterm}` | Per supermarkt de goedkoopste gewone prijs, ook zonder actie |

Gebruik de id's die `search` teruggeeft; zelf samenstellen werkt, maar de vorm kan
veranderen. Een afgelopen actie geeft een antwoord dat zegt dat ze voorbij is (met de
gewone prijs als de keten die nog rekent), een onbekend id een foutmelding.

**Limieten.** Zonder key geldt een daglimiet per afzender, binnen een daglimiet die alle
agents van derden delen. Met een key heb je een eigen daglimiet, naar je plan. Is een
limiet op, dan zegt het antwoord dat en wat je kunt doen.

**Bronvermelding.** Elk antwoord bevat een bronregel met link; laat die staan als je
het antwoord aan een gebruiker toont. De
[API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden) gelden ook hier.

## Winkels in de buurt (OpenStreetMap)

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
volledige lijst per land staat in [`winkellocaties/`](winkellocaties/). Prijzen staan nooit
in dit antwoord.

## Terugroepacties

`GET /api/v1/recalls` geeft de officiële veiligheidswaarschuwingen van de laatste 90
dagen, elk uur bijgewerkt. Gratis en zonder key, buiten de SLA. De host bepaalt het land:
`www.prijsprofeet.nl` geeft de meldingen van de NVWA, `www.prijsprofeet.fr` die van
RappelConso.

```bash
curl -s 'https://www.prijsprofeet.nl/api/v1/recalls?food=true'
```

- `ean` geeft alleen meldingen met precies die barcode, `food` alleen voedsel (`true`) of
  alleen andere producten (`false`).
- **Koppel alleen op de exacte barcode en toon `affected` erbij**: een terugroepactie geldt
  meestal voor een paar partijen, niet voor elke verpakking. `eans_complete: false` betekent
  dat de melding geen barcode noemt, of een die we niet konden gebruiken.
- **Geen melding betekent niet dat een product veilig is.** De officiële melding achter
  `url` is leidend.
- Vervang je kopie in plaats van aan te vullen: een melding die uit de lijst verdwijnt is
  ingetrokken of ouder dan 90 dagen.
- België en Duitsland geven een 404, want daar hebben we nog geen bron die we mogen
  gebruiken. Konden we een bron een dag niet lezen, dan krijg je een 503. Een lege lijst
  betekent dus altijd dat er geen melding past.
- De Nederlandse lijst begint op 25 november 2026.

**Licentie.** De meldingen zijn van de overheid en vallen onder de licentie in `source`.
Noem de bron en `read_at`, en wek niet de indruk dat de overheid je product aanbeveelt.

## Datasets

Liever een bestand dan een API? De [PrijsProfeet Datasets](https://www.prijsprofeet.nl/datasets/)
zijn vaste momentopnames van onze Nederlandse prijsdata als CSV: schapprijzen met elke
prijswijziging, acties met label en geldigheid, met een datasheet en een licentie.
Een dataset is een kopie die je onder de licentie mag bewaren; de API geeft toegang en
vraagt je data te verwijderen als je plan stopt ([voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden)).
Er is een [gratis voorbeeld](https://www.prijsprofeet.nl/datasets/#voorbeeld) en een
speciaal tarief voor universiteiten en onderzoeksinstellingen.

## Bèta

Bètafuncties vallen buiten de SLA en kunnen veranderen zonder de aankondiging van 30
dagen ([voorwaarden, art. 10](https://www.prijsprofeet.nl/api-voorwaarden#beta)). Je
vindt ze in je [API-account](https://www.prijsprofeet.nl/api-account/), onder *Bèta*: daar
zet je ze aan als dat nodig is, en geef je feedback. Nu in bèta:

- [Receptregels naar schapproducten](#receptregels-naar-schapproducten): stuur de regels
  van een recept of boodschappenlijst en krijg per keten het passende product.

[Melding na de nachtrun](#melding-na-de-nachtrun) zat tot 5 november 2026 in de bèta,
[Datafouten melden](#datafouten-melden) tot 26 oktober 2026. Beide zijn nu onderdeel van
de gewone API.

### Receptregels naar schapproducten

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
Colruyt, Albert Heijn (BE), Delhaize en Aldi (BE)). De matching is gemeten op Nederlandse
en op Belgische receptregels. Op Belgische regels vond het hoofdproduct het juiste product
bij 89,7% [84–93%] en 92,4% [88–95%] van de picks (twee blinde sets van 50 regels,
2 december 2026); geen van beide haalt een ondergrens van 90%. Lees een Belgisch totaal
daarom met dezelfde voorzichtigheid, naast `lines_found` en `lines_total`.

**Een regel** is tekst (`"500 g spaghetti"`, `"1 blik tomatenblokjes"`) of een object in de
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

Alleen op `www.prijsprofeet.nl`: de matching is gemeten op Nederlandse regels. Voor Pro en
Business, en voor een Pro-proef. Aanmelden doe je in je
[API-account](https://www.prijsprofeet.nl/api-account/), onder *Bèta*. Deze functie vraagt
toestemming: na je aanmelding zetten we hem voor je aan. Zonder aanmelding geeft de route een
`403`.

## Melding na de nachtrun

Wil je weten wanneer de data van vannacht er staat, in plaats van op de gok te
synchroniseren? Zet hem aan in je
[API-account](https://www.prijsprofeet.nl/api-account/), bij je key, en geef een
https-URL op. Elke ochtend rond 07:05, na onze versheidsmeting, sturen we daar één
POST naartoe:

```json
{
  "type": "nachtrun.gemeten",
  "test": false,
  "day": "2026-10-10",
  "chains": [
    {"retailer": "albert_heijn", "name": "Albert Heijn", "country": "nl", "fresh": true},
    {"retailer": "jumbo", "name": "Jumbo", "country": "nl", "fresh": false}
  ]
}
```

`fresh` is dezelfde versheidsmeting als op [status.prijsprofeet.nl](https://status.prijsprofeet.nl):
de acties van die keten zijn vannacht ververst en compleet. De melding noemt elke keten van beide
winkels; filter op `country` als je er maar één gebruikt.

**Controleer de handtekening.** Elke melding draagt de headers `webhook-id`,
`webhook-timestamp` en `webhook-signature`, volgens
[Standard Webhooks](https://www.standardwebhooks.com/). Het geheim (`whsec_…`) staat in je
account. Elke Standard Webhooks- of Svix-bibliotheek kan hem controleren, of zelf:

```python
import base64, hashlib, hmac

def is_echt(secret: str, headers: dict, body: bytes) -> bool:
    key = base64.b64decode(secret.removeprefix("whsec_"))
    signed = f"{headers['webhook-id']}.{headers['webhook-timestamp']}.".encode() + body
    expected = base64.b64encode(hmac.new(key, signed, hashlib.sha256).digest()).decode()
    return any(
        hmac.compare_digest(sig.partition(",")[2], expected)
        for sig in headers["webhook-signature"].split()
    )
```

Controleer ook dat `webhook-timestamp` niet ouder is dan een paar minuten.

**Wat we verwachten:** een 2xx binnen 10 seconden. Een doorverwijzing volgen we niet.
Lukt het niet, dan proberen we het na 1, 5 en 30 minuten opnieuw. Na 5 nachten op rij
zonder geslaagde melding zetten we hem uit; je ziet dat in je account en zet hem daar
weer aan. Met *Testmelding sturen* in je account krijg je meteen een melding met
`"test": true`.

Voor alle plannen. Sinds 5 november 2026 is de melding geen bèta meer: een breaking
change kondigen we 30 dagen van tevoren aan ([art. 10](https://www.prijsprofeet.nl/api-voorwaarden)).

## Datafouten melden

Ziet een gebruiker van je app een prijs, verpakkingsmaat, naam of vergelijking die niet
klopt, of loopt een actie niet meer? Laat hem dat bij ons melden: wij kunnen de bron
repareren, en dan klopt het voor iedereen. Gratis, zonder key en zonder aanmelding.

**Een knop in je app.** Laat een knop "Klopt er iets niet?" ons formulier openen:

```
https://www.prijsprofeet.nl/melden/?product_id=<product_id>&bron=<je partner-id>
```

(`www.prijsprofeet.be` voor Belgische data.) Je gebruiker kiest daar wat er mis is; we
vragen geen naam of e-mailadres. `bron` gebruiken we alleen voor statistiek. Zo staat er
geen key op het toestel.

**Vanaf je server.** Liever alles in je eigen interface? Stuur de melding naar
`POST /api/v1/reports`. Je noemt één rij (een `product_id`, of een schaprij als
`retailer` + `shelf_id`; met `compared_retailer` de rij van een andere keten op de
vergelijking) en kiest in `field` wat er mis is. De toegestane waarden staan in de
[OpenAPI-spec](openapi.json). Er is bewust geen vrij tekstveld, dus een melding bevat
geen persoonsgegevens. Zonder key 10 meldingen per uur en 30 per dag per IP-adres, met
een key de limiet van je plan.

**De status opvragen.** Met het `id` uit het antwoord geeft `GET /api/v1/reports/{id}`
de stand: `open`, `confirmed` (het klopt niet, de reparatie volgt), `resolved` (onze data
klopt nu) of `rejected` (geen fout gevonden), met `reported_at` en `resolved_at`. Vraag
het op bij de winkel waar je meldde. Met een key geeft `GET /api/v1/reports` al je eigen
meldingen, nieuwste eerst.

Voor iedereen, ook zonder key. Een breaking change aan deze routes kondigen we aan zoals
bij elk ander endpoint (zie [Wijzigingen](#wijzigingen)).

## Wijzigingen

Nieuwe velden, nieuwe ketens en betere dekking rollen we zonder aankondiging uit.
**Breaking changes op een betaald endpoint kondigen we minimaal 30 dagen van tevoren
aan** — per e-mail aan betalende afnemers, en hier in [`CHANGELOG.md`](CHANGELOG.md).
Zet de repo op *Watch → Releases* als je dat wilt volgen.

## Vragen en problemen

- **Klopt de prijs of de vergelijking van één product niet?** Meld het op de
  productpagina via de link "Klopt er iets niet?", of rechtstreeks via
  `https://www.prijsprofeet.nl/melden/?product_id=<product_id>` (zie
  [Datafouten melden](#datafouten-melden)). Zo komt de melding meteen bij de rij
  terecht en wordt hij de volgende ochtend getoetst. Meldingen van gebruikers
  hebben de dataset al meermaals verbeterd.
- **Werkt iets niet, of zit de fout breder dan één product?** Bijvoorbeeld een
  keten die ontbreekt of een hele categorie die verkeerd staat: open een
  [issue](../../issues).
- **"Hoe pak ik X aan?"** Gebruik [Discussions](../../discussions).
- **Welk plan past?** De plannen en prijzen staan op [prijsprofeet.nl/api](https://www.prijsprofeet.nl/api);
  een proef of Business vraag je daar aan. Iets anders zakelijks: info@prijsprofeet.nl.

Deze repo bevat de documentatie, niet de scrapers of de API zelf.

## Voorwaarden

Op elk gebruik van de API — met of zonder key — zijn de
[API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden) van toepassing. De kern:
je mag de data gebruiken en tonen, maar niet doorverkopen of er de dataset mee
namaken. De data is indicatief; controleer een prijs altijd bij de keten zelf.

Elke versie van de voorwaarden staat ook in deze repo. De huidige staat in
[`voorwaarden/api-voorwaarden.md`](voorwaarden/api-voorwaarden.md), de eerdere (1.0 tot
en met 1.13) in [`voorwaarden/eerder/`](voorwaarden/eerder/), en vanaf 1.14 laat de
[geschiedenis van het bestand](https://github.com/PrijsProfeet/supermarkt-api/commits/main/voorwaarden/api-voorwaarden.md)
elke wijziging zien. Bindend is de versie op de site.

De voorwaarden zijn ook vertaald (en, fr, de), zie [`voorwaarden/`](voorwaarden/). De vertalingen
zijn informatief: bij verschil geldt de Nederlandse tekst.

De voorbeeldcode in deze repo staat onder de [MIT-licentie](LICENSE). Die licentie
geldt voor de code, niet voor de data.
