"""Fouten van de PrijsProfeet-API, zodat een aanroeper kan kiezen wat hij opvangt."""


class PrijsProfeetError(Exception):
    """Basis van elke fout uit dit pakket."""

    def __init__(self, status: int, detail: str, retry_after: float | None = None):
        super().__init__(f"{status}: {detail}")
        self.status = status
        self.detail = detail
        self.retry_after = retry_after


class RateLimited(PrijsProfeetError):
    """429. `retry_after` is het aantal seconden wachten, als de server dat noemt."""


class KeyRequired(PrijsProfeetError):
    """401 of 403: de route vraagt een key, of een plan dat deze key niet heeft."""


class Unavailable(PrijsProfeetError):
    """503. Een storing aan onze kant, geen lege uitslag: probeer het straks opnieuw."""
