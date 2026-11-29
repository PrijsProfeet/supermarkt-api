import httpx
import pytest

from prijsprofeet import KeyRequired, PrijsProfeet, RateLimited, Unavailable

UA = "TestApp/1.0 (test@voorbeeld.nl)"


def client(handler, **kw):
    return PrijsProfeet(UA, transport=httpx.MockTransport(handler), **kw)


def test_search_stuurt_ua_en_laat_lege_filters_weg():
    seen = {}

    def handler(request):
        seen["req"] = request
        return httpx.Response(200, json={"results": [], "total": 0})

    client(handler).search("koffie", retailer=None, page_size=5)
    req = seen["req"]
    assert req.url.host == "www.prijsprofeet.nl"
    assert req.url.path == "/api/v1/search"
    assert dict(req.url.params) == {"q": "koffie", "page_size": "5"}
    assert req.headers["user-agent"] == UA
    assert "x-api-key" not in req.headers


def test_country_kiest_de_host():
    seen = {}

    def handler(request):
        seen["host"] = request.url.host
        return httpx.Response(200, json={})

    client(handler, country="be").categories()
    assert seen["host"] == "www.prijsprofeet.be"


def test_key_uit_omgeving(monkeypatch):
    monkeypatch.setenv("PRIJSPROFEET_API_KEY", "geheim")
    seen = {}

    def handler(request):
        seen["key"] = request.headers.get("x-api-key")
        return httpx.Response(200, json={})

    client(handler).categories()
    assert seen["key"] == "geheim"


def test_bot_in_user_agent_wordt_geweigerd():
    with pytest.raises(ValueError):
        PrijsProfeet("MijnBot/1.0")


def test_onbekend_land():
    with pytest.raises(ValueError):
        PrijsProfeet(UA, country="fr")


def test_429_geeft_retry_after():
    def handler(request):
        return httpx.Response(429, json={"detail": "te snel"}, headers={"Retry-After": "12"})

    with pytest.raises(RateLimited) as e:
        client(handler).search("x")
    assert e.value.retry_after == 12.0


def test_403_is_key_required():
    def handler(request):
        return httpx.Response(403, json={"detail": "Pro nodig"})

    with pytest.raises(KeyRequired):
        client(handler).match_ean("8711200432394")


def test_503_is_geen_lege_uitslag():
    def handler(request):
        return httpx.Response(503, json={"detail": "storing"})

    with pytest.raises(Unavailable):
        client(handler).search("x")


def test_standaard_user_agent_noemt_het_pakket():
    seen = {}

    def handler(request):
        seen["ua"] = request.headers["user-agent"]
        return httpx.Response(200, json={})

    PrijsProfeet(transport=httpx.MockTransport(handler)).categories()
    assert seen["ua"].startswith("prijsprofeet-python/")
