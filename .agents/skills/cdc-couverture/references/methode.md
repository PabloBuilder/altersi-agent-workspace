# Méthode : raisonner sur le comportement

## Le comportement d'abord

Une exigence décrit un comportement : un acteur, un déclencheur, un
résultat. Avant de chercher, écrivez-le pour vous en une phrase :
« quand <événement>, le logiciel <action> et l'utilisateur obtient
<résultat> ». Cherchez ensuite **ce comportement**, pas les mots du CDC.

Pièges classiques :

- **Le champ n'est pas la fonction.** Un champ `iban` sur le tiers ne prouve
  pas un prélèvement SEPA ; un champ `dueDate` ne prouve pas des relances.
  Trouvez le service, le batch ou l'action qui fait le travail.
- **Le libellé n'est pas le comportement.** Un menu « Rapprochement » peut
  ne couvrir qu'un cas manuel ; lisez ce que fait le service.
- **Le mot du client n'est pas celui d'AOS.** « Lettrage » = reconcile,
  « relance » = reminder / dunning, « échéancier » = payment schedule,
  « immobilisation » = fixed asset, « analytique » = analytic. Cherchez les
  deux langues.
- **Possible n'est pas standard.** « Faisable avec le Studio » ou « faisable
  par un développement » n'est pas GO : c'est GO sous réserve (Studio,
  paramétrage lourd) ou NO GO (développement).

## Lire le code AOS d'une fonctionnalité

Les emplacements rendus par le serveur ont la forme
`aos/<artefact>/<version>/<chemin>` ; citez-les avec la ligne lue
(`aos/axelor-account/9.1.9/java/com/axelor/…/XxxServiceImpl.java:120`).

1. **Trouver l'entrée.** `code_search` sur un mot métier anglais avec
   `aos_version` et `scope="aos"` ; restreignez avec `glob` (`*.xml` pour les
   vues et actions, `*Service*.java` pour la logique, `*Batch*.java` pour les
   traitements de masse). `code_resolve` donne directement une classe ou une
   vue dont vous connaissez le nom.
2. **Les vues et les actions** (`views/*.xml`) montrent ce que l'utilisateur
   voit et déclenche : un bouton appelle une `action-method` qui mène au
   contrôleur, puis au service.
3. **Les services** (`service/…ServiceImpl.java`) portent la règle métier :
   lisez la méthode avec `code_read` (fenêtre `start`/`end`), suivez les
   appels utiles, pas tous.
4. **Les batchs** (`service/batch/`, objets `…Batch`) couvrent les
   traitements périodiques ou de masse (relances, lettrage, clôture).
5. **Le modèle** (`domains/*.xml`) dit ce qui est stocké ; utile pour une
   exigence de données, jamais suffisant seul pour une exigence de
   traitement.
6. **Les impressions** (modèles BIRT ou d'impression) pour une exigence
   d'édition.

Une recherche tronquée (`truncated`) ou trop large : affinez le motif ou le
`glob` plutôt que de conclure.

## La documentation

Ouvrez la page docs.axelor.com de la fonctionnalité quand elle existe ;
elle confirme l'usage prévu et sert de preuve lisible pour le client. La
documentation peut être en retard ou en avance sur la version : si elle
contredit le code de la version analysée, le code fait foi et l'explication
le signale. Voir `sources.md`.

## Re-vérification (étape 5)

À re-vérifier : **chaque NO GO** et **chaque exigence que le CDC marque
bloquante** (priorité, « obligatoire », « impératif »), quel que soit son
verdict.

Pour chacune :

1. une seconde recherche avec d'autres mots (synonyme métier, terme
   anglais, nom de batch, d'action ou de menu, autre module plausible) ;
2. la lecture du service ou de la vue trouvés, pas seulement la ligne de
   résultat ;
3. la page de documentation du domaine fonctionnel.

Un NO GO qui tombe devient GO ou GO sous réserve avec sa nouvelle preuve. Un
NO GO confirmé cite les deux recherches. Une exigence bloquante dont le
verdict reste fragile garde une confiance moyenne ou faible et
`⚠ À valider`.

## Tenir le fichier de verdicts

Écrivez `verdicts.json` (modèle : `assets/verdicts-modele.json`) au fil de
l'eau, section par section. Les champs `id`, `section` et `text` viennent
tels quels de l'extraction : ne reformulez pas l'exigence du client.
