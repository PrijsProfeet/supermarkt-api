#!/usr/bin/env python3
"""Search the current offers of the German chains on www.prijsprofeet.de.

No dependencies: only the standard library.

    python3 examples/offers_germany.py butter

Some chains answer only with a key, which is free: www.prijsprofeet.de/en/api.
Without one this example skips them and says so.

    export PRIJSPROFEET_API_KEY=...

Germany works per chain: every request names exactly one `retailer`. No
`retailer`, or two of them, is a 403. That is why this example sends one request
per chain. The other routes for offers and matching (`/deals/top`,
`/products/{id}`, `/match/ean`) are closed on www.prijsprofeet.de.
"""

from __future__ import annotations

import json
import os
import sys
import urllib.error
import urllib.parse
import urllib.request

BASE = "https://www.prijsprofeet.de/api/v1"

# Name yourself. Without a key this is the only way we can reach you about a
# breaking change. Leave out 'bot', 'crawler', 'spider' and 'slurp': without a
# key those words give a 403.
USER_AGENT = "PrijsProfeetExample/1.0 (+https://github.com/PrijsProfeet/supermarkt-api)"

CHAINS = {
    "aldi_nord": "Aldi Nord",
    "aldi_sued": "Aldi Süd",
    "denns": "Denns BioMarkt",
    "netto_de": "Netto (Scottie)",
    "penny": "Penny",
}


def search(term: str, chain: str) -> list[dict] | None:
    """The offers of one chain, or None when it needs a key and there is none."""
    query = urllib.parse.urlencode({"q": term, "retailer": chain, "page_size": 25})
    headers = {"User-Agent": USER_AGENT}
    if key := os.environ.get("PRIJSPROFEET_API_KEY"):
        headers["X-API-Key"] = key
    request = urllib.request.Request(f"{BASE}/search?{query}", headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=15) as response:
            return json.load(response)["results"]
    except urllib.error.HTTPError as error:
        if error.code == 401:
            return None
        if error.code == 429:
            sys.exit("Rate limit reached. Without a key that is 120 searches a minute.")
        if error.code == 403:
            # The answer says what is wrong, for example which chains you can name.
            sys.exit(f"403: {json.load(error).get('detail')}")
        raise


def main() -> None:
    term = sys.argv[1] if len(sys.argv) > 1 else "butter"

    offers, skipped = [], []
    for chain, name in CHAINS.items():
        results = search(term, chain)
        if results is None:
            skipped.append(name)
            continue
        # A result can also be 'upcoming': an offer that has not started yet.
        offers += [p for p in results if p.get("promotion_status") == "active"]

    print(f"{len(offers)} offers for {term!r} running today\n")

    for product in sorted(offers, key=lambda p: p["price"]):
        until = (product.get("valid_until") or "")[:10] or "?"
        # Not every chain states an end date; then this one is our estimate.
        about = "about " if product.get("valid_until_estimated") else ""
        print(
            f"  €{product['price']:>6.2f}  {CHAINS[product['retailer']]:<16}"
            f" {product['name'][:50]:<50}  until {about}{until}"
        )

    if skipped:
        print(f"\nSkipped, needs a free key: {', '.join(skipped)}")
    print("\nSource: PrijsProfeet, https://www.prijsprofeet.de")


if __name__ == "__main__":
    main()
