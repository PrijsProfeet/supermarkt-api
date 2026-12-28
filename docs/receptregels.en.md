# Recipe lines to shelf products

[Nederlands](receptregels.md) · **English** · Back to the [README](../README.en.md).

Want to know what the ingredients of a recipe or a shopping list cost at each chain? Send
the lines in one request. For each line and chain you get the product that fits best, at
its regular shelf price, plus two alternatives:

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

Shortened to one line and one chain; prices of 5 November 2026.

**The Netherlands and Belgium.** It works on both storefronts: `www.prijsprofeet.nl` returns
the Dutch chains, `www.prijsprofeet.be` the Belgian ones (`"country": "be"`, including
Colruyt, Albert Heijn (BE), Delhaize and Aldi (BE)). On `www.prijsprofeet.be` the lines
may also be French: send `"line_language": "fr"` along (on `www.prijsprofeet.nl` that
returns a `422`).

**Germany.** Since 28 December 2026 the route also works on `www.prijsprofeet.de`
(`"country": "de"`), with Aldi Nord, Aldi Süd and Globus. Lines are German there
(`"500 g Mehl"`, `"1 Dose gehackte Tomaten"`); you do not need to send `line_language`.
It is the only paid route on the German storefront, and a product photo is only included
as a link to the chain itself.

**Measured.** On blind sets of recipe lines we had not seen beforehand, the route chose the
right main product for 94.5% of Dutch, 93.8% of Flemish and 93.4% [90.1–95.6%] of French
lines, and on `www.prijsprofeet.de` for 94.3% [90.2–96.7%] of German lines (December 2026). Still always read a total next to `lines_found` and `lines_total`.

**Lines are in the storefront's language.** Dutch on `www.prijsprofeet.nl` and
`www.prijsprofeet.be`, German on `www.prijsprofeet.de`. The route cannot read English lines
yet, and German ones only on the German storefront: translate such lines yourself first,
otherwise you often get a wrong product. A line is text (`"500 g spaghetti"`, `"1 blik tomatenblokjes"`) or an
object shaped like schema.org `PropertyValue`: `name`, `value`, `unitCode`, plus optional
`note` (not searched) and `optional`. As `unitCode` use `GRM`, `KGM`, `MLT`, `LTR` or `H87`
(pieces), or the kitchen measures `el`, `tl` and `snufje`. Put any other measure in the name
with `H87`: `{"name": "tenen knoflook", "value": 4, "unitCode": "H87"}`. An unknown
`unitCode` returns a `422` that names the line.

**How we count.** For a weight, volume or number we pick the pack closest to the amount
asked, rounded up to whole packs (`packs`). A kitchen measure (`el`, `teen`, `takje`,
`snufje`) says nothing about what you buy: then we take the smallest pack once, and
`amount` is `null`. So "4 tenen knoflook" is one pack of garlic. Without the word "tenen"
we read 4 pieces of garlic.

**Running promotions.** If a promotion runs on the picked item, it is shown alongside in a
`promo` block, and next to `total_price` (always the shelf price) each chain has a second
total `promo_total`, plus `lines_with_promo`. Which product is picked does not change. Only
promotions that apply to everyone and are cheaper than the shelf price: a loyalty-card price
and an online-only promotion do not count. A multi-buy ("1+1 free", "3 for € 5") only counts
for full bundles; if the line buys fewer, the block is there with `applied: false`, and
`multi_buy_quantity` and `multi_buy_price` say what it costs at that quantity. A combination
across lines is not counted (`promo_group_id` is included), and chains without shelf prices
are not included, not even with their promotions. `valid_until` does not fall after the end
of the first promotion to expire.

**Is this pack bigger than I need?** That is your call, with `pack_size`: the pack size as
a number, in the same unit as `interpreted.amount`, and `null` when the chain states no
readable size. Divide it by the amount asked for and pick your own threshold. We attach no
flag of our own, and that is a measurement: over 1,643 products reviewed by test partners, a
pack is at least twice the amount asked for in 55% of cases, and nine times out of ten that
is simply the normal pack — a litre of sunflower oil for 15 ml is how oil is sold. A warning
from us would therefore sit on more than half of your lines and be wrong most of the time.

**A form that needs a machine is dropped.** A line asking for coffee or espresso returns no
capsules, cups or pads, and no ready-to-drink coffee with milk or sugar; ground coffee,
instant coffee and beans stay, and so does a can without sugar and without milk. If the line
itself asks for that form ("20 koffiecapsules"), you do get it. The same holds for bread: a
line asking for bread returns no baguette or roll unless you ask for one.

**The total** per chain is the sum of `line_price` over the lines found. Always read it next
to `lines_found` out of `lines_total`: a total over 7 of 12 lines is not a basket price.
Optional lines and what is not for sale (`"status": "not_for_sale"`, such as tap water) do
not count. Chains without shelf prices are in `retailers_without_shelf_prices`.

**Limits.** At most 50 lines per request and 10,000 distinct lines per key per day. The
same line twice in one request counts once; it appears twice in the answer and the total.
Whether you send lines in one request or one by one makes no difference to the daily limit.
One request is faster, though, and the per-minute limit counts requests.

**Caching.** Prices are refreshed every night. An answer stays valid until `valid_until`:
cache it until then, per recipe. That way you pay per recipe, not per visitor.

**Privacy.** A list can say something about a person. Send the lines only in the body, from
your server. We do not store them and they appear in no log. We only count how many.

For Pro and Business, and for a Pro trial, without sign-up. With a free key the route
returns a `403`.
