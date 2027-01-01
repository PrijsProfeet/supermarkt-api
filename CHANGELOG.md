# Changelog

Wijzigingen aan de publieke API van [PrijsProfeet](https://www.prijsprofeet.nl/api).
De meest recente staan ook op [/api](https://www.prijsprofeet.nl/api#wat-is-nieuw);
dit is het volledige archief. English: [CHANGELOG.en.md](CHANGELOG.en.md), from 1 December 2026.

Elke wijziging staat hier op de dag zelf. Een **GitHub Release** komt één keer per week,
op maandag, met alle wijzigingen sinds de vorige release. Een wijziging waarvoor je iets
moet doen krijgt meteen een eigen release. Zet de repo op *Watch → Releases* als je
bericht wilt krijgen zonder een pagina in de gaten te houden.

Sinds 2026-10-13 draagt elke sectie in de kop een van drie labels:

- **Actie nodig**: een aankondiging of wijziging waarvoor je iets aan je integratie moet
  doen. Altijd meteen een eigen release.
- **Uitbreiding**: iets nieuws of beters; bestaande velden en gedrag blijven gelijk.
- **Alleen documentatie**: tekst, voorbeelden of de spec-beschrijving; de API zelf
  verandert niet.

Nieuwe velden, nieuwe ketens en betere dekking rollen we zonder aankondiging uit.
**Breaking changes op een betaald endpoint kondigen we minimaal 30 dagen van tevoren
aan** (art. 10 van de [API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden)):
per e-mail aan betalende afnemers én hier.

## 2027-01-01 · Uitbreiding

**Zoeken op naam in `/api/v1/shelf-prices` let niet meer op accenten.** `q=creme fraiche` en
`q=crème fraîche` geven nu dezelfde rijen, ook als een keten het anders schrijft. Je kunt daardoor
meer resultaten krijgen dan eerst. Een korte term met een leesteken, zoals `50%`, vindt nu ook iets.
De volgorde van de resultaten en de velden blijven gelijk.

We stappen voor `q` over op een snellere zoekindex, die we elke nacht rond 04:15 opnieuw opbouwen.
Een artikel dat daarna voor het eerst in het assortiment verschijnt, vind je op naam pas de volgende
dag; met `ean` of `shelf_id` vind je het meteen. Prijzen komen nog steeds uit de actuele gegevens.
Geen actie nodig.

## 2027-01-01 · Alleen documentatie

**De limiet per seconde staat nu in de spec, de gids en de README.** Die limiet bestond al, maar stond
nergens beschreven. De limieten zelf veranderen niet.

- `/api/v1/search`: 10 verzoeken per seconde, met ruimte voor een korte piek van 20 extra.
- De andere endpoints: 30 verzoeken per seconde, met een korte piek van 50 extra.
- We tellen per IP-adres, ook als je een key meestuurt. De limiet per minuut van je plan geldt
  daarnaast.
- Daarboven krijg je een `429` met `Retry-After: 1`. Vraag je een lijst barcodes op, spreid de
  verzoeken dan.

## 2026-12-31 · Uitbreiding

**`/match` zegt vanaf hoeveel stuks een actieprijs geldt.** Elke rij van
`/api/v1/match/ean/{ean}`, `/api/v1/match/product/{id}` en `/api/v1/match/compare/{ean}` heeft twee
nieuwe velden:

- `multi_buy_quantity`: hoeveel stuks je voor de prijs moet kopen, bijvoorbeeld 2 bij
  "1+1 gratis".
- `multi_buy_price`: wat die stuks samen kosten.

`price` verandert niet: dat blijft bij de meeste ketens de prijs per stuk binnen de actie. Koopt
je gebruiker één stuk, vergelijk dan met `original_price`. Is `multi_buy_quantity` leeg, dan
kennen we geen aantal; lees dan ook `promotion`. De volgorde van de rijen, en `best_deal` op
`/match/compare/{ean}`, rekenen nog met `price`.

De MCP-connector noemt de voorwaarde nu ook bij de prijzen van andere supermarkten: "per stuk
bij 2 stuks". Geen actie nodig.

## 2026-12-30 · Uitbreiding

**Kies je supermarkten in de MCP-connector.** `price_recipe` en `fetch` met een `schap:`-id
nemen nu `retailers` aan: hooguit zes namen, bijvoorbeeld `["Albert Heijn", "Jumbo", "Dirk"]`.

- `price_recipe` geeft dan de producten van elke gekozen supermarkt, in plaats van alleen de
  drie goedkoopste.
- `schap:` toont alleen de gekozen supermarkten, ook als ze niet bij de zes goedkoopste horen.
- Vinden we bij een gekozen supermarkt geen gewone prijs, dan zegt het antwoord dat. Van Lidl
  hebben we alleen aanbiedingen.
- Zonder `retailers` verandert er niets. De REST API verandert ook niet.

## 2026-12-30 · Alleen documentatie

**Duitsland: een voorbeeld, en de receptroute staat er nu bij.**

- Nieuw voorbeeld [`offers_germany.py`](examples/offers_germany.py): zoek de lopende
  aanbiedingen van de Duitse ketens op `www.prijsprofeet.de`, met één verzoek per keten.
  Aldi Süd werkt zonder key, voor de andere vier is een gratis key nodig.
- De beschrijving van de Duitse server in `openapi.json` zei dat daar alleen de
  aanbiedingenroutes werken. `POST /api/v1/match/ingredients` (Pro en Business) werkt daar
  ook, en staat er nu bij. Hetzelfde geldt voor de tekst van de 403 bij een route die in
  Duitsland dicht is. Statuscodes en velden veranderen niet.

## 2026-12-29 · Alleen documentatie

**API-voorwaarden versie 1.24: de connector en je key.**

- Artikel 2 van de [API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden) zegt nu dat
  zoeken met de connector zonder key werkt, en dat sommige functies, zoals het prijzen van een
  recept, een key vragen. Dat geldt niet op de platforms die we aanwijzen, nu onder meer
  Claude en ChatGPT.
- Artikel 6 zegt dat de bronvermelding geldt voor elk gebruik van de connector, met of zonder
  key. Dat was al zo; de reden die er stond klopte niet meer.

## 2026-12-29 · Actie nodig

**De connectortool `price_recipe` vraagt een API-key, behalve in Claude en ChatGPT.** Gebruik
je hem in een eigen agent, app of ontwikkeltool (zoals Claude Code), stuur dan je key mee als
header `X-API-Key`. Een [gratis key](https://www.prijsprofeet.nl/api#gratis-key) is genoeg.

- `search`, `fetch` en `show_products` werken zonder key, zoals voorheen.
- De REST API verandert niet.

## 2026-12-29 · Uitbreiding

**Foutmeldingen zijn voortaan Engels.** Een deel van de teksten in `detail` was Nederlands, ook
voor wie een Engelse, Duitse of Franse key heeft. Nu zijn ze op elke host Engels.

- Statuscodes en de opbouw van het antwoord veranderen niet.
- Meldingen over je plan (key verlopen, Pro of Business nodig) blijven in de taal van je key.
- Vergelijk je in je code de letterlijke tekst van `detail`, gebruik dan de statuscode.

## 2026-12-29 · Alleen documentatie

**De inleiding van de spec noemt Duitsland meteen.** De eerste zin noemde alleen Nederland en
België. Nu staat per land wat de API er levert: voor Duitsland de aanbiedingen van Aldi Nord,
Penny, Aldi Süd, Denns BioMarkt en Netto (Scottie), per keten op te vragen, en de prijs van een
recept bij Aldi Nord, Aldi Süd en Globus (Pro en Business). Er staat nu ook dat één key in alle
drie de landen werkt. De README noemt Penny bij de Duitse ketens; die ontbrak daar. De API zelf
verandert niet.

## 2026-12-29 · Alleen documentatie

**De spec noemt OKay bij de Belgische ketens.** OKay levert sinds 29 december aanbiedingen
op `www.prijsprofeet.be/api/v1`, dus `retailer` kan nu ook `okay` zijn, en je kunt er in
`retailer=` op filteren.

- De aanbiedingen komen uit de folder van OKay. Die noemt geen barcodes, dus `ean` is `null`.
  Het merk staat op 164 van de 192 lopende aanbiedingen (29 december).
- OKay levert geen schapprijzen en staat dus niet in `GET /api/v1/shelf-prices`.
- `card_required` is `Xtra`: OKay koppelt zijn folderacties aan de Xtra-kaart of -app.
- De folderprijzen kunnen per winkel verschillen.

Er verandert niets aan een bestaand veld of endpoint. Stuur je geen `retailer=` mee, dan krijg
je de rijen van OKay vanzelf.

## 2026-12-28 · Uitbreiding

**`GET /api/v1/recalls`: geen dubbele meldingen meer, en een onvolledige barcode wordt aangevuld.**

- Op 28 december gaf de NVWA haar meldingen een nieuw id, waardoor de Nederlandse lijst
  dezelfde melding twee keer kon bevatten. Elke melding staat er nu één keer in, onder het
  `id` dat zij eerst had.
- Soms ontbreekt in een Nederlandse melding het laatste cijfer van de barcode. We vullen het
  aan als een keten dat product onder dezelfde naam en inhoud verkoopt. De barcode staat dan
  in `eans`, en `eans_complete` is `false`.

Geen actie nodig. Meer in [docs/terugroepacties.md](docs/terugroepacties.md).

## 2026-12-28 · Uitbreiding

**Receptregels ook in Duitsland: `POST /api/v1/match/ingredients` op `www.prijsprofeet.de`.**

- De route werkt nu ook op `www.prijsprofeet.de`, voor Pro, Business en de Pro-proef, met
  dezelfde key. De regels zijn daar Duits (`"500 g Mehl"`, `"1 Dose gehackte Tomaten"`) en
  het antwoord heeft dezelfde vorm als in Nederland en België.
- Het antwoord telt de ketens waarvan we schapprijzen hebben: Aldi Nord, Aldi Süd en Globus.
  De andere Duitse ketens staan in `retailers_without_shelf_prices`.
- Gemeten op een blinde set van 100 Duitse receptregels: voor 85 regels vond de route bij
  minstens één keten een product, en van de 209 gekozen hoofdproducten was 94,3%
  [90,2–96,7%] goed. Lees een totaal altijd naast `lines_found` en `lines_total`.
  (Gecorrigeerd: hier stond eerst "209 receptregels".)
- Dit is de enige betaalde route op de Duitse winkel. `/shelf-prices`, `/match/ean` en
  `/price-history` blijven daar dicht, en de productroutes leveren er per keten zoals
  voorheen. Een productfoto komt alleen mee als link naar de keten zelf.

Geen actie nodig. Meer in [docs/receptregels.md](docs/receptregels.md).

## 2026-12-28 · Uitbreiding

**`/api/v1/search` legt een leeg antwoord uit.**

- Vindt een zoekopdracht niets, dan staat er een nieuw veld `promotions_only` in het antwoord.
  Het zegt dat dit endpoint alleen aanbiedingen kent: geen resultaat betekent dat we geen
  passende actie vonden, niet dat de keten het product niet verkoopt.
- `search_url` is de link naar dezelfde zoekopdracht op onze site, waar ook normale prijzen
  staan voor zover we die hebben. Er staan geen prijzen in het veld.
- Zijn er wel resultaten, of vraag je alles op met `q=*`, dan is het veld `null`.

Geen actie nodig.

## 2026-12-27 · Alleen documentatie

**API-voorwaarden versie 1.23: wat er na een Pro-proef gebeurt.**

- Artikel 5 van de [API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden) zegt nu wat
  de API al deed: na de proef werkt je key door op Gratis. Er stond dat hij op de einddatum
  stopte.
- De verwijderplicht is ruimer. Na de proef verwijder je binnen 14 dagen alleen de data die je
  met de Pro-functies hebt opgehaald. Wat ook bij Gratis hoort, zoals de aanbiedingen, mag je
  houden zolang je de API op Gratis gebruikt. Sluit je aansluitend Pro of Business af, dan mag
  je alles houden zolang dat plan loopt.
- Artikel 15 noemt nu ook onze mails bij het begin en einde van een proef.

De API zelf verandert niet. Geen actie nodig.

## 2026-12-26 · Uitbreiding

**`POST /api/v1/match/ingredients` is uit de bèta.**

- Elke Pro-, Business- en proefkey kan de route nu gebruiken, zonder aanmelding in het
  API-account. Met een gratis key blijft het een `403`.
- We beloofden vooraf dat de matcher op een blinde set regels die we niet eerder zagen ten
  minste 90% goed zou kiezen, gemeten als ondergrens van het betrouwbaarheidsinterval.
  Dat is gehaald in de talen die de route kent: 94,5% op Nederlandse, 93,8% op Vlaamse en
  93,4% op Franse receptregels.
- Op `www.prijsprofeet.be` mogen de regels Frans zijn, met `"line_language": "fr"`.
- Engelse en Duitse regels kan de route nog niet lezen. Vertaal ze eerst naar het Nederlands,
  anders krijg je vaak een verkeerd product.
- Het contract en de daglimiet blijven hetzelfde. `price_recipe` in de MCP-connector heet
  niet langer bèta.

Geen actie nodig.

## 2026-12-25 · Uitbreiding

**Nieuw: `GET /api/v1/recalls`, officiële terugroepacties. En `/search` en `/deals` krijgen
`recall_url`.**

- `/recalls` geeft de veiligheidswaarschuwingen van de laatste 90 dagen, elk uur
  bijgewerkt: op `www.prijsprofeet.nl` die van de NVWA, op `www.prijsprofeet.fr` die van
  RappelConso. Gratis en zonder key, buiten de SLA.
- Per melding de titel, reden, barcodes, partij en houdbaarheidsdatum waar we die konden
  lezen, en de link naar de officiële melding. Filter op `ean` of `food`.
- `www.prijsprofeet.be` en `www.prijsprofeet.de` geven een 404 en geen lege lijst, want daar
  hebben we nog geen bron die we mogen gebruiken.
- De Nederlandse lijst begint op 25 november 2026.
- `recall_url` op `/search` en de `/deals`-routes is de link naar de melding als die precies
  de barcode van dat product noemt, op dit moment alleen op `www.prijsprofeet.nl`. `null` betekent niet dat een
  product veilig is: niet elke keten publiceert barcodes.

**API-voorwaarden versie 1.22.** Artikel 6 en 7 van de
[API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden) gelden niet voor de meldingen uit
`/recalls`: je mag ze bewaren en doorleveren onder de licentie van de bron (artikel 8). De
voorwaarden noemen nu ook `prijsprofeet.fr`, dat buiten de 99,5% valt (artikel 10).

Zie [Terugroepacties](README.md#terugroepacties). Additief, geen actie nodig.

## 2026-12-24 (2) · Uitbreiding

**`/shelf-prices`: filter op categorie, met nieuw veld `unified_category`.**

- `category=zuivel-eieren` geeft de gewone prijzen van één categorie, bij één keten
  (`retailer=`) of bij alle ketens tegelijk. Het zijn dezelfde categorieën als bij de
  aanbiedingen; `GET /api/v1/categories` geeft de lijst.
- `unified_category` staat op elke rij. `overig` betekent dat we het product niet konden
  plaatsen; dat geldt voor ongeveer 3% van de rijen.
- Alleen op `www.prijsprofeet.nl`, want alleen daar hebben we de indeling gemeten: 97 van 100
  willekeurige producten stonden goed. Elders is het veld `null` en geeft het filter een 422.
- Een onbekende categorie geeft ook een 422, geen lege lijst.
- Het veld vult zich in de nachtrun van 25 december; tot dan geeft het filter niets terug.
- `updated_at` beweegt niet door dat eerste vullen. Haal je eigen kopie dus één keer opnieuw op
  als je het veld wilt bewaren. Verandert een categorie later, dan beweegt `updated_at` wel.

Additief, geen actie nodig.

## 2026-12-24 · Uitbreiding

**De twee suikerkenmerken in `dietary_tags` komen nu ook via de barcode.**

- Schrijft de ene keten "suikervrij" in de naam en een andere keten niet, dan krijgen
  beide rijen het kenmerk als ze dezelfde barcode dragen. Het gaat om ongeveer 800 rijen
  op `.nl` en `.be`.
- Dit geldt alleen voor `zonder-toegevoegde-suiker` en `minder-suiker`, op `/products`,
  `/search` en `/shelf-prices`. Spreken de ketens elkaar tegen, dan blijft het kenmerk weg.
- Ook afgekorte namen ("znd toeg. suiker"), cola light en Pepsi Max krijgen het kenmerk nu.
- De rijen vullen zich met de eerstvolgende nachtrun. `updated_at` op `/shelf-prices`
  verschuift dan eenmalig op die rijen.

Geen actie nodig.

## 2026-12-23 (6) · Alleen documentatie

**`/shelf-prices`: de beschrijving in de spec klopt weer met wat de API geeft.**

- Barcodes: alleen Aldi publiceert er geen. De tekst noemde ook Ekoplaza en Hoogvliet, maar
  daar heeft nu 97% van de rijen een `ean`.
- `image_url` is bij vrijwel elk product gevuld, niet alleen bij vier ketens.
- `retailer_category` en `retailer_category_path` noemen nu ook Delhaize en Poiesz, en het
  pad ook PLUS.
- Voor een keten die per winkel een andere prijs rekent, verwijst de tekst naar `price_basis`.

De API zelf verandert niet.

## 2026-12-23 (5) · Uitbreiding

**Nieuw: `POST /api/v1/stores/search`, supermarkten en drogisterijen in de buurt.**

- Stuur een postcode, of `lat` en `lon` (die worden meteen het dichtstbijzijnde
  postcodemiddelpunt en worden nergens bewaard), met een straal tot 25 km en
  `type` `supermarket`, `drugstore` of `all`.
- Je krijgt de winkels dichtstbijzijnde eerst, met OpenStreetMap-id, adres, `compared`
  (vergelijken we de prijzen van die keten) en `retailer`.
- Gratis en zonder key, op elke winkel.
- De winkellocaties komen uit OpenStreetMap en vallen onder de ODbL, niet onder artikel 6
  en 7 van de [API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden) (versie 1.21,
  artikel 8). De volledige lijst per land staat in [`winkellocaties/`](winkellocaties/).

Nieuw endpoint, geen actie nodig.

## 2026-12-23 (4) · Uitbreiding

**`/shelf-prices?q=` vindt een zoekterm van meer woorden in elke volgorde.**

- "gouda sneden" vond niets naast "Gouda | Jong | Sneden", omdat de term als één stuk tekst
  werd gezocht. Nu telt een rij ook als elk woord in de naam staat.
- Rijen met de hele term komen nog steeds eerst, en alles wat je al vond blijft erin;
  `total` kan dus hoger zijn.
- Met `lang=fr` geldt hetzelfde voor de Franse naam, waar de keten er een heeft.

Additief, geen actie nodig.

## 2026-12-23 (3) · Uitbreiding

**Twee nieuwe waarden in `dietary_tags`: `zonder-toegevoegde-suiker` en `minder-suiker`.**

- Ze staan op `/products`, `/search` en `/shelf-prices`, en werken als filter met `dietary=`
  op `/search`.
- We nemen over wat de keten in de productnaam zet, zoals "zero sugar", "0% suiker" of
  "30% minder suiker". Bewust geen waarde "suikervrij": appelmoes met "0% suiker" op het
  etiket bevat nog steeds suiker van het fruit zelf.
- "suikervrij", "zonder suiker" en "minder suiker" in `q` op `/search` zetten het filter aan;
  `keyword_filters` in het antwoord zegt dat.
- De rijen op `/shelf-prices` vullen zich bij de eerstvolgende nachtrun van elke keten, en
  `updated_at` beweegt dan één keer op de producten die een kenmerk krijgen.

Additief, geen actie nodig.

## 2026-12-23 (2) · Uitbreiding

**De MCP-connector neemt je API-key aan, met een eigen daglimiet.**

- Stuur je key mee als header `X-API-Key` naar `/api/v1/mcp`, dan tellen je aanroepen op je
  key en niet in de ruimte die alle andere agents delen. Het gebruik staat in je
  API-account onder `/mcp`.
- Zonder key blijft de connector werken. Nieuw is een daglimiet per afzender, zodat één
  script niet meer de hele gedeelde ruimte kan opmaken. In Claude en ChatGPT verandert niets.
- API-voorwaarden versie 1.20: artikel 2 zegt nu dat de connector zonder key werkt en er een
  aanneemt. Verder verandert er niets aan wat je mag of moet.

Additief, geen actie nodig.

## 2026-12-23 · Actie nodig

**`/match/product` vult ketens niet meer aan met een zoekopdracht op naam.** Dit is de
wijziging die op 2026-11-21 is aangekondigd.

- Een keten zonder barcode-, naam-, merk- of huismerkkoppeling blijft nu leeg. Een antwoord
  kan daardoor minder rijen hebben, of geen enkele.
- Verdwenen zijn alleen de rijen met `match_level == "fuzzy_text"`, `approx == true` en
  `confidence == 0.5`. Rijen op barcode, naam, merk en huismerk blijven, en de velden ook.
- Actie: alleen als je integratie op die aangevulde rijen rekende.

## 2026-12-22 · Uitbreiding

**`/products` en `/search`: nieuw veld `card_required`.**

- Albert Heijn (in Nederland en België), Delhaize en Colruyt zeggen dat al hun acties een
  gratis klantenkaart vragen: de Bonuskaart, de SuperPlus-kaart (die niet op naam hoeft) en Xtra.
  `card_required` noemt die kaart op elke actierij van die ketens: `"Bonuskaart"`,
  `"SuperPlus"` of `"Xtra"`.
- `null` betekent dat de keten dit niet voor al haar acties zegt, niet dat er nooit een kaart
  nodig is.
- `price` blijft de actieprijs. Anders dan `loyalty_price` is dit geen ledenprijs:
  `loyalty_price` en `loyalty_program` veranderen niet.
- Additief, geen actie nodig.

## 2026-12-22 · Alleen documentatie

**API-voorwaarden versie 1.19: back-up en herstel in artikel 10.**

- Elke nacht maken we een back-up van alle data op een tweede locatie, buiten onze server.
  Valt de server volledig weg, dan staat de API binnen een paar uur weer op een nieuwe
  server, met de data van de laatste nachtelijke back-up (hooguit 24 uur oud).
- De hersteltijd is geklokt: 45 minuten op 22 december 2026, vanaf een lege server.
- Een toezegging erbij; er verandert niets aan wat je mag of moet.

## 2026-12-21 (3) · Actie nodig

**`POST /api/v1/match/ingredients` (bèta): hetzelfde artikel telt één keer in het
totaal.** Kozen twee regels bij een keten hetzelfde artikel, dan telde `total_price` het
twee keer: "500 ml yoghurt" en "300 ml yoghurt" werden twee pakken van een liter. Nu
staat zo'n artikel één keer in `total_price` en `promo_total`, met de verpakkingen op de
opgetelde hoeveelheid. Een regel zonder vergelijkbare hoeveelheid ("1 tl zout") vraagt
niet meer dan zijn eigen verpakking, en een actie wordt over het samengevoegde aantal
gerekend: een meerkoop die alleen samen gehaald wordt, telt nu mee.

Het hoofdproduct draagt een nieuw veld `shared_with` met de `index` van de andere regels
die bij die keten hetzelfde artikel kozen. `line_price` blijft wat een regel alleen kost,
dus **`total_price` is niet meer altijd de som van `line_price`**.

Gemeten op productie: binnen één recept kwam het niet voor. Een weekmenu van 152 regels
als één lijst telde bij elke keten 28 tot 35 artikelen dubbel, samen € 49 tot € 94 te veel
per keten; na de wijziging is dat weg.

**Wat je moet doen:** reken je het totaal zelf na uit `line_price`, lees dan
`shared_with` mee of gebruik `total_price`. Wie alleen `total_price` en `promo_total`
leest, hoeft niets te doen. Dit is een bètafunctie, dus zonder de aankondigingstermijn
van art. 16 van de voorwaarden.

## 2026-12-21 (2) · Alleen documentatie

**Boni staat niet meer in de API.** De laatste Boni-winkel sluit op 23 december. Sinds
14 december publiceert Boni geen folder meer, dus er kwamen al geen Boni-rijen meer mee. De
sleutel `boni` staat niet meer in de ketenlijst van de spec. Een verzoek met `retailer=boni`
op `/products` of `/search` krijgt hem nu terug in `retailer_filter.ignored`. De intro
noemt "10+ Nederlandse supermarkten" in plaats van "20+". Geen actie nodig, tenzij je
integratie `boni` vast meestuurt.

## 2026-12-21 · Uitbreiding

**`/shelf-prices`: Ekoplaza-rijen dragen nu een EAN.**
De gewone prijzen van Ekoplaza hadden geen `ean`; nu heeft 97% van de rijen er een, zodat
je ze met `?ean=` opzoekt. Producten die per gewicht verkocht worden hebben geen barcode en
houden `ean: null`. `updated_at` bewoog één keer op elke rij die een EAN kreeg (16 tot 20
december). Additief, geen actie nodig.

## 2026-12-20 · Uitbreiding

**`/shelf-prices`: doorbladeren met `cursor`, even snel op elke pagina.**
Elk antwoord draagt nu `next_cursor`. Geef die als `cursor` mee, met dezelfde filters en
`page_size` en zonder `page`, en je krijgt de volgende pagina, in dezelfde volgorde als met
`page`. Met `page` slaat elk verzoek alle rijen ervoor over, dus pagina 150 kost ongeveer
150 keer pagina 1; met `cursor` kost elke pagina hetzelfde. Wie een hele keten of de hele
collectie doorloopt, gebruikt beter `cursor`. `next_cursor` is null op de laatste pagina en
bij `q` (een naamzoekopdracht sorteert op relevantie). `cursor` samen met `q` of `page`, of
een cursor die niet van dit endpoint komt, geeft een `422`. De cursor is een ondoorzichtige
string: geef hem ongewijzigd terug. `page` blijft werken zoals het werkte.

```bash
curl -H "X-API-Key: $KEY" \
  "https://www.prijsprofeet.nl/api/v1/shelf-prices?retailer=plus&page_size=100"
# ... "next_cursor": "WzEsIDE3NjY..." }
curl -H "X-API-Key: $KEY" \
  "https://www.prijsprofeet.nl/api/v1/shelf-prices?retailer=plus&page_size=100&cursor=WzEsIDE3NjY..."
```

Additief, geen actie nodig.

## 2026-12-20 · Uitbreiding

**`/shelf-prices`: de verpakking als losse velden, en de maat zoals de keten hem zelf noemt.**
`pack_count`, `unit_content` en `net_content` splitsen `quantity` waar de tekst de delen noemt
("6 x 1 L" is 6 keer 1000 ml, samen 6000 ml; "4 x 6 x 330 ml" is 24 stuks); `unit_content` en
`net_content` zijn een bedrag met een eenheid (`g`, `ml` of `stuk`). "500 g" krijgt alleen
`net_content`, nooit een aantal van 1: het kunnen vier bekers van 125 g zijn. `package_type` staat
er waar de keten de verpakking per artikel noemt (nu Jumbo en Hoogvliet), uit een vaste set:
`bag`, `bar`, `bottle`, `box`, `bucket`, `can`, `crate`, `cup`, `jar`, `multipack`, `net`, `pack`,
`punnet`, `roll`, `tray`, `tub`, `tube`. `quantity_source` is de maat zoals het veld van de keten
hem noemde, vóór onze correcties, en `quantity_derived` zegt of `quantity` daarvan afwijkt.
`ean_sku_count` zegt hoeveel artikelen van de keten dezelfde EAN dragen: Albert Heijn zet een
losse fles en het 6-pack onder één EAN, en dan is `shelf_id` de sleutel van de verpakking. Ook op
`/shelf-prices/{retailer}/{shelf_id}`. `updated_at` beweegt de eerste nacht eenmalig op de rijen die
een verpakking of een gecorrigeerde maat krijgen. Additief, geen actie nodig.

## 2026-12-20 · Uitbreiding

**`POST /api/v1/match/ingredients` leest Franse receptregels op www.prijsprofeet.be (bèta).**
Met `"line_language": "fr"` in de body wordt elke regel eerst naar het Nederlands vertaald,
want de producten worden op hun Nederlandse naam gezocht: "2 c. à soupe d'huile d'olive" wordt
"2 el olijfolie". `line` in het antwoord blijft de regel zoals je hem stuurde,
`interpreted.terms` toont de vertaling. Zonder het veld verandert er niets; op
www.prijsprofeet.nl geeft `fr` een 422. Gemeten op 150 Franse regels van een partner: de
vertaling vindt in 231 van 235 gevallen hetzelfde product als de Nederlandse regel.
Additief, geen actie nodig.

## 2026-12-18 · Uitbreiding

**Nieuw: `GET /api/v1/retailers`, de supermarkten van deze winkel met de sleutel die `retailer=` verwacht.**
Gratis en zonder key. Per keten de sleutel (`retailer`), de naam die bezoekers zien, het pad op
de site (`url_slug`), het land, de dekking (`coverage`, `regions`), het aantal lopende acties
(`active_promotions`), of we er gewone prijzen van hebben (`shelf_prices`), of de keten barcodes
publiceert (`publishes_ean`) en of zijn acties in een vergelijking kunnen staan (`comparable`).
Gebruik hem voor een keuzelijst in plaats van een vaste lijst: er komen ketens bij en er gaan er
af, en elke winkel heeft zijn eigen ketens (www.prijsprofeet.nl de Nederlandse, www.prijsprofeet.be
de Belgische). Op www.prijsprofeet.de staat hij niet open. Additief, geen actie nodig.

## 2026-12-18 · Uitbreiding

**Colruyt en Bio-Planet: een korting vanaf een aantal stuks staat nu in `multi_buy_quantity` en `multi_buy_price`.**
Bij "-25% vanaf 2 stuks" was `price` al de stuksprijs vanaf 2 stuks, maar het minimum stond
alleen in `promotional_text`, dus de prijs las als die van één stuk. Nu is `multi_buy_quantity`
dat minimum en `multi_buy_price` wat dat minimum kost; de korting geldt daarna voor elk volgend
stuk. Bij treden ("-15% vanaf 2 stuks, -25% vanaf 4 stuks") horen ze bij de diepste trede, net
als `price`. `price` verandert niet. Geldt op www.prijsprofeet.be voor `/products`, `/search`
en `/match/*`; de rijen vullen zich bij de eerstvolgende nachtrun van elke keten. Additief,
geen actie nodig.

## 2026-12-18 · Uitbreiding

**Duitse aanbiedingen: Penny erbij op `www.prijsprofeet.de/api/v1`, met een gratis key.**
`retailer=penny` werkt op dezelfde routes als de andere Duitse ketens: `GET /api/v1/search`,
`/products`, `/products/changes` en `/products/retailer/penny`. Net als Aldi Nord, Netto
(Scottie) en Denns BioMarkt vraagt Penny een `X-API-Key`: zonder key krijg je een `401` met de
weg naar de gratis key. Het zijn de wekelijkse aanbiedingen (ongeveer 250 per week), zonder
EAN; de week loopt van maandag tot en met zaterdag, dus op zondag staat er soms nog niets. Een
productfoto komt alleen mee als link naar Penny zelf. Additief, geen actie nodig.

## 2026-12-18 · Uitbreiding

**Nieuw veld `price_basis` op `/shelf-prices` en `/match/*`: geldt de prijs voor één winkel of voor de hele keten.**

- Sommige ketens rekenen per winkel een andere prijs, en daarvan lezen wij de prijs van één winkel
  (Colruyt: Colruyt Ninove; HIT: HIT-Markt Siegburg). Op die rijen staat `price_basis.scope` op
  `store`, met de naam van de winkel in `price_basis.store`. Alle andere rijen hebben `chain`:
  één prijs die de keten voor al zijn winkels publiceert, online of in zijn folder.
- Het veld staat op `/shelf-prices` (lijst en één rij), `/match/ean`, `/match/product` en
  `/match/compare`. Toon het naast een prijs als dat voor je gebruikers uitmaakt, bijvoorbeeld
  in een vergelijking. Additief: er verdwijnt niets.

**API-voorwaarden versie 1.18: een bewijsregister na het einde van je plan.**

- Heb je prijzen aan je gebruikers getoond, dan mag je na het einde van je plan een register
  bewaren van wat je toonde (welke prijs, van welke keten, wanneer en waar), tot 2 jaar na het einde.
  Alleen als bewijs bij een klacht, controle of geschil; niet hergebruiken, publiceren of
  doorleveren. Niet na een proefperiode en niet na beëindiging wegens schending van de voorwaarden.
  Dat is een uitzondering op de verwijderplicht uit artikel 7. Het geeft alleen rechten erbij.

## 2026-12-17 · Alleen documentatie

**De intro van de spec zegt dat de data de onlinestand is.**

- De prijzen en producten zijn wat de keten online publiceert (webshop, app, feed of folder).
  In de winkel kan een prijs afwijken, en een product dat alleen in de winkel ligt, staat
  er niet in. De API zelf verandert niet.

## 2026-12-17 · Uitbreiding

**`/shelf-prices`: `q` zoekt met `lang` ook in de Franse naam.**

- Met `lang` op een taal die de Franse naam van een keten leest (op www.prijsprofeet.be `fr`, `de`
  en `en`) zoekt `q` ook in die Franse naam, zonder acht te slaan op accenten: "creme fraiche"
  vindt "Crème fraîche". Een Franse term als "lait" of "fromage" vond voorheen alleen rijen waarvan
  de Nederlandse naam hem toevallig droeg.
- Zonder `lang` is het antwoord gelijk aan dat van voorheen.

**`/products/changes` neemt `lang`, en een gewijzigde Franse productnaam geeft een `upsert`.**

- Met `lang` (`nl`, `fr`, `de` of `en`, beperkt tot de talen van de host) draagt elke `upsert`
  het product in die taal, net als `/products`. Zonder `lang` verandert er niets aan het antwoord.
- De feed telt nu ook de Franse naam mee die een keten publiceert: verandert alleen die, dan
  krijgt de rij een `upsert`.
- Bij de uitrol (17 december, 08:30 Nederlandse tijd) kreeg elke rij op elke winkel, ook op
  www.prijsprofeet.nl en .de, eenmalig een `upsert` (ruim 22.000), ook zonder `lang`, omdat het
  veld nu in de vergelijking zit. Die rijen zijn verder ongewijzigd; je kunt ze negeren of gewoon
  opnieuw verwerken. Eerder stond hier dat alleen de Belgische rijen met een Franse naam een
  `upsert` zouden krijgen: dat klopte niet.

## 2026-12-16 · Uitbreiding

**`/shelf-prices`: Ekoplaza-schaprijzen krijgen een `ean`.**

- Ekoplaza leverde op schaprijzen tot nu toe geen EAN (`ean` was `null`). We halen hem nu op
  via de productgegevens van de keten, gespreid over meerdere nachten (hooguit 1.500 rijen
  per nacht), dus de dekking loopt de komende dagen op. Producten zonder GTIN, zoals
  weegartikelen, houden `ean: null`.
- Een rij die een EAN krijgt, krijgt daarmee ook een nieuwe `updated_at`, eenmalig per rij.
  Synchroniseer je incrementeel, dan zie je de komende nachten dus veel Ekoplaza-rijen.
- De oudere regel in dit archief, dat `ean` bij Ekoplaza op `/shelf-prices` altijd `null` is,
  geldt niet meer.

**`/match/ingredients` (bèta): de lopende actie op het gekozen product, en per keten een tweede totaal `promo_total`.**

- Elk product krijgt een blok `promo` als er op hetzelfde artikel een actie loopt: de
  actieprijs per stuk, wat de regel ermee kost (`line_price`), `applied`, het mechanisme,
  het actielabel, `multi_buy_quantity`/`multi_buy_price`, de einddatum (en of die geschat
  is) en `promo_group_id`.
- Per keten staat naast `total_price` (altijd de schapprijs) nu `promo_total`, hetzelfde
  mandje met de acties, en `lines_with_promo`. De keuze van het product verandert niet.
- Alleen acties die voor iedereen gelden en goedkoper zijn dan de schapprijs; een
  klantenkaartprijs, een actie alleen online en een combinatie over regels heen tellen niet
  mee.
- Een meerkoop telt alleen voor volle bundels: koopt de regel er minder, dan staat het blok
  er met `applied: false` en geldt de schapprijs.
- `valid_until` van het antwoord valt niet meer na het einde van de eerst aflopende actie.
- Additief, geen actie nodig.

## 2026-12-16 · Uitbreiding

**Huismerk-equivalenten: een multipack naast een los pak met een veel hogere prijs telt niet meer als hetzelfde product.**

De regel voor huismerk-equivalenten vergelijkt de totale inhoud, dus een tray van 6 x 33 cl
(1,98 L) en een fles van 2 L telden als dezelfde maat.

- Noemt precies één kant zijn verpakking als "N x M" en is de gewone prijs van de ene kant
  1,4 keer die van de andere of meer, dan is het paar geen equivalent meer. Bij een lopende
  actie telt de van-prijs.
- Gemeten op de huismerkparen van 16 december: van zulke paren was ruim driekwart een ander
  product.
- Gevolg: `/private-label-equivalents` geeft enkele tientallen paren minder (van ruim 13.000
  in Nederland), en `/match/product` toont die paren niet meer als huismerk-equivalent.
- Velden en gedrag blijven verder gelijk.

## 2026-12-15 · Uitbreiding

**Nieuw veld `deposit` op `/shelf-prices` en `/products`: het statiegeld van de verkoopeenheid.**

`deposit` is het bedrag in euro voor de hele verkoopeenheid zoals de keten het zelf noemt: een
flesje, een 4-pack en een krat hebben elk hun eigen bedrag.

- Het zit nooit in `price` of `unit_price`: het komt erbij.
- `0` betekent dat de keten zegt dat er geen statiegeld is.
- `null` betekent dat de keten niets zegt, niet "geen statiegeld".
- Via onze bronnen geven alleen twee Nederlandse ketens (de ene alleen op acties, en niet bij
  elke drank) en enkele Duitse ketens het. De andere ketens tonen het statiegeld pas in het
  winkelmandje, dus daar is het veld `null`. In Duitsland draagt het merendeel van de drank in
  wegwerpflessen en blikjes wettelijk statiegeld, ook waar een keten het niet noemt.
- Er is geen aparte vlag voor "inbegrepen in de prijs": waar het veld gevuld is, komt het
  erbij.
- `deposit` telt mee voor `updated_at` op `/shelf-prices`: een eerste bedrag (ook `0`), een
  ander bedrag of een verdwenen bedrag laat `updated_at` bewegen, `null` naar `null` niet. Een
  keten die statiegeld op vrijwel elke rij noemt (Poiesz) geeft daardoor eenmalig bijna al zijn
  rijen een nieuwe `updated_at`, bij de nachtrun van 2026-12-16.

## 2026-12-14 · Uitbreiding

**Nieuwe parameter `lang` op elk endpoint met productrijen.**

`lang` (`nl`, `fr`, `de` of `en`) staat nu op `/search`, `/suggest`, `/filter-stats`,
`/categories`, `/deals/*`, `/products` (lijst en detail), `/products/{id}/price-history`,
`/match/*`, `/shelf-prices` en `/private-label-equivalents`.

- De productnaam wordt de naam die de keten zelf in die taal publiceert (in België
  publiceren meerdere ketens Franse namen). Een keten zonder naam in
  die taal houdt de Nederlandse naam.
- Actielabels worden vertaald, en bij `/categories` de categorienamen.
- Codes en slugs (`unified_category`, `promotion_type`, `unit`, `dietary_tags`)
  veranderen nooit.
- Alleen de talen van de host die je aanroept: `.nl` kent nl en en, `.be` nl, fr, de en
  en, `.de` de en en. Een andere taal is een 422.
- Het antwoord draagt een `Content-Language`-header. Bij het zoeken wordt de zoekterm
  ook in die taal gematcht.
- Zonder `lang` is elk antwoord gelijk aan dat van voorheen.
- Niet vertaald: `/products/changes` en `/shelf-prices/history`.

## 2026-12-10 · Alleen documentatie

**`/products/changes`: hoe je een volledige walk controleert.**

De lijstroutes (`/products`, `/products/promotional/all`) pagineren live data en hebben geen
snapshot of versie-id. Wordt er tijdens je walk een actie toegevoegd of verwijderd, dan kunnen rijen
tussen pagina's schuiven en kan een ongewijzigde rij worden overgeslagen, zonder dat daar een event
voor is. De beschrijving noemt nu de controle: vraag eerst een `cursor` op, loop de pagina's af (per
`retailer`, `page_size=100`), vraag daarna `/products/changes` met die cursor en eis dat er geen
wijzigingen voor je scope zijn en dat het aantal unieke `product_id`s gelijk is aan `total`. Zijn er
wel wijzigingen, herhaal dan de walk voor die keten. Een wijziging staat er pas na de volgende
vergelijking, dus herhaal de controle na ongeveer tien minuten.

Het is een gecontroleerde walk, geen transactionele snapshot. De API zelf verandert niet.

## 2026-12-10 · Uitbreiding

**`/shelf-prices`: nieuw veld `dietary_tags`, de dieetkenmerken van het product.**

`dietary_tags` is een lijst met `bio`, `glutenvrij`, `lactosevrij`, `vegan` en `vegetarisch`, met
dezelfde betekenis als op de actierijen. Alleen expliciete labels: wat de keten zelf zegt (Albert
Heijn geeft ze als iconen en eigenschappen) plus dezelfde woorden in naam en merk, nooit afgeleid uit
de categorie. Een lege lijst betekent dat we geen label vonden, niet dat het product de eigenschap
mist. Een wijziging beweegt `updated_at`.

Bestaande velden en gedrag blijven gelijk. De waarden komen mee met de nachtrun van elke keten.

## 2026-12-10 · Uitbreiding

**`/shelf-prices`: nieuwe filters `updated_since`, `shelf_id`, `last_seen_since` en `last_seen_before`, en een nieuw veld `updated_at`.**

`updated_at` zegt wanneer een gepubliceerd veld van de rij voor het laatst veranderde: prijs, naam,
merk, EAN, verpakking, eenheidsprijs, Nutri-Score, uitlekgewicht, bewaarvorm of categorie. Een
gewone nachtelijke waarneming telt niet mee, een andere foto of productlink ook niet, een waarde
die verdwijnt wel. `price_changed_at` blijft apart bestaan. Rijen van vóór dit veld beginnen op
hun `price_changed_at`.

- `updated_since`: alleen rijen waarvan `updated_at` op of na dat moment ligt; te combineren met
  `retailer` en een lijst `ean`.
- `shelf_id`: één artikel-id of tot 100 gescheiden door komma's, met precies één `retailer`
  (een id is alleen binnen een keten uniek). Voor artikelen zonder EAN.
- `last_seen_since`: alleen rijen die we sinds dat moment hebben waargenomen, dus welke
  ongewijzigde prijzen na de nachtrun bevestigd zijn.
- `last_seen_before`: rijen die we sinds dat moment niet zagen, een aanwijzing dat een artikel uit
  het assortiment is. Bij een keten met een gedeeltelijke sweep kan zo'n rij nog verkocht worden.

Bestaande velden en gedrag blijven gelijk. `updated_at` vult zich met de nachtrun van elke keten.

## 2026-12-07 · Uitbreiding

**Nieuw: `GET /shelf-prices/{retailer}/{shelf_id}`, één schaprij op het artikel-id van de keten.**

Met `retailer` en `shelf_id` van een rij uit `/shelf-prices` haal je precies die rij op, met
dezelfde velden als in de lijst. Handig om een product dat je al hebt te verversen zonder te
zoeken. Voor Pro, Business en trial, met de limiet van je plan. Een 404 betekent dat de keten
dit artikel de laatste 60 dagen niet zag; een 503 is een storing en zegt niets over het
artikel. Bestaande routes en velden blijven gelijk.

## 2026-12-06 · Alleen documentatie

**`retailer_category_path`: de beschrijving noemt Poiesz en Ekoplaza.**

Beide ketens vullen het pad nu ook (Poiesz met hoofd-, sub- en subsubcategorie en hun id's,
Ekoplaza met één niveau). De waarden komen mee met de nachtrun van elke keten.

## 2026-12-06 · Uitbreiding

**`/shelf-prices`: nieuw veld `retailer_category_path`, het hele categoriepad met id's.**

`retailer_category_path` geeft het categoriepad van de keten van wortel naar blad, als lijst
van niveaus met een `id` en een `name`. Een `id` is het id van de keten zelf, als tekst, en
`null` waar de keten er geen geeft. Het bestaande `retailer_category` blijft dezelfde
informatie als één tekst. Ketens met een boom geven een pad; bij andere ketens is het `null`.
Bij sommige ketens staat een id alleen op het laatste niveau, bij andere staan er geen ids.

Bestaande velden blijven gelijk. De waarden komen mee met de nachtrun van elke keten.

## 2026-12-06 · Uitbreiding

**`/shelf-prices`: `storage_form` heet `fresh`, `shelf_stable` of `frozen`, en vult `frozen` ook uit de ketencategorie.**

`storage_form` (sinds gisteren, nog geen dag in gebruik) gebruikt Engelse codes in plaats van
`vers`, `houdbaar` en `diepvries`, zoals `loyalty_benefit`: de API wordt in meer talen
gedocumenteerd en een code leest in elke taal gelijk. Waar de eigen categorie van een keten
de diepvries is, staat er nu ook `frozen`, bij Dirk, DekaMarkt, PLUS, Poiesz, SPAR, Vomar,
Aldi, Colruyt en Bio-Planet. Een waarde die de keten zelf geeft wint altijd; uit de naam
raden we nooit. De Nederlandse waarden van gisteren verdwijnen bij de nachtrun van elke
keten.

## 2026-12-05 · Uitbreiding

**`/shelf-prices`: nieuw veld `storage_form`: fresh, shelf_stable of frozen.**

`storage_form` zegt hoe een product bewaard wordt: `fresh`, `shelf_stable` of `frozen`. We
nemen het alleen over waar de keten het zelf zegt en raden het nooit uit de naam. Een keten
geeft alle drie (bij ongeveer twee derde van zijn assortiment), een tweede `fresh` en
`frozen`. Bij andere ketens, en waar de bron niets zegt, is
het `null`; dat betekent niet dat een product geen bewaarvorm heeft. Non-food is `null`.

Bestaande velden blijven gelijk. De waarden komen mee met de nachtrun van elke keten.

## 2026-12-05 · Uitbreiding

**`/shelf-prices`: `retailer_category` nu ook bij Dirk, DekaMarkt, Vomar, Colruyt, Bio-Planet en PLUS.**

Het veld dat op 5 december is toegevoegd, wordt nu door meer ketens gevuld. Dirk en DekaMarkt
leveren de afdeling (dezelfde als `retailer_category` op hun acties), Vomar
"Afdeling/Hoofdgroep", Colruyt en Bio-Planet hun hoofdcategorie en PLUS de categorie uit zijn
feed. Delhaize en de Duitse Aldi's geven nog `null`. Er verandert niets aan bestaande velden;
de waarden komen mee met de nachtrun van elke keten.

## 2026-12-05 · Uitbreiding

**`/shelf-prices`: nieuw veld `drained_weight`, het uitlekgewicht in gram.**

Bij potten en blik is de prijs per kilo van `unit_price` de prijs per verpakkingsmaat, niet
per uitlekgewicht. `drained_weight` geeft het uitlekgewicht in gram zoals de keten het zelf
noemt. Alleen Jumbo levert het, op ongeveer 3% van zijn assortiment (22% van de conserven);
bij andere ketens is het `null`. We tonen het alleen als het kleiner is dan een
verpakkingsmaat die uit één gewicht bestaat: Jumbo zet bij producten zonder uitlek het
nettogewicht in dat veld, en bij "4 x 140 g" het totaal, en dat is geen uitlekgewicht.
`null` betekent dus niet dat een product geen uitlekgewicht heeft.

Bestaande velden blijven gelijk. De waarden komen mee met de nachtrun van Jumbo.

## 2026-12-05 · Uitbreiding

**`/shelf-prices`: nieuwe velden `retailer_category` en `private_label`.**

`retailer_category` is de categorie zoals de keten hem zelf noemt, met dezelfde naam en
betekenis als op de acties. De strings verschillen per keten en zijn onderling niet
vergelijkbaar; waar een keten geen categorie publiceert, of wij hem nog niet lezen, is de
waarde `null`. Waar de keten een boom van categorieën heeft, staat er de hoofdcategorie en
de laag eronder ("Hoofdcategorie/Subcategorie"), zonder thema- en seizoenscategorieën.
`private_label` zegt of het het eigen merk van de keten is, afgeleid uit merk en keten met
dezelfde regel als op de acties; `null` bij ketens die daar geen signaal voor geven.

Beide staan alleen erbij: bestaande velden blijven gelijk. De ketencategorie komt mee met
de nachtrun van elke keten.

## 2026-12-03 · Alleen documentatie

**`POST /match/ingredients`: de README noemt nu de gemeten precisie op Belgische regels.**
Er stond "nog niet gemeten". Twee blinde sets van 50 Belgische receptregels (2 december)
gaven 89,7% [84–93%] en 92,4% [88–95%] voor het hoofdproduct; de API zelf verandert niet.

## 2026-12-02 (3) · Uitbreiding

**`/shelf-prices?q=`: de rij die jouw zoekterm zelf is, staat nu bovenaan.** `q` is een
kale tekstzoekopdracht op de naam, zonder relevantie: "AH Appels" vond ook "AH Appelsap"
en "AH Appelstroop", en de exacte naam stond vaak niet bovenaan omdat de volgorde alleen
`last_seen` kende. Rijen waarvan de naam gelijk is aan `q` (hoofdletters maken niet uit)
staan nu eerst, daarna rijen die ermee beginnen als heel woord ("AH Appels 1 kg"), daarna
de rest. Binnen die groepen blijft de volgorde zoals ze was. Er komen dezelfde rijen terug
en `total` verandert niet, alleen de volgorde; doorbladeren geeft nog steeds elke rij
precies één keer. Zoek je een exact product, gebruik dan `ean`: een barcode is de enige
zekere sleutel. Zonder `q` verandert er niets. De beschrijving van `q` in de spec noemt
deze volgorde.

## 2026-12-02 (2) · Uitbreiding

**Nieuw veld `loyalty_benefit`: is een ledenprijs een kassaprijs of een tegoed op de
kaart?** `loyalty_price` betekende niet bij elke keten hetzelfde. Bij Lidl Plus en de
Duitse apps betaal je die prijs met het programma aan de kassa. Bij de Intermarché-kaart
(BE) betaal je aan de kassa de gewone prijs en krijg je het verschil als tegoed op je
kaart, voor een volgende aankoop. Elke rij met een `loyalty_price` draagt nu
`loyalty_benefit`: `checkout_price` of `card_credit`, en `null` als er geen ledenprijs is.
Tel een `card_credit` niet als korting op deze aankoop. Bij Intermarché is
`loyalty_price` de prijs per stuk na het tegoed, bij het aantal dat `promotional_text`
vraagt ("2de aan -50% NAAR KEUZE"). Het veld staat op `/products` en `/search`;
`loyalty_price` en `loyalty_program` blijven ongewijzigd, en de beschrijving van
`loyalty_price` in de spec noemt niet langer alleen Lidl Plus. Op `/products` komen de
waarden mee met de nachtrun van elke keten, op `/search` na de volgende volledige
reindex.

## 2026-12-02 · Actie nodig

**Aldi (BE): een actie "2de aan -X%" draagt geen bundelvelden meer.** Bij "2de aan -50 %"
en vergelijkbare acties noemt Aldi de prijs van het pak van twee: een avocado van
`2 x 1 st.` staat op € 1,93, en dat is wat je voor beide betaalt (€ 1,29 plus de helft).
Wij zetten daar `multi_buy_quantity` 2 en `multi_buy_price` € 3,87 naast, alsof het om
twee pakken ging, en `promotion_type` stond op `one_plus_one`. Op die rijen zijn de
bundelvelden nu `null` en is `promotion_type` `percentage`; `price`, `original_price` en
`quantity` veranderen niet. Gemeten raakt dit 27 lopende rijen bij Aldi (BE). Las je
integratie `multi_buy_price` als de prijs van de actie, lees dan `price`. Dezelfde regel
gold al voor "N+M gratis". De waarden komen mee met de nachtrun.

## 2026-12-01 · Uitbreiding

- `POST /api/v1/match/ingredients` (bèta) werkt nu ook op `www.prijsprofeet.be`, met de Belgische ketens. De matcher is voor Nederlandse receptregels gemeten; de Belgische precisie is nog niet gemeten, en de bèta zegt dat.

## 2026-11-29 · Uitbreiding

**Python-pakket `prijsprofeet` op PyPI.** Een dunne client rond de REST-API (`search`, `product`,
`products`, `categories`, `top_deals`, `match_ean`, `shelf_prices`) met herkenbare fouten voor een
429, 401/403 en 503, en een verplichte `user_agent`. De API zelf verandert niet. Zie [`python/`](python/).

## 2026-11-28 · Uitbreiding

**`POST /api/v1/partner/signup` accepteert `lang: "fr"` en `lang: "de"`.** De bevestigingsmail met de
keylink, de bevestigings- en keypagina en de bronvermelding komen dan in het Frans of Duits. Het
account en de rest van de ontwikkelaarsflow blijven Nederlands of Engels: wie in het Frans of Duits
aanmeldt krijgt een Engels account. `nl` en `en` werken ongewijzigd, en zonder `lang` blijft het
Nederlands. De voorwaarden en de privacyverklaring blijven Nederlands.

## 2026-11-28 · Alleen documentatie

**De spec noemt nu een contactadres en de voorwaarden.** `info.contact` (info@prijsprofeet.nl) en
`info.license` (de API-voorwaarden) staan in `openapi.json` en `openapi.en.json`, zodat
directories en codegeneratoren weten wie erachter zit en onder welke voorwaarden de data geldt.
Geen endpoint of veld verandert. De API-pagina van `prijsprofeet.de` staat daarnaast in het Duits
(`https://www.prijsprofeet.de/api`).

## 2026-11-28 · Uitbreiding

**Duitse aanbiedingen: Aldi Nord, Netto (Scottie) en Denns BioMarkt erbij op
`www.prijsprofeet.de/api/v1`, alle drie met een gratis key.** `retailer=aldi_nord`,
`retailer=netto_de` en `retailer=denns` werken op dezelfde routes als `aldi_sued`: `GET /api/v1/search`, `/products`, `/products/changes` en
`/products/retailer/{retailer}`. Anders dan bij Aldi Süd, die sleutelloos bereikbaar blijft,
vragen deze drie een `X-API-Key`: zonder key krijg je een `401` met de weg naar de gratis
key. Zo kunnen we je bij een storing of wijziging bereiken. Denns BioMarkt is de Duitse bioketen; zijn aanbiedingen hebben een echte einddatum en
de tag `bio`. Netto (Scottie) is de Deense
keten van Salling met ~340 winkels vooral in het noorden en oosten, niet Netto
Marken-Discount; hij publiceert geen EAN, en zijn week loopt van maandag tot en met
zaterdag, dus op zondag staat er niets. Voor `.nl` en `.be` en voor de andere Duitse routes
verandert er niets; de ketenlijst bij `retailer` in de specificaties noemt alle vier.

## 2026-11-26 · Alleen documentatie

**Pagina voor agentbouwers op de MCP-connector, en de README noemt alle tools.** Op
[prijsprofeet.nl/agents](https://www.prijsprofeet.nl/agents/) (Engels:
[/en/agents](https://www.prijsprofeet.nl/en/agents/)) staan het adres per land, een
voorbeeldaanroep, de tools en wanneer je de [REST-API](https://www.prijsprofeet.nl/api)
nodig hebt in plaats van de connector. In de README staan nu ook `show_products` en
`price_recipe` (bèta), die er al waren. Alleen tekst, de API en de connector zelf
veranderen niet.

## 2026-11-25 · Uitbreiding

**Bèta receptregels: "vers" vindt nu ook gewassen en ongewassen groente.** Een regel die
"vers" zegt (`verse spinazie`, `150 g spinazie vers`) weigerde elk product met een extra
woord in de naam, en Jumbo en Dirk noemen hun verse spinazie "Gewassen Spinazie" en
"Spinazie ongewassen". Daardoor kwam er bij die twee ketens niets terug. De woorden
`gewassen`, `ongewassen`, `kleinverpakking` en `grootverpakking` tellen bij een regel met
"vers" niet meer als extra woord. Zonder "vers" in de regel verandert er niets, en
diepvries en gerechten met het woord erin blijven afvallen. Een reparatie in de bèta,
zonder wijziging aan velden; een bèta valt niet onder de aankondigingstermijn van art. 10.

## 2026-11-24 (3) · Actie nodig

**Bij Aldi is `original_price` nu `null` als hij gelijk is aan `price`.** Een aanbieding
met een geldigheidsvenster maar zonder eigen streepprijs (Aldi's "op=op"-specials) kreeg
zijn huidige prijs als van-prijs, dus `original_price` stond op dezelfde waarde als
`price`. Dat is geen van-prijs: er is niets om tegen te vergelijken, en het las als "geen
korting". Gemeten op productie raakte dit 144 van 259 lopende rijen bij Aldi NL en 41 van
105 bij Aldi-BE. Nu staat `original_price` alleen op een rij als hij hoger is dan
`price`. Staat je integratie op `original_price != null` om een korting te herkennen,
dan krijg je er bij Aldi minder (en geen valse) bij; de velden zelf blijven, en
`discount_percentage` en `savings_*` waren op deze rijen al `null`. De waarden komen mee
met de nachtrun. Een rij die Aldi niet meer aanbiedt blijft tot zijn einddatum staan met
de oude waarde.

## 2026-11-24 (2) · Uitbreiding

**Bèta receptregels: `organic`, en twee regels die een 503 gaven of de verkeerde variant
kozen.** `POST /api/v1/match/ingredients` neemt nu het optionele veld `organic`:
`allow` (standaard, het antwoord van altijd) of `avoid`. Bij `avoid` krijgt een regel die
zelf geen bio vraagt de biologische producten (in de naam of het merk, zoals Bio+ en AH
Biologisch) achteraan, na het gewone product van dezelfde keten. Het is een voorkeur en
geen filter: heeft een keten alleen bio, dan blijft dat het product, en een regel die bio
vraagt blijft bio krijgen. Over 430 beoordeelde regels verandert `allow` geen enkel
hoofdproduct en `avoid` er 148; twee eerdere testpartners keurden bio-keuzes juist goed,
vandaar dat het een keuze van jou is en geen nieuwe standaard.

Twee reparaties in dezelfde bèta, zonder wijziging aan velden. Een maat achter een
verpakking ("1 zak spinazie van 450 g", "uit het zakje van 150 g") werd als zoekwoord
gelezen en gaf een 503 of `not_understood`; nu is het de verpakkingsmaat. En een regel
die "vers" zegt krijgt geen diepvries meer (Jumbo en Dirk noemen die kaal
"Bladspinazie"). Een bèta valt niet onder de aankondigingstermijn van art. 10.

## 2026-11-24 · Actie nodig

**`unit_price` van Albert Heijn is nu overal prijs gedeeld door de verpakkingsmaat.**
Op de lopende acties van Albert Heijn (NL en BE) nam `unit_price` het cijfer van AH zelf
over. Dat is bij potten en blik de prijs per kilo uitlekgewicht (Hak bruine bonen 720 g:
€ 3,31 per kilo, terwijl prijs gedeeld door 720 g € 2,14 geeft), en bij een "3-pack" de
prijs van het hele pack in plaats van per stuk. Elke andere keten en de schaprijzen van AH
rekenen prijs gedeeld door `quantity`, dus twee ketens op één product waren niet te
vergelijken. Nu rekent ook de actierij zo, en geven `unit_price` en `unit` het bruto
cijfer per `kg`, `L` of `stuk`. Gemeten raakt dit 154 van 2.931 lopende rijen bij AH en
19 van 849 bij AH-BE. Staat je integratie op het uitlekgewicht, dan verandert die waarde;
de velden zelf blijven. Alleen als de maat niet te lezen is, blijft het cijfer van AH
staan. De waarden komen mee met de nachtrun.

## 2026-11-23 · Alleen documentatie

**Bèta receptregels: `total_price` zegt nu dat de som over verschillende
verpakkingsgroottes loopt.** Alleen de beschrijving in de spec is aangevuld, de
antwoorden veranderen niet. `total_price` telt `line_price` op over de gekozen
verpakkingen, zonder te corrigeren voor het verschil in grootte tussen ketens: kiest een
keten één grote verpakking (een 12-pack voor een regel van 1 liter), dan lijkt hij
duurder zonder dat de prijs hoger is. Lees `pack_size` per product mee, en let op een
eenheid die niet bij de regel past (stuk tegen L).

## 2026-11-21 · Actie nodig

**Aankondiging: `/match/product` vult ketens per 23 december 2026 niet meer aan met een
zoekopdracht op naam.** Onder drie barcodetreffers vult nu een zoekopdracht op naam de
ketens die nog open staan. Die rijen zijn de zwakste van het antwoord: gemeten op 1.500
producten met een barcode bij twee ketens wees hij in 31% van de gevallen helemaal het
verkeerde product aan, en per rij klopt 54%. Ook met strengere regels bleef hij op 74%
per rij, waar de rijen op naam, merk en huismerk op 93 tot 99% zitten. Per 23 december
2026 draait hij niet meer; een keten die geen barcode-, naam-, merk- of
huismerkkoppeling vindt, blijft dan leeg in plaats van aangevuld met een gok.

Wat je nu nodig hebt: niets, tenzij je integratie rekent op meer dan wat de andere
koppelingen vinden. De rijen die verdwijnen herken je aan `match_level == "fuzzy_text"`
samen met `approx == true` en `confidence == 0.5` (die laatste waarde hoort bij geen
enkele andere bron). Rijen op barcode (`exact_ean`), op naam of merk en het
huismerk-equivalent blijven, net als de velden `approx`, `match_level` en `confidence`
zelf. De Vergelijk-kaart op de site draait deze zoekopdracht al niet meer.

## 2026-11-18 · Actie nodig

**`nutriscore` staat nu ook op een schapprijs, en spreekt overal kleine letters.**
`GET /api/v1/shelf-prices` draagt per rij `nutriscore`, zodat een schapprijs hetzelfde
over een product zegt als `/products` al deed. Gevuld waar de keten zelf een Nutri-Score
publiceert — Albert Heijn (NL en BE), Colruyt, Bio-Planet en Delhaize — en `null` bij
elke andere keten.

**Waarvoor je iets moet doen:** het veld was niet overal gelijk geschreven. Albert Heijn
gaf `a` t/m `e`, de drie Belgische ketens `A` t/m `E` (1.055 van de 3.217 rijen met een
cijfer), en Delhaize op vijf rijen `Z` — dat laatste is geen cijfer maar een merk dat de
Nutri-Score weigert. Overal geldt nu één vocabulaire: een kleine letter `a` t/m `e`, en
wat geen cijfer is geeft `null` in plaats van een letter. Dat raakt `/products`,
`/products/{id}` en de nieuwe velden op `/shelf-prices`.

- Filter je op `== "a"`, dan vind je vanaf nu ook de rijen die een hoofdletter droegen.
- Vergeleek je zelf op een hoofdletter (`== "A"`), dan moet dat een kleine letter worden.
- Las je `Z` als een cijfer, dan is dat nu `null`.

De waarden komen mee met de nachtrun van elke keten; `/products/{id}` serveert zijn
antwoord 24 uur uit de cache, dus die rijen volgen binnen een dag.

Daarnaast wordt de Nutri-Score vanaf nu bewaard in onze eigen historie, zodat er een
reeks over tijd ontstaat. Dat is geen API-wijziging: `/products/{id}/price-history`
publiceert het veld niet.

## 2026-11-17 (2) · Actie nodig

**`confidence` ordent de bronnen nu volgens de gemeten precisie.** Het veld is een vaste rang
per bron, geen score per rij, en de zoekopdracht op naam stond met 0,85 boven elke beter
gemeten benadering: boven het huismerk van een andere keten (0,70) en boven een treffer op naam
of op merk en naam (0,60), terwijl die zoekopdracht van de vier juist de minst betrouwbare is.
De nieuwe ladder:

| waarde | bron | gemeten precisie per gekozen rij |
|---|---|---|
| 0,98 | lopende actie op dezelfde barcode | de barcode identificeert het product |
| 0,95 | schapprijs op dezelfde barcode | idem |
| 0,90 | waarneming van hoogstens 60 dagen op dezelfde barcode | idem |
| 0,80 | het huismerk van een andere keten onder dezelfde naam en maat | 99% |
| 0,60 | een treffer op naam, of op merk en naam | 93-96% |
| 0,50 | de zoekopdracht op naam die ketens vult onder drie barcodetreffers | ver daaronder |

De drie barcoderangen veranderen niet. Het huismerk gaat van 0,70 naar 0,80 en de zoekopdracht
van 0,85 naar 0,50.

**Wat je moet doen**: alleen als je op dit veld rangschikt of sorteert. Dan verandert de
volgorde van je benaderingen, en wel in de richting die de meting aangeeft: de zwakste staat
nu onderaan in plaats van bovenaan. Gebruik je het veld niet, of filter je op `match_level`,
dan verandert er niets.

**Niet als kans lezen, en niet als drempel gebruiken.** De getallen zijn rangen. 0,50 bij de
zoekopdracht betekent "onder elke andere benadering", niet "de helft klopt". Dat stond er al,
en de beschrijving in de spec zei tot vandaag toch "0.85 name match" terwijl die tier 0,60
droeg; die tekst is rechtgezet.

Geen veld verdwijnt en geen rij verdwijnt uit het antwoord.

## 2026-11-17 · Actie nodig

**`approx` staat nu ook op de zoekrijen van `GET /api/v1/match/product/{product_id}`.**
Onder drie barcodetreffers vult een zoekopdracht op naam de ketens die nog open staan.
Die rijen hebben net zo goed geen barcode onder zich als een treffer op naam, op merk en
naam of op het huismerk van een andere keten, maar ze stonden op `approx: false`, terwijl de
spec en `/api` zeiden dat je op dat veld kon filteren om alleen barcodetreffers over te
houden. Dat was onwaar. Ze staan nu op `true`.

**Wat je moet doen**: alleen als je op `approx` filtert of ertegen aan sorteert. Filterde
je op `approx == false` om alleen barcodetreffers te houden, dan krijg je nu inderdaad
alleen die; de zoekrijen die er eerst tussen zaten vallen weg. Wil je ze juist houden,
filter dan niet op `approx`. Welke rij uit welke koppeling komt staat per rij in
`match_level`: `exact_ean` is de barcodetreffer, en `fuzzy_text` dekt zowel de treffer op
naam of merk als de zoekopdracht. `approx == false` is daarmee precies dezelfde
verzameling als `match_level == "exact_ean"`, en dat blijft zo.

Geen veld verdwijnt en geen rij verdwijnt uit het antwoord: alleen de waarde van `approx`
op de zoekrijen verandert. Gemeten tegen de stand van vóór de wijziging over 128
producten: dezelfde rijen, 190 rijen van `false` naar `true`, geen enkel ander veld
anders. Gemeld door een afnemer die zijn vergelijking op dit veld indeelde.

## 2026-11-15 · Alleen documentatie

**De spec noemt Bio-Planet, Intermarché en Spar bij de Belgische ketens.** Die drie
leveren sinds 15 november data op `www.prijsprofeet.be/api/v1`, dus `retailer` kan nu
ook `bioplanet`, `intermarche` en `spar_be` zijn, en je kunt er in `retailer=` op
filteren. Gemeten op 15 november over hun lopende aanbiedingen: Bio-Planet draagt
een barcode op 241 van 241, Intermarché op 69 van 93 (74%) en Spar op 0 van 109 — bij
die laatste komt een match dus alleen van naam en merk. Bio-Planet levert daarnaast
schapprijzen (`GET /api/v1/shelf-prices`, Pro).

Er verandert niets aan een bestaand veld of endpoint — een keten erbij rollen we uit
zonder aankondiging, en je krijgt die rijen vanzelf als je geen `retailer=` meestuurt.
Deze regel staat er omdat de spec en de README ze nu bij naam noemen: de intro leest
"20+ Nederlandse en 10+ Belgische supermarkten" in plaats van 7 Belgische, en de
`retailer`-parameter somt per host zijn eigen ketens op.

## 2026-11-14 · Uitbreiding

**Bèta receptregels: de verpakkingsmaat als getal, en koffie die een apparaat vraagt
valt af.** Elk product op `POST /api/v1/match/ingredients` draagt nu `pack_size`: de
verpakkingsmaat als getal (`{"value": 0.8, "unit": "kg"}`), in dezelfde eenheid als
`interpreted.amount`, en `null` als de keten geen leesbare maat noemt. Zo kun je zelf
bepalen of een verpakking groter is dan je nodig hebt, zonder onze `quantity`-tekst
("1 liter", "250g", "Inhoud: 10 stuks, 350 g") uit te lezen.

Wij vellen dat oordeel bewust niet, en dat is gemeten: over 1.643 door testpartners
beoordeelde producten is een verpakking bij 55% minstens twee keer de gevraagde
hoeveelheid, en daarvan is 738 goedgekeurd tegen 75 afgekeurd — negen van de tien keer
is zo'n verpakking dus simpelweg de normale (een liter olie voor 15 ml). Van die 75
afgekeurde producten waren er 74 fout om het product, niet om de maat. Een vlaggetje
"grote verpakking" van ons zou dus bij meer dan de helft van je regels staan en meestal
onterecht; de drempel hoort bij jou.

Daarnaast levert een regel die om koffie of espresso vraagt geen capsules, cups of pads
meer (die vragen een apparaat), en geen kant-en-klare koffie met melk of suiker. Gemalen
koffie, oploskoffie en bonen blijven, en een blikje zonder suiker en zonder melk ook.
Vraagt de regel zelf om capsules of pads ("20 koffiecapsules"), dan krijg je die wel.
Gemeten over 2.698 beoordeelde producten verandert deze regel twee hoofdproducten, beide
ten goede, en geen enkel ander.

Bestaande velden en gedrag blijven gelijk.

## 2026-11-13 · Actie nodig

**Elke operatie in de spec heeft een vaste naam (`operationId`).** De namen waren
afgeleid uit functienaam, pad en methode, zoals `list_products_api_v1_products_get`, en zo
heette elke methode in een gegenereerde client. Twee routes deelden bovendien
`search_products`. Nu heeft elke operatie een eigen, korte naam die niet meer stil
verandert.

**Wat je moet doen**: alleen als je een client genereert uit `openapi.json`. Een client die
je al hebt blijft werken, want de API zelf verandert niet. Genereer je opnieuw, dan krijgen
de methodes de nieuwe namen hieronder; pas je code daarop aan. Roep je de API direct aan
(HTTP), dan verandert er niets.

| Endpoint | Oud | Nieuw |
|---|---|---|
| `GET /health` | `health_check_api_v1_health_get` | `get_health` |
| `GET /products` | `list_products_api_v1_products_get` | `list_products` |
| `GET /products/changes` | `list_product_changes_api_v1_products_changes_get` | `list_product_changes` |
| `GET /products/{product_id}` | `get_product_api_v1_products__product_id__get` | `get_product` |
| `GET /products/{product_id}/price-history` | `get_price_history_api_v1_products__product_id__price_history_get` | `get_price_history` |
| `GET /products/{product_id}/forecast` | `get_forecast_api_v1_products__product_id__forecast_get` | `get_forecast` |
| `GET /products/search/{query}` | `search_products_api_v1_products_search__query__get` | `search_products_by_path` |
| `GET /products/folder/{folder_id}` | `get_products_by_folder_api_v1_products_folder__folder_id__get` | `list_products_by_folder` |
| `GET /products/retailer/{retailer}` | `get_products_by_retailer_api_v1_products_retailer__retailer__get` | `list_products_by_retailer` |
| `GET /products/promotional/all` | `get_promotional_products_api_v1_products_promotional_all_get` | `list_promotions` |
| `GET /search` | `search_products_api_v1_search_get` | `search_products` |
| `GET /categories` | `get_categories_api_v1_categories_get` | `list_categories` |
| `GET /filter-stats` | `get_filter_stats_api_v1_filter_stats_get` | `get_filter_stats` |
| `GET /match/ean/{ean}` | `match_by_ean_api_v1_match_ean__ean__get` | `match_by_ean` |
| `GET /match/product/{product_id}` | `match_for_product_api_v1_match_product__product_id__get` | `match_by_product` |
| `GET /match/compare/{ean}` | `compare_prices_api_v1_match_compare__ean__get` | `compare_prices` |
| `GET /match/stats` | `get_ean_stats_api_v1_match_stats_get` | `get_ean_coverage` |
| `POST /match/ingredients` | `match_ingredients_api_v1_match_ingredients_post` | `match_ingredients` |
| `GET /shelf-prices` | `search_shelf_prices_api_v1_shelf_prices_get` | `search_shelf_prices` |
| `GET /shelf-prices/history` | `shelf_price_history_api_v1_shelf_prices_history_get` | `list_shelf_price_history` |
| `GET /private-label-equivalents` | `private_label_equivalents_api_v1_private_label_equivalents_get` | `list_private_label_equivalents` |
| `GET /deals/top` | `get_top_deals_endpoint_api_v1_deals_top_get` | `list_top_deals` |
| `GET /deals/brand/{brand}` | `get_brand_deals_api_v1_deals_brand__brand__get` | `list_brand_deals` |
| `GET /deals/summary` | `deals_summary_endpoint_api_v1_deals_summary_get` | `get_deals_summary` |
| `GET /deals/popular` | `popular_deals_endpoint_api_v1_deals_popular_get` | `list_popular_deals` |
| `GET /deals/by-type` | `deals_by_type_endpoint_api_v1_deals_by_type_get` | `list_deals_by_type` |
| `GET /deals/new` | `new_deals_endpoint_api_v1_deals_new_get` | `list_new_deals` |
| `POST /partner/signup` | `request_free_key_api_v1_partner_signup_post` | `request_free_key` |
| `GET /partner/usage` | `partner_usage_api_v1_partner_usage_get` | `get_partner_usage` |
| `GET /sla/summary` | `sla_public_api_v1_sla_summary_get` | `get_sla_summary` |
| `POST /reports` | `create_report_api_v1_reports_post` | `create_report` |
| `GET /reports` | `list_reports_api_v1_reports_get` | `list_reports` |
| `GET /reports/{report_id}` | `report_status_api_v1_reports__report_id__get` | `get_report` |

## 2026-11-12 · Uitbreiding

**`GET /api/v1/match/compare/{ean}`: de beste deal is te betalen.** Per keten toont de
vergelijking nu eerst een lopende actie of de schapprijs, dan pas een komende actie of een
prijs uit het archief. `best_deal`, `max_savings` en `savings_percent` tellen alleen rijen
die je vandaag kunt kopen (`active`, `shelf`); `best_deal` is `null` als die er niet zijn.
Tot vandaag kon `best_deal` een actie zijn die pas volgende week begint. Een `500` noemt de
interne fout niet meer.

**`GET /api/v1/deals/by-type` volgt de term.** Tot vandaag gaf elk `type` de 1+1-acties
(ook `type=korting`). Een term die een mechanisme noemt geeft nu alle acties van die
`promotion_type`: `1+1` en `2e halve prijs` zijn `one_plus_one`, `3 voor 5` is `multi_buy`,
`25% korting` is `percentage`. Een andere term zoekt één woord uit het label, precies zoals
de keten het schrijft (bijvoorbeeld `OP=OP`). Wat niets vindt, geeft een lege lijst. Voor
`type=1+1` verandert er niets.

**Een ongeldige key valt niet meer stil terug op de limieten zonder key.** Op een gratis
endpoint wordt een onbekende of ingetrokken `X-API-Key` nog steeds bediend zoals zonder key,
maar het antwoord draagt nu de header `X-PrijsProfeet-Notice`. Zo zie je een typfout in je
key voordat je tegen de lagere limieten aanloopt. Kan je key door een storing bij ons niet
worden opgezocht, dan geeft een endpoint dat een key vraagt een `503` met `Retry-After`,
niet meer de `403` "Invalid API key".

**MCP-connector.** `search` (en `fetch` met `schap:`) neemt geen kale EAN meer aan; het
antwoord legt uit dat je op naam zoekt en verwijst naar de API voor barcodes. Een `GET` op
de connector geeft een `405` in plaats van een stroom die nooit iets stuurt; stuur JSON-RPC
met `POST`. De gangbare MCP-SDK's gaan daar zonder meer mee om.

## 2026-11-12 · Alleen documentatie

**Elk succesantwoord heeft nu een model in de spec.** Veertien antwoorden stonden er als
ongetypeerd object in, waaronder `/products/{id}/price-history` (`PriceHistoryEntry`),
`/products/{id}/forecast` (`ForecastResponse`, of `null`), `/match/compare/{ean}`
(`PriceComparison`), `/match/stats` (`EanCoverageStats`), `/partner/usage` (`PartnerUsage`) en
de `/deals`-lijsten (`DealProduct`). De antwoorden zelf veranderen niet; een gegenereerde
client krijgt na opnieuw genereren getypeerde velden in plaats van `dict`.

**De specificatie beschrijft de foutantwoorden.** Elke operatie noemt nu wat je kunt
terugkrijgen, met één foutmodel `Error` (`detail` staat er altijd, `error` en `retry_after`
soms): `429` en `503` met `Retry-After` overal, `401` en `403` waar een key verplicht is.
`GET /api/v1/partner/usage` en `GET /api/v1/reports` staan nu als key-verplicht, wat ze
altijd al waren. `pp_uid` en `include_all_retailers` op `/search` staan niet meer in de spec:
die zijn voor de site, en zonder cookie deden ze niets. De server `www.prijsprofeet.de` zegt
welke keten en routes hij levert. De API zelf verandert niet; genereer je een client, dan
kan hij er na opnieuw genereren anders uitzien.

## 2026-11-06 · Uitbreiding

**Een gratis key vraag je aan via het formulier op [/api](https://www.prijsprofeet.nl/api#gratis-key).**
`POST /api/v1/partner/signup` vraagt nu een `turnstile_token`: de controle tegen spam van
Cloudflare, die het formulier zelf invult. Een aanvraag uit een script krijgt een 400.
Voor keys die er al zijn, en voor elk ander endpoint, verandert niets.

## 2026-11-05 · Alleen documentatie

**De melding na de nachtrun is uit de bèta.** De webhook van elke ochtend rond 07:05 is
nu onderdeel van de gewone API. Payload, handtekening en herhaalpogingen zijn
ongewijzigd. Aan- en uitzetten doe je in je
[API-account](https://www.prijsprofeet.nl/api-account/), bij je key; een URL en geheim die
je al had blijven staan, je hoeft niets te doen. Een breaking change kondigen we voortaan
aan volgens art. 10. Zie [de README](README.md#melding-na-de-nachtrun).

## 2026-11-05 · Uitbreiding

**Bèta: receptregels naar schapproducten, `POST /api/v1/match/ingredients`.** Stuur tot 50
regels van een recept of boodschappenlijst (`"500 g spaghetti"`, of een object met `name`,
`value` en `unitCode`) en krijg per regel per keten het passende product met de gewone
schapprijs, plus twee alternatieven. Per keten staat een totaal naast het aantal gevonden
regels. Antwoorden blijven geldig tot `valid_until`, na de nachtrun. Voor Pro en Business,
alleen op `www.prijsprofeet.nl`, 10.000 verschillende regels per key per dag. Aanmelden in je
[API-account](https://www.prijsprofeet.nl/api-account/), onder *Bèta*; zie
[de README](README.md#receptregels-naar-schapproducten). De regels worden nergens bewaard of
gelogd.

## 2026-11-04 · Uitbreiding

**Duitse aanbiedingen: Aldi Süd op `www.prijsprofeet.de/api/v1`.** Dezelfde key en
hetzelfde schema als op `.nl` en `.be`. Duitsland levert per keten: noem precies één keten
in `retailer=aldi_sued` op `GET /api/v1/search`, `/products` of `/products/changes`, of
gebruik `GET /api/v1/products/retailer/aldi_sued`. Andere routes en vragen zonder die keten
geven een 403. `image_url` is alleen gevuld als de foto op de site van de keten zelf staat.
De specificaties hebben `https://www.prijsprofeet.de` als extra server, en de
ketenlijst bij `retailer` noemt per host welke sleutels gelden. Voor `.nl` en `.be`
verandert er niets.

## 2026-10-29 · Actie nodig

**Verwijderd: vijf altijd-lege velden uit `/search`.** Zoals aangekondigd op 28 september
zijn `title`, `promotion`, `promotional_labels`, `match_type` en `match_confidence`
verwijderd uit `GET /api/v1/search` en de OpenAPI-specificaties. Ze droegen altijd `null`;
de sleutels worden nu weggelaten. Gebruik `promotional_keywords` voor de actietekst en
`promotion_type` voor het mechanisme.

## 2026-10-26 · Alleen documentatie

**Datafouten melden is uit de bèta.** `POST /api/v1/reports`, `GET /api/v1/reports`,
`GET /api/v1/reports/{id}` en het formulier `/melden/` zijn onderdeel van de gewone API.
De velden, waarden en limieten zijn ongewijzigd; de beschrijving in de spec zegt niet meer
"Beta". Een breaking change aan deze routes kondigen we voortaan aan volgens art. 10.

## 2026-10-26 · Uitbreiding

**Nieuwe categorie: `maaltijden` (verse maaltijden).** `unified_category` op een rij kan
nu ook `maaltijden` zijn: verse en kant-en-klare maaltijden, bowls en maaltijdsalades.
Waar een keten een eigen maaltijdcategorie heeft, volgen we die; babyvoeding,
maaltijdmixen en diepvriesmaaltijden houden hun categorie. `category=maaltijden` op
`GET /api/v1/search` geeft alleen deze rijen, en `/api/v1/categories` telt ze mee.
Broodbeleg-salades (eiersalade, Johma, tonijnsalade) staan nu bij `kaas` in plaats van
verspreid over `groente-fruit` en `snoep-koek-chips`, en kooksauzen zoals Chicken Tonight
bij `soepen-conserven-sauzen`. Op 26 oktober zijn ongeveer 530 van de ruim 20.000
producten opnieuw ingedeeld; filter je zelf op `unified_category`, dan kunnen rijen van
categorie wisselen.

## 2026-10-23 · Uitbreiding

**`/shelf-prices` neemt een lijst EAN's, `price_changed_since` en `max_age_days`.**
`ean` op `GET /api/v1/shelf-prices` neemt nu één EAN of er tot 100, gescheiden door
komma's: je ververst je eigen producten met een paar aanroepen in plaats van één per
product. `price_changed_since` (ISO 8601) geeft alleen rijen waarvan de prijs sindsdien
veranderde, dus met `ean` haal je alleen op wat er in jouw lijst bewoog;
`price_changed_at` beweegt alleen bij een echte prijswijziging. `max_age_days` (1 tot 60,
standaard 60) laat rijen weg die we langer niet zagen, want een keten die SKU-id's
vernieuwt laat de oude rij achter tot hij verloopt. Een ongeldige EAN in de lijst geeft een
422 met die EAN. Een enkele `ean` werkt zoals voorheen; in de spec vervalt alleen de
lengtebeperking op `ean`. Het blijft opvragen wat je product nodig heeft: alle EAN's
langslopen is nog steeds het aflopen van de catalogus (art. 6 van de voorwaarden).

## 2026-10-20 (2) · Uitbreiding

**Een keten erbij op `www.prijsprofeet.nl`: Amazing Oriental** (`amazing_oriental`), de
Aziatische supermarkt. Elke actie draagt een merk en een productlink, maar geen EAN, dus
een vergelijking komt alleen via merk en naam (`approx`). Geen schapprijzen. De acties
staan in `/products`, `/search` en `/deals`; `retailer=amazing_oriental` werkt vanaf de
eerste nachtrun. Het is de twintigste Nederlandse keten. Geen veld en geen gedrag van een
route veranderd.

## 2026-10-20 · Uitbreiding

**`/search` zegt of de resultaten een benadering zijn.** Het nieuwe veld `approximate` op
`GET /api/v1/search` is `true` als geen resultaat alle woorden van `q` bevat. De
resultaten komen dan uit de fuzzy fase, gerangschikt op relevantie, en elk resultaat hoeft
maar een deel van de woorden te dragen. Sorteer je zulke resultaten zelf op prijs, dan
komen de losste treffers bovenaan. Bevat elk resultaat de hele zoekopdracht, dan is het
`false`. Er verandert verder niets.

## 2026-10-19 (2) · Uitbreiding

**Drie nieuwe categorieën: `bier`, `wijn` en `sterke-drank`.** `unified_category` op een
rij kan nu ook `bier`, `wijn` of `sterke-drank` zijn. Aperitieven, premixen en
alcoholvrije gin rekenen we tot sterke drank, seltzers en cider tot bier, port en sherry
tot wijn. `category=bier-wijn-sterke-drank` op `/api/v1/search` blijft alle drank geven,
de drie soorten inbegrepen, en in `/api/v1/categories` telt die categorie ze mee. Met
`category=wijn` krijg je alleen wijn. Wat we niet kunnen indelen, zoals een wijn met alleen
een domeinnaam, houdt `bier-wijn-sterke-drank`. Vergelijk je zelf `unified_category` op
een rij met `bier-wijn-sterke-drank`, neem dan ook de drie soorten mee.

## 2026-10-19 · Uitbreiding

**`/search` leest `huismerk` en `bio` als filter.** Staat `huismerk` of `huismerken` in
`q`, dan zetten `GET /api/v1/search` en `GET /api/v1/filter-stats` `private_label=true`
aan; `bio`, `biologisch` en `biologische` zetten de dieettag `bio` aan. Het woord valt uit
de zoekopdracht en de rest wordt gezocht met het filter erbij: `huismerk melk` zoekt melk
onder de huismerken, `huismerk` alleen geeft alle huismerkacties. Tot nu toe zochten deze
woorden in de productnaam (`huismerk` vond niets). Het nieuwe veld `keyword_filters` zegt
welke woorden een filter werden (`words`) en wat er overbleef (`query`, `*` als er niets
over was). Een `private_label` die je zelf meestuurt wint. Zonder zo'n woord verandert er
niets.

## 2026-10-17 · Uitbreiding

**De API-pagina, de gids, je key en je API-account zijn er ook in het Engels.**
[www.prijsprofeet.nl/en/api](https://www.prijsprofeet.nl/en/api) en
[/en/supermarket-api/](https://www.prijsprofeet.nl/en/supermarket-api/) bestaan op beide
winkels, net als de Nederlandse pagina's. Vraag je daar een gratis key aan, dan krijg je
de mail, de pagina met je key en je [API-account](https://www.prijsprofeet.nl/api-account/)
in het Engels; in het account wissel je de taal. Daarvoor heeft
`POST /api/v1/partner/signup` een optioneel veld `lang` (`nl` of `en`, standaard `nl`).
Zonder dat veld verandert er niets. De API-voorwaarden blijven Nederlands, en alleen die
versie is geldend.

## 2026-10-13 · Alleen documentatie

**Releases komen voortaan één keer per week.** Tot nu toe kreeg elke wijziging een eigen
GitHub Release, soms vier op één dag, en de meeste vroegen niets van je. Vanaf nu staat
elke wijziging hier nog steeds op de dag zelf, maar volgt de release op maandag, met alles
van die week. Een wijziging waarvoor je iets aan je integratie moet doen (**Actie nodig**)
krijgt meteen een eigen release. Elke nieuwe sectie draagt vanaf vandaag een label in de
kop: **Actie nodig**, **Uitbreiding** of **Alleen documentatie**. De API zelf verandert niet.

## 2026-10-12 (4)

**De status van een melding opvragen (bèta).** Met het `id` dat `POST /api/v1/reports`
teruggeeft vraag je met `GET /api/v1/reports/{id}` later op waar de melding staat:
`open`, `confirmed` (het klopt niet, de reparatie volgt), `resolved` (onze data klopt nu)
of `rejected` (geen fout gevonden), met `reported_at` en `resolved_at`. Zo kun je je
gebruiker laten weten dat de fout die hij meldde is opgelost. Gratis en zonder key; het
id is niet te raden. Vraag het op bij de winkel waar je meldde: een Nederlandse melding
staat niet op `www.prijsprofeet.be`. Met een key geeft `GET /api/v1/reports` al je eigen
meldingen, nieuwste eerst. Geen veld en geen gedrag van een bestaande route veranderd.

## 2026-10-12 (3)

**Drie ketens erbij op `www.prijsprofeet.nl`: Boni, Coop en Dagwinkel** (`boni`, `coop`,
`dagwinkel`). Alle drie komen uit hun weekfolder: geen merk, geen EAN en geen productlink,
dus ze staan nooit op een vergelijking, net als Vomar en Nettorama. Hun acties staan in
`/products`, `/search` en `/deals`; `retailer=boni` werkt vanaf nu. Geen veld en geen
gedrag van een route veranderd.

## 2026-10-12 (2)

**`POST /api/v1/reports` is bèta, en er is een meldformulier.** De velden en hun waarden
kunnen na echt gebruik nog veranderen; elke wijziging staat hier. Geen eigen server, of
een app? Laat je knop "Klopt er iets niet?" dan ons formulier openen:
`https://www.prijsprofeet.nl/melden/?product_id=<id>&bron=<je partner-id>`
(`www.prijsprofeet.be` voor Belgische data). Je gebruiker kiest daar wat er niet klopt,
zonder key op het toestel en zonder account. `bron` gebruiken we alleen voor statistiek.
Geen veld en geen gedrag van een route veranderd.

## 2026-10-12

**Nieuw: een datafout melden met `POST /api/v1/reports`.** Ziet een gebruiker van je app
een prijs, verpakkingsmaat, naam of vergelijking die niet klopt, of loopt een actie niet
meer, dan stuur je dat rechtstreeks naar ons: wij kunnen het repareren. Gratis en zonder
key. Je noemt één rij (een `product_id`, of een schaprij als `retailer` + `shelf_id`;
met `compared_retailer` de rij van een andere keten op de vergelijking) en kiest in
`field` wat er mis is. Er is bewust geen vrij tekstveld, dus een melding bevat geen
persoonsgegevens. We toetsen elke melding meteen tegen onze actuele data en tegen
hetzelfde product bij de andere ketens; is onze data al bijgewerkt, dan is `status`
`resolved`. Zonder key 10 meldingen per uur en 30 per dag per IP-adres, met een key de
limiet van je plan. Houd je key op je server. Geen veld en geen gedrag van een bestaande
route veranderd.

## 2026-10-10 (4)

**De bèta *Melding na de nachtrun* staat open voor alle plannen.** Op Pro of Business
accepteer je met het vinkje bij de aanmelding het bèta-artikel (art. 10) van versie 1.14
van de voorwaarden nu al. Voor betaalde plannen gaat die versie anders pas op
13 november 2026 in. De rest van versie 1.14 blijft die datum houden. Geen veld en geen
gedrag van een route veranderd.

## 2026-10-10 (3)

**Goedkoper huismerk bij `/match/product`, op verzoek.** Met `include_substitutes=true`
draagt het antwoord een nieuw veld `substitutes`: huismerken met dezelfde naam en
verpakking (hooguit 10% verschil) die minder kosten dan de lopende actie van het A-merk.
Hooguit één per keten, de keten van het product zelf inbegrepen, en hooguit drie,
goedkoopste eerst. Het is een **ander product**, dus deze rijen staan nooit in `matches`.
Zonder de parameter is `substitutes` `null`. Leeg bij een product dat geen A-merk in de
actie is, bij bier, wijn en sterke drank, en als er geen goedkoper huismerk is. Gemeten
op handgelabelde paren: 38 van 38 beoordeeld als nuttig alternatief. Geen veld weg en
geen gedrag van een bestaande route veranderd.

## 2026-10-10 (2)

**De API-documentatie is er ook in het Engels.** Dezelfde specificatie met Engelse
beschrijvingen staat in [`openapi.en.json`](openapi.en.json) en als Swagger-UI op
[prijsprofeet.nl/docs/en](https://www.prijsprofeet.nl/docs/en); de README heeft een
Engelse versie in [`README.en.md`](README.en.md). Paden, velden en schema zijn
identiek aan `openapi.json`. De API-voorwaarden blijven Nederlands en die tekst
geldt. Geen veld en geen gedrag van een route veranderd.

## 2026-10-10

**`/shelf-prices/history` (Business): ook een maatwissel bij gelijke prijs is een rij.**
Vanaf de nacht van 10 op 11 oktober schrijven we een rij als een product dezelfde
gewone prijs houdt maar een andere verpakkingsmaat krijgt. Op zo'n rij is `price`
gelijk aan `previous_price` en staat de nieuwe maat in `quantity`. Een andere spelling
van dezelfde maat ("300 ml" en "0,3 l") geeft geen rij. Geen veld weg, geen bestaande
rij veranderd.

## 2026-10-09 (2)

**Vijf nieuwe ketens op `www.prijsprofeet.nl`: SPAR, Nettorama, Gewoon Coop, MCD en
Boon's Markt.** Sinds 8 oktober, met `retailer: "spar"`, `"nettorama"`,
`"gewoon_coop"`, `"mcd"` en `"boons_markt"`. Hun aanbiedingen komen uit de folder van de
keten: per actie een naam, prijs en geldigheid, maar **geen EAN, geen merk en geen
productlink**. Ze staan dus in `/products` en `/search`, maar niet in de koppeling over
ketens heen (`/match/*`). SPAR levert daarnaast schapprijzen mét EAN via
`/api/v1/shelf-prices` (Pro); die vullen zich over een paar nachten, nu 68% met EAN. De
parameter `retailer` noemt de vijf in `openapi.json`. Geen veld en geen gedrag van een
route veranderd.

## 2026-10-09

**`private_label` herkent de gedeelde Superunie-merken.** Derlon, Bonbébé,
Vismarine, Daily Chef, First Choice, Sum & Sam en Go Vega! zijn huismerken van
inkooporganisatie Superunie en tellen nu als `private_label: true` bij de
aangesloten ketens die we voeren: PLUS, Dirk, DekaMarkt, Hoogvliet, Vomar en
Poiesz. Bij een andere keten blijven ze `false`. Lopende acties krijgen de vlag
bij de eerstvolgende scrape van hun keten. Voor Business groeit
`/private-label-equivalents` daardoor met ruim 1.500 paren (NL: van ~2.780 naar
3.045 huismerkgroepen). Geen veld en geen gedrag van een route veranderd.

## 2026-10-07 (3)

**Nieuwe keten: Poiesz.** De noordelijke keten (Friesland, Groningen, Drenthe)
staat sinds vandaag op `www.prijsprofeet.nl`, met `retailer: "poiesz"`. Zijn
aanbiedingen en schapprijzen dragen een EAN (95% van de catalogus), dus
`/match/*` koppelt Poiesz exact op barcode. De beschrijving van de
`retailer`-parameter noemt Poiesz; verder geen veld en geen gedrag veranderd.

## 2026-10-07 (2)

**`/shelf-prices`: Hoogvliet's schapprijzen dragen een EAN.** Sinds Hoogvliets
webshopwissel van 6 oktober heeft ~75% van zijn schaprijen een `ean`. De
beschrijving noemt daarom alleen nog Aldi als keten zonder barcode. Ekoplaza's
schaprijen blijven `ean: null`: die barcode halen we bewust niet op. Geen veld
en geen gedrag veranderd.

## 2026-10-07

**Hoogvliet levert EAN's.** Sinds Hoogvliet op 6 oktober 2026 van webshop
wisselde, dragen ~95% van zijn aanbiedingen en ~75% van zijn schapprijzen een
EAN, dus `/match/*` koppelt Hoogvliet nu exact op barcode in plaats van op
naam. De beschrijving van `GET /api/v1/match/product/{product_id}` noemt
daarom alleen nog Aldi's schapprijzen als bron zonder barcode. Geen veld en
geen gedrag van de route veranderd.

## 2026-10-06 (3)

**Nieuw voor Business: de schapprijsreeks en de huismerk-equivalenten.**

- `GET /api/v1/shelf-prices/history` geeft elke beweging van de reguliere
  prijs per product, sinds we een keten volgen (de eerste sinds september
  2026). De eerste rij van een product heeft `previous_price: null`: dan
  begonnen we te kijken. Blader de hele reeks door om de maanden van vóór je
  eigen integratie op te halen, en vraag daarna met `since` alleen wat er
  bijkwam. De volgorde is totaal: oudste eerst, dan `retailer` en `shelf_id`.
- `GET /api/v1/private-label-equivalents` geeft per paar twee huismerkproducten
  van twee ketens die volgens onze gemeten regel hetzelfde product zijn:
  dezelfde naam zonder merk, ketenprefix en maat, een verpakking die minder dan
  10% verschilt, en geen van de vooraf vastgelegde verschillen (bio, 0%/light,
  laags, kaasrijping). Gemeten precisie: 77 van 78 voor Nederland, 27 van 27
  voor België.

Beide alleen met een Business-key; Pro, proef en gratis krijgen een `403`.

**Prijs.** Vanaf 1 december 2026 is Business €299 per maand, op jaarcontract.
Wie vóór die datum tekent, betaalt €249 per maand tot het einde van het eerste
contractjaar.
Aan Gratis en Pro verandert niets. De
[API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden) zijn daarvoor
bijgewerkt naar versie 1.12.

Puur toegevoegd: geen veld en geen bestaand gedrag gewijzigd.

## 2026-10-06 (2)

**`/deals/popular`, `/deals/by-type` en `/deals/new` nemen nu ook `?retailer=`.**
Dezelfde parameter als `/deals/top`: herhaal hem voor meerdere ketens
(`?retailer=jumbo&retailer=plus`). Een onbekende keten geeft een `400` met de
geldige waarden, geen lege lijst. Zonder de parameter verandert er niets.

Daarnaast noemt de beschrijving van de API het aantal Nederlandse ketens nu
"10+" in plaats van "10".

Puur toegevoegd: geen veld en geen bestaand gedrag gewijzigd.

## 2026-10-06

**`/match/product` vindt nu ook ketens zonder barcode-treffer, gemarkeerd met `approx: true`.**
`/match/product/{id}` draait nu dezelfde koppelingen als de Vergelijk-kaart op
onze productpagina's. Naast de exacte EAN-treffers komen er rijen bij uit drie
koppelingen:

- naam en verpakking bij ketens die geen barcode publiceren (de schapprijzen
  van Aldi, Hoogvliet en Vomar);
- het huismerk van een andere keten onder dezelfde naam en verpakking;
- merk, naam en verpakking voor een product zonder barcode.

Zo'n rij heeft `approx: true` en `match_level: "fuzzy_text"`; een huismerk
heeft daarnaast `private_label_equivalent: true`. Gemeten precisie per gekozen
rij: 89% (naam), 92% (merk en naam), 99% (huismerk). Op 500 lopende
Nederlandse acties krijgt 7,8% van de antwoorden een rij bij. Een schaprij
waarvoor `/products/{id}` geen antwoord heeft, krijgt `product_id: null`, zoals
op elke andere schaprij.

De zoekkoppeling op naam werkt precies als voorheen, dus elke rij die je eerder
kreeg blijft. Daardoor kan één keten nu twee rijen hebben: een benadering en
een zoektreffer. Wil je alleen barcode-treffers, filter dan op `approx` is
`false` en `match_level` is `exact_ean`. `/match/ean` verandert niet en geeft
alleen exacte barcode-treffers.

**Uitbreiding, geen nieuwe beperking.** Er verdwijnt geen rij en geen veld, en
er verandert geen veldbetekenis.

## 2026-10-05 (2)

**Nieuw: `/products/changes`, alleen wat er sinds je vorige sync veranderde.**
In plaats van elke nacht heel `/api/v1/products` door te bladeren, sync je één
keer en volg je daarna `GET /api/v1/products/changes?cursor=…`. Elke wijziging
is een `upsert` (nieuw of gewijzigd, met de actuele rij in `product`) of een
`delete` (de actie staat er niet meer; `product` is `null`).

1. Vraag zonder `cursor` en bewaar de `cursor` uit het antwoord.
2. Sync één keer volledig via `/api/v1/products`.
3. Vraag daarna met je bewaarde `cursor`, verwerk de wijzigingen in volgorde,
   bewaar de nieuwe `cursor` en vraag direct door zolang `has_more` `true` is.

Een wijziging staat er binnen ongeveer tien minuten in (`as_of` zegt wanneer we
het laatst keken) en blijft 30 dagen bewaard: een oudere cursor krijgt een `410`,
dan sync je opnieuw volledig. Een storing is een `503`, nooit een lege lijst.
Gratis, zonder key, en per winkel: `www.prijsprofeet.be` geeft de Belgische
wijzigingen, zoals elk ander endpoint.

**Uitbreiding, geen nieuwe beperking.** Er komt een endpoint bij; aan
`/products` verandert niets.

## 2026-10-05

**Zonder key: maximaal 500 zoekopdrachten op een losse barcode per dag per IP.**
`GET /api/v1/search` houdt zijn limiet van 120 per minuut, en telt daarnaast
maximaal 500 zoekopdrachten per dag per IP-adres waarvan `q` alleen een barcode
is (8 tot 14 cijfers). Zoeken op een woord en `q=*` tellen niet mee. Over de
afgelopen twee weken zat geen enkele gebruiker zonder key boven de 360 per dag.
De `429` zegt in `detail` waarom. Met een
[gratis key](https://www.prijsprofeet.nl/api#gratis-key) geldt deze daglimiet
niet; dan telt alleen de limiet per minuut van je plan.

## 2026-10-04

**`/match/ean` en `/match/product` hebben nu een beschreven rij, met `valid_until_estimated`.**
De spec beschreef het antwoord als een open object, dus `match_level`, `confidence`,
`approx` en `private_label_equivalent` stonden nergens uitgelegd (gevraagd door een
partner). Elke match-rij is nu het schema `MatchRow`, met een beschrijving per veld.
Bouw op `match_level` (`exact_ean` of `fuzzy_text`) om een barcode-treffer van een
benadering te onderscheiden; `confidence` is een vaste waarde per bron en geen score
per rij. `approx` en `private_label_equivalent` zijn op de API vandaag altijd `false`.

Nieuw op elke match-rij: `valid_until_estimated`, met dezelfde betekenis als op
`/products` en `/search`: `true` is een einddatum die wij schatten, `null` op schap- en
historierijen, die geen actievenster hebben.

`source_product` van `/match/product` draagt nu altijd het veld `error`: `null`, of
`"not_found"` zoals voorheen.

**Uitbreiding, geen nieuwe beperking.** Er komen velden bij; er verdwijnt geen veld en
er verandert geen waarde.

## 2026-10-03

**Je API-account: verbruik, keys en een Pro-proef op één plek.** Op
[www.prijsprofeet.nl/api-account/](https://www.prijsprofeet.nl/api-account/) log je in
met het e-mailadres van je key (niet met de key zelf). Je ziet er je verbruik van de
laatste 30 dagen, maakt een nieuwe key (de oude werkt dan nog 24 uur door), trekt een
key in, en vraagt vanaf een gratis key een Pro-proef aan. De beschrijving bovenaan
`/docs` en in deze spec verwijst er nu naar.

**Geen wijziging aan de API zelf.** Alleen de beschrijving in de spec veranderde; er
verandert geen endpoint, veld of waarde.

## 2026-10-02

**`/partner/usage` geeft nu je verbruik per dag over 30 dagen.** Het veld
`daily_usage` telt je aanroepen per Nederlandse kalenderdag, oudste eerst, per
endpointgroep (`search`, `products`, `deals`, `match`, `shelf_prices`,
`price_history`, `forecast`, `overig`) en per statusklasse. Twee klassen zijn apart:
`429` (je loopt tegen je limiet aan) en `403_plan` (je vraagt betaalde data zonder
betaald plan). Kunnen we de historie even niet lezen, dan is het veld `null`, nooit
een lege lijst.

`plan` noemt voortaan het plan dat geldt: een verlopen trial leest `free`, en
`/partner/usage` werkt na het verlopen gewoon door.

**Uitbreiding, geen nieuwe beperking.** Er komt een veld bij; er verdwijnt geen veld.

## 2026-10-01 (7)

**`/shelf-prices` geeft nu ook `image_url`.** Een productfoto bij de schapprijs, waar
de keten er een meelevert: PLUS, Ekoplaza, Colruyt en Delhaize. Bij de andere ketens
is het veld `null`. Hetzelfde veld als op `/products` en `/search`.

**Uitbreiding, geen nieuwe beperking.** Er komt een veld bij; er verdwijnt geen veld
en er verandert geen waarde.

## 2026-10-01 (6)

**`/shelf-prices` noemt nu de eenheid van `unit_price`.** Elke rij draagt een veld
`unit`: `kg`, `L` of `stuk`, dezelfde woorden als op `/products` en `/search`. Tot nu
toe gaf `/shelf-prices` wel de prijs per eenheid maar niet welke eenheid, zodat je die
zelf uit `quantity` moest afleiden, in de spelling van elke keten. `unit` is `null`
waar `unit_price` dat ook is.

**Uitbreiding, geen nieuwe beperking.** Er komt een veld bij; er verdwijnt geen veld
en er verandert geen waarde.

## 2026-10-01 (5)

**De `retailer`-parameters zeggen nu welke sleutels ze per host aannemen.** De spec
beschreef `retailer` per endpoint anders: `/search` noemde vier Nederlandse ketens,
`/products/retailer/{retailer}` drie, `/shelf-prices` de tien Nederlandse, en de rest
niets. Een Belgische sleutel stond nergens, terwijl die per host verschilt.

Het is de **sleutel uit het `retailer`-veld van elk antwoord**, niet de URL-slug van de
site:

- `www.prijsprofeet.nl`: `albert_heijn`, `jumbo`, `aldi`, `lidl`, `ekoplaza`, `plus`,
  `dekamarkt`, `hoogvliet`, `vomar`, `dirk`
- `www.prijsprofeet.be`: `delhaize`, `albert_heijn_be`, `colruyt`, `carrefour`,
  `aldi_be`, `lidl_be`, `jumbo_be`

Dus `albert_heijn_be` op `.be`, ook al staat de pagina daar op
`/aanbiedingen/albert-heijn/`. Alle acht `retailer`-parameters dragen nu dezelfde
tekst, en die volgt de lijst met actieve ketens. Een sleutel die de host niet voert,
staat op `/products` en `/search` in `retailer_filter.ignored`.

**Alleen documentatie.** Er verandert geen endpoint, veld of antwoord.

## 2026-10-01 (4)

**`current_only=true` op `/match/*` houdt nu ook de schapprijs.** De parameter
belooft "alleen wat je vandaag kunt kopen", maar hield alleen lopende acties over
(`promotion_status: "active"`). De rijen met `"shelf"`, de actuele reguliere prijs
bij een keten, vielen weg, terwijl je die vandaag gewoon betaalt. Een keten zonder
lopende actie zag er daardoor uit als afwezig, ook als hij met zijn schapprijs de
goedkoopste was. Gemeten op 1 oktober over 300 lopende acties met een match:
`current_only=true` gaf er 102 een leeg antwoord, met de schapprijs erbij nog 3.

`is_current_deal` blijft wat het was: `true` alleen op een lopende actie, want een
schapprijs is geen deal. Wil je alleen acties, filter dan op dat veld.

**Volgde je het advies van 8 september?** Daar stond dat `current_only=true` alleen
rijen met een productpagina oplevert. Dat klopt niet meer: een `shelf`-rij kan
`product_id: null` dragen. Wil je alleen rijen met een `product_id`, filter dan op
`is_current_deal` of op `product_id` zelf. Het voorbeeld in
[`examples/matching.py`](examples/matching.py) rekent "vandaag te koop" nu als
`active` of `shelf`.

**Uitbreiding, geen nieuwe beperking.** Je krijgt meer rijen terug; er verdwijnt
geen veld en er verandert geen waarde.

## 2026-10-01 (3)

**De spec noemt nu beide winkels.** De beschrijving bovenaan `openapi.json` sprak
alleen van "10 Nederlandse supermarkten", terwijl dezelfde spec ook geldt voor
`www.prijsprofeet.be/api/v1`. Hij noemt nu 10 Nederlandse en 7 Belgische ketens, en
zegt dat de host het land bepaalt: dezelfde paden, hetzelfde schema, en één key
werkt op beide. Dat stond al in de README en onder `servers`, maar niet in de
beschrijving die `/docs` en een gegenereerde client als eerste tonen.

**Alleen documentatie.** Er verandert geen endpoint, veld of antwoord.

## 2026-10-01 (2)

**`unit` is nu bij elke keten `kg`, `L` of `stuk`.** Aldi schreef zijn eigen
spelling: `l` op 14 van 414 rijen in Nederland, en in België `per kg`, `per l` en
`per st.` op 225 van 273 rijen. Die rijen dragen nu dezelfde woorden als de andere
ketens; `unit_price` verandert er niet door.

Op 15 Belgische rijen gaf Aldi een eenheidsprijs die niet te vergelijken is:
`per wasbeurt`, of `bijv. 20 g: per kg` bij één prijs voor meerdere maten (een
kruidenmix van 20, 40 of 45 g). Daar staan `unit` en `unit_price` nu op `null`, of
op een prijs per liter als de verpakking een inhoud noemt. Om dezelfde reden krijgt
een `quantity` met een keuze uit maten (`200 g/250 g`) geen eenheidsprijs meer. In
de spec beschrijft `unit` nu deze woordenschat; er stond `kg, l, stuk`, met een
kleine l die de API nooit teruggaf.

**Correctie, geen nieuwe beperking.** De waarden komen nu overeen met wat de
documentatie al beloofde. Schakel je op `unit == "L"`, dan telt Aldi voortaan mee.
De Aldi-rijen worden bijgewerkt bij de nachtelijke run van 2 oktober.

## 2026-10-01

**API-voorwaarden versie 1.11: bronvermelding naar prijsprofeet.be mag voor de
Belgische data.** Artikel 6 vroeg op Gratis en tijdens een proef altijd een link
naar `prijsprofeet.nl`, ook als je app alleen de Belgische ketens toont. Wie de
data van `www.prijsprofeet.be/api/v1` gebruikt, linkt nu naar `prijsprofeet.be`
([API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden), artikel 6).
Een kant-en-klaar fragment met kopieerknop staat op
[prijsprofeet.nl/api](https://www.prijsprofeet.nl/api#bronvermelding) en
[prijsprofeet.be/api](https://www.prijsprofeet.be/api#bronvermelding):

```html
Aanbiedingen via <a href="https://www.prijsprofeet.nl">PrijsProfeet</a>
```

Toont jouw product de bronvermelding en staat het online, dan zetten we het
graag op [Gebouwd met PrijsProfeet](https://www.prijsprofeet.nl/gebouwd-met-prijsprofeet/),
met een gewone link naar je site.

**Gunstiger voor jou, geen nieuwe beperking.** Een bestaande link naar
`prijsprofeet.nl` blijft voldoen.

## 2026-09-30 (2)

**API-voorwaarden versie 1.10: releases en onderhoud tellen mee voor de
Business-SLA.** Artikel 10 sloot "onderhoud en releases" uit van de 99,5%. Dat
doet het niet meer: gaat de API tijdens een update onderuit, dan telt dat als
storing, net als elke andere. Gemeten over 142 releases in de tweede helft van
september gaf de API daarbij geen enkele 5xx en zag de externe probe 2
mislukte metingen op 528, allebei van één los certificaatincident: de
uitzondering scheelde ons een honderdste procent en gaf jou een voorbehoud.
De maandcijfers op `GET /api/v1/sla/summary` vanaf september zijn zonder
uitzondering berekend; de velden `maintenance_minutes`, `release_windows` en
`samples.excluded` staan alleen nog op juli en augustus, die onder de oude
regel zijn vastgelegd ([API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden),
artikel 10).

**Gunstiger voor jou, geen nieuwe beperking.**

## 2026-09-30

**API-voorwaarden versie 1.9: de lopende acties synchroniseren staat er nu
uitdrukkelijk in.** Artikel 6 zei dat "alle producten op rij" ophalen de dataset
nabouwen is, en dat las ook als een verbod op wat de meeste integraties terecht
doen: de lopende aanbiedingen regelmatig in hun geheel ophalen via
`/api/v1/products` of `/api/v1/search`. Dat mag, en staat er nu zo in. Wat niet
mag is ongewijzigd: de catalogus product voor product aflopen, zoals elk
product-id langs `/api/v1/products/{id}` of elke EAN langs de zoek- of
match-endpoints ([API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden),
artikel 6).

**Verduidelijking, geen nieuwe beperking.** Er valt niets weg dat eerder was
toegestaan.

## 2026-09-29 (2)

**Zeven nieuwe categorieën: zes uit `drogisterij`, en `huisdier` uit `huishouden`.**
`unified_category` en de `category`-parameter kennen nu `baby-kind`, `huidverzorging`,
`haarverzorging`, `deodorant`, `mondverzorging`, `gezondheid` en `huisdier`. Wat niet
in een van de zes drogisterijcategorieën past (zakdoekjes, sets, onbenoemde
verzorging) blijft onder `drogisterij`, dat nu "Drogisterij overig" heet; zonnebrand
valt onder `huidverzorging`. `huishouden` heet nu "Huishouden". `GET /api/v1/categories`
geeft de volledige lijst en een nieuwe groep, `verzorging`.

**Let op als je filtert op `category=drogisterij` of `category=huishouden`:** die
geven nu alleen wat overblijft. Bij `drogisterij` is dat gemeten op 29 september 5%
van wat het gaf in Nederland en 10% in België; bij `huishouden` staat ongeveer de
helft (dierenvoer en -verzorging) nu onder `huisdier`. Wil je het oude bereik, vraag
dan de nieuwe categorieën erbij op.

## 2026-09-29

**Business-SLA per host.** De 99,5% beschikbaarheid per kalendermaand geldt nu op elke
host die je gebruikt: `www.prijsprofeet.nl` en `www.prijsprofeet.be`. Elke host wordt
apart gemeten en apart afgerekend, nooit als gemiddelde (art. 10 van de
[API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden), versie 1.8).
`GET /api/v1/sla/summary` geeft de cijfers van de host waarop je hem aanroept en draagt
daarvoor een nieuw veld `host`. Oktober 2026 is de eerste volle maand voor `.be`.

**Toevoeging, geen wijziging.** Er komt één veld bij en er verdwijnt er geen; op
`www.prijsprofeet.nl` blijven de cijfers gelijk.

## 2026-09-28 (3)

**`/match/*`: de laatste actie staat nu ook op een `shelf`-rij.** Een keten met een
actuele schapprijs gaf tot nu toe alleen die prijs terug, en de actie die daar kort
geleden liep viel weg: `last_deal_price` en `last_deal_until` stonden alleen op een
`historical`-rij. Nu dragen ze op beide de meest recente actie van dezelfde keten en
verpakking in de afgelopen 60 dagen, naast de reguliere prijs in `price`. Gemeten op
28 september ging het om 58% van de schaprijen op onze eigen vergelijkingen. Op een
`historical`-rij verdwijnt de actie ook niet meer zodra wij daarna een gewone prijs
zagen.

**Toevoeging, geen wijziging.** Er komt geen veld bij en er verdwijnt er geen; wat
eerst `null` was, is nu vaker gevuld.

## 2026-09-28 (2)

**Nieuw: de Belgische ketens op `www.prijsprofeet.be/api/v1`.** De API antwoordt
per host, net als de site: op `www.prijsprofeet.be` krijg je de Belgische ketens,
met dezelfde endpoints, hetzelfde schema en dezelfde key als op
`www.prijsprofeet.nl`. De ketens en hun dekking staan op
[prijsprofeet.be/api](https://www.prijsprofeet.be/api#ketens).

**Op `www.prijsprofeet.nl` verandert er niets.** Daar komen alleen Nederlandse
ketens terug, ook als je een Belgische keten bij naam vraagt: die staat dan in
`retailer_filter.ignored`.

**De spec noemt nu beide hosts als server.** `openapi.json` heeft twee entries in
`servers`; de eerste blijft `https://www.prijsprofeet.nl`, dus een client die je
al gegenereerd hebt, blijft werken zoals hij werkt. Wil je Belgische data, kies
dan `https://www.prijsprofeet.be`.

De [API-voorwaarden](https://www.prijsprofeet.nl/api-voorwaarden) (versie 1.7)
gelden voor beide hosts. De beschikbaarheidsnorm van het Business-plan wordt
gemeten op `www.prijsprofeet.nl`.

## 2026-09-28

**Aangekondigd: vijf altijd-lege velden verdwijnen uit `/search`.**
`title`, `promotion`, `promotional_labels`, `match_type` en `match_confidence`
dragen op `GET /api/v1/search` nooit een waarde: gemeten op 28 september stond
geen van de vijf op één van de 16.809 rijen. Ze staan nu als `deprecated` in de
spec en **vervallen op of na 29 oktober 2026**. Lees je ze, dan kreeg je altijd
`null`; haal ze uit je model of parser voordat ze verdwijnen. De informatie die
ze suggereerden staat elders: de actietekst in `promotional_keywords`, het
mechanisme in `promotion_type`.

Nieuw op [/api](https://www.prijsprofeet.nl/api#welk-endpoint): *welk endpoint
voor welke vraag*.

## 2026-09-25

**Zonder key: maximaal 200 productdetails per dag per IP.**
`GET /api/v1/products/{id}` houdt zijn limiet van 120 per minuut, en telt
daarnaast maximaal 200 opvragingen per dag per IP-adres. Over de afgelopen twee
weken zat geen enkele gebruiker zonder key boven de 36 per dag. Met een
[gratis key](https://www.prijsprofeet.nl/api#gratis-key) geldt deze daglimiet
niet; dan telt alleen de limiet per minuut van je plan.

## 2026-09-24

**Nieuw: `retailer_filter` zegt wanneer een `retailer`-waarde niet is
toegepast.** Vroeg je om een keten die wij niet voeren, dan viel dat filter weg
en kreeg je stilzwijgend alle ketens terug — een `200` die eruitziet als
antwoord op je vraag, maar het niet is. Over de afgelopen 30 dagen gebeurde dat
bij 5,0% van alle verzoeken met `retailer=`, meestal door een tikfout in de
slug (`ah` in plaats van `albert_heijn`) of door een keten die niet in ons
aanbod zit.

Is er iets weggevallen, dan draagt het antwoord nu:

```json
{
  "retailer_filter": {
    "ignored": ["picnic"],
    "applied": ["albert_heijn", "jumbo", "..."]
  }
}
```

`ignored` bevat de waarden die niet zijn toegepast, precies zoals je ze stuurde;
`applied` de ketens waar de resultaten wél uit komen. Is alles toegepast, dan is
het veld `null` — op een normaal verzoek verandert er dus niets.

Waar: `/products`, `/products/promotional/all`, `/products/search/{query}`,
`/products/retailer/{retailer}` en `/search`. Bij
`/products/retailer/{retailer}` is `applied` een lege lijst: die route valt niet
terug op andere ketens maar geeft niets, en dat was tot nu toe niet te
onderscheiden van "deze keten heeft deze week geen acties". Op `/search` geldt
het ook voor een komma-gescheiden lijst waarvan een deel afvalt.

**Toevoeging, geen wijziging.** Er verdwijnt geen veld en geen statuscode
verandert; bestaande integraties werken ongewijzigd. In `openapi.json` komt er
precies één schema bij (`RetailerFilterNotice`) en verdwijnt er niets.

## 2026-09-23

**Hersteld: `/filter-stats` miste ketens in de ketentelling.** De telling gaf
maximaal tien ketens terug en was niet beperkt tot de ketens die op de site
staan, waardoor Lidl en Vomar eruit vielen en `total` niet optelde bij de som
per keten. De telling is nu gescoopt op de ketens die we tonen, dus alle tien
staan er weer in.

De spec verandert hierdoor niet: dit is een correctie in de data die het
endpoint teruggeeft, niet in zijn schema. `openapi.json` is dus ongewijzigd.

## 2026-09-22

**Hersteld: doorbladeren van `/shelf-prices` sloeg rijen over.** De volgorde
was alleen "meest recent gezien", en honderden rijen worden in dezelfde
milliseconde gezien. Bij gelijke waarden kon de volgorde per verzoek
verschillen, waardoor een deel van de rijen op twee pagina's verscheen en een
even groot deel op geen enkele: bij Dirk 296 van de 7.768. De volgorde is nu
meest recent gezien, dan `retailer`, dan `shelf_id`, zodat elke rij precies één
keer langskomt. **Heb je de lijst eerder volledig opgehaald, haal hem dan één
keer opnieuw op.** Doe een volledige synchronisatie buiten de nachtelijke
verversing (ongeveer 01:00-02:30). De beschrijving van het endpoint in de spec
is aangevuld met toegang, filters, volgorde, dekking en versheid, en
`retailer` noemt de geldige slugs.

**`GET /api/v1/shelf-prices` staat nu in de spec (Pro).** De reguliere
schapprijs van het assortiment, dus ook van producten die niet in de actie zijn.
Zoek op naam (`q`, minimaal 2 tekens) en/of exacte EAN (`ean`), filter op keten
(`retailer`), pagineer met `page` en `page_size` (maximaal 100). Elke rij draagt
`price_changed_at` (sinds wanneer deze prijs geldt) en `last_seen` (wanneer wij
hem het laatst zagen), allebei met de Nederlandse UTC-offset. Het endpoint
draaide al bij een paar afnemers en verandert niet; het valt nu onder dezelfde
afspraken als de andere betaalde endpoints.

Dekking: negen van de tien ketens. Lidl publiceert geen reguliere prijzen en
ontbreekt. Bij Aldi, Ekoplaza en Hoogvliet is `ean` altijd `null`: zoek daar op
naam. Dit is de huidige prijs, geen prijsverloop.

**`/products/{id}/forecast` zegt nu waarom er geen voorspelling is.** Is de
body `null`, dan staat de reden in de header `X-Forecast-Reason`:
`no_price_history` (geen historie voor dit id), `too_few_promos` (minder dan twee
acties om een ritme uit af te leiden), `retailer_not_supported` (voor deze keten
publiceren we geen voorspelling, omdat ons gemeten trackrecord daar tekortschiet),
`weak_backtest` (de eigen actiegeschiedenis van dit product laat geen voorspelbaar
ritme zien) of `error`. De body blijft `null`, dus bestaande integraties werken
ongewijzigd. Gemeld door een afnemer.

**Nieuw op `/products`, `/products/{id}`, de andere productroutes en `/search`:
`online_only`. Uitgebreid: `in_store_only` is nu ook bij Jumbo gevuld.**
`online_only` is `true` als de keten zelf zegt dat de actie alleen in zijn
webshop geldt en niet in de winkel. Een online-only prijs hoort niet in een
winkelplan. Albert Heijn geeft het per bonusgroep op, Jumbo per actie ("Alleen
online"). Jumbo's label "Alleen in de winkel" vult nu ook `in_store_only`.
Gemeld door een afnemer.

**De twee sluiten elkaar uit.** Waar `in_store_only` `true` is, is
`online_only` `false`, en omgekeerd. Zo is elke Lidl-actie nu ook expliciet
`online_only: false`. `null` betekent nog steeds "niet beoordeeld", en niet
"ook in de winkel".

**Nieuw op dezelfde routes: `max_per_customer`.** Het maximale aantal keer dat
één klant deze actie mag afnemen, als de keten dat voor déze actie opgeeft.
Vandaag doen twee ketens dat. Jumbo geeft het bij ongeveer een kwart van zijn
lopende acties op, met waarden van 2 tot 25. DekaMarkt geeft het een enkele
keer op, bijvoorbeeld "Max. 8 kratten per klant." bij bier. Gemeld door een
afnemer.

**`null` betekent niet "onbeperkt".** Het betekent dat de keten voor deze actie
geen eigen limiet opgeeft. Een aantal ketens hanteert één huisregel voor alle
acties, en die zetten we niet op elke rij. Zoals gepubliceerd op 21 september:
Jumbo maximaal 4 dezelfde aanbiedingen per klant per bezoek, tenzij anders
aangegeven. PLUS maximaal 5, tenzij anders vermeld. Hoogvliet maximaal 8. Aldi
maximaal 4 per bezoek, alleen voor non-food. Staat bij Jumbo een eigen
`max_per_customer`, dan geldt dat getal in plaats van de huisregel.

## 2026-09-21

**Hersteld: bij Lidl stond in `price` soms de Lidl Plus-ledenprijs. Nieuw:
`loyalty_price` en `loyalty_program`.** Lidl publiceert bij een Lidl
Plus-actie een aparte ledenprijs, en die lazen wij als de gewone actieprijs.
Dat gold voor ongeveer 1 op de 10 Lidl-acties (29 in de meting van 20 en 21
september), met een ledenkorting van 13 tot 52%. Wie de app niet heeft,
betaalde dus meer dan `price` aangaf. Gemeld door een afnemer.

**Wat er verandert.** `price` is nu altijd de prijs die iedereen betaalt. Bij
zo'n actie is dat de normale Lidl-prijs, dus zonder `original_price` en met
`savings_percentage` 0. De ledenprijs staat in `loyalty_price`, met
`loyalty_program: "Lidl Plus"`. Zo kies je zelf welke prijs je gebruiker
krijgt. `promotion_type` is voor deze rijen `null`, want voor wie geen lid is,
is er geen korting. Dit corrigeert ook de zin hieronder (20 september) dat een
loyaliteitseis niet in onze bron stond: bij Lidl stond hij er wel.

**`null` betekent "niet beoordeeld", niet "geen ledenprijs".** Alleen Lidl
publiceert zo'n prijs. De velden staan op `/products`, `/products/{id}`, de
andere productroutes en `/search`. De rijen worden bij de eerstvolgende
nachtelijke scrape rechtgezet. In `/price-history` van eerdere weken kan de
ledenprijs nog staan.

## 2026-09-20

**Uitgebreid: `promo_group_id` is nu ook bij Hoogvliet gevuld.** Hoogvliet was
de enige keten met een eigen actie-id die het veld leeg liet: op 19 september
droeg geen van de 414 lopende Hoogvliet-acties een groeps-id. Het is nu
Hoogvliets eigen actiecode (bijvoorbeeld `hoogvliet_202638001`), dus
`GET /api/v1/products?promo_group_id=…` geeft ook daar alle deelnemers aan één
actie.

**Nagemeten voordat we het aanzetten.** Over de lopende week: 123 groepen en 677
producten, waarbij elke groep één actie is met een eigen titel en
geldigheidsperiode ("Elixio of Santa Terra — alle flessen van 0,75 liter") en de
leden de varianten daarvan zijn. Zit een product in twee groepen (21 van 677),
dan draagt het de eerste.

**`promo_group_mixable` blijft bij Hoogvliet `null`.** Een gedeelde id bewijst
niet dat je de producten mag combineren voor de actie, en Hoogvliet zegt dat
nergens; vandaag zegt alleen Ekoplaza het wel.

**Wanneer.** Na de eerstvolgende nachtelijke scrape.

**`multi_buy_price` is nu ook gevuld bij 1+1, 2e gratis, 2e halve prijs en
3e gratis.** Zo'n actie noemt geen bedrag, maar wel een verhouding, en tegen
de reguliere prijs is dat een totaal. Dat totaal is het bedrag dat je aan de
kassa betaalt.

**Waarom het niet uit `price` te herleiden was.** `price` is de prijs van één
stuk en staat afgerond op de cent. Die afronding is niet terug te rekenen: een
1+1 op een artikel van €10,99 geeft een stuksprijs van €5,50, en tweemaal
€5,50 is €11,00 — een cent meer dan je betaalt. Gemeten op 20 september wijkt
`multi_buy_quantity × price` op **98,1%** van de lopende 1+1-acties af van het
werkelijke totaal, omdat vrijwel elke winkelprijs op een oneven cent eindigt.
Bij Ekoplaza gaat het niet om centen maar om een mediaan van €2,32, omdat de
stuksprijs daar bij een Kies & Mix niet meebeweegt. Gemeld door een afnemer.

**`price` verandert niet.** Alleen `multi_buy_price` vult zich waar hij eerst
`null` was; hij blijft `null` als wij van die keten geen reguliere prijs
krijgen. Vult zich bij de eerstvolgende nachtelijke scrape.

**Nieuw op `/search`: `extracted_at` en `currency`.** `/products` gaf die al;
op `/search` moest je ze aannemen. `extracted_at` zegt wanneer wij die rij voor
het laatst gezien hebben — `valid_from`/`valid_until` zeggen wanneer de *actie*
loopt, en dat is een andere vraag dan hoe vers onze waarneming is. Let op:
`extracted_at` is niet "sinds wanneer geldt deze prijs". Puur toegevoegd, per
direct gevuld. Gemeld door een afnemer.

## 2026-09-20

**Nieuw op `/products`, `/products/{id}`, de andere productroutes en
`/search`: `in_store_only`.** Een actieprijs zonder de voorwaarde waaronder
hij geldt, is voor een boodschappenplan niet bruikbaar. Twee ketens zeggen die
voorwaarde zelf en dat signaal gooiden we tot nu toe weg. `true` betekent dat
de actie alleen in de winkel geldt en niet in de webshop van die keten.
Gemeld door een afnemer.

**Waar het vandaan komt.** Bij Albert Heijn uit de eigen winkelvlag op de
bonusgroep (gemeten 20 september: 45 van 4.964 lopende acties `true`), bij
Lidl uit het beschikbaarheidslabel op het product zelf ("Alleen in de winkel
vanaf 21/09 - 27/09"). Loopt een Lidl-actie ook online, dan staat het veld op
`false`.

**`null` betekent "niet beoordeeld", niet "dus ook online".** De andere acht
ketens publiceren hierover geen signaal, dus doen wij er geen uitspraak over.
Twee dingen zitten er bewust niet in, omdat ze niet in onze bron staan:
"alleen online" en een loyaliteitseis (Lidl Plus).

**Puur toegevoegd, geen wijziging aan bestaande velden.** Het veld vult zich
bij de eerstvolgende nachtelijke scrape.

## 2026-09-20

**Hersteld: `multi_buy_quantity` en `multi_buy_price` zijn nu ook bij Aldi
gevuld.** Aldi levert het mechanisme zonder bedrag — het etiket zegt "2 VOOR"
en het bedrag staat in een apart veld — en wij zetten die twee pas bij elkaar
nádat we het etiket gelezen hadden. Daardoor bleven beide velden bij Aldi leeg,
ook na de wijziging van 18 september: gemeten op 19 september droeg geen van de
197 lopende Aldi-acties een `multi_buy_quantity`. Gemeld door een afnemer.

**Let op wat `price` bij Aldi betekent.** Aldi publiceert het bundeltotaal als
prijs: "2 VOOR 0.79" leest als `price: 0.79` met `multi_buy_quantity: 2`, dus
dat bedrag koopt twee artikelen. Bij de andere ketens is `price` de prijs van
één artikel (bij 1+1 en multi-buy al verlaagd waar de keten ons dat laat
afleiden). Dat stond al op /api, maar niet in de veldbeschrijving zelf; `price`
en `multi_buy_price` zeggen het nu ook in deze spec en op `/docs`.

De velden vullen zich na de eerstvolgende nachtelijke scrape. Bestaande velden
veranderen niet.

## 2026-09-18 (3)

**Gewijzigd op `/products/{id}/price-history`: `promotion_type` is nu het
mechanisme, de actietekst staat in het nieuwe veld `promotion_text`.** Op dit
endpoint droeg `promotion_type` de letterlijke actietekst van de keten
("2 VOOR 3.99"), terwijl hetzelfde veld op `/products` en `/search` het
mechanisme is. Nu betekent de naam overal hetzelfde: een van `percentage`,
`multi_buy`, `one_plus_one`, `volume`, `limited` of `starting`, of `null` als
de actietekst geen mechanisme noemt ("Actie", "Gratis bezorging bij 12 euro").
Wie de tekst las, vindt hem voortaan in `promotion_text`. Een week zonder actie
heeft beide op `null`.

## 2026-09-18 (2)

**Gewijzigd: `promotion_type` spreekt nu bij elke keten hetzelfde vocabulaire
(#1053).** Het veld droeg bij de meeste ketens het mechanisme, maar bij PLUS,
Ekoplaza, Hoogvliet en Vomar de bron waar de rij vandaan kwam (`feed`,
`website`, `webshop`, `folder`) en bij Lidl, Dirk en DekaMarkt eigen woorden
(`percentage_discount`, `promotional`). Wie filterde op
`promotion_type=one_plus_one` miste zo bijvoorbeeld elke 1+1-actie van PLUS.
Het is nu altijd een van `percentage`, `multi_buy`, `one_plus_one`, `volume`,
`limited` of `starting`, afgeleid uit de actietekst van de keten, of `null` als
die tekst geen mechanisme noemt en er ook geen van-voorprijs is ("Actie").
Daarbij wordt "2DE HALVE PRIJS" nu herkend; tot nu toe werd alleen "2e"
gelezen. Gemeld door een afnemer.

**Nieuw op `/products`, `/products/{id}` en `/search`: `promo_group_id` en
`promo_group_mixable` (#1056).** Producten die samen één actie vormen ("Kies &
Mix 2 voor 6,00") droegen niets dat ze verbond. `promo_group_id` is de eigen
actie-id van de keten; `GET /api/v1/products?promo_group_id=…` geeft alle
deelnemers. Gevuld bij Albert Heijn, Jumbo, Dirk, DekaMarkt en Ekoplaza; de
andere ketens publiceren geen actie-id. `promo_group_mixable` is `true` als de
keten zegt dat de producten samen tellen voor één actie, `false` als de actie
per product geldt, en `null` als de keten het niet zegt. Vandaag zegt alleen
Ekoplaza het: een gedeelde id bewijst op zich niet dat je mag combineren.

**Wanneer.** `promotion_type` klopt meteen op `/products` en
`/products/{id}`, en op `/search` na de eerstvolgende nachtelijke scrape. De
twee nieuwe velden vullen zich na die scrape.

## 2026-09-18

**Nieuw op `/products`, `/products/{id}` en de andere productroutes:
`multi_buy_quantity`, `multi_buy_price` en `valid_until_estimated` (#1055,
#1054, #1057).** De eerste twee beschrijven een bundelactie zoals de keten hem
noemt: `2` en `3.0` bij "2 VOOR 3,-", `2` en `null` bij "1+1 gratis" (geen
totaalbedrag genoemd). Ze stonden al op `/search`, maar lazen daar altijd
`null`: we lazen de actietekst wel om `price` te corrigeren, maar bewaarden het
resultaat niet. Gemeld door een afnemer.

**Wat de velden wel en niet zeggen.** Ze zijn alleen gevuld bij een bundel van
twee of meer; "Per stuk €1,49" is een stuksprijs, geen bundel. `price` blijft
de prijs van één artikel waar de keten ons dat laat afleiden, behalve bij Aldi,
dat het bundeltotaal als prijs publiceert. "2 VOOR 3,-" (met komma) werd tot
nu toe niet herkend en nu wel. Vomar blijft leeg: onze bron voor Vomar levert
geen actietekst mee.

**`valid_until_estimated`** is `true` als `valid_until` *onze schatting* is en
geen datum die de keten publiceerde. Dat geldt vandaag alleen voor langlopende
PLUS-acties: de PLUS-feed kent geen einddatum, dus schuiven we het einde elke
nacht twee dagen op zolang de actie in de feed staat, en kan een actie tot twee
dagen na haar echte einde nog als `active` lezen. Bij de wekelijkse PLUS-acties
staat het veld op `false`, bij alle andere ketens op `null`: "niet beoordeeld",
niet "door de keten opgegeven". Het staat ook op `/search`.

**Puur toegevoegd, geen wijziging aan bestaande velden.** De velden vullen zich
bij de eerstvolgende nachtelijke scrape.

## 2026-09-15 (2)

**Gewijzigd op `GET /products/{id}`: `nutriscore` staat er nu ook op producten
die de keten zelf niet zelf publiceert, gevuld via een exacte EAN-match bij een
andere keten (#979).** We scrapen Nutri-Score uitsluitend uit Albert Heijns
eigen feed; elke andere keten publiceerde tot nu toe `null`, ook wanneer
precies dezelfde EAN bij AH wél een score droeg — een formulering verandert
niet per winkel. Gemeten vóór de bouw: van de 1.429 AH-EAN's met een score
wordt **652 (45,6%)** ook bij een andere keten verkocht, wat de "eerst meten"-
drempel haalde.

**Alleen op de detailroute, alleen op read, alleen als het nodig is.** De
lookup draait één keer per aanvraag, en alleen wanneer de opgeloste respons
zelf `nutriscore: null` heeft én een `ean` draagt — een product met een eigen
score kost geen extra lookup. Niet toegepast op `/products`,
`/products/promotional/all` of de andere lijst-/bulkroutes: die geven tot 100
rijen per aanroep, waar dit 100 losse lookups zou kosten; alleen de
enkelvoudige detailroute betaalt de extra rondgang.

**Wat er niet verandert.** Elke keten kan de bron zijn, niet alleen AH — het
veld is symmetrisch, dus een keten die morgen zelf een score publiceert voedt
vanzelf elke andere keten mee, zonder codewijziging. De schapprijs-laag
(`/match/*`) blijft buiten deze propagatie: die matcht op naam, niet op EAN, en
een gezondheidsclaim vraagt om een exacte bron, geen gok.

## 2026-09-15

**Uitgebreid op `private_label` (`/search`, `/filter-stats`): meer echte
huismerken herkend bij PLUS, Dirk, DekaMarkt en Hoogvliet.** `Bio+`, `Melkan`
en `G'woon` zijn gedeelde Superunie-inkoopmerken (dezelfde eigen-merk-status
als de merknaam van de keten zelf), en `Casa Italiana` bleek niet
Detailresult-exclusief maar ook bij Hoogvliet te lopen — de detectie kende ze
nog niet. Gemeten effect op `/filter-stats`: het aandeel `true` ging van
vrijwel nul naar 15 van 557 (DekaMarkt), 15 van 543 (Hoogvliet) en 33 van 786
(Dirk); bij PLUS (461 van 2889) en Ekoplaza (2 van 423, via `Puur Nl`) klopte
het al grotendeels.

**Correctie op de regel van 12 sep hieronder: Vomar levert wél rijen op dit
filter, allemaal `false`, niet "geen rijen aan weerskant".** Dat klopte op
12 sep, maar veranderde daarna stilzwijgend: Vomar's promo-producten (waar
`/search` op leest) dragen geen merkveld, dus elke Vomar-rij test `false` in
plaats van afwezig te zijn. Vomar's échte huismerken (Bio+, Melkan, G'woon,
Zuivelmeester) zijn wél zichtbaar, maar alleen via de schapprijs-laag op
`/match/*`, niet hier. Lidl blijft wel volledig afwezig aan beide kanten van
dit filter, zoals hieronder beschreven.

## 2026-09-12

**Nieuw op `/search` en `/filter-stats`: de parameter `private_label`.** Filtert
op het eigen huismerk van de keten (`true`) of juist op A-merken (`false`);
weglaten geeft geen filter. Ketens zonder betrouwbaar merksignaal (Lidl, Vomar)
leveren geen rijen aan weerskant van dit filter — dat is geen gok, ze zijn
gewoon afwezig. `/filter-stats` krijgt er een `private_label`-telling bij,
naast `dietary`. **Puur toegevoegd, geen wijziging aan bestaande velden.**

**`openapi.json` liep achter op de site: `/api/v1/sla/summary` ontbrak.** Dat
keyless, vijf minuten gecachete endpoint (maandelijkse beschikbaarheidscijfers
voor een externe statuspagina) draait al een tijd live maar was nooit
geëxporteerd. Toegevoegd, zonder wijziging aan wat er al in de spec stond.

## 2026-09-11

**Gewijzigd op `/deals/top`: `DealGroup.brand` kan nu `null` zijn.** Een
deal-groep zonder merk — vrijwel altijd losse groente of fruit — kreeg tot nu
toe de naam **"Huismerk"** toegewezen. Dat is feitelijk onjuist: het veld
beweerde een herkomst die er niet is. `brand` staat in `openapi.json` nu als
`["string", "null"]` in plaats van verplicht `string`.

**Wat er niet verandert.** De overige velden van een groep —
`promotion_type`, `variant_count`, `savings_percentage`, `savings_amount`,
`retailer`, `representative_product` — blijven zoals ze waren.

**Wat je nu doet.** Vertrouwt jouw client erop dat `brand` nooit leeg is, dan
is dit het moment om dat los te laten. Genereer je een client uit de spec,
dan is dat opnieuw genereren.

**Wanneer je het tegenkomt.** Alleen bij groepen zonder merk; een deal met
een merk verandert niet. Op de huidige catalogus is dat een kleine
minderheid van de rijen op deze route.

## 2026-09-08 (2)

**Gewijzigd op `/match/*`: een `shelf`-rij draagt `product_id: null` tenzij
`/products/{id}` dat id ook echt kan beantwoorden.** Een schaprij is gesleuteld
op de eigen SKU van de keten, en die SKU heeft vaak geen levend product — hij zat
nooit in de aanbieding, of alleen in het verleden, en die route serveert alleen
levende producten. We publiceerden dat id toch, en aan de respons was niet te
zien dat je er niets mee kon. Gemeld door een afnemer, die het las zoals iedereen
het zou lezen: als een sleutel die je kunt opvragen.

**Hoe vaak dat speelde.** Gemeten over 200 gesamplede schaprijen mét EAN per
keten kon `/products/{id}` er 15 tot 42 beantwoorden; de rest niet. Op EAN
`8711200432394` (Calvé Pindakaas) loopt geen enkele actie, dus daar zijn alle
vier de matches schaprijen en gaf geen van de vier ids een antwoord.

**Let op het verschil met de website.** Een artikel dat ooit in de actie zat
houdt bij ons een productpagina, met zijn prijsgeschiedenis, en
`/product/{id}/{slug}` rendert die gewoon. Maar `/products/{id}` in de API geeft
er een `404` op, want die serveert alleen wat nu loopt. Het veld volgt daarom de
API en niet de pagina: een id dat je krijgt, kun je ophalen.

**Wat je nu doet.** Sleutel op `ean` zolang je schaprijen meeneemt — dat is
sowieso de sleutel die over ketens heen werkt. De rij houdt `retailer`, `ean`,
`price`, `quantity`, `url` en `price_changed_at`; alleen de sleutel die nergens
heen ging is weg. Wil je uitsluitend rijen met een productpagina, gebruik dan
`current_only=true`: dat houdt alleen `promotion_status: "active"` over.

**Het veld is leeg, niet verdwenen.** `product_id` staat er nog steeds op elke
match en leest `null` waar niets oplost — een sleutel die uit de JSON verdwijnt
is lastiger voor een getypeerde client dan een die expliciet leeg is. Dit is de
enige wijziging van vandaag die iets wegneemt; de andere voegen alleen toe.
Alleen de beschrijving van `/match/ean/{ean}` wijzigde in `openapi.json`; de
respons van `/match/*` is daar een ongetypeerd object, dus voor dat deel hoeft
geen client opnieuw.

## 2026-09-08

**Nieuw in `openapi.json`: de API-sleutel staat er nu in als security scheme
(`ApiKeyAuth`, header `X-API-Key`).** Op `/docs` krijg je daardoor een
*Authorize*-knop: je voert je sleutel eenmalig in en hij gaat automatisch mee.
Genereer je een client uit de spec, dan kent die de header nu ook — tot nu toe
stond hij alleen in het proza op `/api`, dus een gegenereerde client wist niet
dat hij bestond. Gemeld door een afnemer die elke beveiligde route met een
handgebouwde `curl` moest proberen.

**Waar hij verplicht is en waar niet.** Op `/match/*` en
`/products/{id}/price-history` staat de sleutel als vereist; dat zijn de twee
endpoints die een betaald plan vragen. Op de gratis endpoints (`/search`,
`/products`, `/deals`, `/categories`, `/filter-stats`) staat hij als optioneel —
die werken zonder sleutel en dat blijft zo. Meesturen loont daar wel: met
sleutel val je onder het ratelimiet van je plan in plaats van onder de anonieme
limiet per endpoint, die op `/products` 30 per minuut is.

**Gecorrigeerd: `/products/{id}` gaf een `404` op `base_product_id`.** Dat is
precies het veld waarvan we [op 6 september](#2026-09-06) schreven dat je erop
moet dedupliceren — en het was het enige id dat de route niet kon beantwoorden.
Oorzaak: het stabiele id staat op geen enkele rij opgeslagen, we leiden het af
bij het uitlezen, en de route zocht exact. Gemeten over 200 producten per keten:
**1.393 van de 1.393** stabiele ids gaven een `404`, bij alle zeven ketens die
een weekdatum in het `product_id` dragen (Albert Heijn, Aldi, Lidl, PLUS, Dirk,
DekaMarkt, Hoogvliet). Bij Jumbo, Ekoplaza en Vomar zit er geen datum in het id,
dus daar speelde het niet.

**Puur verruimend.** Een gedateerd `product_id` werkt onveranderd; wat eerst een
`404` gaf, geeft nu de actie die op dat moment loopt. Hetzelfde gold voor
`/match/product/{product_id}`, ook opgelost.

**Verduidelijkt: `/match/ean/{ean}` waarschuwt nu dat een GTIN geen
verpakkingsmaat is.** Het endpoint is bewust ongegate — het moet alles met die
barcode teruggeven — maar de beschrijving zei alleen "for price comparison", en
dat nodigt uit tot een `min(price)` over rijen die verschillende verpakkingen
zijn. Eén EAN kan het blik, de multipack en de tray zijn: `5000112658620` draagt
bij Albert Heijn een blik van EUR 0,85, een 8-pack van EUR 5,19 en een 20-pack
van EUR 13,19. Filter op `quantity`, dat op elke match staat, of gebruik
`/match/product/{product_id}`, dat die controle voor je doet. Alleen de tekst in
de spec wijzigde; het gedrag niet.

**Genereer je client opnieuw** als je hem uit de spec bouwt: `openapi.json`
draagt een nieuw `components.securitySchemes` en een `security`-blok per
operatie. Er is geen veld bijgekomen of verdwenen, en er is geen pad bijgekomen
of verdwenen.

## 2026-09-06

**Nieuw op elke route die een product teruggeeft — `/products`,
`/products/{id}`, `/products/promotional/all`, `/products/search/{q}`,
`/products/folder/{id}` en `/products/retailer/{r}`: `base_product_id` — het
`product_id` zonder de weekdatum, en dus de sleutel om op te dedupliceren.** Een `product_id` draagt de actieweek, dus dezelfde SKU krijgt
een nieuw id zodra er een actie begint. Wie op `product_id` ontdubbelt ziet een
heraangeboden artikel daardoor als een nieuw product. Gemeld door een afnemer die
vier Aldi-artikelen elke nacht opnieuw binnenkreeg: Aldi vernieuwt die dagelijks,
zelfde artikel, zelfde prijs, venster één dag opgeschoven — `1233345_2026-09-05`
en `1233345_2026-09-06` zijn allebei `base_product_id: "1233345"`.

**Het veld bestond al op `/search`; het ontbrak op precies de routes die je
paginert.** Dat was een omissie, geen keuze — we berekenen die sleutel al bij het
indexeren.

**Puur toegevoegd, en altijd gevuld.** Bestaande velden veranderen niet. Bij
Jumbo, Ekoplaza en Vomar staat er geen datum in het `product_id`, dus daar is het
gelijk aan `product_id` — nooit leeg, zodat je er niet per keten een uitzondering
voor hoeft te maken. **Let op bij Vomar:** die ids worden per folder afgeleid en
rotéren wekelijks, dus daar dedupliceert het veld niet over weken heen. Het is
geen sleutel tussen ketens; gebruik daarvoor `ean`.

Het veld staat nieuw in `openapi.json` op `ProductResponse`.

## 2026-09-04 (4)

**Gecorrigeerd: `min_valid_from` en `max_valid_from` werkten alleen op
`/products`, niet op `/products/promotional/all`.** Op die tweede route kreeg je
een `200` met het volle totaal, ongeacht de datum — een onbekende parameter wordt
stil genegeerd, en dat leest als een antwoord. Gemeld door een afnemer, een dag
na de introductie. Beide routes lezen nu hetzelfde filter, met dezelfde `422` op
een datum die we niet kunnen lezen. De twee parameters staan nieuw in
`openapi.json` voor die route.

**Nieuw op `/match/*`: `price_changed_at` op een `shelf`-rij — sinds wanneer die
reguliere prijs geldt.** Een tijdstip in ISO 8601 met Nederlandse offset
(`2026-09-04T01:38:22+02:00`). Spiegel je schapprijzen, dan kun je een rij
overslaan waarvan de prijs sinds je vorige ophaal niet bewoog, in plaats van hem
opnieuw te verwerken. Op `active`-, `upcoming`- en `historical`-rijen is het veld
`null`: een actie heeft een venster (`valid_from`/`valid_until`), geen "sinds".

**Puur toegevoegd.** Bestaande velden veranderen niet. Het veld staat in
[`examples/matching.py`](examples/matching.py); de respons van `/match/*` is in
de spec een ongetypeerd object, dus voor dat deel hoeft geen client opnieuw.

## 2026-09-04 (3)

**De API-voorwaarden zijn op twee punten verduidelijkt, allebei in jouw voordeel.**
Versie 1.2 (31 augustus, artikel 7) en versie 1.3 (3 september, artikel 6). Er
verdwijnt geen recht en er komt geen verbod bij: de tekst zegt nu wat hij al
bedoelde. We kondigen het aan omdat een verduidelijking die je niet leest niets
verduidelijkt — verplicht is het niet, want artikel 16 vraagt een termijn van 30
dagen bij een wijziging en dit versmalt niets.

**Artikel 7 — je eigen waarnemingen mag je bewaren.** De regel "cache prijsdata niet
langer dan 24 uur" maakte geen onderscheid en las dus als een verbod op onthouden wat
je zelf gemeten hebt. Die 24 uur gaat over de prijs die je als **actueel** toont. Wat
je wanneer bij ons hebt opgehaald mag je bewaren en tonen zolang je plan loopt —
bijvoorbeeld om een opgeblazen referentieprijs te herkennen. Wat niet mag, is die
reeks doorleveren als dataset of feed: publiceren als downloadbaar bestand, in een
publieke repository, of via een eigen API.

**Artikel 6 — de grens bij "nabouwen" gaat over hoe je ophaalt, niet over hoeveel je
bewaart.** Het verbod stond geformuleerd als een intentie ("data onttrekken *om* onze
database te reconstrueren") en dat kan niemand toetsen — wij niet over jou, en
belangrijker: jij niet over jezelf. Wie zich aan de regel wil houden moet kunnen
nagaan of hij dat doet. De waarneembare toets staat er nu naast:

- Vraag je op wat je gebruikers of je product nodig hebben, dan is dat **normaal
  gebruik** — ook als er na een jaar veel ligt, en ook als het schapprijzen zijn en
  niet alleen aanbiedingen.
- Loop je onze catalogus af om hem te vullen (alle producten of alle EAN's op rij,
  ongeacht of iemand ernaar vroeg), dan is dat **onttrekken**, ook als het er weinig
  zijn.

**Waarom nu.** Twee afnemers stelden hier in vier dagen tijd dezelfde vraag over —
mag ik houden wat ik zelf heb opgehaald — en kregen het antwoord geen van beiden uit
de tekst. Als twee mensen die de voorwaarden hebben gelézen het er niet uit halen,
dan ligt dat aan de tekst. Dezelfde vraag staat nu ook in de FAQ op
[/api](https://www.prijsprofeet.nl/api), want alleen de juridische tekst aanpassen
herhaalt precies die fout.

**Niets te doen.** Geen schemawijziging, geen veld erbij of eraf, `openapi.json`
ongewijzigd. Je hoeft geen client opnieuw te genereren.

## 2026-09-04 (2)

**Nieuw op `/search`: `unmatched_terms` — de woorden uit je zoekopdracht die
niets opleveren.** Zoek je op twee woorden waarvan er één nergens op slaat, dan
gaf het antwoord tot nu toe gewoon resultaten voor de rest, zonder enig signaal.
Gemeten: `zzzzz barista` gaf **exact hetzelfde antwoord** als `oatly barista`, en
`oatly chips` gaf 84 producten die allemaal Lay's waren — terwijl er geen enkel
Oatly-product in de catalogus stond.

**Puur toegevoegd.** `results`, `total` en de rest veranderen niet; laat je het
veld links liggen, dan blijft alles zoals het was. Wel nieuw in `openapi.json`,
dus **genereer je client opnieuw** als je die uit de spec bouwt.

**Wat je ermee kunt.** Is `unmatched_terms` niet leeg, dan beantwoorden de
resultaten alleen de rest van de zoekopdracht. Dat is precies het geval waarin je
gebruiker denkt dat wij een merk voeren dat wij niet voeren. Wij zetten er zelf
"Geen resultaten voor *oatly*. Hieronder alles voor *barista*." boven.

**Wanneer het gevuld is.** Alleen bij zoekopdrachten van twee of meer woorden die
op de fuzzy terugval uitkomen. Een exact resultaat vereist de héle zoekopdracht,
dus daar kan per definitie geen woord zijn weggevallen — het veld is dan leeg. Een
woord dat alléén fuzzy matcht telt als gevonden; dat heeft wél bijgedragen. En
slaan álle woorden nergens op terwijl er toch resultaten zijn, dan blijft het veld
leeg: een melding die de hele zoekopdracht ontkent terwijl er resultaten staan is
misleidender dan geen melding.

## 2026-09-04

**Dirk en DekaMarkt leveren nu ook schapprijzen — `promotion_status: "shelf"`
komt bij drie ketens vandaan in plaats van bij één.** Tot nu toe kwam die vierde
status alleen van PLUS. Een match waarin Dirk of DekaMarkt deze week niets
promoot, draagt voortaan hun reguliere prijs van vandaag in plaats van de laatste
prijs die wij daar toevallig zagen — of in plaats van helemaal niets.

**Geen schemawijziging.** Zelfde velden, zelfde vorm; alleen meer en betere rijen
in `/api/v1/match/*`. Wat je merkt:

- **Meer ketens per match.** Gemeten over onze eigen live catalogus komen er
  1.713 rijen bij op producten waar die keten vandaag níet in het antwoord staat,
  en 231 producten worden voor het eerst überhaupt vergelijkbaar.
- **Verse in plaats van oude prijzen.** 2.843 rijen die nu `historical` zijn
  (maximaal 60 dagen oud) worden `shelf`. ⚠️ Als je op die status filtert of erop
  labelt: dezelfde SKU kan dus van `historical` naar `shelf` verspringen zonder
  dat de prijs verandert — 92,8% van die rijen draagt exact hetzelfde bedrag.
- **Verpakkingsmaat gevuld.** De schaprijen dragen `quantity` en, waar die
  parseerbaar is, `unit_price`/`unit`. Een prijs zonder de verpakking is niet
  vergelijkbaar.

**Wat het niet is:** een volledig assortiment per keten in de API. De schaprijen
voeden de matching; ze verschijnen niet als losse producten in `/products` of
`/search` (een schapprijs is geen aanbieding).

## 2026-09-03 (2)

**Nieuw op `/search`: `brand_hub` — de merkpagina die bij deze zoekopdracht
hoort.** Zoek je op een merk (`?q=oatly`, maar ook `?q=oatly%20barista`), dan
draagt het antwoord voortaan een extra veld met de merkpagina erbij: naam, slug,
url, bij hoeveel ketens dat merk in de actie is geweest en over hoeveel
promoweken. Is de zoekopdracht geen merk, dan is het veld `null`.

**`results` verandert niet.** Het veld staat er náást, niet in — precies zodat
een integratie die de productlijst uitleest hier niets van merkt. Puur
toegevoegd; laat je het veld links liggen, dan blijft alles zoals het was.

Gematcht op de langste prefix van de zoekopdracht, hoofdletter- en
leestekenongevoelig: `Hertog Jan krat` komt bij het bier uit en niet bij het
gelijknamige ijs.

## 2026-09-03

**Nieuw op `/products`: filteren op de startdag van een actie — `min_valid_from`
en `max_valid_from`.** Allebei optioneel, allebei inclusief, in de vorm
`YYYY-MM-DD` (bijvoorbeeld `?min_valid_from=2026-09-03`). Gevraagd door een
afnemer die wekelijks synchroniseert en tot nu toe de hele lijst moest ophalen om
er een paar honderd nieuwe acties uit te vissen. **Puur toegevoegd** — laat je ze
weg, dan verandert er niets aan het antwoord.

**Een datum die we niet kunnen lezen geeft een `422`, geen genegeerde parameter.**
`valid_from` is een datumstring, dus de vergelijking is lexicografisch:
`2026-9-1` of `01-09-2026` zou een `200` opleveren met de verkeerde rijen. Het
antwoord noemt de parameter en de verwachte vorm. De compacte schrijfwijze
(`20260903`) wordt geaccepteerd en genormaliseerd.

**`valid_from` mag nu ook in `sort_by` op `/products`.** De lijst van 27 augustus
wordt daarmee: `extracted_at`, `price`, `name`, `product_id`, `valid_from`.
Filteren op een startdag zonder erop te kunnen sorteren laat je alsnog blind
pagineren.

**Gecorrigeerd: `unit_price` bij Albert Heijn hoorde bij de reguliere prijs zodra
de actie een percentagekorting was.** Onze bron geeft de prijs per eenheid bij de
prijs vóór de korting; wij rekenden die alleen terug bij "2 voor …" en "1+1
gratis". Gemeld door een afnemer en gemeten op 3 september over alle lopende
acties met een korting én een prijs per eenheid: **831 van 2.607 rijen bij Albert
Heijn**, en **nul bij de andere negen ketens** — die leiden de stukprijs zelf uit
de actieprijs af. Voorbeeld: Amstel Pilsener 0,3 l voor €0,56 stond op €2,50/L
(dat is 0,75 / 0,3) en is nu €1,87/L. **`price`, `original_price` en `unit` zijn
ongewijzigd**, en er is geen veld bij of af — rekende je zelf al met
`price / quantity`, dan verandert er voor jou niets. De live rijen lopen mee met
de eerstvolgende nachtelijke scrape.

## 2026-09-02

**Nieuw: `promotion_status: "shelf"` — de reguliere prijs die een keten vandaag
rekent.** Tot nu toe kende `/match/*` drie waarden: `active`, `upcoming` en
`historical`. Er is er een vierde bij. Een `shelf`-rij is *geen* aanbieding —
`original_price`, `valid_from` en `valid_until` zijn `null` en `is_current_deal`
is `false` — maar het is wél wat je vandaag bij die keten betaalt.

**Filter je op een lijst statussen, vul die dan aan.** Dit is het enige dat je
integratie kan raken. Laat je onbekende waarden vallen, dan verlies je precies de
rijen met de meest actuele prijs; behandel je alles wat niet `active` is als
"verlopen", dan klopt dat voor `historical` en niet voor `shelf`.

**Wat er praktisch verandert.** Waar `/match/*` je eerder een `historical`-rij gaf
— de laatste prijs die wíj bij die keten zagen, tot zestig dagen oud — staat er nu
vaak een prijs van vandaag. Gemeten op 2 september over onze eigen
vergelijkkaarten: **1.514 producten krijgen zo'n rij, en bij 1.050 daarvan verving
hij een waarneming die tot twee maanden oud kon zijn.** Het maakt niet zozeer méér
producten vergelijkbaar — het maakt de prijs actueel op de producten die dat al
waren.

**Vandaag alleen PLUS.** Dat is een eigenschap van de bron en niet van het
endpoint: de meeste ketens publiceren alleen wat in de aanbieding is. Komt er een
keten bij, dan staat dat hier.

**Niet op `/search` en `/products`.** Daar houdt `promotion_status` zijn drie oude
waarden. Een schapprijs is geen aanbieding, dus hij staat niet tussen de acties —
je komt hem alleen tegen als vergelijkingsrij in `/match/*`.

**Geen schemawijziging** — geen veld erbij of eraf en `openapi.json` is
ongewijzigd, dus een gegenereerde client hoeft niet opnieuw. Wel nieuw:
[`examples/matching.py`](examples/matching.py), dat elke match met zijn status
print. De respons van `/match/*` staat in de spec als ongetypeerd object, dus dat
voorbeeld is de plek waar de veldnamen staan.

**Let op `best_deal` in `/match/compare/{ean}`:** dat is de laagste prijs ongeacht
status. Controleer daar `promotion_status` — nu ook op `shelf`.

## 2026-08-27 (2)

**Drie velden zijn uit het `/search`-antwoord verdwenen: `effective_unit_price`,
`unit_normalized` en `unit_price_raw`.** Alle drie stonden op **elk** product op
`null` — ze werden gevuld door een indexeerder die in de praktijk niet draaide.
Lees je ze uit, dan kreeg je dus al `null` en verandert er feitelijk niets; wel
verdwijnen ze uit `openapi.json`, dus **een gegenereerde client krijgt die drie
attributen niet meer**. Regenereer je client als je die uit de spec bouwt.

**De stukprijs zit in `unit_price`, met de eenheid in `unit`** (`kg`, `L` of
`stuk`). Die twee zijn ongewijzigd en gevuld op 62% van de producten. Reken je
zelf per eenheid, gebruik dan die twee — en let erop dat je alleen producten met
dezelfde `unit` onderling vergelijkt.

**Zoeksuggesties werken weer.** `/api/v1/suggest` gaf voor élke zoekterm een lege
lijst terug, met een `200`: het completion-veld waarop die endpoint zoekt, stond
niet in de index die daadwerkelijk gebouwd werd. Er waren drie definities van de
index en de laatste die draaide won. Dat is er nu één, en de suggesties komen
terug zodra de nachtelijke reindex is gelopen.

**Geen wijziging aan paden** — 24, ongewijzigd. Geen ander veld geraakt.

## 2026-08-27

**`sort_by` weigert nu een veld waarop niet gesorteerd kan worden, met een 422 in
plaats van een 500.** Op `/search` gaf een onbekend of niet-sorteerbaar veld een
serverfout — inclusief het voorbeeld dat in onze eigen documentatie stond
(`effective_unit_price:asc`) en de voor de hand liggende gok `name:asc`. Je krijgt
nu een 422 die de toegestane velden opsomt, en die lijst staat in de spec bij de
parameter zelf, zodat documentatie en gedrag niet meer uit elkaar kunnen lopen.

Toegestaan op `/search`: `price`, `savings_percentage`, `product_id`,
`savings_amount`, `original_price`, `discount_percentage`, `extracted_at`,
`valid_until` — elk optioneel met `:asc` of `:desc`. Op `/products`:
`extracted_at`, `price`, `name`, `product_id`.

**Wat dit voor je integratie betekent.** Gebruik je een van bovenstaande velden,
dan verandert er niets. Stuurde je een ander veld, dan kreeg je daarvoor een 500
(`/search`) of een willekeurig geordende pagina met een 200 (`/products`) — dat
laatste gaf met `page`/`page_size` eroverheen dubbele én ontbrekende rijen. Nu
zegt het antwoord wat er mis is.

`effective_unit_price` staat niet meer in de lijst met sorteervelden: dat veld is
op alle producten `null` en er kon dus nooit op gesorteerd worden. De stukprijs
zit in `unit_price` met `unit`.

**Geen wijziging aan paden of schema's.**

## 2026-08-25

**Zoekresultaten staan in een andere volgorde — zelfde velden, zelfde aantal.** Onze
relevantie-sortering woog mee hoe lang een productnaam is, en dat is een huisconventie
van de keten en geen eigenschap van de aanbieding. Ketens die hun producten uitgebreid
benoemen zakten daardoor structureel naar onderen: op `Doritos` stonden de drie
Jumbo-rijen op plek 30 t/m 32 van 33. **Naamlengte telt niet meer mee**; bij gelijke
relevantie beslist de prijs, oplopend. **Geen schemawijziging** — maar sorteer je zelf
niet na, dan krijg je een andere volgorde terug dan voorheen.

**Nieuw op `/search`: de parameter `include_all_retailers` en het veld
`retailer_preference`.** Allebei alleen van betekenis voor browserverkeer met een
`pp_uid`-cookie, waar een opgeslagen winkelvoorkeur de resultaten versmalt. **Voor
integraties met een API-sleutel verandert er niets**: er is geen voorkeur om toe te
passen, dus de parameter doet niets en het veld is altijd `null`. Puur toegevoegd.

**`openapi.json` bevat geen interne modellen meer: 59 schema's → 12.** De spec filterde
de interne endpoints wel uit de `paths`, maar niet uit `components.schemas` — die worden
uit de routes verzameld vóórdat dat filter draait. Daardoor stonden 47 modellen in de
spec die vanaf geen enkel gedocumenteerd endpoint bereikbaar waren, zoals
`UserDataExport`, `PushSubscription` en `ScraperMetrics`. **Geen enkel endpoint en geen
enkel gedocumenteerd model is verdwenen** — alle 24 paden staan er nog. Genereer je een
client uit deze spec, dan krijg je voortaan alleen klassen die je ook echt kunt
gebruiken.

## 2026-08-09

**De OpenAPI-specificatie is nu machinaal op te halen.** Tot nu toe was de spec alleen
in een browser te bekijken op [/docs](https://www.prijsprofeet.nl/docs);
geautomatiseerde clients krijgen daar een `403`, dus codegeneratie was onmogelijk.
[`openapi.json`](openapi.json) in deze repo is de kopie die je wél kunt ophalen. Geen
wijziging aan de API zelf.

## 2026-08-01

**Nieuw: `retailer_category` — de categorie zoals de keten hem zélf publiceert.** Staat op `/products` en `/products/{id}`. `unified_category` is onze normalisatie over 10 ketens; dit is de onbewerkte schapindeling van de winkel erachter, letterlijk overgenomen. **Puur toegevoegd** — geen bestaand veld gewijzigd of verwijderd.

**Let op: die strings zijn niet vergelijkbaar tússen ketens.** Elke keten heeft zijn eigen taxonomie ("Aardappelen, groente en fruit" bij Jumbo, "Aardappelen, groente, fruit" bij PLUS, "AGF" bij Ekoplaza). Wil je één noemer over alle ketens, blijf dan bij `unified_category`.

**Dekking, gemeten op 1 aug over 10.450 lopende en aankomende acties: 87,7%.** PLUS, DekaMarkt, Dirk en Ekoplaza 100%, Jumbo 99,9%, Albert Heijn 97,9% (die publiceert `Hoofdcategorie/Subcategorie`, 676 verschillende waarden). **Aldi, Hoogvliet en Vomar publiceren géén categorie** — daar is het veld `null`. **En Lidl publiceert op élk product dezelfde waarde `"Food"`**: het veld is er wel, maar zegt niets. Val je terug op `unified_category`, controleer dan niet alleen op `null` maar behandel `"Food"` als afwezig.

Niet op `/search`: die respons is ongewijzigd. Gevraagd door een afnemer die per keten synchroniseert — blijf zulke verzoeken vooral sturen.

## 2026-07-28

**DekaMarkt: procentkortingen stonden op de schapprijs, en acties liepen een dag te lang.** Twee correcties die je data merkbaar veranderen. **Geen schemawijziging** — zelfde velden, zelfde volgorde, alleen betere waarden.

**1. Een "25% KORTING"-actie stond op de volle prijs.** De bron geeft bij zo'n actie dezelfde prijs terug als actieprijs én als normale prijs, dus zagen wij geen korting: het product kwam binnen op de schapprijs, zónder doorstreepprijs. Dat raakte 107 van de 112 procentacties — een smoothie met 50% korting stond op €2,75 in plaats van €1,38. **Prijzen bij DekaMarkt kunnen dus flink lager zijn dan wat je gisteren ophaalde, en `original_price` is nu gevuld waar je eerder `null` kreeg.** `unit_price` rekent mee.

**2. `valid_until` liep één dag te ver door.** DekaMarkt geeft als einddatum de *wisseldag* terug, niet de laatste geldige dag; Dirk geeft wél de laatste geldige dag, en dat verschil liep door dezelfde regel code. Een DekaMarkt-actie eindigt nu een dag eerder dan je gewend was. Filter je op `valid_until`, dan verdwijnen verlopen acties nu op het juiste moment — en verschijnt dezelfde actie niet meer twee keer op de wisseldag, tegen twee prijzen.

Beide correcties zijn met terugwerkende kracht doorgevoerd in het prijsverloop (`/price-history`): 2.231 rijen. Cachet je onze data, ververs dan je DekaMarkt-rijen. Andere ketens zijn niet geraakt.

## 2026-07-23

**`/deals/top` geeft nu `valid_from` en `valid_until` terug.** Die twee velden zaten er niet in — niet leeg, maar volledig afwezig — dus je kon niet zien wanneer een aanbieding afloopt. Cachet je onze respons en ververs je op je eigen schema, dan is dat een probleem: actieweken rollen *midweeks* om, dus een deal kan tussen twee verversingen verlopen en dan toon je de prijs van vorige week. Beide velden staan nu in `representative_product`; controleer `valid_until` voor je rendert. **Puur toegevoegd** — bestaande velden en volgorde zijn ongewijzigd, dus je integratie blijft werken. Gemeld door een gebruiker wiens dashboard hier tegenaan liep; blijf zulke dingen vooral sturen.

## 2026-07-14

**Nieuw: `?current_only=true` op `/match/*`.** Wil je alleen matches die je vandáág kunt kopen, zet 'm aan — dan vallen acties van volgende week en recent gerekende prijzen eruit. **Let op dat dit dekking kost:** op onze eigen vergelijkkaarten houdt 29% van de producten dan géén enkele match over. Daarom staat hij standaard uit.

**De standaardvolgorde verandert niet.** We overwogen de geldige matches vooraan te zetten, zodat een simpele `matches[0]` altijd klopt — maar we hebben *"gesorteerd op prijs"* gedocumenteerd, en artikel 10 van de voorwaarden verplicht ons betalende afnemers 30 dagen vooraf te informeren bij een breaking change op een betaald endpoint. Een parameter erbij mag meteen; de volgorde omgooien niet. Wil je die wijziging, laat het weten — dan kondigen we 'm netjes aan.

## 2026-07-14

**De goedkoopste match is niet altijd te koop — nu staat het er ook bij.** `/match/*` gaf altijd al acties terug die pas *volgende week* beginnen (ongeveer een kwart van de catalogus) en rijen met de prijs die een keten *recent* rekende. Dat is opzet: "volgende week bij Jumbo goedkoper" is precies wat je gebruiker wil weten. Maar ons voorbeeld liet die velden niet zien, en een `min(price)` over alle matches geeft dus een prijs die vandaag niet bestaat. **De respons is niet veranderd** — `is_current_deal`, `promotion_status` en `valid_from` zaten er al in; ze staan nu in het voorbeeld en in de docs. Filter of label erop.

Ook gecorrigeerd: bij zes multipacks stond de verpakkingsgrootte van *één stuk* in `quantity`, waardoor `unit_price` onzin was (een sixpack Dr Pepper stond op €2.090,91 per liter). Parseer je `unit_price`, dan kunnen die waarden dus gewijzigd zijn — in je voordeel.

## 2026-07-14

**De benadering op `/match/*` is scherper — en geeft nu `quantity` terug.** Twee dingen die voor je integratie uitmaken.

**1. `quantity` was altijd `null` op een benaderde match.** Het veld zat wél in de index, maar we vroegen het nooit op. Vanaf nu staat de verpakkingsgrootte er gewoon in (`"6 x 0,33 l"`, `"330 ml"`). Parse je die: hij kan nu dus gevuld zijn waar je eerder altijd `null` kreeg.

**2. Een sixpack wordt niet meer naast een los blikje gezet.** De maat-controle keek naar de productnaam, en die noemt maar bij ~16% van de producten een formaat — bij *"Grolsch Premium pilsner blik tray"* staat het nergens. Daardoor kon een 6-pack naast een enkel blikje van een ander merk van €0,67 belanden: op een prijsvergelijker leest dat als "6× goedkoper elders". We kijken nu naar het `quantity`-veld (dat bij ~79% van de producten gevuld is), en een ander merk komt niet meer náást het echte merk te staan. Gemeten over 1.500 gevallen: **577 foute regels minder, en precies één goede regel verloren**. Een benadering blijft een benadering — indicatief, geen productidentiteit.

## 2026-07-14

**Gratis key, direct te krijgen — en hij telt op je key.** Vraag er [hier](https://www.prijsprofeet.nl/api#gratis-key) een aan: mail je adres, klik de link, key op je scherm. Geen wachttijd en geen verkoopgesprek. Je limiet wordt **150/min op je key** in plaats van 30–120/min per endpoint op je IP — vooral op de lijst- en bulk-endpoints (30/min) scheelt dat een factor 5. De blokkade op `bot`/`crawler` in je User-Agent geldt met een key ook niet meer. Zonder key blijft alles werken zoals het werkte; er komt geen slot op.

## 2026-07-14

**Ekoplaza-dekking van 24% naar 95%.** Ekoplaza's EAN's stonden al in de bron, maar we haalden ze maar bij een vijfde van de aanbiedingen op. Nu bij vrijwel alle. Let op: Ekoplaza is volledig biologisch en deelt zijn EAN's met géén andere keten, dus dit levert wél product-identiteit op `/products/*` en `/match/ean/{ean}`, maar géén nieuwe cross-retailer matches. Producten zonder EAN zijn weeg-artikelen uit de winkel (los fruit, kaas van het mes) — dat zijn geen GTIN's en die geven we bewust niet als EAN terug.

## 2026-07-13

**PLUS levert nu EAN's — en komt in de exacte matching.** Dekking van 0% naar **100%**, en PLUS deelt nu **1.165 EAN's** met Albert Heijn, Jumbo, Dirk en DekaMarkt. Daarmee is PLUS in één klap de grootste bron van exacte cross-retailer matches via `/match/*`. Ook het aanbod groeide fors: van ~275 naar ~2.100 producten.

## 2026-07-12

**Pro en Business tellen nu op je key, niet op je IP.** Bouw je server-side, dan deelde je hele gebruikersbestand één IP-limiet. Betaalde plannen krijgen hun eigen budget (300 resp. 1.000/min) los van het IP. De gratis limieten staan per endpoint (30–120/min per IP) — eerder noemden we hier één getal dat niet klopte.

## 2026-07-12

**`/deals/top` filtert nu op retailer.** Geef één of meer ketens mee (`?retailer=albert_heijn&retailer=jumbo`) om de toplijsten te beperken tot de winkels die jij bedient. Eerder stond hier een `/deals`-endpoint vermeld dat niet bestond — dat is gecorrigeerd.

## 2026-07-11

**DekaMarkt levert nu EAN's.** Dekking van 0% naar 98% — exacte cross-retailer matching via `/match/*` loopt nu ook langs DekaMarkt.

## 2026-07-10

**Dirk levert nu EAN's.** Dekking van 0% naar 99% — exacte cross-retailer matching via `/match/*` loopt nu ook langs Dirk.

## 2026-07-10

**Gratis tier heeft geen key meer nodig.** Zoeken, producten en aanbiedingen zijn direct te gebruiken, zonder registratie. *Het getal dat hier eerst stond (60/min) klopte niet en is verwijderd; de limieten die nu gelden staan [op de API-pagina](https://www.prijsprofeet.nl/api#rate-limits).*

## 2026-06-20

**Benadering als terugval op `/match/*`.** Levert een product geen EAN-match op, dan volgt een benadering op naam, merk en categorie (indicatief, geen productidentiteit).

## 2026-06-17

**Jumbo EAN-dekking hersteld naar 99%.** Meer betrouwbare cross-retailer matches tussen Albert Heijn en Jumbo.
