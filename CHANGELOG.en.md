# Changelog

Changes to the public API of [PrijsProfeet](https://www.prijsprofeet.nl/en/api).
The most recent ones are also on [/en/api](https://www.prijsprofeet.nl/en/api#wat-is-nieuw).

This English version starts on 1 December 2026. Older changes are in the
[Dutch changelog](CHANGELOG.md), which is the full archive.

Every change appears here on the day itself. A **GitHub Release** follows once a week, on
Monday, with all changes since the previous release. A change that requires something from
you gets its own release straight away. Set the repo to *Watch → Releases* if you want to be
notified without keeping an eye on a page.

Every section carries one of three labels in its heading:

- **Action needed**: an announcement or change that requires you to do something in your
  integration. Always its own release, straight away.
- **Addition**: something new or better; existing fields and behaviour stay the same.
- **Documentation only**: text, examples or the spec description; the API itself does not
  change.

We roll out new fields, new chains and better coverage without announcement.
**We announce breaking changes on a paid endpoint at least 30 days in advance** (art. 10 of
the [API terms](https://www.prijsprofeet.nl/en/api-terms)): by email to paying customers and
here.

## 2027-01-01 · Addition

**Searching by name in `/api/v1/shelf-prices` now ignores accents.** `q=creme fraiche` and
`q=crème fraîche` return the same rows, even when a chain spells it differently. You may therefore
get more results than before. A short term with a punctuation mark, such as `50%`, now finds rows
too. The order of the results and the fields stay the same.

We are moving `q` to a faster search index, which we rebuild every night around 04:15 (Dutch time).
An item that first appears in the range after that can be found by name the next day; with `ean` or
`shelf_id` you find it right away. Prices still come from the current data. No action needed.

## 2027-01-01 · Documentation only

**The limit per second is now in the spec, the guide and the README.** This limit already existed but
was not described anywhere. The limits themselves do not change.

- `/api/v1/search`: 10 requests per second, with room for a short burst of 20 extra.
- The other endpoints: 30 requests per second, with a short burst of 50 extra.
- We count per IP address, also when you send a key. The limit per minute of your plan applies
  as well.
- Above that you get a `429` with `Retry-After: 1`. If you request a list of barcodes, spread
  the requests out.

## 2026-12-31 · Addition

**`/match` says how many items a promotion price asks for.** Every row of
`/api/v1/match/ean/{ean}`, `/api/v1/match/product/{id}` and `/api/v1/match/compare/{ean}` has two new
fields:

- `multi_buy_quantity`: how many items you have to buy for the price, for example 2 for
  "1+1 gratis" (buy one, get one free).
- `multi_buy_price`: what those items cost together.

`price` does not change: at most chains it is still the price per item within the promotion. If
your user buys one item, compare `original_price` instead. If `multi_buy_quantity` is empty, we
do not know a number; read `promotion` as well. The order of the rows, and `best_deal` on
`/match/compare/{ean}`, still use `price`.

The MCP connector now also states the condition next to the prices at other supermarkets: "per
stuk bij 2 stuks" (per item when you buy 2). No action needed.

## 2026-12-30 · Addition

**Choose your supermarkets in the MCP connector.** `price_recipe` and `fetch` with a `schap:`
id now accept `retailers`: up to six names, for example `["Albert Heijn", "Jumbo", "Dirk"]`.

- `price_recipe` then returns the products of every chosen supermarket, instead of only the
  three cheapest.
- `schap:` shows only the chosen supermarkets, even if they are not among the six cheapest.
- If we find no regular price at a chosen supermarket, the answer says so. For Lidl we only
  have offers.
- Without `retailers` nothing changes. The REST API does not change either.

## 2026-12-30 · Documentation only

**Germany: an example, and the recipe route is now listed.**

- New example [`offers_germany.py`](examples/offers_germany.py): search the current offers
  of the German chains on `www.prijsprofeet.de`, with one request per chain. Aldi Süd works
  without a key, the other four need a free one.
- The description of the German server in `openapi.json` said that only the offer routes
  work there. `POST /api/v1/match/ingredients` (Pro and Business) works there too, and is now
  listed. The same goes for the text of the 403 on a route that is closed in Germany. Status
  codes and fields do not change.

## 2026-12-29 · Documentation only

**API terms version 1.24: the connector and your key.**

- Article 2 of the [API terms](https://www.prijsprofeet.nl/en/api-terms) now says that
  searching with the connector works without a key, and that some functions, such as pricing a
  recipe, require one. That does not apply on the platforms we designate, currently including
  Claude and ChatGPT.
- Article 6 says that attribution applies to every use of the connector, with or without a
  key. That was already the case; the reason given there no longer held.

## 2026-12-29 · Action needed

**The connector tool `price_recipe` needs an API key, except in Claude and ChatGPT.** If you
use it in your own agent, app or developer tool (such as Claude Code), send your key as the
header `X-API-Key`. A [free key](https://www.prijsprofeet.nl/en/api#gratis-key) is enough.

- `search`, `fetch` and `show_products` work without a key, as before.
- The REST API does not change.

## 2026-12-29 · Addition

**Error messages are now in English.** Some of the texts in `detail` were in Dutch, even if your
key is set to English, German or French. They are now in English on every host.

- Status codes and the structure of the response do not change.
- Messages about your plan (key expired, Pro or Business required) stay in the language of your
  key.
- If your code compares the literal text of `detail`, use the status code instead.

## 2026-12-29 · Documentation only

**The introduction of the spec now mentions Germany straight away.** The first sentence only named
the Netherlands and Belgium. It now says what the API offers per country: for Germany the
promotions of Aldi Nord, Penny, Aldi Süd, Denns BioMarkt and Netto (Scottie), requested per
chain, and the price of a recipe at Aldi Nord, Aldi Süd and Globus (Pro and Business). It also
says that one key works in all three countries. The README now lists Penny among the German
chains; it was missing there. The API itself does not change.

## 2026-12-29 · Documentation only

**The spec lists OKay among the Belgian chains.** OKay has had promotions on
`www.prijsprofeet.be/api/v1` since 29 December, so `retailer` can now also be `okay`, and you
can filter on it with `retailer=`.

- The promotions come from OKay's leaflet. It prints no barcodes, so `ean` is `null`. The
  brand is present on 164 of the 192 current promotions (29 December).
- OKay has no regular shelf prices, so it is not in `GET /api/v1/shelf-prices`.
- `card_required` is `Xtra`: OKay ties its leaflet promotions to the Xtra card or app.
- Leaflet prices can differ per store.

No existing field or endpoint changes. If you do not send `retailer=`, you get the OKay rows
automatically.

## 2026-12-28 · Addition

**`GET /api/v1/recalls`: no more duplicate notices, and an incomplete barcode is completed.**

- On 28 December the NVWA gave its notices a new id, so the Dutch list could contain the same
  notice twice. Every notice is now listed once, under the `id` it had first.
- Sometimes a Dutch notice leaves out the last digit of the barcode. We complete it when a
  chain sells that product under the same name and size. The barcode is then in `eans`, and
  `eans_complete` is `false`.

No action needed. More in [docs/terugroepacties.en.md](docs/terugroepacties.en.md).

## 2026-12-28 · Addition

**Recipe lines in Germany too: `POST /api/v1/match/ingredients` on `www.prijsprofeet.de`.**

- The route now also works on `www.prijsprofeet.de`, for Pro, Business and the Pro trial,
  with the same key. Lines are German there (`"500 g Mehl"`, `"1 Dose gehackte Tomaten"`) and
  the response has the same shape as in the Netherlands and Belgium.
- The response counts the chains we have shelf prices for: Aldi Nord, Aldi Süd and Globus.
  The other German chains are listed in `retailers_without_shelf_prices`.
- Measured on a blind set of 100 German recipe lines: for 85 lines the route found a product
  at one chain or more, and of the 209 main products it chose, 94.3% [90.2–96.7%] were right.
  Always read a total next to `lines_found` and `lines_total`.
  (Corrected: this first said "209 recipe lines".)
- This is the only paid route on the German storefront. `/shelf-prices`, `/match/ean` and
  `/price-history` stay closed there, and the product routes deliver per chain as before. A
  product photo is only included as a link to the chain itself.

No action needed. More in [docs/receptregels.en.md](docs/receptregels.en.md).

## 2026-12-28 · Addition

**`/api/v1/search` explains an empty result.**

- When a search finds nothing, the response has a new field, `promotions_only`. It says that
  this endpoint covers promotions only: no result means we found no matching promotion, not
  that the chain does not sell the product.
- `search_url` links to the same search on our site, which also shows regular prices where we
  have them. The field itself contains no prices.
- When there are results, or when you request everything with `q=*`, the field is `null`.

No action needed.

## 2026-12-27 · Documentation only

**API terms version 1.23: what happens after a Pro trial.**

- Article 5 of the [API terms](https://www.prijsprofeet.nl/en/api-terms) now says what the
  API already did: after the trial your key keeps working on the Free plan. It used to say
  that the key stopped on the end date.
- The deletion duty is more lenient. After the trial you only delete, within 14 days, the data
  you retrieved with the Pro features. Whatever is also part of Free, such as the promotions,
  you may keep for as long as you use the API on Free. If you move straight on to Pro or
  Business, you may keep everything for as long as that plan runs.
- Article 15 now also mentions our emails at the start and end of a trial.

The API itself does not change. No action needed.

## 2026-12-26 · Addition

**`POST /api/v1/match/ingredients` is out of beta.**

- Every Pro, Business and trial key can now use the route, without signing up for it in the API
  account. With a free key it remains a `403`.
- We promised in advance that the matcher would choose correctly for at least 90% of a blind
  set of lines we had not seen before, measured as the lower bound of the confidence interval.
  It achieved that in the languages the route knows: 94.5% on Dutch, 93.8% on Flemish and
  93.4% on French recipe lines.
- On `www.prijsprofeet.be` the lines may be in French, with `"line_language": "fr"`.
- The route cannot read English and German lines yet. Translate them into Dutch first,
  otherwise you will often get the wrong product.
- The contract and the daily limit stay the same. `price_recipe` in the MCP connector is no
  longer labelled beta.

No action needed.

## 2026-12-25 · Addition

**New: `GET /api/v1/recalls`, official product recalls. And `/search` and `/deals` get
`recall_url`.**

- `/recalls` returns the safety warnings of the last 90 days, updated every hour: on
  `www.prijsprofeet.nl` those of the NVWA, on `www.prijsprofeet.fr` those of RappelConso. Free
  and without a key, outside the SLA.
- Per notice you get the title, reason, barcodes, batch and best-before date where we could
  read them, and the link to the official notice. Filter by `ean` or `food`.
- `www.prijsprofeet.be` and `www.prijsprofeet.de` return a 404 rather than an empty list,
  because we do not have a source there yet that we are allowed to use.
- The Dutch list starts on 25 November 2026.
- `recall_url` on `/search` and the `/deals` routes is the link to the notice when it names the
  exact barcode of that product, for now only on `www.prijsprofeet.nl`. `null` does not mean
  that a product is safe: not every chain publishes barcodes.

**API terms version 1.22.** Articles 6 and 7 of the
[API terms](https://www.prijsprofeet.nl/en/api-terms) do not apply to the notices from
`/recalls`: you may store them and pass them on under the licence of the source (article 8).
The terms now also mention `prijsprofeet.fr`, which is not covered by the 99.5% (article 10).

See [Product recalls](docs/terugroepacties.en.md). Additive, no action needed.

## 2026-12-24 (2) · Addition

**`/shelf-prices`: filter by category, with the new field `unified_category`.**

- `category=zuivel-eieren` returns the regular prices of one category, at one chain
  (`retailer=`) or at all chains at once. These are the same categories as for the promotions;
  `GET /api/v1/categories` returns the list.
- `unified_category` is on every row. `overig` means that we could not place the product; that
  is the case for about 3% of the rows.
- Only on `www.prijsprofeet.nl`, because that is the only place where we have measured the
  classification: 97 out of 100 random products were placed correctly. Elsewhere the field is
  `null` and the filter returns a 422.
- An unknown category also returns a 422, not an empty list.
- The field is filled in the nightly run of 25 December; until then the filter returns nothing.
- `updated_at` does not move because of that first fill. So fetch your own copy once more if you
  want to store the field. If a category changes later, `updated_at` does move.

Additive, no action needed.

## 2026-12-24 · Addition

**The two sugar tags in `dietary_tags` are now also applied through the barcode.**

- If one chain writes "suikervrij" (sugar-free) in the name and another does not, both rows get
  the tag when they carry the same barcode. This concerns about 800 rows on `.nl` and `.be`.
- This only applies to `zonder-toegevoegde-suiker` and `minder-suiker`, on `/products`,
  `/search` and `/shelf-prices`. If the chains contradict each other, the tag is left out.
- Abbreviated names ("znd toeg. suiker"), cola light and Pepsi Max now get the tag too.
- The rows are filled in the next nightly run. `updated_at` on `/shelf-prices` then moves once
  on those rows.

No action needed.

## 2026-12-23 (6) · Documentation only

**`/shelf-prices`: the description in the spec matches what the API returns again.**

- Barcodes: only Aldi does not publish any. The text also named Ekoplaza and Hoogvliet, but
  there 97% of the rows now have an `ean`.
- `image_url` is filled for almost every product, not just at four chains.
- `retailer_category` and `retailer_category_path` now also mention Delhaize and Poiesz, and the
  path also PLUS.
- For a chain that charges a different price per store, the text points to `price_basis`.

The API itself does not change.

## 2026-12-23 (5) · Addition

**New: `POST /api/v1/stores/search`, supermarkets and drugstores nearby.**

- Send a postcode, or `lat` and `lon` (these are immediately converted to the nearest postcode
  centre and are not stored anywhere), with a radius of up to 25 km and `type` `supermarket`,
  `drugstore` or `all`.
- You get the stores nearest first, with OpenStreetMap id, address, `compared` (whether we
  compare that chain's prices) and `retailer`.
- Free and without a key, on every storefront.
- The store locations come from OpenStreetMap and fall under the ODbL, not under articles 6 and
  7 of the [API terms](https://www.prijsprofeet.nl/en/api-terms) (version 1.21, article 8). The
  full list per country is in [`winkellocaties/`](winkellocaties/).

New endpoint, no action needed.

## 2026-12-23 (4) · Addition

**`/shelf-prices?q=` finds a search term of several words in any order.**

- "gouda sneden" found nothing next to "Gouda | Jong | Sneden", because the term was searched
  for as one piece of text. Now a row also counts when every word is in the name.
- Rows with the whole term still come first, and everything you already found stays in; `total`
  can therefore be higher.
- With `lang=fr` the same applies to the French name, where the chain has one.

Additive, no action needed.

## 2026-12-23 (3) · Addition

**Two new values in `dietary_tags`: `zonder-toegevoegde-suiker` (no added sugar) and
`minder-suiker` (less sugar).**

- They are on `/products`, `/search` and `/shelf-prices`, and work as a filter with `dietary=`
  on `/search`.
- We adopt what the chain puts in the product name, such as "zero sugar", "0% suiker" or "30%
  minder suiker". Deliberately no value "sugar-free": apple sauce with "0% suiker" on the label
  still contains sugar from the fruit itself.
- "suikervrij", "zonder suiker" and "minder suiker" in `q` on `/search` switch the filter on;
  `keyword_filters` in the response says so.
- The rows on `/shelf-prices` are filled in the next nightly run of each chain, and `updated_at`
  then moves once on the products that get a tag.

Additive, no action needed.

## 2026-12-23 (2) · Addition

**The MCP connector accepts your API key, with its own daily limit.**

- Send your key as the `X-API-Key` header to `/api/v1/mcp` and your calls count towards your key
  instead of the allowance shared by all other agents. You can see the usage in your API account
  under `/mcp`.
- The connector keeps working without a key. New is a daily limit per sender, so that one script
  can no longer use up the whole shared allowance. Nothing changes in Claude and ChatGPT.
- API terms version 1.20: article 2 now says that the connector works without a key and accepts
  one. Nothing else changes about what you may or must do.

Additive, no action needed.

## 2026-12-23 · Action needed

**`/match/product` no longer fills in chains with a search by name.** This is the change
announced on 2026-11-21.

- A chain without a barcode, name, brand or private-label match now stays empty. A response can
  therefore have fewer rows, or none at all.
- Only the rows with `match_level == "fuzzy_text"`, `approx == true` and `confidence == 0.5` are
  gone. Rows matched on barcode, name, brand and private label remain, and so do the fields.
- Action: only if your integration relied on those filled-in rows.

## 2026-12-22 · Addition

**`/products` and `/search`: new field `card_required`.**

- Albert Heijn (in the Netherlands and Belgium), Delhaize and Colruyt state that all their
  promotions require a free loyalty card: the Bonuskaart, the SuperPlus card (which does not have
  to be registered in your name) and Xtra. `card_required` names that card on every promotion row
  of those chains: `"Bonuskaart"`, `"SuperPlus"` or `"Xtra"`.
- `null` means that the chain does not state this for all its promotions, not that a card is
  never needed.
- `price` remains the promotion price. Unlike `loyalty_price` this is not a member price:
  `loyalty_price` and `loyalty_program` do not change.
- Additive, no action needed.

## 2026-12-22 · Documentation only

**API terms version 1.19: backup and recovery in article 10.**

- Every night we back up all data to a second location, outside our server. If the server is
  lost completely, the API is back within a few hours on a new server, with the data of the last
  nightly backup (at most 24 hours old).
- The recovery time was measured: 45 minutes on 22 December 2026, starting from an empty server.
- An added commitment; nothing changes about what you may or must do.

## 2026-12-21 (3) · Action needed

**`POST /api/v1/match/ingredients` (beta): the same item counts once in the total.** When two
lines chose the same item at a chain, `total_price` counted it twice: "500 ml yoghurt" and
"300 ml yoghurt" became two one-litre cartons. Now such an item appears once in `total_price` and
`promo_total`, with the number of packs based on the combined quantity. A line without a comparable
quantity ("1 tl zout", 1 tsp salt) does not ask for more than its own pack, and a promotion is
calculated over the combined number: a multi-buy that is only reached together now counts.

The main product carries a new field `shared_with` with the `index` of the other lines that chose
the same item at that chain. `line_price` remains what a line costs on its own, so **`total_price`
is no longer always the sum of `line_price`**.

Measured in production: it did not occur within a single recipe. A weekly menu of 152 lines sent
as one list counted 28 to 35 items twice at each chain, together €49 to €94 too much per chain;
after the change that is gone.

**What you need to do:** if you recalculate the total from `line_price` yourself, also read
`shared_with` or use `total_price`. If you only read `total_price` and `promo_total`, you do not
need to do anything. This is a beta feature, so without the notice period of art. 16 of the terms.

## 2026-12-21 (2) · Documentation only

**Boni is no longer in the API.** The last Boni store closes on 23 December. Boni has not
published a folder since 14 December, so no Boni rows were coming in any more. The key `boni` is
no longer in the chain list of the spec. A request with `retailer=boni` on `/products` or
`/search` now gets it back in `retailer_filter.ignored`. The intro says "10+ Dutch supermarkets"
instead of "20+". No action needed, unless your integration always sends `boni`.

## 2026-12-21 · Addition

**`/shelf-prices`: Ekoplaza rows now carry an EAN.**
The regular prices of Ekoplaza had no `ean`; now 97% of the rows have one, so you can look them up
with `?ean=`. Products sold by weight have no barcode and keep `ean: null`. `updated_at` moved once
on every row that got an EAN (16 to 20 December). Additive, no action needed.

## 2026-12-20 · Addition

**`/shelf-prices`: page through with `cursor`, equally fast on every page.**
Every response now carries `next_cursor`. Pass it as `cursor`, with the same filters and
`page_size` and without `page`, and you get the next page, in the same order as with `page`. With
`page`, every request skips all the rows before it, so page 150 costs about 150 times page 1; with
`cursor` every page costs the same. If you walk through a whole chain or the whole collection,
`cursor` is the better choice. `next_cursor` is null on the last page and with `q` (a search by name
sorts by relevance). `cursor` together with `q` or `page`, or a cursor that does not come from this
endpoint, returns a `422`. The cursor is an opaque string: return it unchanged. `page` keeps working
the way it did.

```bash
curl -H "X-API-Key: $KEY" \
  "https://www.prijsprofeet.nl/api/v1/shelf-prices?retailer=plus&page_size=100"
# ... "next_cursor": "WzEsIDE3NjY..." }
curl -H "X-API-Key: $KEY" \
  "https://www.prijsprofeet.nl/api/v1/shelf-prices?retailer=plus&page_size=100&cursor=WzEsIDE3NjY..."
```

Additive, no action needed.

## 2026-12-20 · Addition

**`/shelf-prices`: the packaging as separate fields, and the size as the chain itself states it.**
`pack_count`, `unit_content` and `net_content` split `quantity` where the text names the parts
("6 x 1 L" is 6 times 1000 ml, 6000 ml together; "4 x 6 x 330 ml" is 24 pieces); `unit_content` and
`net_content` are an amount with a unit (`g`, `ml` or `stuk`, meaning piece). "500 g" only gets
`net_content`, never a count of 1: it could be four cups of 125 g. `package_type` is there where the
chain names the packaging per item (currently Jumbo and Hoogvliet), from a fixed set: `bag`, `bar`,
`bottle`, `box`, `bucket`, `can`, `crate`, `cup`, `jar`, `multipack`, `net`, `pack`, `punnet`, `roll`,
`tray`, `tub`, `tube`. `quantity_source` is the size as the chain's field stated it, before our
corrections, and `quantity_derived` says whether `quantity` differs from it. `ean_sku_count` says how
many of the chain's items carry the same EAN: Albert Heijn puts a single bottle and the 6-pack under
one EAN, and then `shelf_id` is the key of the pack. Also on `/shelf-prices/{retailer}/{shelf_id}`.
On the first night `updated_at` moves once on the rows that get packaging or a corrected size.
Additive, no action needed.

## 2026-12-20 · Addition

**`POST /api/v1/match/ingredients` reads French recipe lines on www.prijsprofeet.be (beta).**
With `"line_language": "fr"` in the body, every line is first translated into Dutch, because the
products are searched by their Dutch name: "2 c. à soupe d'huile d'olive" becomes "2 el olijfolie".
`line` in the response remains the line as you sent it, `interpreted.terms` shows the translation.
Without the field nothing changes; on www.prijsprofeet.nl `fr` returns a 422. Measured on 150 French
lines from a partner: in 231 of 235 cases the translation finds the same product as the Dutch line.
Additive, no action needed.

## 2026-12-18 · Addition

**New: `GET /api/v1/retailers`, the supermarkets of this storefront with the key that `retailer=` expects.**
Free and without a key. Per chain you get the key (`retailer`), the name visitors see, the path on the
site (`url_slug`), the country, the coverage (`coverage`, `regions`), the number of current promotions
(`active_promotions`), whether we have regular prices for it (`shelf_prices`), whether the chain
publishes barcodes (`publishes_ean`) and whether its promotions can be part of a comparison
(`comparable`). Use it for a selection list instead of a fixed list: chains come and go, and every
storefront has its own chains (www.prijsprofeet.nl the Dutch ones, www.prijsprofeet.be the Belgian
ones). It is not open on www.prijsprofeet.de. Additive, no action needed.

## 2026-12-18 · Addition

**Colruyt and Bio-Planet: a discount from a minimum number of items is now in `multi_buy_quantity` and `multi_buy_price`.**
With "-25% vanaf 2 stuks" (25% off from 2 items) `price` already was the price per item from 2 items,
but the minimum was only in `promotional_text`, so the price read as that of a single item. Now
`multi_buy_quantity` is that minimum and `multi_buy_price` is what that minimum costs; after that the
discount applies to every further item. With tiers ("-15% vanaf 2 stuks, -25% vanaf 4 stuks") they
belong to the deepest tier, just like `price`. `price` does not change. Applies on
www.prijsprofeet.be to `/products`, `/search` and `/match/*`; the rows are filled in the next nightly
run of each chain. Additive, no action needed.

## 2026-12-18 · Addition

**German promotions: Penny added on `www.prijsprofeet.de/api/v1`, with a free key.**
`retailer=penny` works on the same routes as the other German chains: `GET /api/v1/search`,
`/products`, `/products/changes` and `/products/retailer/penny`. Like Aldi Nord, Netto (Scottie) and
Denns BioMarkt, Penny requires an `X-API-Key`: without a key you get a `401` that points to the free
key. These are the weekly promotions (about 250 per week), without EAN; the week runs from Monday to
Saturday, so on Sunday there is sometimes nothing yet. A product photo is only included as a link to
Penny itself. Additive, no action needed.

## 2026-12-18 · Addition

**New field `price_basis` on `/shelf-prices` and `/match/*`: does the price apply to one store or to the whole chain?**

- Some chains charge a different price per store, and for those we read the price of one store
  (Colruyt: Colruyt Ninove; HIT: HIT-Markt Siegburg). On those rows `price_basis.scope` is `store`,
  with the name of the store in `price_basis.store`. All other rows have `chain`: one price that the
  chain publishes for all its stores, online or in its folder.
- The field is on `/shelf-prices` (list and single row), `/match/ean`, `/match/product` and
  `/match/compare`. Show it next to a price if that matters to your users, for example in a
  comparison. Additive: nothing disappears.

**API terms version 1.18: a record of evidence after your plan ends.**

- If you showed prices to your users, you may keep a record after your plan ends of what you showed
  (which price, from which chain, when and where), for up to 2 years after the end. Only as evidence in
  a complaint, inspection or dispute; not for reuse, publication or passing on. Not after a trial and
  not after termination for breach of the terms. This is an exception to the deletion duty in article
  7. It only adds rights.

## 2026-12-17 · Documentation only

**The intro of the spec says that the data reflects what is online.**

- The prices and products are what the chain publishes online (webshop, app, feed or folder). In the
  store a price can differ, and a product that is only available in the store is not included. The API
  itself does not change.

## 2026-12-17 · Addition

**`/shelf-prices`: with `lang`, `q` also searches the French name.**

- With `lang` set to a language that reads a chain's French name (on www.prijsprofeet.be `fr`, `de` and
  `en`), `q` also searches that French name, ignoring accents: "creme fraiche" finds "Crème fraîche".
  A French term such as "lait" or "fromage" previously only found rows whose Dutch name happened to
  contain it.
- Without `lang` the response is the same as before.

**`/products/changes` accepts `lang`, and a changed French product name gives an `upsert`.**

- With `lang` (`nl`, `fr`, `de` or `en`, limited to the languages of the host) every `upsert` carries
  the product in that language, just like `/products`. Without `lang` nothing changes in the response.
- The feed now also takes into account the French name that a chain publishes: if only that changes, the
  row gets an `upsert`.
- At the rollout (17 December, 08:30 Dutch time) every row on every storefront, including
  www.prijsprofeet.nl and .de, got a one-off `upsert` (more than 22,000), also without `lang`, because
  the field is now part of the comparison. Those rows are otherwise unchanged; you can ignore them or
  simply process them again. This entry previously said that only the Belgian rows with a French name
  would get an `upsert`: that was incorrect.

## 2026-12-16 · Addition

**`/shelf-prices`: Ekoplaza shelf prices get an `ean`.**

- Until now Ekoplaza supplied no EAN on shelf prices (`ean` was `null`). We now retrieve it through the
  chain's product data, spread over several nights (at most 1,500 rows per night), so coverage grows
  over the coming days. Products without a GTIN, such as items sold by weight, keep `ean: null`.
- A row that gets an EAN also gets a new `updated_at`, once per row. If you synchronise incrementally,
  you will therefore see many Ekoplaza rows over the coming nights.
- The older line in this archive saying that `ean` is always `null` for Ekoplaza on `/shelf-prices` no
  longer applies.

**`/match/ingredients` (beta): the current promotion on the chosen product, and a second total `promo_total` per chain.**

- Every product gets a `promo` block if there is a promotion on the same item: the promotion price per
  item, what the line costs with it (`line_price`), `applied`, the mechanism, the promotion label,
  `multi_buy_quantity`/`multi_buy_price`, the end date (and whether it is estimated) and
  `promo_group_id`.
- Per chain, next to `total_price` (always the shelf price), there is now `promo_total`, the same basket
  with the promotions, and `lines_with_promo`. The choice of product does not change.
- Only promotions that apply to everyone and are cheaper than the shelf price; a loyalty card price, an
  online-only promotion and a combination across lines do not count.
- A multi-buy only counts for full bundles: if the line buys fewer, the block is there with
  `applied: false` and the shelf price applies.
- `valid_until` of the response no longer falls after the end of the promotion that expires first.
- Additive, no action needed.

## 2026-12-16 · Addition

**Private-label equivalents: a multipack next to a single pack with a much higher price no longer counts as the same product.**

The rule for private-label equivalents compares the total content, so a tray of 6 x 33 cl (1.98 L) and
a 2 L bottle counted as the same size.

- If exactly one side states its pack as "N x M" and the regular price of one side is 1.4 times that of
  the other or more, the pair is no longer an equivalent. For a current promotion the original price
  counts.
- Measured on the private-label pairs of 16 December: well over three quarters of such pairs were a
  different product.
- Consequence: `/private-label-equivalents` returns a few dozen fewer pairs (out of more than 13,000 in
  the Netherlands), and `/match/product` no longer shows those pairs as a private-label equivalent.
- Fields and behaviour otherwise stay the same.

## 2026-12-15 · Addition

**New field `deposit` on `/shelf-prices` and `/products`: the deposit on the sales unit.**

`deposit` is the amount in euros for the whole sales unit as the chain itself states it: a bottle, a
4-pack and a crate each have their own amount.

- It is never included in `price` or `unit_price`: it comes on top.
- `0` means that the chain says there is no deposit.
- `null` means that the chain says nothing, not "no deposit".
- Through our sources only two Dutch chains (one of them only on promotions, and not for every drink) and
  a few German chains provide it. The other chains only show the deposit in the shopping basket, so there
  the field is `null`. In Germany most drinks in single-use bottles and cans carry a deposit by law, even
  where a chain does not mention it.
- There is no separate flag for "included in the price": where the field is filled, it comes on top.
- `deposit` counts towards `updated_at` on `/shelf-prices`: a first amount (including `0`), a different
  amount or an amount that disappears moves `updated_at`, `null` to `null` does not. A chain that states a
  deposit on almost every row (Poiesz) therefore gives almost all its rows a new `updated_at` once, in the
  nightly run of 2026-12-16.

## 2026-12-14 · Addition

**New parameter `lang` on every endpoint with product rows.**

`lang` (`nl`, `fr`, `de` or `en`) is now on `/search`, `/suggest`, `/filter-stats`, `/categories`,
`/deals/*`, `/products` (list and detail), `/products/{id}/price-history`, `/match/*`, `/shelf-prices`
and `/private-label-equivalents`.

- The product name becomes the name that the chain itself publishes in that language (in Belgium several
  chains publish French names). A chain without a name in that language keeps the Dutch name.
- Promotion labels are translated, and on `/categories` the category names.
- Codes and slugs (`unified_category`, `promotion_type`, `unit`, `dietary_tags`) never change.
- Only the languages of the host you call: `.nl` knows nl and en, `.be` nl, fr, de and en, `.de` de and
  en. Any other language is a 422.
- The response carries a `Content-Language` header. When searching, the search term is also matched in
  that language.
- Without `lang` every response is the same as before.
- Not translated: `/products/changes` and `/shelf-prices/history`.

## 2026-12-10 · Documentation only

**`/products/changes`: how to verify a full walk.**

The list routes (`/products`, `/products/promotional/all`) paginate over live data and have no snapshot
or version id. If a promotion is added or removed during your walk, rows can shift between pages and an
unchanged row can be skipped, without an event for it. The description now gives the check: first request
a `cursor`, walk through the pages (per `retailer`, `page_size=100`), then request `/products/changes`
with that cursor and require that there are no changes for your scope and that the number of unique
`product_id`s equals `total`. If there are changes, repeat the walk for that chain. A change only appears
after the next comparison, so repeat the check after about ten minutes.

It is a verified walk, not a transactional snapshot. The API itself does not change.

## 2026-12-10 · Addition

**`/shelf-prices`: new field `dietary_tags`, the dietary characteristics of the product.**

`dietary_tags` is a list with `bio` (organic), `glutenvrij` (gluten-free), `lactosevrij` (lactose-free),
`vegan` and `vegetarisch` (vegetarian), with the same meaning as on the promotion rows. Explicit labels
only: what the chain itself says (Albert Heijn provides them as icons and properties) plus the same words
in name and brand, never derived from the category. An empty list means that we found no label, not that
the product lacks the characteristic. A change moves `updated_at`.

Existing fields and behaviour stay the same. The values arrive with the nightly run of each chain.

## 2026-12-10 · Addition

**`/shelf-prices`: new filters `updated_since`, `shelf_id`, `last_seen_since` and `last_seen_before`, and a new field `updated_at`.**

`updated_at` says when a published field of the row last changed: price, name, brand, EAN, pack size, unit
price, Nutri-Score, drained weight, storage form or category. An ordinary nightly observation does not
count, nor does a different photo or product link; a value that disappears does. `price_changed_at`
remains as a separate field. Rows from before this field start at their `price_changed_at`.

- `updated_since`: only rows whose `updated_at` is at or after that moment; can be combined with
  `retailer` and a list of `ean`.
- `shelf_id`: one item id or up to 100 separated by commas, with exactly one `retailer` (an id is only
  unique within a chain). For items without an EAN.
- `last_seen_since`: only rows that we have observed since that moment, in other words which unchanged
  prices were confirmed after the nightly run.
- `last_seen_before`: rows that we have not seen since that moment, an indication that an item is no
  longer in the range. At a chain with a partial sweep such a row may still be on sale.

Existing fields and behaviour stay the same. `updated_at` is filled with the nightly run of each chain.

## 2026-12-07 · Addition

**New: `GET /shelf-prices/{retailer}/{shelf_id}`, one shelf row by the chain's item id.**

With `retailer` and `shelf_id` of a row from `/shelf-prices` you retrieve exactly that row, with the same
fields as in the list. Useful for refreshing a product you already have without searching. For Pro,
Business and trial, with the limit of your plan. A 404 means that the chain has not shown this item in the
last 60 days; a 503 is an outage and says nothing about the item. Existing routes and fields stay the
same.

## 2026-12-06 · Documentation only

**`retailer_category_path`: the description mentions Poiesz and Ekoplaza.**

Both chains now fill the path too (Poiesz with main category, subcategory and sub-subcategory and their
ids, Ekoplaza with one level). The values arrive with the nightly run of each chain.

## 2026-12-06 · Addition

**`/shelf-prices`: new field `retailer_category_path`, the whole category path with ids.**

`retailer_category_path` gives the chain's category path from root to leaf, as a list of levels with an
`id` and a `name`. An `id` is the chain's own id, as text, and `null` where the chain does not provide one.
The existing `retailer_category` remains the same information as a single text. Chains with a tree provide
a path; at other chains it is `null`. At some chains there is only an id on the last level, at others there
are no ids.

Existing fields stay the same. The values arrive with the nightly run of each chain.

## 2026-12-06 · Addition

**`/shelf-prices`: `storage_form` is `fresh`, `shelf_stable` or `frozen`, and now also fills `frozen` from the chain's category.**

`storage_form` (introduced yesterday, in use for less than a day) uses English codes instead of `vers`,
`houdbaar` and `diepvries`, like `loyalty_benefit`: the API is documented in several languages and a code
reads the same in every language. Where a chain's own category is the freezer section, the value is now
also `frozen`, at Dirk, DekaMarkt, PLUS, Poiesz, SPAR, Vomar, Aldi, Colruyt and Bio-Planet. A value that the
chain itself provides always wins; we never guess from the name. Yesterday's Dutch values disappear with
the nightly run of each chain.

## 2026-12-05 · Addition

**`/shelf-prices`: new field `storage_form`: fresh, shelf_stable or frozen.**

`storage_form` says how a product is stored: `fresh`, `shelf_stable` or `frozen`. We only adopt it where
the chain itself says so and never guess it from the name. One chain provides all three (for about two
thirds of its range), a second `fresh` and `frozen`. At other chains, and where the source says nothing, it
is `null`; that does not mean that a product has no storage form. Non-food is `null`.

Existing fields stay the same. The values arrive with the nightly run of each chain.

## 2026-12-05 · Addition

**`/shelf-prices`: `retailer_category` now also at Dirk, DekaMarkt, Vomar, Colruyt, Bio-Planet and PLUS.**

The field added on 5 December is now filled by more chains. Dirk and DekaMarkt supply the department (the
same as `retailer_category` on their promotions), Vomar "Department/Main group", Colruyt and Bio-Planet
their main category and PLUS the category from its feed. Delhaize and the German Aldis still return `null`.
Nothing changes in existing fields; the values arrive with the nightly run of each chain.

## 2026-12-05 · Addition

**`/shelf-prices`: new field `drained_weight`, the drained weight in grams.**

For jars and tins, the price per kilo in `unit_price` is the price per pack size, not per drained weight.
`drained_weight` gives the drained weight in grams as the chain itself states it. Only Jumbo supplies it,
for about 3% of its range (22% of the tinned and jarred food); at other chains it is `null`. We only show it
when it is smaller than a pack size that consists of a single weight: for products without a drained weight
Jumbo puts the net weight in that field, and for "4 x 140 g" the total, and that is not a drained weight.
So `null` does not mean that a product has no drained weight.

Existing fields stay the same. The values arrive with Jumbo's nightly run.

## 2026-12-05 · Addition

**`/shelf-prices`: new fields `retailer_category` and `private_label`.**

`retailer_category` is the category as the chain itself names it, with the same name and meaning as on the
promotions. The strings differ per chain and are not comparable with each other; where a chain does not
publish a category, or we do not read it yet, the value is `null`. Where the chain has a tree of categories,
it holds the main category and the level below it ("Main category/Subcategory"), without theme and seasonal
categories. `private_label` says whether it is the chain's own brand, derived from brand and chain with the
same rule as on the promotions; `null` at chains that give no signal for it.

Both are purely additional: existing fields stay the same. The chain category arrives with the nightly run
of each chain.

## 2026-12-03 · Documentation only

**`POST /match/ingredients`: the README now states the measured precision on Belgian lines.**
It used to say "not measured yet". Two blind sets of 50 Belgian recipe lines (2 December) gave 89.7%
[84–93%] and 92.4% [88–95%] for the main product; the API itself does not change.

## 2026-12-02 (3) · Addition

**`/shelf-prices?q=`: the row that is your search term itself now comes first.** `q` is a plain text search
on the name, without relevance: "AH Appels" also found "AH Appelsap" and "AH Appelstroop", and the exact name
was often not at the top because the order only knew `last_seen`. Rows whose name equals `q` (upper or lower
case does not matter) now come first, then rows that start with it as a whole word ("AH Appels 1 kg"), then
the rest. Within those groups the order stays as it was. The same rows are returned and `total` does not
change, only the order; paging through still returns every row exactly once. If you are looking for an exact
product, use `ean`: a barcode is the only certain key. Without `q` nothing changes. The description of `q` in
the spec states this order.

## 2026-12-02 (2) · Addition

**New field `loyalty_benefit`: is a member price a checkout price or a credit on the card?** `loyalty_price`
did not mean the same at every chain. With Lidl Plus and the German apps you pay that price at the checkout
with the programme. With the Intermarché card (BE) you pay the regular price at the checkout and get the
difference as credit on your card, for a next purchase. Every row with a `loyalty_price` now carries
`loyalty_benefit`: `checkout_price` or `card_credit`, and `null` if there is no member price. Do not count a
`card_credit` as a discount on this purchase. At Intermarché `loyalty_price` is the price per item after the
credit, at the number of items that `promotional_text` requires ("2de aan -50% NAAR KEUZE", second item at
half price). The field is on `/products` and `/search`; `loyalty_price` and `loyalty_program` remain
unchanged, and the description of `loyalty_price` in the spec no longer mentions only Lidl Plus. On
`/products` the values arrive with the nightly run of each chain, on `/search` after the next full reindex.

## 2026-12-02 · Action needed

**Aldi (BE): a promotion "2de aan -X%" (second item at X% off) no longer carries bundle fields.** With "2de aan
-50 %" and similar promotions Aldi states the price of the pack of two: an avocado of `2 x 1 st.` is listed at
€1.93, and that is what you pay for both (€1.29 plus half). We put `multi_buy_quantity` 2 and
`multi_buy_price` €3.87 next to it, as if it were two packs, and `promotion_type` was `one_plus_one`. On those
rows the bundle fields are now `null` and `promotion_type` is `percentage`; `price`, `original_price` and
`quantity` do not change. Measured, this affects 27 current rows at Aldi (BE). If your integration read
`multi_buy_price` as the price of the promotion, read `price` instead. The same rule already applied to "N+M
gratis" (N+M free). The values arrive with the nightly run.

## 2026-12-01 · Addition

- `POST /api/v1/match/ingredients` (beta) now also works on `www.prijsprofeet.be`, with the Belgian chains. The matcher has been measured for Dutch recipe lines; the Belgian precision has not been measured yet, and the beta says so.
