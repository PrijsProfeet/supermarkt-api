# Terugroepacties

**Nederlands** · [English](terugroepacties.en.md) · Terug naar de [README](../README.md).

`GET /api/v1/recalls` geeft de officiële veiligheidswaarschuwingen van de laatste 90
dagen, elk uur bijgewerkt. Gratis en zonder key, buiten de SLA. De host bepaalt het land:
`www.prijsprofeet.nl` geeft de meldingen van de NVWA, `www.prijsprofeet.fr` die van
RappelConso.

```bash
curl -s 'https://www.prijsprofeet.nl/api/v1/recalls?food=true'
```

- `ean` geeft alleen meldingen met precies die barcode, `food` alleen voedsel (`true`) of
  alleen andere producten (`false`).
- **Koppel alleen op de exacte barcode en toon `affected` erbij**: een terugroepactie geldt
  meestal voor een paar partijen, niet voor elke verpakking. `eans_complete: false` betekent
  dat de melding geen barcode noemt, of een die we niet konden gebruiken. Ontbreekt alleen
  het laatste cijfer, dan vullen we dat aan als een keten het product onder dezelfde naam en
  inhoud verkoopt; ook dan is `eans_complete` `false`.
- **Geen melding betekent niet dat een product veilig is.** De officiële melding achter
  `url` is leidend.
- Vervang je kopie in plaats van aan te vullen: een melding die uit de lijst verdwijnt is
  ingetrokken of ouder dan 90 dagen.
- België en Duitsland geven een 404, want daar hebben we nog geen bron die we mogen
  gebruiken. Konden we een bron een dag niet lezen, dan krijg je een 503. Een lege lijst
  betekent dus altijd dat er geen melding past.
- De Nederlandse lijst begint op 25 november 2026.

**Licentie.** De meldingen zijn van de overheid en vallen onder de licentie in `source`.
Noem de bron en `read_at`, en wek niet de indruk dat de overheid je product aanbeveelt.
