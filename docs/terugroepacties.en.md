# Product recalls

[Nederlands](terugroepacties.md) · **English** · Back to the [README](../README.en.md).

`GET /api/v1/recalls` returns the official safety warnings of the last 90 days, updated
hourly. Free and keyless, outside the SLA. The host decides the country:
`www.prijsprofeet.nl` gives the notices of the NVWA, `www.prijsprofeet.fr` those of
RappelConso.

```bash
curl -s 'https://www.prijsprofeet.nl/api/v1/recalls?food=true'
```

- `ean` returns only notices with exactly that barcode, `food` only food (`true`) or only
  other products (`false`).
- **Match on the exact barcode only, and show `affected` with it**: a recall usually
  concerns a few batches, not every pack. `eans_complete: false` means the notice names no
  barcode, or one we could not use. If only the last digit is missing, we complete it when a
  chain sells the product under the same name and size; `eans_complete` is `false` then too.
- **No notice does not mean a product is safe.** The official notice behind `url` is
  leading.
- Replace your copy instead of adding to it: a notice that disappears from the list was
  withdrawn or is older than 90 days.
- Belgium and Germany return a 404, because we have no source we may use there yet. If we
  could not read a source for a day, you get a 503. An empty list therefore always means
  that no notice matches.
- The Dutch list starts on 25 November 2026.

**Licence.** The notices belong to the authorities and fall under the licence in `source`.
Name the source and `read_at`, and do not suggest that the authority endorses your product.
