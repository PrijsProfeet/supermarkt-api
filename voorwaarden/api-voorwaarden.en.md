<!--
Gegenereerd uit app/templates/seo/api_voorwaarden.html door
scripts/maintenance/export_api_terms.py. Niet met de hand bewerken.
-->

> **Archive copy of the English translation.** This translation is for
> information only. If it differs from the Dutch text, the Dutch text prevails:
> <https://www.prijsprofeet.nl/api-voorwaarden>. This file keeps every version as a commit, so you can read what
> applied on an earlier date: see the [history of this file](https://github.com/PrijsProfeet/supermarkt-api/commits/main/voorwaarden/api-voorwaarden.en.md).

# API terms

> This translation is for information only. If the translation and the Dutch text differ, the Dutch text prevails. Read the [governing Dutch text](https://www.prijsprofeet.nl/api-voorwaarden).

Version 1.24, 29 December 2026

> **Summary.** You may use our data to build your own product. You may not use it to build a copy of our database, you may not resell the raw data, and after a trial period you delete the Pro data; after a subscription you delete all stored data. Price data is indicative; check with the retailer.

## 1. Who we are

The PrijsProfeet API is offered by **Better Call Birdman**, a sole proprietorship (eenmanszaak) registered with the Dutch Chamber of Commerce under number **84948396** ("PrijsProfeet", "we", "us"). In these terms you ("you", "customer") are the party that uses the API.

We may transfer this agreement, with all rights and obligations, to a legal entity in which the owner of Better Call Birdman holds control, for example a B.V. that continues the API. By taking a key or using the API you already agree to this now (section 6:159 of the Dutch Civil Code). We will let paying customers know of such a transfer by email at least **30 days** in advance, with the new name and the KvK number. If you do not agree, you may cancel with effect from the transfer date. Your plan, your key, your price and these terms continue unchanged on the transfer.

## 2. What these terms apply to

These terms apply to **all** access to the API at `prijsprofeet.nl/api/v1/*`, `prijsprofeet.be/api/v1/*`, `prijsprofeet.de/api/v1/*` and `prijsprofeet.fr/api/v1/*`, with or without an API key, paid or free. They do not apply to ordinary use of the website; our [disclaimer](https://www.prijsprofeet.nl/disclaimer) applies to that. Where these terms differ from the disclaimer, these terms prevail as far as the API is concerned.

This also applies to the MCP connector at `/api/v1/mcp`, with which assistants and agents request our data as answer text. Searching with the connector works without a key. For some functions, such as pricing a recipe, we require an API key, except on the platforms we designate for this (currently including Claude and ChatGPT). If you send an API key, the usage belongs to that key and its own daily limit applies.

Our [privacy policy](https://www.prijsprofeet.nl/privacy) **does apply to both**: article 8 of it describes exactly which data we process about API customers and how long we keep it. See also article 15 below.

You accept these terms:

- **Free (without key):** by using the API. There is no registration, so use counts as acceptance.
- **Free (with key):** by requesting a free key on the [API page](https://www.prijsprofeet.nl/api). The form links to these terms, and the email with which you collect the key links to them again, so you can read them before you have the key.
- **Trial, Pro and Business:** by putting the API key into use. We include these terms with the email in which you receive the key, before an invoice follows.

## 3. The plans

| Plan | Access | Limit | Commercial use | Attribution | SLA |
|---|---|---|---|---|---|
| **Free** without key | Public endpoints, no key needed | 30–120 req/min **per endpoint**, per IP address | Yes | Required | No |
| **Free** with key | The same endpoints; free key available on request | 150 req/min **on your key** instead of your IP address | Yes | Required | No |
| **Trial** | Everything in Pro, temporarily | 300 req/min | No, evaluation only | Required | No |
| **Pro** | + `/match/*`, `/shelf-prices` and `/price-history` | 300 req/min | Yes | Not needed | No |
| **Business** | Everything in Pro, + `/shelf-prices/history` and `/private-label-equivalents` | up to 1,000 req/min | Yes | Not needed | Yes, see article 10 |

Current prices are on the [API page](https://www.prijsprofeet.nl/api). Prices exclude VAT.

**About the limits.** Without a key we count per endpoint and per IP address; with a key we count on the key. If you build server-side, your whole user base would otherwise share one IP limit. That is exactly why the free key exists. The numbers given are the limits we apply today; we may adjust them if the load requires it. For paying customers we do not lower them without the notice period of article 16.

## 4. Your API key

A key is personal to you or your organisation. The following applies:

- **Keep it secret.** Do not put it in client-side code, a public repository or an app that you ship to end users. Whoever has the key can use it.
- **We attribute traffic under your key to you.** Even if someone else uses it. If you suspect your key has leaked, request a new one or let us know.
- **A new key replaces the old one.** If you request a free key again with the same email address, we rotate a new one for you and the old one stops working immediately. We show a key **once**: we only store a hash ourselves and cannot show it again.
- **We do not rotate paid keys through the form.** That could break a running integration. Contact us for that.
- **We may revoke a key** in accordance with article 12. A revoked key does not come back to life by requesting a key again.

## 5. Trial period

On request we give a **trial period of 14 days** with Pro functionality, free of charge and without payment details. A few extra rules apply:

- The trial is meant to **evaluate**, not to run a product in production with it or to gain a commercial advantage from it.
- The trial **expires automatically**; we do not have to cancel anything and neither do you. From the end date your key keeps working on the Free plan, with the access, the limit and the rules that go with it (article 3). The Pro features stop at that point.
- One trial period per organisation. A trial only turns into a paid plan if you explicitly agree to that. Nothing is converted or charged automatically.
- During the trial no availability guarantees apply and our liability is excluded to the extent the law allows.

> **Duty to delete afterwards.** Within **14 days** after the end of the trial period you delete all data you retrieved with the Pro features from your systems, including caches, copies, exports and backups as far as technically possible. So you may not keep or continue to use that data. At our request you confirm the deletion in writing.
>
> Data that is also part of Free, such as the offers, you may keep for as long as you go on using the API on Free. If you take out Pro or Business directly afterwards, you may keep all data from the trial for as long as that plan runs. For data from a trial, this arrangement takes precedence over article 7. After the end of a paid plan, article 7 applies.

## 6. What you may and may not do with the data

For as long as your plan runs, we give you a **non-exclusive, non-transferable and revocable** right to request the data through the API and to process it in your own product, service, research or internal tool.

Not allowed is:

- **Rebuilding the dataset.** Systematically or on a large scale extracting data in order to reconstruct, rebuild or duplicate (a substantial part of) our database.
- **Reselling raw data.** Reselling, passing on or offering the data as-is as your own data feed or API. Building a product that runs on the data is allowed; reselling the data itself is not.
- **Circumventing limits.** Using multiple keys or accounts, sharing keys with third parties, or working around the rate limits.
- **Suggesting that a supermarket is behind it.** We are independent and have no ties with the chains mentioned; do not present the data as coming from or approved by a retailer.
- Use that is contrary to the law or that harms the service, the infrastructure or other users.

**Where the line on “rebuilding” lies.** It is about *how you fetch*, not *how much you keep*.

- **Synchronising the running offers is allowed.** You may regularly fetch the offers that are running now or start soon in full through the list endpoints (`/api/v1/products` and `/api/v1/search`), page by page, per chain or all at once, to keep your product up to date. That is what those endpoints are for. The offers are updated once a night, so fetching a few times a day is more than enough.
- **Requesting what your users or your product need** is normal use, even if a lot has accumulated after a year, and also if it concerns shelf prices and not only offers.
- **Walking through the catalogue product by product is not allowed.** Requesting all products or all EANs in sequence, regardless of whether anyone asked for them, is the extraction described in the first line above, even if there are few of them. Examples are every product id along `/api/v1/products/{id}` or every EAN along the search or match endpoints. If you want all running offers, use the list endpoints from the first point.

What you kept from normal use you may keep and show for as long as your plan runs; article 7 says what happens to it when your plan ends.

**The connector.** Answers from the connector are meant to be shown to a user. The same rules as above apply to requesting and using them: you do not systematically rebuild the dataset with them and you do not offer the answers as your own data feed or API. The attribution in this article applies to every use of the connector, with or without a key: name PrijsProfeet as the source, with a link to the page of the product or brand mentioned. The connector has a daily limit for callers other than the Claude and ChatGPT platforms; if you need more, use the API with a key. We may limit use per caller, and the level of the limits is not set out in these terms.

**Attribution, for Free and Trial only.** If you use the API without a key or during a trial period, and your users see the data, you visibly credit **PrijsProfeet** as the source with a link to `prijsprofeet.nl`, to `prijsprofeet.be` if you use the Belgian data, to `prijsprofeet.de` if you use the German data, or to `prijsprofeet.fr` if you use the French data, on every screen or page where that data appears. Those who pay nothing pay in attribution.

**Pro and Business are exempt from this**: you may use the data in your own product without attribution.

## 7. Caching, storage and deletion

You may cache and store data for as long as your plan runs; that is part of normal use. Prices change weekly: do not cache price data for longer than 24 hours, so that your users do not see an expired offer.

**Those 24 hours concern the price you show as *current***, not what you measured yourself. You may keep and show your own observations (what you fetched from us and when) for as long as your plan runs, for example to recognise an inflated reference price. What is not allowed is passing that series on as a dataset or feed: publishing it as a downloadable file, in a public repository, or through an API of your own. See also article 6.

If your plan, your trial period or this contract ends, you **delete the data obtained through the API within 14 days** from your systems, including caches and copies. Derived, aggregated data that cannot be traced back to our dataset (for example a statistic in a report) you may keep. At our request you confirm the deletion in writing.

**Evidence of what you showed.** If you showed prices to your users, you may keep a record of what you showed after your plan ends: which price, from which chain, when and where. You use that record only as evidence in a complaint, an inspection or a dispute about what you showed. You do not reuse it in your product, you do not publish it and you do not pass it on. You keep it for at most 2 years after your plan ends, or longer while a complaint, inspection or dispute that began within that period is running. This is an exception to the deletion obligation above. It does not apply after a trial period (you show nothing to users there, article 5), nor if we end your access for breach of these terms (article 12).

**Datasets.** A dataset from [prijsprofeet.nl/datasets](https://www.prijsprofeet.nl/datasets/) is a copy under its own licence and is not covered by the duty to delete in this article. That licence gives no access to the API. Data you obtain through the API stays under these terms, even if the same data is in your dataset.

## 8. Intellectual property

Product names, descriptions and images are the property of the supermarkets and rights holders concerned; we claim no ownership of them. Our rights, including the database right, do apply to the **collection** (the normalised, enriched and historical dataset that we compile and maintain). These terms give you a right of use, not ownership.

**Store locations from OpenStreetMap.** The stores and their addresses from `/api/v1/stores/search` come from OpenStreetMap and fall under the Open Database License (ODbL 1.0), not under our rights in the collection. Articles 6 and 7 do not apply to that data: you may store, share and pass it on under the terms of the ODbL, with the credit “© OpenStreetMap contributors”. The full list per country is available as a file in our public repository [PrijsProfeet/supermarkt-api](https://github.com/PrijsProfeet/supermarkt-api). Prices and promotions are not part of that answer and remain under these terms.

**Official recall notices.** The notices from `/api/v1/recalls` come from official bodies and fall under the licence given with the source in the answer (currently CC0 for the NVWA and the Licence Ouverte 2.0 for RappelConso), not under our rights in the collection. Articles 6 and 7 do not apply to those notices: you may store, share and pass them on under the terms of that licence. The list is not a complete safety check: a product not being listed does not mean it is safe, and the official notice is leading. The endpoint is not covered by the availability target in article 10. Prices and promotions are not part of that answer and remain under these terms.

## 9. Origin and reliability of the data

**Where the data comes from.** We collect prices and offers from public sources and from feeds made available to us, once a night per chain. We do not log in anywhere and do not retrieve data that sits behind an account or a paywall.

**What we record:** product name, brand, price, offer price and mechanism, validity dates, EAN, pack size, category and the location of the product image. **What we do not:** no customer data of the supermarkets, and no stock, margin or other business data.

**How long.** Current offers disappear as soon as they expire. We keep our own series of observations (which price we saw on which day) indefinitely; that series is what Pro and Business give access to.

**Questions from supermarkets.** If you are a supermarket and have questions about how we process your prices, email [info@prijsprofeet.nl](mailto:info@prijsprofeet.nl).

The data is compiled with care, but:

- prices and offers may differ from the current price in the shop or web shop;
- cross-retailer matches on **EAN** are exact, but not every chain publishes EANs. If a match yields no EAN hit, an **approximation** on name, brand and category follows. It is indicative and sometimes wrong: it is not a product identity;
- dietary classifications (organic, vegan, gluten-free, lactose-free) are derived automatically and are indicative, not guaranteed;
- forecasts ("Profeet voorspelt") are statistical estimates, not commitments.

If you build a service for end users on this, you include an appropriate disclaimer yourself and refer your users to the retailer for the current price. The API is provided **"as is"**, with no guarantee that the data is accurate, complete or suitable for your purpose.

## 10. Availability, support and changes

For Free, Trial and Pro we give **no availability guarantee**. We do our best, but maintenance, outages and downtime may occur.

For **Business** we aim for **99.5% availability per calendar month** on every host you use (`prijsprofeet.nl`, `prijsprofeet.be`), measured with our own monitoring. Each host is measured separately; if you use two, the target applies to each of them and not to an average. `prijsprofeet.de` and `prijsprofeet.fr` are not yet covered by this target. If we do not meet the target on a host you use, you receive on request a credit in proportion to the monthly price. That credit is your **only** remedy if the target is not met. **Releases and maintenance count**: if the API goes down during an update or maintenance, that is an outage like any other. Only the following fall outside the measurement: **force majeure**, attacks on the infrastructure, outages at our hosting or CDN provider, and outages or changes at the supermarkets from which we obtain the data.

**Support** runs through [info@prijsprofeet.nl](mailto:info@prijsprofeet.nl). We are available on **working days from 09:00 to 17:00** (Europe/Amsterdam) and respond to an outage report received within that window **within one working day**. Business customers get priority. This is the only support channel; a report through any other channel does not start the period.

Outside those hours monitoring simply keeps running: an external probe checks every 30 seconds whether the API is reachable, alerts go straight to the administrator and the services restart themselves after a crash. That is **not 24/7 support**, and we do not promise it: an outage that starts on a Saturday evening and does not recover by itself can last until the next morning. Live status of the website and API, and the monthly figures from this article: [status.prijsprofeet.nl](https://status.prijsprofeet.nl) — hosted externally, so also available during an outage on our side.

**Backup and recovery.** Every night we back up all data to a second location, outside our server. If the server is lost entirely, the API is back on a new server within a few hours, with the data of the last nightly backup (at most 24 hours old). We have timed the recovery: 45 minutes on 22 December 2026.

The API is under development: endpoints, fields and coverage change. For a **breaking change** to a paid endpoint we inform paying customers at least **30 days** in advance by email. Non-breaking changes (new fields, new chains, better coverage) we make without notice.

<a id="beta"></a>**Beta features.** We offer some features as a beta first, to test them with a few customers before they are available to everyone. You sign up per feature and per key in your API account; for some features we give permission first, and a beta feature may be limited to certain plans. If your plan ends, your access to a beta feature that belongs to that plan ends too. A beta feature is **not** covered by the availability target in this article and **not** by the 30-day notice period: we may change, interrupt or stop it at any time, and we will say so in your API account. You can unsubscribe at any time; whatever the feature changed for your key then stops. If we stop a beta feature, or make it available to everyone (it is then no longer a beta and the ordinary rules of this article apply), that remains visible with its date in the archive of your account. If this changes something about an endpoint you already use, the 30-day notice period does apply to that change. If you take part in a beta feature, we may email you about that feature, for example to ask for your feedback. In all other respects these terms apply in full, article 6 (what you may do with the data) in particular. With every sign-up you confirm that you know this article. A tool in the connector that we designate as beta falls under the same exceptions as a beta feature. Signing up is not needed for this, because the connector has no key.

## 11. Prices, payment and cancellation

- Prices are in euros and **exclude VAT**.
- Pro runs per month and is invoiced monthly in advance. You can also pay for Pro annually in advance, at the annual rate shown on the [API page](https://www.prijsprofeet.nl/api). Business runs per contract year and is invoiced annually in advance. Payment term: 14 days.
- You may cancel at the end of the current period: for Pro the month (the year if you pay annually), for Business the contract year. Amounts already paid are not refunded, except as set out below for switching from Pro to Business.
- Switching from Pro to Business is possible at any time. The Business contract year then starts on the switch date, at the rate that applies on that day. If you paid for Pro annually in advance, we set off the unused part as credit against the first Business invoice: the number of full months of your Pro year that have not yet started, at one twelfth of the amount you paid for that year. That credit is not paid out in cash. Switching from Business to Pro is possible at the end of the contract year.
- If you do not pay, we may suspend the key after we have sent you a reminder.
- We announce price changes at least 30 days in advance. If you do not agree, you may cancel with effect from the effective date.

## 12. Suspension, termination and discontinuing the service

We may suspend or terminate your access with immediate effect if you breach these terms (in particular article 6) or if your use endangers the stability or security of the service. Where that is reasonable, we warn first. After termination the duty to delete from article 7 applies.

**If we ourselves stop the API**, we will let paying customers know by email at least **3 months** in advance. In that case you may keep using the data you fetched before the end date until the end of that period. That is an exception to the deletion duty of article 7, so that you have time to switch. If we terminate your access because you breached these terms, that exception does not apply and article 7 applies in full.

## 13. Liability

Our liability is limited to the amount you paid us for the API in the **12 months** preceding the event causing the damage. For Free and Trial that means: our liability is excluded, to the extent the law allows.

We are not liable for indirect damage, including lost profit, missed savings, loss of revenue, reputational damage or damage to your customers, for example through incorrect, outdated or incomplete price, dietary or matching data, or through unavailability of the API.

These limitations do not apply in case of intent or deliberate recklessness on our part.

## 14. Business use

The paid plans (Trial, Pro, Business) are offered exclusively to **businesses and professional users**, not to consumers. By taking a key you confirm that you act in the exercise of a profession or business.

## 15. Personal data

The data the API *returns* (products, prices, offers) contains **no personal data**. What reaches us does depend on how you build:

- **Server-side** (your server queries us): we only see your server. No data about your users reaches us and **no data processing agreement** is needed.
- **Device-direct** (your user's app or browser queries us directly): we then receive that end user's IP address. We **store requests with a valid key without that IP address**: our access logs leave the field empty and keep only your partner id, time, method and endpoint. Such an IP address may still appear in our *error* logs when a request fails (during an outage or when a request is refused because of overload); we also keep those for 30 days. If you want additional arrangements on this, we will conclude a data processing agreement on request.

If you build server-side, that is also the better choice for your limit: with a key it counts on your key instead of on one shared IP address (article 3).

We do keep data about customers with a key: your partner name, the **email address** with which you requested the key (plus the site or repo you may have given with it), your plan and limits, and per request your partner id, the time and the endpoint, for invoicing, limits, abuse detection and support. We use that email address to reach you about the API itself: outages, breaking changes, release notes and the start and end of your trial. No advertising, and you are not put on a newsletter. We keep access logs for 30 days. We only store your API key as a hash. See [Privacy & Cookie Policy](https://www.prijsprofeet.nl/privacy), article 8.

## 16. Changes to these terms

We may change these terms. Paying customers receive changes by email at least **30 days** in advance. If you do not agree with a change, you may cancel with effect from the effective date. For users without a key, the version on this page at the time of use applies.

## 17. Governing law

**Dutch law** applies to these terms. We submit disputes to the competent court in the district where Better Call Birdman is established, unless mandatory law provides otherwise.

## Contact

Questions about these terms, or about a trial period or plan:  
info@prijsprofeet.nl

Better Call Birdman, KvK 84948396
