---
name: cdc-couverture
description: Mesure la couverture d'un cahier des charges (CDC) par le standard Axelor Open Suite d'une version donnée et produit un tableau GO / NO GO (Excel + Markdown) dont chaque verdict cite une preuve — un emplacement du code AOS ou une page de documentation ouverte. Lit un CDC .xlsx, .docx ou .md déjà découpé en exigences, raisonne sur le comportement et non sur les noms de champs, re-vérifie chaque NO GO. Fonctionne sans sous-agent (Goose). Triggers in French — analyser un cahier des charges, couverture du standard, GO / NO GO, est-ce que AOS le fait, avant-vente, réponse à appel d'offres, un fichier CDC fourni.
user-invocable: true
disable-model-invocation: true
---

# cdc-couverture — GO / NO GO d'un cahier des charges

## Mission

Un client envoie un cahier des charges déjà découpé en exigences. L'avant-vente
doit dire, exigence par exigence, ce que le **standard** AOS d'une version
donnée couvre, avec une preuve pour chaque verdict, puis livrer un classeur
lisible (feuille « Synthèse » puis feuille « Détail »).

Règle d'or : **pas de preuve, pas de verdict.** Un verdict GO, GO sous réserve
ou NO GO cite un emplacement `aos/<module>/<version>/…:ligne` lu avec
`code_read`, ou l'URL d'une page de documentation réellement ouverte. Le
script de mise en forme refuse un tableau où une preuve manque.

Les quatre verdicts sont définis dans `references/verdicts.md`, la méthode
dans `references/methode.md`, les sources dans `references/sources.md`. Lisez
les trois avant la première exigence.

## Prérequis

- Le serveur de recherche `axelor-lookup` (outils `code_versions`,
  `code_search`, `code_resolve`, `code_read`), joignable par le VPN.
- Python 3 pour les deux scripts du dossier `scripts/` de cette compétence
  (`python3` ; sous Windows `python` ou `py -3`). Dans les commandes,
  `<dossier de la compétence>` est le dossier qui contient ce `SKILL.md`.

**Serveur absent ou injoignable.** Le serveur est vérifié dès l'étape 1, et
dans les deux cas vous vous arrêtez là, avant toute extraction, en disant
exactement la phrase qui correspond :

- l'outil `code_versions` n'existe pas dans votre client (serveur pas
  enregistré) :

  > Le serveur de recherche Axelor n'est pas encore configuré dans votre client IA : demandez-le à votre référent (il sera installé automatiquement par une prochaine version). Sans lui, je ne peux pas prouver les verdicts.

- l'outil existe mais l'appel échoue ou expire :

  > Serveur de recherche Axelor injoignable : connectez le VPN puis relancez. Sans lui, je ne peux pas prouver les verdicts.

Ne produisez aucun verdict de mémoire, même « probable ».

## Déroulé

### 1. Le fichier et la version

Il faut le fichier du CDC (.xlsx, .docx ou .md) et la version AOS visée
(par exemple `9.1.9`). S'il en manque un, demandez-le avec `guided-questions`
(pour la version : proposez les versions citées dans le CDC ou la
conversation, plus « autre »). Un .xls, .doc ou .pdf : demandez de
l'enregistrer en .xlsx ou .docx.

Dès que la version est connue, vérifiez le serveur :
`code_versions(aos_version="<version>")`. Outil absent ou échec : la phrase
correspondante ci-dessus (« pas encore configuré » ou « injoignable »), et
rien d'autre. Version inconnue du serveur :
demandez une autre version avec `guided-questions`. Gardez la réponse, elle
sert à l'étape 3.

### 2. Extraire les exigences

```
python3 <dossier de la compétence>/scripts/cdc_extract.py <fichier> --output <dossier du CDC>/exigences.json
```

Options : `--sheet <nom>` (sinon la première feuille), `--column <en-tête ou
lettre>` quand la colonne des exigences n'est pas trouvée, `--no-split-lists`
pour garder entier un titre suivi d'une liste numérotée. Les règles de
découpage sont en tête du script ; l'essentiel :

- tableur : une ligne = une exigence ; n° tiré d'une colonne « N° », « Id »,
  « Réf », sinon numéro de ligne ; section tirée d'une colonne « Section »,
  « Chapitre », « Domaine »… ou des lignes-bandeaux ;
- Word / Markdown : un élément numéroté = une exigence (numérotation
  automatique de Word ou tapée dans le texte, « 3.1 », « 3.2.1 ») ; tout le
  texte jusqu'au titre suivant lui appartient ; un chapitre de premier niveau
  qui a des sous-parties devient une section, un chapitre sans sous-partie
  mais avec du texte reste une exigence ; un sous-titre non numéroté reçoit
  le n° de son parent suivi d'un rang (« 3.1-1 », « 3.1-2 ») ; une liste
  numérotée (« 1. », « 2. »…) qui fait l'essentiel d'un titre est découpée,
  un élément = une exigence (« 2.11 ») ; les lignes « Exigence 4 : … » ou
  « EX-4 : … » (code suivi de « : ») donnent une exigence chacune ; sous un
  élément numéroté, elles en deviennent des sous-exigences (« 3.1-E4 »,
  « 3.1-EX-4 ») et sont signalées dans `notes`.

