# Sources

## Le serveur de recherche Axelor (`axelor-lookup`)

Serveur interne joignable par le VPN. Il lit les sources AOS (publiques et
Enterprise) et Axelor Open Platform de chaque version. Outils utilisés ici :

| Outil | Usage |
|---|---|
| `code_versions(aos_version=…)` | modules de la version, avec `source` (`public`, `enterprise`, `package`, `aop`) et `warnings` pour les modules absents ou ignorés |
| `code_search(pattern, aos_version=…, scope="aos", glob=…, max_results=…)` | recherche par motif ; rend `matches` (`location`, `line`, `text`), `truncated`, `warnings` |
| `code_resolve(name, aos_version=…)` | trouve une classe ou une vue par son nom ; rend `results` (`location`, `kind`) |
| `code_read(location, start, end)` | lit un fichier ; `total_lines` et `truncated` disent s'il reste à lire |

Passez toujours `aos_version` : sans elle, la recherche peut porter sur une
autre version que celle du CDC. N'utilisez pas les outils `instance_*` ni le
paramètre `client` : une couverture du standard ne regarde ni une instance ni
un code client.

Outils absents du client (serveur pas encore enregistré) ou serveur
injoignable (VPN coupé) : la compétence s'arrête avec la phrase prévue pour
chaque cas dans `SKILL.md` — « pas encore configuré » (demander au
référent) ou « injoignable » (connecter le VPN).

## Le correspondant de versions

`code_versions` s'appuie sur le service public d'Axelor
`https://version-matcher.axelor.com` : pour une version AOS, il donne la
version d'Axelor Open Platform (`aop`) et la version retenue de chaque
module, publique ou Enterprise. Une version de module différente de la
version AOS demandée est normale (les modules Enterprise ont leur propre
numérotation).

## Les modules Enterprise

Un module de source `enterprise` n'est disponible qu'avec une licence
Enterprise. Une exigence couverte seulement par un tel module : verdict GO
sous réserve (la réserve est la licence), colonne « Licence Enterprise » à
oui. Si le serveur signale un module Enterprise absent (`warnings`), son code
n'est pas lisible : appuyez-vous sur la documentation et baissez la
confiance.

## La documentation officielle

- `https://docs.axelor.com/` — documentation fonctionnelle et technique
  d'Axelor Open Suite et d'Axelor Open Platform. Choisissez la page de la
  version la plus proche de celle du CDC ; citez l'URL exacte de la page
  ouverte comme preuve.
- Une page jamais ouverte n'est pas une preuve : ne citez pas une URL
  devinée.
