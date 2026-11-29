from __future__ import annotations

import os
from importlib.metadata import PackageNotFoundError, version
from typing import Any

import httpx

from .errors import KeyRequired, PrijsProfeetError, RateLimited, Unavailable

# Elke winkel is een eigen host en levert alleen de ketens van zijn eigen land.
HOSTS = {
    "nl": "https://www.prijsprofeet.nl",
    "be": "https://www.prijsprofeet.be",
    "de": "https://www.prijsprofeet.de",
}

# Zonder key geeft een User-Agent met een van deze woorden een 403.
_VERBODEN_IN_UA = ("bot", "crawler", "spider", "slurp")

try:
    _VERSIE = version("prijsprofeet")
except PackageNotFoundError:  # niet geïnstalleerd, bv. direct uit de bronmap
    _VERSIE = "onbekend"

DEFAULT_USER_AGENT = (
    f"prijsprofeet-python/{_VERSIE} (+https://github.com/PrijsProfeet/supermarkt-api)"
)


class PrijsProfeet:
    """Dunne client: elke methode is één verzoek en geeft het JSON-antwoord terug.

    >>> pp = PrijsProfeet()
    >>> pp.search("koffie", promotion_status="active")["results"][0]["name"]

    Zonder `user_agent` stuurt de client `prijsprofeet-python/<versie>`. Geef er zelf een mee
    met een contactadres (`MijnApp/1.0 (jij@voorbeeld.nl)`): zonder key is dat de enige manier
    waarop we je kunnen bereiken bij een breaking change. De key komt uit `api_key` of
    `PRIJSPROFEET_API_KEY`.

    Antwoorden zijn gewone dicts, zodat een nieuw veld in de API je code niet breekt.
    Let op `promotion_status`: alleen `active` (en `shelf`, de gewone prijs) is vandaag
    betaalbaar. Wie daar niet op filtert toont prijzen die niet bestaan.
    """

    def __init__(
        self,
        user_agent: str = DEFAULT_USER_AGENT,
        *,
        api_key: str | None = None,
        country: str = "nl",
        timeout: float = 15.0,
        transport: httpx.BaseTransport | None = None,
    ):
        if country not in HOSTS:
            raise ValueError(f"country moet een van {sorted(HOSTS)} zijn, niet {country!r}")
        if any(woord in user_agent.lower() for woord in _VERBODEN_IN_UA):
            raise ValueError(
                "Zet geen 'bot', 'crawler', 'spider' of 'slurp' in je user_agent: "
                "zonder key geeft dat een 403."
            )
        headers = {"User-Agent": user_agent}
        key = api_key or os.environ.get("PRIJSPROFEET_API_KEY")
        if key:
            headers["X-API-Key"] = key
        self._http = httpx.Client(
            base_url=f"{HOSTS[country]}/api/v1",
            headers=headers,
            timeout=timeout,
            transport=transport,
        )

    def close(self) -> None:
        self._http.close()

    def __enter__(self) -> PrijsProfeet:  # noqa: PYI034 (Self vraagt Python 3.11)
        return self

    def __exit__(self, *_: object) -> None:
        self.close()

    def _get(self, path: str, **params: Any) -> Any:
        params = {k: v for k, v in params.items() if v is not None}
        response = self._http.get(path, params=params)
        if response.is_success:
            return response.json()
        try:
            detail = str(response.json().get("detail", response.text))
        except ValueError:
            detail = response.text[:200]
        retry = response.headers.get("Retry-After")
        retry_after = float(retry) if retry and retry.replace(".", "", 1).isdigit() else None
        status = response.status_code
        if status == 429:
            raise RateLimited(status, detail, retry_after)
        if status in (401, 403):
            raise KeyRequired(status, detail)
        if status == 503:
            raise Unavailable(status, detail, retry_after)
        raise PrijsProfeetError(status, detail)

    # Gratis, zonder key

    def search(self, q: str, **filters: Any) -> dict:
        """Zoek producten. Filters: retailer, category, promotion_status, dietary, page, ..."""
        return self._get("/search", q=q, **filters)

    def product(self, product_id: str) -> dict:
        return self._get(f"/products/{product_id}")

    def products(self, **filters: Any) -> dict:
        return self._get("/products", **filters)

    def categories(self) -> dict:
        return self._get("/categories")

    def top_deals(self, **filters: Any) -> dict:
        return self._get("/deals/top", **filters)

    # Betaald plan

    def match_ean(self, ean: str, **filters: Any) -> dict:
        """Hetzelfde product bij de andere ketens. Vraagt een key met een betaald plan."""
        return self._get(f"/match/ean/{ean}", **filters)

    def shelf_prices(self, **filters: Any) -> dict:
        """Gewone (niet-actie) prijzen, zoekbaar op q of ean. Vraagt een key met een betaald plan."""
        return self._get("/shelf-prices", **filters)