Le script ne redécoupe jamais une exigence. Il liste dans `ignored` (et sur
sa sortie d'erreur), avec la raison, chaque titre qu'il n'a pas repris,
chaque numéro tapé qu'il a laissé dans le texte (« numéro traité comme
texte »), chaque ligne de tableur lue comme intitulé de section ou sans
texte d'exigence ; un
n° en double est renommé « <n°> (2) ». Montrez le nombre d'exigences, la
colonne ou les titres retenus (lignes de progression du script), les cinq
premières exigences, **toute la liste `ignored`** et **toute la liste
`notes`** (les listes numérotées découpées, les lignes « Exigence N : »
reprises sous un élément numéroté), puis confirmez avec
`guided-questions` :

```
Exigences extraites : 42 (colonne B « Exigence fonctionnelle », n° en colonne A)
  A) C'est bon, on continue
  B) Mauvaise colonne : en choisir une autre
  C) Retirer des éléments qui ne sont pas des exigences (introduction, annexes…)
  D) Reprendre un élément ignoré
  E) Garder chaque titre entier au lieu de découper ses listes numérotées
```

Le choix E relance l'extraction avec `--no-split-lists`. Seules les lignes
« Exigence N : », « Exigence N. » et « CODE-N : » (par exemple « EX-4 : »)
sont reconnues comme lignes d'exigence ; toute autre forme (« EX-4 Texte »,
« Exigence 4 - Texte ») reste du texte de l'exigence qui la contient.

Si le CDC marque des exigences bloquantes (colonne « Priorité », mention
« obligatoire »…), notez leurs n° : elles seront re-vérifiées à l'étape 5.

### 3. Fixer les versions

La réponse de `code_versions` (étape 1) liste les modules de cette version
avec leur source : `public`, `enterprise`, `aop` (socle Axelor Open
Platform). Annoncez en une ligne la version AOP associée, celle du Studio
(module `axelor-studio`) quand il figure dans la liste, les modules
Enterprise (« licence Enterprise ») et chaque avertissement de module absent
du serveur : une exigence qui dépend d'un module absent ne peut pas être
prouvée par le code (cherchez la documentation, sinon confiance faible et
`⚠ À valider`).

### 4. Analyser section par section

Traitez les sections l'une après l'autre, dans l'ordre du CDC. Cela marche
dans tout client, sans sous-agent ; un client qui a des sous-agents peut
traiter plusieurs sections en parallèle, ce n'est jamais nécessaire.

Pour chaque exigence :

1. Reformulez pour vous le **comportement** attendu (qui fait quoi, quand,
   avec quel résultat), pas les mots du CDC.
2. Cherchez ce comportement : `code_search` (avec `aos_version` et
   `scope="aos"`, `glob` pour viser un module ou un type de fichier),
   `code_resolve` pour une classe ou une vue connue, `code_read` pour lire
   la logique trouvée. Ouvrez la page docs.axelor.com qui décrit la
   fonctionnalité quand elle existe. Méthode détaillée :
   `references/methode.md`.
3. Décidez le verdict **sur le comportement, pas sur la présence d'un
   champ** : un champ `iban` ne prouve pas un import de relevés.
4. Notez : verdict, module, « couvert » (Oui / Partiel / Non), ce que fait
   AOS et ce qui manque (deux ou trois phrases, vocabulaire du client),
   preuves (une ou plusieurs, `aos/…:ligne` ou URL), confiance (élevée,
   moyenne, faible), licence Enterprise (oui si seul un module `enterprise`
   couvre l'exigence).

Une exigence qui ne porte pas sur le logiciel (formation, hébergement,
garantie) est « Hors logiciel », sans preuve. Rien trouvé après une vraie
recherche : NO GO, avec comme preuve la recherche faite
(« code_search « camt » dans aos 9.1.9 : aucun résultat ») et la page de
documentation consultée.

Tenez le fichier `<dossier du CDC>/verdicts.json` à jour au fil des sections
(format : `assets/verdicts-modele.json`), pour ne rien perdre si la session
s'interrompt.

### 5. Re-vérifier

Reprenez **chaque NO GO** et **chaque exigence bloquante** du CDC : nouvelle
recherche avec d'autres mots (synonymes métier, nom anglais du concept, nom
de batch ou d'action), lecture du service trouvé. Un NO GO qui tombe devient
GO ou GO sous réserve avec sa preuve ; un NO GO confirmé garde la trace des
deux recherches. Règle complète : `references/methode.md`.

### 6. Produire le classeur

```
python3 <dossier de la compétence>/scripts/cdc_xlsx.py <dossier du CDC>/verdicts.json "<dossier du CDC>/GO-NOGO AOS <version> - <nom du CDC>.xlsx" --md "<dossier du CDC>/GO-NOGO AOS <version> - <nom du CDC>.md"
```

Le script refuse (code 1, « preuve manquante ») si une exigence GO, GO sous
réserve ou NO GO n'a pas de preuve : complétez la preuve, ne changez pas le
verdict pour contourner le refus. Il refuse aussi un verdict ou une
confiance hors des valeurs admises, et un n° d'exigence en double.

### 7. Rendre compte

Dans la conversation, en quelques lignes : les totaux par verdict, les NO GO
et les GO sous réserve décisifs (ceux qui pèsent sur la décision), les
exigences qui demandent une licence Enterprise, les points `⚠ À valider`, et
le chemin des deux fichiers. Pas de copie du tableau entier.

## Ce que la compétence ne fait pas

- Elle ne chiffre pas : le chiffrage d'un écart est un autre travail.
- Elle ne juge pas une instance client ni un code spécifique : seulement le
  standard AOS de la version demandée.
- Elle n'invente rien : une affirmation sans preuve est marquée
  `⚠ À valider` dans l'explication, avec une confiance faible.
