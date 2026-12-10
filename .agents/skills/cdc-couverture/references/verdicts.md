# Les quatre verdicts

Un verdict dit ce que le **standard** AOS de la version analysée fait de
l'exigence, sans développement spécifique. Il se décide sur le comportement
observé dans le code ou la documentation, jamais sur une impression.

| Verdict | Définition | Preuve |
|---|---|---|
| **GO** | Le standard couvre l'exigence telle quelle, au plus par paramétrage simple (une case à cocher, une configuration, une séquence, un modèle d'impression existant). | Obligatoire |
| **GO sous réserve** | Le standard couvre l'essentiel, mais un écart subsiste : paramétrage lourd ou Studio, licence Enterprise, comportement proche mais pas identique, point à confirmer avec le client. L'explication nomme la réserve. | Obligatoire |
| **NO GO** | Le standard ne couvre pas l'exigence : il faut un développement spécifique, un connecteur ou un autre outil. | Obligatoire (la recherche faite) |
| **Hors logiciel** | L'exigence ne porte pas sur le logiciel : prestation, formation, hébergement, organisation, matériel, clause contractuelle. | Aucune |

## Exemples (CDC fictif d'une brasserie)

- « Saisie des écritures avec contrôle de l'équilibre débit / crédit. » —
  **GO** : la validation d'une écriture refuse un déséquilibre ; preuve :
  le service de validation des écritures (`aos/axelor-account/<version>/…:ligne`).
- « Lettrage automatique des comptes de tiers selon nos règles. » —
  **GO sous réserve** : le lettrage automatique existe, les règles se
  paramètrent mais celles du client sont à confirmer ; preuve : le batch de
  lettrage et la page de documentation du lettrage.
- « Import des relevés bancaires au format XYZ propriétaire. » — **NO GO**
  si aucun lecteur de ce format n'existe ; preuve : les deux recherches
  faites et leur résultat vide, plus la page de documentation des relevés
  bancaires listant les formats pris en charge.
- « Prévisions de trésorerie sur 12 mois. » — **GO** ou **GO sous réserve**
  selon le module qui le porte ; si seul un module `enterprise` le couvre :
  « Licence Enterprise » = oui et la réserve le dit.
- « Formation de dix utilisateurs clés. » — **Hors logiciel**.

## Les autres colonnes

- **Couvert** : Oui (GO), Partiel (GO sous réserve), Non (NO GO), vide pour
  Hors logiciel.
- **Module AOS** : l'artefact qui porte le comportement (`axelor-account`,
  `axelor-bank-payment`…), vide si rien.
- **Ce que fait AOS / ce qui manque** : deux ou trois phrases dans le
  vocabulaire du client ; pour une réserve ou un NO GO, ce qui manque
  exactement.
- **Confiance** : *élevée* — code lu et comportement vérifié, ou page de
  documentation explicite ; *moyenne* — code trouvé mais lecture partielle,
  ou documentation seule sur un point fin ; *faible* — indice indirect,
  module absent du serveur, interprétation de l'exigence incertaine
  (ajoutez `⚠ À valider` dans l'explication).
- **Licence Enterprise** : oui quand l'exigence n'est couverte que par un
  module dont `code_versions` donne la source `enterprise`.
