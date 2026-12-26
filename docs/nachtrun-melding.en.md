# Notification after the nightly run

[Nederlands](nachtrun-melding.md) · **English** · Back to the [README](../README.en.md).

Want to know when last night's data is in, instead of syncing on a guess? Switch it on in your
[API account](https://www.prijsprofeet.nl/api-account/?lang=en), with your key, and provide an
https URL. Every morning around 07:05, after our freshness measurement, we send one POST
there:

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

`fresh` is the same freshness measurement as on [status.prijsprofeet.nl](https://status.prijsprofeet.nl):
that chain's promotions were refreshed last night and are complete. The notification lists
every chain of both storefronts; filter on `country` if you only use one.

**Verify the signature.** Every notification carries the headers `webhook-id`,
`webhook-timestamp` and `webhook-signature`, following
[Standard Webhooks](https://www.standardwebhooks.com/). The secret (`whsec_…`) is in your
account. Any Standard Webhooks or Svix library can verify it, or do it yourself:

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

Also check that `webhook-timestamp` is no older than a few minutes.

**What we expect:** a 2xx within 10 seconds. We don't follow redirects. If it fails, we
retry after 1, 5 and 30 minutes. After 5 consecutive nights without a successful
notification we switch it off; you'll see that in your account and can switch it back on
there. *Testmelding sturen* (send test notification) in your account sends you a
notification with `"test": true` right away.

Available on every plan. Since 5 November 2026 the notification is no longer a beta: we
announce a breaking change 30 days in advance ([art. 10](https://www.prijsprofeet.nl/en/api-terms)).
