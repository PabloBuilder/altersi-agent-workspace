---
name: classeur-traitement-export
description: "Préparer un classeur Excel explicable, de la source au tableau d'export en valeurs fixes. Invocation manuelle uniquement."
user-invocable: true
disable-model-invocation: true
---

# Classeur source, traitement, résultats et export

## Objectif

Construire un classeur qui permet de suivre le passage des données d'origine aux valeurs finales, puis de produire un CSV d'import. Expliquer le traitement simplement, sans cacher la logique dans un script ni confondre préparation et import effectif.

Suivre les instructions de routage du projet et le skill XLSX applicable. Pour un import Axelor, consulter aussi les règles correspondant à la méthode envisagée. Le classeur ne donne aucune autorisation de modifier Axelor.

**Terminé quand :** les sources, le périmètre, la destination et les limites sont identifiés, sans écriture sur le système cible.

## Structure attendue

Par défaut, produire un classeur simple de **quatre onglets**, dans l'ordre ci-dessous, sur le modèle du classeur `6073-correction-noms-fullname.xlsx` : `1 Source`, `2 Traitement`, `3 Resultats`, `4 Export valeurs`. Adapter au besoin métier sans ajouter d'onglets ou de tableaux de statut, d'explications ou de versions redondantes. Ne pas empiler de nouvelles feuilles sur des versions intermédiaires : repartir des sources et construire une nouvelle copie claire. Ne jamais modifier les fichiers sources.

Si le fichier d'entrée possède des feuilles d'origine à préserver, les conserver dans la copie sans multiplier les copies visibles ; si cela empêche de respecter le nombre d'onglets demandé, expliquer le compromis et demander confirmation. Pour plusieurs sources, privilégier des blocs clairement identifiés dans `1 Source`, avec provenance et identifiants ; des feuilles source supplémentaires sont acceptables seulement si nécessaires à la fidélité ou expressément demandées.

1. **Source** : reprendre fidèlement les données d'entrée, avec leurs en-têtes et identifiants. Ne pas modifier le fichier original. Si plusieurs sources sont nécessaires, les distinguer et documenter leur provenance, leur environnement et leur date lorsque connue.
2. **Traitement** : présenter, sur les seules lignes à traiter, l'identifiant, les valeurs **avant** et les valeurs **après**, côte à côte. Relier les valeurs initiales à `1 Source` par des formules ; calculer les valeurs après avec des **formules Excel** lisibles et vérifiables, pas des résultats calculés à l'extérieur puis présentés comme des formules. Un script peut préparer les données et écrire les formules, pas masquer la règle métier. Préserver les données non concernées ; documenter les hypothèses, filtres, sources, valeurs vides et doublons.
3. **Résultats** : reprendre l'identifiant et les valeurs **avant / après** par des formules liées à `2 Traitement`, comme dans l'exemple. Montrer clairement ce qui change, sans ajouter des colonnes techniques ou de statut répétitives ; ne pas prétendre que les corrections sont appliquées.
4. **Export valeurs** : tableau final avec uniquement les colonnes nécessaires à l'import, en **valeurs fixes sans formule**, y compris les identifiants de rapprochement. Vérifier la concordance avec les résultats calculés. Cet export est un instantané : si les sources ou formules changent, le recalculer, le régénérer et le revérifier.

Si plusieurs types d'enregistrements exigent des imports différents, prévoir une feuille d'export par type, nommée explicitement : c'est une exception justifiée aux quatre onglets, à expliquer brièvement. Ne jamais mélanger plusieurs blocs dans une feuille destinée à être enregistrée directement en CSV. Si la méthode d'import n'est pas confirmée, présenter ces exports comme des propositions à contrôler, pas comme des fichiers prêts à importer.

**Terminé quand :** le chemin source → formules → avant / après → valeurs fixes est visible et que les exceptions sont exclues.

## Lisibilité

- Dans les feuilles de traitement et de résultats, placer à gauche du tableau une courte explication dans une **case bleue**, en français simple : source, règle et lecture du résultat. Garder l'avant / après immédiatement lisible et ne pas créer d'onglet supplémentaire pour ces explications.
- Les feuilles d'export CSV doivent contenir **uniquement le tableau exportable**, avec les en-têtes et données à partir de A1 : pas de texte d'explication, colonne vide ni bloc supplémentaire. Les explications se trouvent dans les feuilles précédentes.
- Utiliser des noms de feuilles explicites, des en-têtes lisibles et des largeurs adaptées. Ne pas ajouter de colonne `statut`, `validation`, « OK » ou équivalent dans les résultats ou les exports lorsque l'avant / après suffit. Un contrôle technique peut exister dans le traitement uniquement s'il explique une règle nécessaire ; les lignes ambiguës, sans correspondance, multiples ou sans valeur valide sont exclues de l'export et répertoriées séparément pour vérification, sans créer d'onglet inutile dans le classeur principal.
- Ne pas exposer de secrets ni de données personnelles inutiles. Ne jamais écraser silencieusement le fichier d'origine ou un livrable existant.

**Terminé quand :** les tableaux sont compréhensibles sans onglets redondants et que chaque feuille d'export commence en A1.

## Contrôles et livraison

- Vérifier les volumes, l'unicité des identifiants, les lignes retenues et exclues, les résultats attendus et les cas limites. Comparer **chaque ligne** des valeurs fixes de l'export aux résultats calculés, et contrôler leur rattachement à la source. Vérifier également l'absence de formules dans chaque export, leur nombre de lignes et l'absence de doublons ; ne pas se limiter à comparer les totaux ou un seul champ. Une validation du format ne prouve pas l'exactitude métier.
- Recalculer et vérifier les formules avec les outils disponibles selon le skill XLSX. Si le recalcul complet n'est pas possible, le signaler explicitement et ne pas annoncer un classeur entièrement validé.
- Ne pas supposer que le CSV est directement importable : confirmer l'environnement, le modèle, les noms de colonnes et le comportement de la méthode d'import. Pour une relation multiple, préserver les autres liens et tester le comportement d'écrasement et le format du séparateur.
- Avant toute mise à jour dans Axelor : vérifier les droits, le périmètre et les archivés, prévoir un test limité et demander l'autorisation appropriée. Les IDs peuvent différer entre environnements.
- Livrer le chemin exact du classeur final, les volumes vérifiés et les limites ; distinguer fichier prêt pour revue, test d'import et traitement effectivement exécuté. Éviter de multiplier les versions visibles : ranger les intermédiaires hors du dossier de livraison ou les supprimer si leur suppression est autorisée, sans effacer les sources, preuves ou sauvegardes utiles. Si le recalcul ou la vérification échoue, ne pas annoncer un résultat validé.

**Terminé quand :** les contrôles sont exécutés et leurs résultats observés, ou les contrôles impossibles et leurs limites sont explicitement signalés.
