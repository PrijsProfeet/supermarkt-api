<!--
Gegenereerd uit app/templates/seo/api_voorwaarden.html door
scripts/maintenance/export_api_terms.py. Niet met de hand bewerken.
-->

> **Archivkopie der deutschen Übersetzung.** Diese Übersetzung dient nur der
> Information. Weicht sie vom niederländischen Text ab, gilt der niederländische
> Text: <https://www.prijsprofeet.nl/api-voorwaarden>. Diese Datei hält jede Fassung als Commit fest, sodass Sie
> nachlesen können, was an einem früheren Datum galt: siehe den
> [Verlauf dieser Datei](https://github.com/PrijsProfeet/supermarkt-api/commits/main/voorwaarden/api-voorwaarden.de.md).

# API-Bedingungen

> Diese Übersetzung dient nur der Information. Weichen Übersetzung und niederländischer Text voneinander ab, gilt der niederländische Text. Lesen Sie den [maßgeblichen niederländischen Text](https://www.prijsprofeet.nl/api-voorwaarden).

Version 1.24, 29. Dezember 2026

> **Zusammenfassung.** Sie dürfen unsere Daten nutzen, um Ihr eigenes Produkt zu bauen. Sie dürfen damit keine Kopie unserer Datenbank aufbauen und die Rohdaten nicht weiterverkaufen, und nach Ablauf einer Testphase löschen Sie die Pro-Daten, nach Ablauf eines Abonnements alle gespeicherten Daten. Preisdaten sind indikativ; prüfen Sie beim Händler nach.

## 1. Wer wir sind

Die PrijsProfeet API wird angeboten von **Better Call Birdman**, Einzelunternehmen (eenmanszaak), eingetragen bei der niederländischen Handelskammer unter der Nummer **84948396** („PrijsProfeet“, „wir“, „uns“). In diesen Bedingungen sind Sie („Sie“, „Kunde“) die Partei, die die API nutzt.

Wir dürfen diesen Vertrag mit allen Rechten und Pflichten auf eine juristische Person übertragen, an der der Inhaber von Better Call Birdman die Kontrolle hält, zum Beispiel eine B.V., die die API fortführt. Mit der Abnahme eines Keys oder der Nutzung der API stimmen Sie dem schon jetzt zu (Artikel 6:159 des niederländischen Bürgerlichen Gesetzbuchs). Zahlende Kunden informieren wir über eine solche Übertragung mindestens **30 Tage** vorher per E-Mail, mit dem neuen Namen und der KvK-Nummer. Sind Sie nicht einverstanden, können Sie zum Datum der Übertragung kündigen. Ihr Tarif, Ihr Key, Ihr Preis und diese Bedingungen laufen bei der Übertragung unverändert weiter.

## 2. Anwendungsbereich dieser Bedingungen

Diese Bedingungen gelten für **jeden** Zugriff auf die API unter `prijsprofeet.nl/api/v1/*`, `prijsprofeet.be/api/v1/*`, `prijsprofeet.de/api/v1/*` und `prijsprofeet.fr/api/v1/*`, mit oder ohne API-Key, kostenpflichtig oder kostenlos. Sie gelten nicht für die gewöhnliche Nutzung der Website; dafür gilt unser [Haftungsausschluss](https://www.prijsprofeet.nl/disclaimer). Weichen diese Bedingungen vom Haftungsausschluss ab, gehen diese Bedingungen vor, soweit es um die API geht.

Das gilt auch für den MCP-Connector unter `/api/v1/mcp`, mit dem Assistenten und Agenten unsere Daten als Antworttext abfragen. Die Suche mit dem Connector funktioniert ohne Key. Für einige Funktionen, etwa die Preisberechnung für ein Rezept, verlangen wir einen API-Key, außer auf den Plattformen, die wir dafür bestimmen (derzeit unter anderem Claude und ChatGPT). Senden Sie einen API-Key mit, gehört die Nutzung zu diesem Key und es gilt ein eigenes Tageslimit.

Unsere [Datenschutzerklärung](https://www.prijsprofeet.nl/privacy) gilt **für beide**: Artikel 8 darin beschreibt genau, welche Daten wir von API-Kunden verarbeiten und wie lange wir sie aufbewahren. Siehe auch Artikel 15 unten.

Sie akzeptieren diese Bedingungen:

- **Kostenlos (ohne Key):** indem Sie die API nutzen. Es gibt keine Registrierung, daher gilt die Nutzung als Annahme.
- **Kostenlos (mit Key):** indem Sie auf der [API-Seite](https://www.prijsprofeet.nl/api) einen kostenlosen Key beantragen. Beim Formular steht ein Link zu diesen Bedingungen, und in der E-Mail, mit der Sie den Key abholen, steht er erneut, sodass Sie sie lesen können, bevor Sie den Key haben.
- **Test, Pro und Business:** indem Sie den API-Key in Gebrauch nehmen. Wir senden diese Bedingungen mit der E-Mail mit, in der Sie den Key erhalten, bevor eine Rechnung folgt.

## 3. Die Tarife

| Tarif | Zugang | Limit | Gewerbliche Nutzung | Quellenangabe | SLA |
|---|---|---|---|---|---|
| **Kostenlos** ohne Key | Öffentliche Endpoints, kein Key nötig | 30–120 Anfragen/Min. **pro Endpoint**, pro IP-Adresse | Ja | Verpflichtend | Nein |
| **Kostenlos** mit Key | Dieselben Endpoints; kostenloser Key auf Anfrage | 150 Anfragen/Min. **auf Ihren Key** statt auf Ihre IP-Adresse | Ja | Verpflichtend | Nein |
| **Test** | Alles aus Pro, befristet | 300 Anfragen/Min. | Nein, nur Evaluation | Verpflichtend | Nein |
| **Pro** | + `/match/*`, `/shelf-prices` und `/price-history` | 300 Anfragen/Min. | Ja | Nicht nötig | Nein |
| **Business** | Alles aus Pro, + `/shelf-prices/history` und `/private-label-equivalents` | bis zu 1.000 Anfragen/Min. | Ja | Nicht nötig | Ja, siehe Artikel 10 |

Aktuelle Preise stehen auf der [API-Seite](https://www.prijsprofeet.nl/api). Preise verstehen sich ohne Umsatzsteuer.

**Zu den Limits.** Ohne Key zählen wir pro Endpoint und pro IP-Adresse; mit einem Key zählen wir auf den Key. Bauen Sie serverseitig, würde sich sonst Ihr gesamter Nutzerstamm ein IP-Limit teilen. Genau deshalb gibt es den kostenlosen Key. Die genannten Zahlen sind die Limits, die wir heute anwenden; wir können sie anpassen, wenn die Last es erfordert. Für zahlende Kunden senken wir sie nicht ohne die Ankündigungsfrist von Artikel 16.

## 4. Ihr API-Key

Ein Key ist persönlich für Sie oder Ihre Organisation. Dabei gilt:

- **Halten Sie ihn geheim.** Legen Sie ihn nicht in clientseitigen Code, ein öffentliches Repository oder eine App, die Sie an Endnutzer ausliefern. Wer den Key hat, kann ihn nutzen.
- **Verkehr unter Ihrem Key rechnen wir Ihnen zu.** Auch wenn ein anderer ihn nutzt. Vermuten Sie, dass Ihr Key abgeflossen ist, beantragen Sie einen neuen oder teilen Sie es uns mit.
- **Ein neuer Key ersetzt den alten.** Beantragen Sie mit derselben E-Mail-Adresse erneut einen kostenlosen Key, erzeugen wir einen neuen für Sie und der alte funktioniert sofort nicht mehr. Wir zeigen einen Key **einmal**: Wir speichern selbst nur einen Hash und können ihn nicht erneut anzeigen.
- **Kostenpflichtige Keys erneuern wir nicht über das Formular.** Das könnte eine laufende Integration unterbrechen. Wenden Sie sich dafür an uns.
- **Wir können einen Key widerrufen** gemäß Artikel 12. Ein widerrufener Key lebt nicht dadurch wieder auf, dass Sie erneut einen Key beantragen.

## 5. Testphase

Auf Anfrage gewähren wir eine **Testphase von 14 Tagen** mit Pro-Funktionalität, kostenlos und ohne Zahlungsdaten. Dafür gelten einige zusätzliche Regeln:

- Der Test dient dazu, zu **evaluieren**, nicht dazu, ein Produkt damit im Produktivbetrieb zu betreiben oder daraus einen geschäftlichen Vorteil zu ziehen.
- Der Test **läuft automatisch ab**; wir müssen nichts kündigen und Sie auch nicht. Ab dem Enddatum funktioniert Ihr Key im Tarif Gratis weiter, mit dem Zugang, dem Limit und den Regeln, die dazugehören (Artikel 3). Die Pro-Funktionen enden dann.
- Eine Testphase pro Organisation. Ein Test geht nur in einen kostenpflichtigen Tarif über, wenn Sie dem ausdrücklich zustimmen. Nichts wird automatisch umgestellt oder abgebucht.
- Während des Tests gelten keine Verfügbarkeitsgarantien und unsere Haftung ist ausgeschlossen, soweit das Gesetz es zulässt.

> **Löschpflicht nach Ablauf.** Innerhalb von **14 Tagen** nach Ende der Testphase löschen Sie alle Daten, die Sie mit den Pro-Funktionen abgerufen haben, aus Ihren Systemen, einschließlich Caches, Kopien, Exporten und Backups, soweit technisch möglich. Sie dürfen diese Daten also nicht behalten oder weiter nutzen. Auf unsere Bitte bestätigen Sie die Löschung schriftlich.
>
> Daten, die auch zu Gratis gehören, etwa die Angebote, dürfen Sie behalten, solange Sie die API im Tarif Gratis weiter nutzen. Schließen Sie im Anschluss Pro oder Business ab, dürfen Sie alle Daten aus dem Test behalten, solange dieser Tarif läuft. Für Daten aus einem Test hat diese Regelung Vorrang vor Artikel 7. Nach dem Ende eines kostenpflichtigen Tarifs gilt Artikel 7.

## 6. Was Sie mit den Daten tun dürfen und was nicht

Solange Ihr Tarif läuft, räumen wir Ihnen ein **nicht ausschließliches, nicht übertragbares und widerrufliches** Recht ein, die Daten über die API abzufragen und in Ihrem eigenen Produkt, Dienst, Ihrer Forschung oder Ihrem internen Tool zu verarbeiten.

Nicht erlaubt ist:

- **Den Datensatz nachbauen.** Systematisch oder in großem Umfang Daten entnehmen, um (einen wesentlichen Teil) unserer Datenbank zu rekonstruieren, nachzubauen oder zu duplizieren.
- **Weiterverkauf von Rohdaten.** Die Daten unverändert weiterverkaufen, weitergeben oder als eigenen Datenfeed oder eigene API anbieten. Ein Produkt zu bauen, das auf den Daten läuft, ist erlaubt; die Daten selbst weiterzuverkaufen nicht.
- **Limits umgehen.** Mehrere Keys oder Konten nutzen, Keys mit Dritten teilen oder an den Rate Limits vorbeiarbeiten.
- **Den Eindruck erwecken, ein Supermarkt stehe dahinter.** Wir sind unabhängig und haben keine Verbindung zu den genannten Ketten; stellen Sie die Daten nicht als von einem Händler stammend oder von ihm genehmigt dar.
- Nutzung, die gegen das Gesetz verstößt oder den Dienst, die Infrastruktur oder andere Nutzer schädigt.

**Wo die Grenze beim „Nachbauen“ liegt.** Sie betrifft, *wie Sie abrufen*, nicht, *wie viel Sie aufbewahren*.

- **Die laufenden Angebote zu synchronisieren ist erlaubt.** Sie dürfen die Aktionen, die jetzt laufen oder demnächst beginnen, regelmäßig vollständig über die Listen-Endpoints abrufen (`/api/v1/products` und `/api/v1/search`), Seite für Seite, pro Kette oder alle auf einmal, um Ihr Produkt aktuell zu halten. Dafür sind diese Endpoints da. Die Aktionen werden einmal pro Nacht aktualisiert, mehrere Abrufe pro Tag genügen daher völlig.
- **Abfragen, was Ihre Nutzer oder Ihr Produkt brauchen,** ist normale Nutzung, auch wenn sich nach einem Jahr viel angesammelt hat, und auch wenn es um Regalpreise geht und nicht nur um Angebote.
- **Den Katalog Produkt für Produkt abzulaufen ist nicht erlaubt.** Alle Produkte oder alle EANs der Reihe nach abzufragen, unabhängig davon, ob jemand danach gefragt hat, ist die Entnahme aus dem ersten Satz oben, auch wenn es nur wenige sind. Beispiele sind jede Produkt-ID entlang `/api/v1/products/{id}` oder jede EAN entlang der Such- oder Match-Endpoints. Wenn Sie alle laufenden Angebote möchten, nutzen Sie die Listen-Endpoints aus dem ersten Punkt.

Was Sie aus normaler Nutzung aufbewahrt haben, dürfen Sie behalten und anzeigen, solange Ihr Tarif läuft; Artikel 7 regelt, was am Ende Ihres Tarifs damit geschieht.

**Der Connector.** Antworten des Connectors sind dafür gedacht, einem Nutzer angezeigt zu werden. Für das Abfragen und Verwenden gelten dieselben Regeln wie oben: Sie bauen damit nicht systematisch den Datensatz nach und bieten die Antworten nicht als eigenen Datenfeed oder eigene API an. Die Quellenangabe aus diesem Artikel gilt für jede Nutzung des Connectors, mit oder ohne Key: Nennen Sie PrijsProfeet als Quelle, mit einem Link zur Seite des genannten Produkts oder der genannten Marke. Der Connector hat ein Tageslimit für Aufrufer außerhalb der Plattformen Claude und ChatGPT; brauchen Sie mehr, nutzen Sie die API mit einem Key. Wir dürfen die Nutzung pro Aufrufer begrenzen, und die Höhe der Limits steht nicht in diesen Bedingungen.

**Quellenangabe, nur für Kostenlos und Test.** Nutzen Sie die API ohne Key oder während einer Testphase und sehen Ihre Nutzer die Daten, geben Sie **PrijsProfeet** sichtbar als Quelle an, mit einem Link auf `prijsprofeet.nl`, auf `prijsprofeet.be`, wenn Sie die belgischen Daten nutzen, auf `prijsprofeet.de`, wenn Sie die deutschen Daten nutzen, oder auf `prijsprofeet.fr`, wenn Sie die französischen Daten nutzen, auf jedem Bildschirm und jeder Seite, auf der diese Daten erscheinen. Wer nichts bezahlt, zahlt mit der Quellenangabe.

**Pro und Business sind davon befreit**: Sie dürfen die Daten ohne Quellenangabe in Ihr eigenes Produkt einbauen.

## 7. Caching, Speicherung und Löschung

Sie dürfen Daten cachen und speichern, solange Ihr Tarif läuft; das gehört zur normalen Nutzung. Preise ändern sich wöchentlich: Cachen Sie Preisdaten nicht länger als 24 Stunden, damit Ihre Nutzer kein abgelaufenes Angebot sehen.

**Diese 24 Stunden beziehen sich auf den Preis, den Sie als *aktuell* anzeigen**, nicht auf das, was Sie selbst gemessen haben. Ihre eigenen Beobachtungen (was Sie wann bei uns abgerufen haben) dürfen Sie aufbewahren und anzeigen, solange Ihr Tarif läuft, zum Beispiel um einen aufgeblähten Referenzpreis zu erkennen. Nicht erlaubt ist es, diese Reihe als Datensatz oder Feed weiterzugeben: sie als herunterladbare Datei, in einem öffentlichen Repository oder über eine eigene API zu veröffentlichen. Siehe auch Artikel 6.

Endet Ihr Tarif, Ihre Testphase oder dieser Vertrag, **löschen Sie die über die API erhaltenen Daten innerhalb von 14 Tagen** aus Ihren Systemen, einschließlich Caches und Kopien. Abgeleitete, aggregierte Daten, die sich nicht auf unseren Datensatz zurückführen lassen (zum Beispiel eine Statistik in einem Bericht), dürfen Sie behalten. Auf unsere Bitte bestätigen Sie die Löschung schriftlich.

**Nachweis dessen, was Sie angezeigt haben.** Haben Sie Ihren Nutzern Preise angezeigt, dürfen Sie nach dem Ende Ihres Tarifs ein Verzeichnis dessen aufbewahren, was Sie angezeigt haben: welcher Preis, von welcher Kette, wann und wo. Sie nutzen dieses Verzeichnis nur als Nachweis bei einer Beschwerde, einer Kontrolle oder einem Streit über das, was Sie angezeigt haben. Sie verwenden es nicht erneut in Ihrem Produkt, Sie veröffentlichen es nicht und Sie geben es nicht weiter. Sie bewahren es höchstens 2 Jahre nach dem Ende Ihres Tarifs auf, oder länger, solange eine Beschwerde, Kontrolle oder ein Streit läuft, der innerhalb dieser Frist begonnen hat. Das ist eine Ausnahme von der Löschpflicht oben. Sie gilt nicht nach einer Testphase (dort zeigen Sie Nutzern nichts an, Artikel 5) und nicht, wenn wir Ihren Zugang wegen Verstoßes gegen diese Bedingungen beenden (Artikel 12).

**Datensätze.** Ein Datensatz von [prijsprofeet.nl/datasets](https://www.prijsprofeet.nl/datasets/) ist eine Kopie unter eigener Lizenz und unterliegt nicht der Löschpflicht dieses Artikels. Diese Lizenz gibt keinen Zugang zur API. Daten, die Sie über die API erhalten, bleiben diesen Bedingungen unterworfen, auch wenn dieselben Angaben in Ihrem Datensatz stehen.

## 8. Geistiges Eigentum

Produktnamen, -beschreibungen und -bilder sind Eigentum der jeweiligen Supermärkte und Rechteinhaber; wir beanspruchen daran kein Eigentum. An der **Sammlung** (dem normalisierten, angereicherten und historischen Datensatz, den wir zusammenstellen und pflegen) bestehen dagegen unsere Rechte, darunter das Datenbankrecht. Diese Bedingungen geben Ihnen ein Nutzungsrecht, kein Eigentum.

**Filialstandorte aus OpenStreetMap.** Die Filialen und ihre Adressen aus `/api/v1/stores/search` stammen aus OpenStreetMap und unterliegen der Open Database License (ODbL 1.0), nicht unseren Rechten an der Sammlung. Für diese Daten gelten die Artikel 6 und 7 nicht: Sie dürfen sie unter den Bedingungen der ODbL speichern, teilen und weitergeben, mit dem Hinweis „© OpenStreetMap-Mitwirkende“. Die vollständige Liste je Land steht als Datei in unserem öffentlichen Repository [PrijsProfeet/supermarkt-api](https://github.com/PrijsProfeet/supermarkt-api). Preise und Angebote sind nicht Teil dieser Antwort und bleiben diesen Bedingungen unterworfen.

**Amtliche Produktrückrufe.** Die Meldungen aus `/api/v1/recalls` stammen von amtlichen Stellen und unterliegen der Lizenz, die in der Antwort bei der Quelle steht (derzeit CC0 für die NVWA und die Licence Ouverte 2.0 für RappelConso), nicht unseren Rechten an der Sammlung. Für diese Meldungen gelten die Artikel 6 und 7 nicht: Sie dürfen sie unter den Bedingungen dieser Lizenz speichern, teilen und weitergeben. Die Liste ist keine vollständige Sicherheitsprüfung: Dass ein Produkt nicht darin steht, bedeutet nicht, dass es sicher ist, und maßgeblich ist die amtliche Meldung. Der Endpunkt fällt nicht unter das Verfügbarkeitsziel aus Artikel 10. Preise und Angebote sind nicht Teil dieser Antwort und bleiben diesen Bedingungen unterworfen.

## 9. Herkunft und Zuverlässigkeit der Daten

**Woher die Daten kommen.** Wir sammeln Preise und Angebote aus öffentlichen Quellen und aus Feeds, die uns zur Verfügung gestellt werden, einmal pro Nacht und Kette. Wir melden uns nirgends an und rufen keine Daten ab, die hinter einem Konto oder einer Bezahlschranke liegen.

**Was wir erfassen:** Produktname, Marke, Preis, Aktionspreis und -mechanismus, Gültigkeitsdaten, EAN, Packungsgröße, Kategorie und die Fundstelle des Produktbilds. **Was nicht:** keine Kundendaten der Supermärkte und keine Bestands-, Margen- oder sonstigen Unternehmensdaten.

**Wie lange.** Aktuelle Angebote verschwinden, sobald sie ablaufen. Unsere eigene Beobachtungsreihe (welchen Preis wir an welchem Tag gesehen haben) bewahren wir unbegrenzt auf; diese Reihe ist es, die Pro und Business zugänglich machen.

**Fragen von Supermärkten.** Sind Sie ein Supermarkt und haben Fragen dazu, wie wir Ihre Preise verarbeiten, schreiben Sie an [info@prijsprofeet.nl](mailto:info@prijsprofeet.nl).

Die Daten werden sorgfältig zusammengestellt, aber:

- Preise und Angebote können vom aktuellen Preis im Geschäft oder Webshop abweichen;
- Cross-Retailer-Matches über die **EAN** sind exakt, aber nicht jede Kette veröffentlicht EANs. Liefert ein Match keinen EAN-Treffer, folgt eine **Annäherung** über Name, Marke und Kategorie. Sie ist indikativ und manchmal falsch: Sie ist keine Produktidentität;
- Ernährungsklassifizierungen (Bio, vegan, glutenfrei, laktosefrei) werden automatisch abgeleitet und sind indikativ, nicht garantiert;
- Prognosen („Profeet voorspelt“) sind statistische Schätzungen, keine Zusagen.

Bauen Sie darauf einen Dienst für Endnutzer, nehmen Sie selbst einen passenden Vorbehalt auf und verweisen Ihre Nutzer für den aktuellen Preis an den Händler. Die API wird **"as is"** geliefert, ohne Garantie, dass die Daten richtig, vollständig oder für Ihren Zweck geeignet sind.

## 10. Verfügbarkeit, Support und Änderungen

Für Kostenlos, Test und Pro geben wir **keine Verfügbarkeitsgarantie**. Wir geben unser Bestes, aber Wartung, Störungen und Ausfälle können vorkommen.

Für **Business** streben wir eine **Verfügbarkeit von 99,5 % pro Kalendermonat** auf jedem Host an, den Sie nutzen (`prijsprofeet.nl`, `prijsprofeet.be`), gemessen mit unserem eigenen Monitoring. Jeder Host wird separat gemessen; nutzen Sie zwei, gilt das Ziel für jeden von beiden und nicht für einen Durchschnitt. `prijsprofeet.de` und `prijsprofeet.fr` fallen noch nicht unter dieses Ziel. Erreichen wir das Ziel auf einem von Ihnen genutzten Host nicht, erhalten Sie auf Anfrage eine Gutschrift im Verhältnis zum Monatspreis. Diese Gutschrift ist Ihr **einziges** Mittel, wenn das Ziel nicht erreicht wird. **Releases und Wartung zählen mit**: Fällt die API bei einem Update oder einer Wartung aus, ist das eine Störung wie jede andere. Nur Folgendes fällt aus der Messung: **höhere Gewalt**, Angriffe auf die Infrastruktur, Störungen bei unserem Hosting- oder CDN-Anbieter sowie Störungen oder Änderungen bei den Supermärkten, von denen wir die Daten beziehen.

**Support** läuft über [info@prijsprofeet.nl](mailto:info@prijsprofeet.nl). Wir sind an **Werktagen von 09:00 bis 17:00 Uhr** (Europe/Amsterdam) erreichbar und antworten auf eine Störungsmeldung, die in diesem Zeitfenster eingeht, **innerhalb eines Werktags**. Business-Kunden haben dabei Vorrang. Das ist der einzige Supportkanal; eine Meldung über einen anderen Kanal setzt die Frist nicht in Gang.

Außerhalb dieser Zeiten läuft die Überwachung einfach weiter: Eine externe Probe prüft alle 30 Sekunden, ob die API erreichbar ist, Alarme gehen direkt an den Administrator und die Dienste starten nach einem Absturz selbst neu. Das ist **kein 24/7-Support**, und das versprechen wir auch nicht: Eine Störung, die am Samstagabend beginnt und sich nicht von selbst behebt, kann bis zum nächsten Morgen dauern. Live-Status von Website und API sowie die Monatszahlen aus diesem Artikel: [status.prijsprofeet.nl](https://status.prijsprofeet.nl) — extern gehostet, also auch bei einer Störung bei uns abrufbar.

**Sicherung und Wiederherstellung.** Jede Nacht sichern wir alle Daten an einem zweiten Ort außerhalb unseres Servers. Fällt der Server vollständig aus, läuft die API innerhalb weniger Stunden wieder auf einem neuen Server, mit den Daten der letzten nächtlichen Sicherung (höchstens 24 Stunden alt). Die Wiederherstellungszeit haben wir gemessen: 45 Minuten am 22. Dezember 2026.

Die API ist in Entwicklung: Endpoints, Felder und Abdeckung ändern sich. Bei einer **Breaking Change** an einem kostenpflichtigen Endpoint informieren wir zahlende Kunden mindestens **30 Tage** vorher per E-Mail. Nicht brechende Änderungen (neue Felder, neue Ketten, bessere Abdeckung) führen wir ohne Ankündigung durch.

<a id="beta"></a>**Beta-Funktionen.** Manche Funktionen bieten wir zunächst als Beta an, um sie mit einigen Kunden zu testen, bevor sie allen zur Verfügung stehen. Sie melden sich pro Funktion und pro Key in Ihrem API-Konto an; bei manchen Funktionen erteilen wir zuerst eine Freigabe, und eine Beta-Funktion kann auf bestimmte Tarife beschränkt sein. Endet Ihr Tarif, endet auch Ihr Zugang zu einer Beta-Funktion, die zu diesem Tarif gehört. Eine Beta-Funktion unterliegt **nicht** dem Verfügbarkeitsziel dieses Artikels und **nicht** der Ankündigungsfrist von 30 Tagen: Wir können sie jederzeit ändern, unterbrechen oder einstellen und teilen das in Ihrem API-Konto mit. Sie können sich jederzeit wieder abmelden; was die Funktion für Ihren Key verändert hat, endet dann. Stellen wir eine Beta-Funktion ein oder machen wir sie für alle verfügbar (dann ist sie keine Beta mehr und es gelten die gewöhnlichen Regeln dieses Artikels), bleibt das mit Datum im Archiv Ihres Kontos sichtbar. Ändert sich dadurch etwas an einem Endpoint, den Sie bereits nutzen, gilt für diese Änderung die Ankündigungsfrist von 30 Tagen. Nehmen Sie an einer Beta-Funktion teil, dürfen wir Ihnen dazu E-Mails senden, zum Beispiel um Ihr Feedback zu erbitten. Im Übrigen gelten diese Bedingungen uneingeschränkt, insbesondere Artikel 6 (was Sie mit den Daten tun dürfen). Bei jeder Anmeldung bestätigen Sie, dass Sie diesen Artikel kennen. Ein Tool im Connector, das wir als Beta kennzeichnen, unterliegt denselben Ausnahmen wie eine Beta-Funktion. Eine Anmeldung ist dafür nicht nötig, da der Connector keinen Key hat.

## 11. Preise, Zahlung und Kündigung

- Preise verstehen sich in Euro und **ohne Umsatzsteuer**.
- Pro läuft monatlich und wird monatlich im Voraus berechnet. Sie können Pro auch jährlich im Voraus bezahlen, zum Jahrestarif, der auf der [API-Seite](https://www.prijsprofeet.nl/api) steht. Business läuft pro Vertragsjahr und wird jährlich im Voraus berechnet. Zahlungsfrist: 14 Tage.
- Sie können zum Ende des laufenden Zeitraums kündigen: bei Pro zum Monatsende (bei Jahreszahlung zum Jahresende), bei Business zum Ende des Vertragsjahres. Bereits gezahlte Beträge werden nicht erstattet, außer wie unten beim Wechsel von Pro zu Business beschrieben.
- Der Wechsel von Pro zu Business ist jederzeit möglich. Das Business-Vertragsjahr beginnt dann am Wechseldatum, zu dem Tarif, der an diesem Tag gilt. Haben Sie Pro jährlich im Voraus bezahlt, verrechnen wir den ungenutzten Teil als Guthaben mit der ersten Business-Rechnung: die Anzahl voller Monate Ihres Pro-Jahres, die noch nicht begonnen haben, zu einem Zwölftel des Betrags, den Sie für dieses Jahr gezahlt haben. Dieses Guthaben wird nicht bar ausgezahlt. Der Wechsel von Business zu Pro ist zum Ende des Vertragsjahres möglich.
- Bei Nichtzahlung dürfen wir den Key sperren, nachdem wir Ihnen eine Erinnerung geschickt haben.
- Preisänderungen kündigen wir mindestens 30 Tage vorher an. Sind Sie damit nicht einverstanden, dürfen Sie zum Datum des Inkrafttretens kündigen.

## 12. Sperrung, Beendigung und Einstellung des Dienstes

Wir dürfen Ihren Zugang mit sofortiger Wirkung sperren oder beenden, wenn Sie gegen diese Bedingungen verstoßen (insbesondere gegen Artikel 6) oder Ihre Nutzung die Stabilität oder Sicherheit des Dienstes gefährdet. Wo das angemessen ist, warnen wir zuerst. Nach der Beendigung gilt die Löschpflicht aus Artikel 7.

**Stellen wir die API selbst ein**, teilen wir das zahlenden Kunden mindestens **3 Monate** vorher per E-Mail mit. Sie dürfen die vor dem Enddatum abgerufenen Daten in diesem Fall bis zum Ende dieser Frist weiter nutzen. Das ist eine Ausnahme von der Löschpflicht aus Artikel 7, damit Sie Zeit zum Umstieg haben. Beenden wir Ihren Zugang wegen Verstoßes gegen diese Bedingungen, gilt diese Ausnahme nicht und Artikel 7 gilt uneingeschränkt.

## 13. Haftung

Unsere Haftung ist auf den Betrag begrenzt, den Sie uns in den **12 Monaten** vor dem schadenverursachenden Ereignis für die API gezahlt haben. Für Kostenlos und Test bedeutet das: Unsere Haftung ist ausgeschlossen, soweit das Gesetz es zulässt.

Wir haften nicht für indirekte Schäden, darunter entgangener Gewinn, verpasste Einsparungen, Umsatzeinbußen, Rufschäden oder Schäden bei Ihren Kunden, zum Beispiel durch falsche, veraltete oder unvollständige Preis-, Ernährungs- oder Matching-Daten oder durch Nichtverfügbarkeit der API.

Diese Beschränkungen gelten nicht bei Vorsatz oder bewusster Leichtfertigkeit unsererseits.

## 14. Gewerbliche Nutzung

Die kostenpflichtigen Tarife (Test, Pro, Business) werden ausschließlich an **Unternehmen und beruflich Handelnde** angeboten, nicht an Verbraucher. Mit der Abnahme eines Keys bestätigen Sie, dass Sie in Ausübung eines Berufs oder Gewerbes handeln.

## 15. Personenbezogene Daten

Die Daten, die die API *zurückgibt* (Produkte, Preise, Angebote), enthalten **keine personenbezogenen Daten**. Was bei uns ankommt, hängt jedoch davon ab, wie Sie bauen:

- **Serverseitig** (Ihr Server fragt uns ab): Wir sehen nur Ihren Server. Keine Daten Ihrer Nutzer gelangen zu uns und ein **Auftragsverarbeitungsvertrag** ist nicht nötig.
- **Device-direct** (die App oder der Browser Ihres Nutzers fragt uns direkt ab): Dann erhalten wir die IP-Adresse dieses Endnutzers. Anfragen mit gültigem Key **speichern wir ohne diese IP-Adresse**: Unsere Zugriffsprotokolle lassen das Feld leer und behalten nur Ihre Partner-ID, Zeitpunkt, Methode und Endpoint. In unseren *Fehler*protokollen kann eine solche IP-Adresse noch vorkommen, wenn eine Anfrage fehlschlägt (bei einer Störung oder bei Ablehnung wegen Überlastung); auch diese speichern wir 30 Tage. Möchten Sie dazu ergänzende Vereinbarungen, schließen wir auf Anfrage einen Auftragsverarbeitungsvertrag.

Bauen Sie serverseitig, ist das auch für Ihr Limit die bessere Wahl: Mit einem Key zählt es auf Ihren Key statt auf eine gemeinsame IP-Adresse (Artikel 3).

Von Kunden mit Key speichern wir dagegen Daten: Ihren Partnernamen, die **E-Mail-Adresse**, mit der Sie den Key beantragt haben (plus die gegebenenfalls angegebene Website oder das Repo), Ihren Tarif und Ihre Limits sowie pro Anfrage Ihre Partner-ID, den Zeitpunkt und den Endpoint, für Abrechnung, Limits, Missbrauchserkennung und Support. Diese E-Mail-Adresse nutzen wir, um Sie zur API selbst zu erreichen: Störungen, Breaking Changes, Release Notes sowie Beginn und Ende Ihres Tests. Keine Werbung, und Sie landen dadurch nicht in einem Newsletter. Zugriffsprotokolle bewahren wir 30 Tage auf. Ihren API-Key speichern wir nur als Hash. Siehe [Datenschutz- und Cookie-Richtlinie](https://www.prijsprofeet.nl/privacy), Artikel 8.

## 16. Änderung dieser Bedingungen

Wir können diese Bedingungen ändern. Zahlende Kunden erhalten Änderungen mindestens **30 Tage** vorher per E-Mail. Sind Sie mit einer Änderung nicht einverstanden, können Sie zum Datum des Inkrafttretens kündigen. Für Nutzer ohne Key gilt die Fassung, die zum Zeitpunkt der Nutzung auf dieser Seite steht.

## 17. Anwendbares Recht

Auf diese Bedingungen findet **niederländisches Recht** Anwendung. Streitigkeiten legen wir dem zuständigen Gericht in dem Bezirk vor, in dem Better Call Birdman ihren Sitz hat, sofern zwingendes Recht nichts anderes bestimmt.

## Kontakt

Fragen zu diesen Bedingungen oder zu einer Testphase oder einem Tarif:  
info@prijsprofeet.nl

Better Call Birdman, KvK 84948396
