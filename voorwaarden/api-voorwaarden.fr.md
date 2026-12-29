<!--
Gegenereerd uit app/templates/seo/api_voorwaarden.html door
scripts/maintenance/export_api_terms.py. Niet met de hand bewerken.
-->

> **Copie d’archive de la traduction française.** Cette traduction est fournie à
> titre informatif. En cas de différence avec le texte néerlandais, le texte
> néerlandais prévaut : <https://www.prijsprofeet.nl/api-voorwaarden>. Ce fichier conserve chaque version sous forme de
> commit, afin que vous puissiez lire ce qui s’appliquait à une date antérieure :
> voir l’[historique de ce fichier](https://github.com/PrijsProfeet/supermarkt-api/commits/main/voorwaarden/api-voorwaarden.fr.md).

# Conditions de l’API

> Cette traduction est fournie à titre informatif. En cas de différence entre la traduction et le texte néerlandais, le texte néerlandais prévaut. Lisez le [texte néerlandais qui fait foi](https://www.prijsprofeet.nl/api-voorwaarden).

Version 1.24, 29 décembre 2026

> **Résumé.** Vous pouvez utiliser nos données pour développer votre propre produit. Vous ne pouvez pas les utiliser pour constituer une copie de notre base de données, vous ne pouvez pas revendre les données brutes, et à la fin d’une période d’essai, vous supprimez les données Pro ; à la fin d’un abonnement, vous supprimez toutes les données stockées. Les prix sont indicatifs ; vérifiez auprès de l’enseigne.

## 1. Qui nous sommes

L’API PrijsProfeet est proposée par **Better Call Birdman**, entreprise individuelle (eenmanszaak) inscrite à la Chambre de commerce néerlandaise sous le numéro **84948396** (« PrijsProfeet », « nous »). Dans les présentes conditions, vous (« vous », « client ») êtes la partie qui utilise l’API.

Nous pouvons transférer le présent contrat, avec tous les droits et obligations, à une personne morale dont le propriétaire de Better Call Birdman détient le contrôle, par exemple une B.V. qui poursuit l’API. En prenant une clé ou en utilisant l’API, vous y consentez dès à présent (article 6:159 du Code civil néerlandais). Nous informons les clients payants d’un tel transfert par e-mail au moins **30 jours** à l’avance, avec la nouvelle dénomination et le numéro KvK. Si vous n’êtes pas d’accord, vous pouvez résilier à la date du transfert. Votre formule, votre clé, votre prix et les présentes conditions se poursuivent inchangés lors du transfert.

## 2. Champ d’application des présentes conditions

Les présentes conditions s’appliquent à **tout** accès à l’API sur `prijsprofeet.nl/api/v1/*`, `prijsprofeet.be/api/v1/*`, `prijsprofeet.de/api/v1/*` et `prijsprofeet.fr/api/v1/*`, avec ou sans clé API, payant ou gratuit. Elles ne s’appliquent pas à l’usage ordinaire du site web ; notre [avis de non-responsabilité](https://www.prijsprofeet.nl/disclaimer) s’applique à celui-ci. Lorsque les présentes conditions diffèrent de cet avis, elles prévalent pour ce qui concerne l’API.

Cela s’applique aussi au connecteur MCP sur `/api/v1/mcp`, avec lequel des assistants et des agents demandent nos données sous forme de texte de réponse. La recherche avec le connecteur fonctionne sans clé. Pour certaines fonctions, comme le calcul du prix d’une recette, nous demandons une clé API, sauf sur les plateformes que nous désignons à cet effet (actuellement, entre autres, Claude et ChatGPT). Si vous envoyez une clé API, l’utilisation est rattachée à cette clé et une limite journalière propre s’applique.

Notre [politique de confidentialité](https://www.prijsprofeet.nl/privacy) s’applique **aux deux** : son article 8 décrit précisément quelles données nous traitons concernant les clients de l’API et combien de temps nous les conservons. Voir aussi l’article 15 ci-dessous.

Vous acceptez les présentes conditions :

- **Gratuit (sans clé) :** en utilisant l’API. Il n’y a pas d’inscription ; l’utilisation vaut donc acceptation.
- **Gratuit (avec clé) :** en demandant une clé gratuite sur la [page API](https://www.prijsprofeet.nl/api). Le formulaire renvoie vers les présentes conditions, et l’e-mail avec lequel vous récupérez la clé y renvoie à nouveau, de sorte que vous pouvez les lire avant d’avoir la clé.
- **Essai, Pro et Business :** en mettant la clé API en service. Nous joignons les présentes conditions à l’e-mail dans lequel vous recevez la clé, avant qu’une facture ne suive.

## 3. Les formules

| Formule | Accès | Limite | Usage commercial | Mention de la source | SLA |
|---|---|---|---|---|---|
| **Gratuit** sans clé | Endpoints publics, aucune clé nécessaire | 30–120 req/min **par endpoint**, par adresse IP | Oui | Obligatoire | Non |
| **Gratuit** avec clé | Les mêmes endpoints ; clé gratuite sur demande | 150 req/min **sur votre clé** au lieu de votre adresse IP | Oui | Obligatoire | Non |
| **Essai** | Tout Pro, temporairement | 300 req/min | Non, évaluation uniquement | Obligatoire | Non |
| **Pro** | + `/match/*`, `/shelf-prices` et `/price-history` | 300 req/min | Oui | Pas nécessaire | Non |
| **Business** | Tout Pro, + `/shelf-prices/history` et `/private-label-equivalents` | jusqu’à 1 000 req/min | Oui | Pas nécessaire | Oui, voir l’article 10 |

Les prix actuels figurent sur la [page API](https://www.prijsprofeet.nl/api). Les prix s’entendent hors TVA.

**À propos des limites.** Sans clé, nous comptons par endpoint et par adresse IP ; avec une clé, nous comptons sur la clé. Si vous développez côté serveur, tous vos utilisateurs partageraient sinon une seule limite d’IP. C’est précisément la raison d’être de la clé gratuite. Les chiffres indiqués sont les limites que nous appliquons aujourd’hui ; nous pouvons les adapter si la charge l’exige. Pour les clients payants, nous ne les abaissons pas sans respecter le délai de préavis de l’article 16.

## 4. Votre clé API

Une clé est personnelle, pour vous ou votre organisation. À cet égard :

- **Gardez-la secrète.** Ne la mettez pas dans du code côté client, un dépôt public ou une application que vous livrez à des utilisateurs finaux. Quiconque possède la clé peut l’utiliser.
- **Le trafic sous votre clé vous est imputé.** Même si quelqu’un d’autre l’utilise. Si vous soupçonnez que votre clé a fuité, demandez-en une nouvelle ou prévenez-nous.
- **Une nouvelle clé remplace l’ancienne.** Si vous demandez à nouveau une clé gratuite avec la même adresse e-mail, nous en générons une nouvelle et l’ancienne cesse immédiatement de fonctionner. Nous affichons une clé **une seule fois** : nous ne conservons nous-mêmes qu’un hash et ne pouvons pas l’afficher à nouveau.
- **Nous ne renouvelons pas les clés payantes via le formulaire.** Cela pourrait casser une intégration en cours. Contactez-nous pour cela.
- **Nous pouvons révoquer une clé** conformément à l’article 12. Une clé révoquée ne revit pas en demandant à nouveau une clé.

## 5. Période d’essai

Sur demande, nous accordons une **période d’essai de 14 jours** avec les fonctionnalités Pro, gratuite et sans coordonnées de paiement. Quelques règles supplémentaires s’appliquent :

- L’essai est destiné à **évaluer**, pas à faire tourner un produit en production ni à en tirer un avantage commercial.
- L’essai **expire automatiquement** ; nous n’avons rien à résilier, et vous non plus. À partir de la date de fin, votre clé continue de fonctionner sur la formule Gratuit, avec l’accès, la limite et les règles qui s’y appliquent (article 3). Les fonctions Pro s’arrêtent alors.
- Une période d’essai par organisation. Un essai ne devient une formule payante que si vous l’acceptez expressément. Rien n’est converti ni prélevé automatiquement.
- Pendant l’essai, aucune garantie de disponibilité ne s’applique et notre responsabilité est exclue dans la mesure où la loi le permet.

> **Obligation de suppression à la fin.** Dans les **14 jours** suivant la fin de la période d’essai, vous supprimez de vos systèmes toutes les données récupérées avec les fonctions Pro, y compris caches, copies, exports et sauvegardes dans la mesure du techniquement possible. Vous ne pouvez donc pas conserver ces données ni continuer à les utiliser. À notre demande, vous confirmez la suppression par écrit.
>
> Les données qui font aussi partie de Gratuit, comme les promotions, vous pouvez les conserver tant que vous continuez à utiliser l’API sur Gratuit. Si vous souscrivez Pro ou Business dans la foulée, vous pouvez conserver toutes les données de l’essai tant que cette formule est en cours. Pour les données d’un essai, cette règle prévaut sur l’article 7. Après la fin d’une formule payante, l’article 7 s’applique.

## 6. Ce que vous pouvez et ne pouvez pas faire avec les données

Tant que votre formule court, nous vous accordons un droit **non exclusif, non transférable et révocable** d’interroger les données via l’API et de les traiter dans votre propre produit, service, recherche ou outil interne.

Ne sont pas autorisés :

- **Reconstituer le jeu de données.** Extraire des données de manière systématique ou à grande échelle afin de reconstituer, recréer ou dupliquer (une partie substantielle de) notre base de données.
- **Revente de données brutes.** Revendre, transmettre ou proposer les données telles quelles comme votre propre flux de données ou API. Construire un produit qui s’appuie sur les données est autorisé ; revendre les données elles-mêmes ne l’est pas.
- **Contourner les limites.** Utiliser plusieurs clés ou comptes, partager des clés avec des tiers ou contourner les limites de débit.
- **Laisser entendre qu’un supermarché est derrière nous.** Nous sommes indépendants et n’avons aucun lien avec les enseignes citées ; ne présentez pas les données comme provenant d’une enseigne ou approuvées par elle.
- Tout usage contraire à la loi ou qui nuit au service, à l’infrastructure ou à d’autres utilisateurs.

**Où se situe la limite de la « reconstitution ».** Elle concerne *la manière dont vous récupérez*, pas *la quantité que vous conservez*.

- **Synchroniser les promotions en cours est autorisé.** Vous pouvez récupérer régulièrement, dans leur intégralité, les promotions qui sont en cours ou qui commencent prochainement via les endpoints de liste (`/api/v1/products` et `/api/v1/search`), page par page, par enseigne ou toutes à la fois, pour tenir votre produit à jour. C’est à cela que servent ces endpoints. Les promotions sont mises à jour une fois par nuit ; quelques récupérations par jour sont donc largement suffisantes.
- **Demander ce dont vos utilisateurs ou votre produit ont besoin** est un usage normal, même si beaucoup de données se sont accumulées au bout d’un an, et même s’il s’agit de prix en rayon et pas seulement de promotions.
- **Parcourir le catalogue produit par produit n’est pas autorisé.** Demander tous les produits ou tous les EAN à la suite, que quelqu’un les ait demandés ou non, constitue l’extraction décrite à la première ligne ci-dessus, même s’ils sont peu nombreux. Par exemple : chaque identifiant de produit via `/api/v1/products/{id}` ou chaque EAN via les endpoints de recherche ou de correspondance. Si vous voulez toutes les promotions en cours, utilisez les endpoints de liste du premier point.

Ce que vous avez conservé dans le cadre d’un usage normal, vous pouvez le garder et l’afficher tant que votre formule court ; l’article 7 dit ce qu’il en advient à la fin de votre formule.

**Le connecteur.** Les réponses du connecteur sont destinées à être montrées à un utilisateur. Les mêmes règles que ci-dessus s’appliquent à leur demande et à leur utilisation : vous ne reconstruisez pas systématiquement le jeu de données avec elles et vous ne proposez pas les réponses comme flux de données ou API propre. La mention de la source prévue par le présent article s’applique à tout usage du connecteur, avec ou sans clé : indiquez PrijsProfeet comme source, avec un lien vers la page du produit ou de la marque cité. Le connecteur a une limite journalière pour les appelants autres que les plateformes Claude et ChatGPT ; si vous avez besoin de plus, utilisez l’API avec une clé. Nous pouvons limiter l’usage par appelant, et le niveau des limites ne figure pas dans les présentes conditions.

**Mention de la source, uniquement pour Gratuit et Essai.** Si vous utilisez l’API sans clé ou pendant une période d’essai, et que vos utilisateurs voient les données, vous mentionnez de façon visible **PrijsProfeet** comme source, avec un lien vers `prijsprofeet.nl`, vers `prijsprofeet.be` si vous utilisez les données belges, vers `prijsprofeet.de` si vous utilisez les données allemandes ou vers `prijsprofeet.fr` si vous utilisez les données françaises, sur chaque écran ou page où ces données apparaissent. Qui ne paie rien paie en mention de la source.

**Pro et Business en sont dispensés** : vous pouvez intégrer les données dans votre propre produit sans mention de la source.

## 7. Mise en cache, stockage et suppression

Vous pouvez mettre en cache et stocker des données tant que votre formule court ; cela fait partie d’un usage normal. Les prix changent chaque semaine : ne mettez pas en cache les données de prix plus de 24 heures, afin que vos utilisateurs ne voient pas une promotion expirée.

**Ces 24 heures concernent le prix que vous affichez comme *actuel***, pas ce que vous avez mesuré vous-même. Vous pouvez conserver et afficher vos propres observations (ce que vous avez récupéré chez nous et quand) tant que votre formule court, par exemple pour repérer un prix de référence gonflé. Ce qui n’est pas autorisé, c’est de transmettre cette série comme jeu de données ou flux : la publier sous forme de fichier téléchargeable, dans un dépôt public ou via une API propre. Voir aussi l’article 6.

Si votre formule, votre période d’essai ou le présent contrat prend fin, vous **supprimez de vos systèmes les données obtenues via l’API dans les 14 jours**, y compris caches et copies. Vous pouvez conserver les données dérivées et agrégées qui ne sont pas rattachables à notre jeu de données (par exemple une statistique dans un rapport). À notre demande, vous confirmez la suppression par écrit.

**Preuve de ce que vous avez affiché.** Si vous avez affiché des prix à vos utilisateurs, vous pouvez conserver, après la fin de votre formule, un registre de ce que vous avez affiché : quel prix, de quelle enseigne, quand et où. Vous n’utilisez ce registre que comme preuve en cas de plainte, de contrôle ou de litige portant sur ce que vous avez affiché. Vous ne le réutilisez pas dans votre produit, vous ne le publiez pas et vous ne le transmettez pas. Vous le conservez au maximum 2 ans après la fin de votre formule, ou plus longtemps tant qu’une plainte, un contrôle ou un litige commencé dans ce délai est en cours. C’est une exception à l’obligation de suppression ci-dessus. Elle ne s’applique pas après une période d’essai (vous n’y affichez rien à des utilisateurs, article 5), ni si nous mettons fin à votre accès pour violation des présentes conditions (article 12).

**Jeux de données.** Un jeu de données de [prijsprofeet.nl/datasets](https://www.prijsprofeet.nl/datasets/) est une copie sous licence propre et n’est pas soumis à l’obligation de suppression du présent article. Cette licence ne donne pas accès à l’API. Les données que vous obtenez par l’API restent soumises aux présentes conditions, même si les mêmes données figurent dans votre jeu de données.

## 8. Propriété intellectuelle

Les noms, descriptions et images des produits sont la propriété des supermarchés et ayants droit concernés ; nous n’en revendiquons pas la propriété. Nos droits, y compris le droit sur les bases de données, s’appliquent en revanche à la **collection** (le jeu de données normalisé, enrichi et historique que nous constituons et tenons à jour). Les présentes conditions vous donnent un droit d’usage, pas la propriété.

**Emplacements des magasins issus d’OpenStreetMap.** Les magasins et leurs adresses fournis par `/api/v1/stores/search` proviennent d’OpenStreetMap et relèvent de l’Open Database License (ODbL 1.0), et non de nos droits sur la collection. Les articles 6 et 7 ne s’appliquent pas à ces données : vous pouvez les conserver, les partager et les transmettre selon les conditions de l’ODbL, avec la mention « © les contributeurs d’OpenStreetMap ». La liste complète par pays est disponible sous forme de fichier dans notre dépôt public [PrijsProfeet/supermarkt-api](https://github.com/PrijsProfeet/supermarkt-api). Les prix et les promotions ne figurent pas dans cette réponse et restent soumis aux présentes conditions.

**Rappels de produits officiels.** Les avis fournis par `/api/v1/recalls` proviennent d’organismes officiels et relèvent de la licence indiquée avec la source dans la réponse (actuellement CC0 pour la NVWA et la Licence Ouverte 2.0 pour RappelConso), et non de nos droits sur la collection. Les articles 6 et 7 ne s’appliquent pas à ces avis : vous pouvez les conserver, les partager et les transmettre selon les conditions de cette licence. La liste n’est pas un contrôle de sécurité complet : l’absence d’un produit ne signifie pas qu’il est sûr, et l’avis officiel fait foi. Cet endpoint n’est pas couvert par l’objectif de disponibilité de l’article 10. Les prix et les promotions ne figurent pas dans cette réponse et restent soumis aux présentes conditions.

## 9. Origine et fiabilité des données

**D’où viennent les données.** Nous collectons les prix et promotions à partir de sources publiques et de flux mis à notre disposition, une fois par nuit et par enseigne. Nous ne nous connectons nulle part et ne récupérons aucune donnée située derrière un compte ou un accès payant.

**Ce que nous enregistrons :** nom du produit, marque, prix, prix promotionnel et mécanisme, dates de validité, EAN, taille du conditionnement, catégorie et l’emplacement de l’image du produit. **Ce que nous n’enregistrons pas :** aucune donnée clients des supermarchés, ni stocks, marges ou autres données d’entreprise.

**Combien de temps.** Les promotions actuelles disparaissent dès qu’elles expirent. Nous conservons sans limite notre propre série d’observations (quel prix nous avons vu quel jour) ; c’est cette série à laquelle Pro et Business donnent accès.

**Questions des supermarchés.** Si vous êtes un supermarché et avez des questions sur la façon dont nous traitons vos prix, écrivez à [info@prijsprofeet.nl](mailto:info@prijsprofeet.nl).

Les données sont compilées avec soin, mais :

- les prix et promotions peuvent différer du prix actuel en magasin ou en ligne ;
- les correspondances entre enseignes par **EAN** sont exactes, mais toutes les enseignes ne publient pas d’EAN. Si une correspondance ne donne aucun résultat par EAN, une **approximation** par nom, marque et catégorie suit. Elle est indicative et parfois erronée : ce n’est pas une identité de produit ;
- les classifications alimentaires (bio, végane, sans gluten, sans lactose) sont déduites automatiquement et sont indicatives, non garanties ;
- les prévisions (« Profeet voorspelt ») sont des estimations statistiques, pas des engagements.

Si vous développez sur cette base un service pour des utilisateurs finaux, vous ajoutez vous-même une réserve appropriée et renvoyez vos utilisateurs à l’enseigne pour le prix actuel. L’API est fournie **"en l’état"**, sans garantie que les données soient exactes, complètes ou adaptées à votre usage.

## 10. Disponibilité, assistance et modifications

Pour Gratuit, Essai et Pro, nous ne donnons **aucune garantie de disponibilité**. Nous faisons de notre mieux, mais maintenance, pannes et interruptions peuvent survenir.

Pour **Business**, nous visons une **disponibilité de 99,5 % par mois civil** sur chaque hôte que vous utilisez (`prijsprofeet.nl`, `prijsprofeet.be`), mesurée par notre propre supervision. Chaque hôte est mesuré séparément ; si vous en utilisez deux, l’objectif s’applique à chacun d’eux et non à une moyenne. `prijsprofeet.de` et `prijsprofeet.fr` ne sont pas encore couverts par cet objectif. Si nous n’atteignons pas l’objectif sur un hôte que vous utilisez, vous recevez sur demande un avoir proportionnel au prix mensuel. Cet avoir est votre **seul** recours si l’objectif n’est pas atteint. **Les mises en production et la maintenance comptent** : si l’API tombe pendant une mise à jour ou une maintenance, c’est une panne comme une autre. Seuls sont exclus de la mesure : la **force majeure**, les attaques contre l’infrastructure, les pannes chez notre hébergeur ou notre fournisseur de CDN, et les pannes ou modifications chez les supermarchés dont nous tirons les données.

**L’assistance** passe par [info@prijsprofeet.nl](mailto:info@prijsprofeet.nl). Nous sommes joignables les **jours ouvrables de 09:00 à 17:00** (Europe/Amsterdam) et répondons à un signalement de panne reçu dans cette plage **dans un jour ouvrable**. Les clients Business sont prioritaires. C’est le seul canal d’assistance ; un signalement par un autre canal ne fait pas courir le délai.

En dehors de ces heures, la surveillance continue de tourner : une sonde externe vérifie toutes les 30 secondes que l’API est joignable, les alertes vont directement à l’administrateur et les services redémarrent d’eux-mêmes après un plantage. Ce n’est **pas une assistance 24 h/24 et 7 j/7**, et nous ne la promettons pas : une panne qui commence un samedi soir et ne se résout pas d’elle-même peut durer jusqu’au lendemain matin. État en direct du site et de l’API, et les chiffres mensuels de cet article : [status.prijsprofeet.nl](https://status.prijsprofeet.nl) — hébergé en externe, donc consultable aussi pendant une panne chez nous.

**Sauvegarde et restauration.** Chaque nuit, nous sauvegardons toutes les données sur un second site, en dehors de notre serveur. Si le serveur est entièrement perdu, l’API est de nouveau disponible sur un nouveau serveur en quelques heures, avec les données de la dernière sauvegarde nocturne (au plus 24 heures). Nous avons chronométré la restauration : 45 minutes le 22 décembre 2026.

L’API est en développement : endpoints, champs et couverture évoluent. En cas de **modification rompant la compatibilité** d’un endpoint payant, nous en informons les clients payants au moins **30 jours** à l’avance par e-mail. Les modifications sans rupture (nouveaux champs, nouvelles enseignes, meilleure couverture) sont déployées sans annonce.

<a id="beta"></a>**Fonctionnalités bêta.** Certaines fonctionnalités sont d’abord proposées en bêta, afin de les tester avec quelques clients avant qu’elles soient disponibles pour tous. Vous vous inscrivez par fonctionnalité et par clé dans votre compte API ; pour certaines fonctionnalités, nous donnons d’abord notre accord, et une fonctionnalité bêta peut être limitée à certaines formules. Si votre formule prend fin, votre accès à une fonctionnalité bêta liée à cette formule prend fin également. Une fonctionnalité bêta n’est **pas** couverte par l’objectif de disponibilité du présent article et **pas** non plus par le délai de préavis de 30 jours : nous pouvons la modifier, l’interrompre ou l’arrêter à tout moment, et nous l’indiquons dans votre compte API. Vous pouvez vous désinscrire à tout moment ; ce que la fonctionnalité avait modifié pour votre clé cesse alors. Si nous arrêtons une fonctionnalité bêta, ou la rendons disponible pour tous (ce n’est alors plus une bêta et les règles ordinaires du présent article s’appliquent), cela reste visible avec sa date dans l’archive de votre compte. Si cela modifie un endpoint que vous utilisez déjà, le délai de préavis de 30 jours s’applique bien à cette modification. Si vous participez à une fonctionnalité bêta, nous pouvons vous écrire à son sujet, par exemple pour vous demander votre avis. Pour le reste, les présentes conditions s’appliquent pleinement, l’article 6 (ce que vous pouvez faire avec les données) en particulier. À chaque inscription, vous confirmez connaître le présent article. Un outil du connecteur que nous désignons comme bêta relève des mêmes exceptions qu’une fonctionnalité bêta. Il n’est pas nécessaire de s’inscrire, puisque le connecteur n’a pas de clé.

## 11. Prix, paiement et résiliation

- Les prix sont en euros et **hors TVA**.
- Pro est mensuel et facturé mensuellement à l’avance. Vous pouvez aussi payer Pro à l’année à l’avance, au tarif annuel indiqué sur la [page API](https://www.prijsprofeet.nl/api). Business court par année contractuelle et est facturé annuellement à l’avance. Délai de paiement : 14 jours.
- Vous pouvez résilier à la fin de la période en cours : pour Pro le mois (l’année en cas de paiement annuel), pour Business l’année contractuelle. Les montants déjà payés ne sont pas remboursés, sauf comme indiqué ci-dessous pour le passage de Pro à Business.
- Le passage de Pro à Business est possible à tout moment. L’année contractuelle Business commence alors à la date du changement, au tarif en vigueur ce jour-là. Si vous avez payé Pro à l’année à l’avance, nous imputons la part inutilisée sous forme d’avoir sur la première facture Business : le nombre de mois complets de votre année Pro qui n’ont pas encore commencé, à raison d’un douzième du montant payé pour cette année. Cet avoir n’est pas versé en espèces. Le passage de Business à Pro est possible à la fin de l’année contractuelle.
- En cas de non-paiement, nous pouvons suspendre la clé après vous avoir envoyé un rappel.
- Nous annonçons les modifications de prix au moins 30 jours à l’avance. Si vous n’êtes pas d’accord, vous pouvez résilier à la date d’effet.

## 12. Suspension, résiliation et arrêt du service

Nous pouvons suspendre ou mettre fin à votre accès avec effet immédiat si vous enfreignez les présentes conditions (en particulier l’article 6) ou si votre usage met en danger la stabilité ou la sécurité du service. Lorsque c’est raisonnable, nous avertissons d’abord. Après la résiliation, l’obligation de suppression de l’article 7 s’applique.

**Si nous arrêtons nous-mêmes l’API**, nous en informons les clients payants par e-mail au moins **3 mois** à l’avance. Dans ce cas, vous pouvez continuer à utiliser les données récupérées avant la date de fin jusqu’à la fin de ce délai. Il s’agit d’une exception à l’obligation de suppression de l’article 7, afin que vous ayez le temps de passer à autre chose. Si nous mettons fin à votre accès pour violation des présentes conditions, cette exception ne s’applique pas et l’article 7 s’applique pleinement.

## 13. Responsabilité

Notre responsabilité est limitée au montant que vous nous avez payé pour l’API au cours des **12 mois** précédant l’événement dommageable. Pour Gratuit et Essai, cela signifie : notre responsabilité est exclue, dans la mesure où la loi le permet.

Nous ne sommes pas responsables des dommages indirects, notamment manque à gagner, économies manquées, perte de chiffre d’affaires, atteinte à la réputation ou dommage chez vos clients, par exemple en raison de données de prix, alimentaires ou de correspondance inexactes, périmées ou incomplètes, ou de l’indisponibilité de l’API.

Ces limitations ne s’appliquent pas en cas de dol ou de faute intentionnelle de notre part.

## 14. Usage professionnel

Les formules payantes (Essai, Pro, Business) sont proposées exclusivement aux **entreprises et aux utilisateurs professionnels**, pas aux consommateurs. En prenant une clé, vous confirmez agir dans l’exercice d’une profession ou d’une entreprise.

## 15. Données personnelles

Les données que l’API *renvoie* (produits, prix, promotions) ne contiennent **aucune donnée personnelle**. Ce qui nous parvient dépend en revanche de la façon dont vous développez :

- **Côté serveur** (votre serveur nous interroge) : nous ne voyons que votre serveur. Aucune donnée de vos utilisateurs ne nous parvient et **aucun contrat de sous-traitance** n’est nécessaire.
- **Device-direct** (l’application ou le navigateur de votre utilisateur nous interroge directement) : nous recevons alors l’adresse IP de cet utilisateur final. Nous **conservons les requêtes avec une clé valide sans cette adresse IP** : nos journaux d’accès laissent le champ vide et ne conservent que votre identifiant de partenaire, l’heure, la méthode et l’endpoint. Une telle adresse IP peut encore figurer dans nos journaux d’*erreurs* lorsqu’une requête échoue (en cas de panne ou de refus pour cause de surcharge) ; nous les conservons également 30 jours. Si vous souhaitez des accords complémentaires à ce sujet, nous concluons sur demande un contrat de sous-traitance.

Si vous développez côté serveur, c’est aussi le meilleur choix pour votre limite : avec une clé, elle se compte sur votre clé et non sur une adresse IP partagée (article 3).

Nous conservons en revanche des données sur les clients avec une clé : votre nom de partenaire, l’**adresse e-mail** avec laquelle vous avez demandé la clé (plus le site ou le dépôt éventuellement indiqué), votre formule et vos limites, et par requête votre identifiant de partenaire, l’heure et l’endpoint, pour la facturation, les limites, la détection d’abus et l’assistance. Nous utilisons cette adresse e-mail pour vous joindre au sujet de l’API elle-même : pannes, modifications rompant la compatibilité, notes de version, ainsi que le début et la fin de votre essai. Pas de publicité, et vous n’êtes pas inscrit à une newsletter. Nous conservons les journaux d’accès 30 jours. Nous ne conservons votre clé API que sous forme de hash. Voir la [Politique de confidentialité et de cookies](https://www.prijsprofeet.nl/privacy), article 8.

## 16. Modification des présentes conditions

Nous pouvons modifier les présentes conditions. Les clients payants reçoivent les modifications par e-mail au moins **30 jours** à l’avance. Si vous n’êtes pas d’accord avec une modification, vous pouvez résilier à la date d’effet. Pour les utilisateurs sans clé, la version figurant sur cette page au moment de l’utilisation s’applique.

## 17. Droit applicable

Le **droit néerlandais** s’applique aux présentes conditions. Nous soumettons les litiges au tribunal compétent de l’arrondissement où Better Call Birdman est établie, sauf disposition impérative contraire.

## Contact

Questions sur les présentes conditions, sur une période d’essai ou une formule :  
info@prijsprofeet.nl

Better Call Birdman, KvK 84948396
