# MCP connector

[Nederlands](mcp.md) · **English** · Back to the [README](../README.en.md).

Besides the REST API there is an **MCP server** for AI assistants and agents. Searching
works without a key and without registration; `price_recipe` needs a
[free key](https://www.prijsprofeet.nl/en/api#gratis-key) outside Claude and ChatGPT.

| | |
|---|---|
| Netherlands | `https://www.prijsprofeet.nl/api/v1/mcp` |
| Belgium | `https://www.prijsprofeet.be/api/v1/mcp` |
| Germany | `https://www.prijsprofeet.de/api/v1/mcp` |
| Transport | Streamable HTTP, POST only (a GET answers `405`) |
| Authentication | not needed to search; an API key (`X-API-Key`) for `price_recipe`, except in Claude and ChatGPT |

The host decides the country, as with the API. Building an agent or assistant on it? The
address, an example call and the line to the API are at
[prijsprofeet.nl/en/agents](https://www.prijsprofeet.nl/en/agents/). To add it as a user
in Claude or ChatGPT, see the steps (in Dutch) at
[prijsprofeet.nl/chatgpt-en-claude](https://www.prijsprofeet.nl/chatgpt-en-claude/); it
is listed in the directory of Claude (Netherlands, Belgium and Germany) and ChatGPT
(Netherlands and Belgium).

**How to add it** (Netherlands; swap the address for Belgium or Germany):

```bash
# Claude Code
claude mcp add --transport http prijsprofeet https://www.prijsprofeet.nl/api/v1/mcp
```

```json
// Cursor: .cursor/mcp.json (or ~/.cursor/mcp.json)
{ "mcpServers": { "prijsprofeet": { "url": "https://www.prijsprofeet.nl/api/v1/mcp" } } }
```

If your agent makes many calls, send your [free API key](https://www.prijsprofeet.nl/en/api#gratis-key).
You get your own daily limit and do not share it with other agents; the usage is in your
[API account](https://www.prijsprofeet.nl/api-account/?lang=en) under `/mcp`.

```bash
claude mcp add --transport http prijsprofeet https://www.prijsprofeet.nl/api/v1/mcp \
  --header "X-API-Key: YOUR_KEY"
```

In Claude and ChatGPT you add it as a user through the directory. ChatGPT is not a
one-liner: the app is only used when you pick it in the conversation (@PrijsProfeet).

**What it is for.** The connector answers a user's question: where a product is on
offer this week, where it is cheapest right now, what it normally costs. The answer is
short text (in Dutch) with a link to the page it came from, not raw rows, not EANs and
not full price series. **If you are building your own product or app, use the
[REST API](../README.en.md#getting-started)**; the connector is not a keyless route to the same data.

**Tools**

| Tool | What |
|---|---|
| `search` | Search by product or brand name. Returns brand pages and products, each with an `id`. An EAN is not accepted as a query. |
| `fetch` | Fetch a result by its `id`. |
| `show_products` | The same products as cards with a photo, for clients that show a widget. Netherlands and Belgium only. |
| `price_recipe` | The ingredients of a recipe: per supermarket the total, with how many ingredients were found. At most 20 lines per call, Netherlands, Belgium and Germany only. Lines in Dutch, in Belgium also in French, in Germany in German. Needs a key outside Claude and ChatGPT. |

| Id | Returns |
|---|---|
| `merk:{slug}` | A brand's offers, running ones first, then upcoming ones, each cheapest first |
| `merk:{slug}:{n}` | Page `n` of those; the answer names the id of the next page as long as there are more |
| `product:{id}` | Price, validity, lowest promotional price of the past six months, and the price at other supermarkets |
| `schap:{zoekterm}` | Per supermarket the cheapest regular price, also without a promotion |

Use the ids that `search` returns; building them yourself works, but the format may
change. An ended promotion returns an answer saying so (with the regular price if the
chain still charges one), an unknown id returns an error.

**Choosing supermarkets.** With `price_recipe`, or with `fetch` and a `schap:` id, you can
pass `retailers`: up to six names, for example `["Albert Heijn", "Jumbo"]`. Without it,
`schap:` shows the six cheapest supermarkets and `price_recipe` the products of the three
cheapest. A name we do not know, and a chosen supermarket without a regular price, are
mentioned in the answer.

**Limits.** Without a key there is a daily limit per sender, within a daily limit that all
third-party agents share. With a key you have your own daily limit, according to your
plan. When a limit is used up, the answer says so and what you can do.

**Attribution.** Every answer carries a source line with a link; keep it when you show
the answer to a user. The [API terms](https://www.prijsprofeet.nl/en/api-terms) apply
here too.
