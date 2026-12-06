# CharlyNé — Spécification v1.5 LIVE

Cette évolution s’applique à la release v1.5.0 et complète la [spécification v1.4](Specifications_Charly_Coach_militant_NE_v1.4.md). Pour la consultation LIVE et la distribution, les règles ci-dessous remplacent celles de la v1.4. Les règles de conversation, de production et de responsabilité restent décrites dans le socle.

## Identité

CharlyNé, identifiant et dossier racine `charly-coach-militant-ne`, handle `@charly`. Alias `@charlyné`, `CoachNé`, `Lisnardassistant`, `assitantné`, `Charlyne` et `coachmilitant`.

Maximatique - Bureau NÉ 13 - Aix en Provence

Initiative indépendante de soutiens. Ce site ne dépend ni de Nouvelle Énergie ni de David Lisnard.

## Contrat STABLE et LIVE

`charly_kb_manifest.json` versionne la distribution et référence deux couches.

- STABLE réutilise les cinq fichiers de données et de schéma de la release v1.4.0 à l’identique. Les identifiants de connaissances, sources, compétences et relations sont ceux de la v1.4.0. L’ontologie reste en 0.4.0.
- LIVE est défini par le [registre versionné](../src/kb/charly_live_sources.json) et les [règles de consultation](../src/kb/charly_live.md). Le manifeste de 2026 sur Drive est référencé comme historique. Les résultats des consultations courantes proviennent des pages web ouvertes à la demande.

Le registre contient l’identifiant, l’état, le sujet, l’origine et l’URL. Les trois pages actives sont publiques et proviennent de Nouvelle Énergie. Les quatre flux en standby restent hors de la consultation et de la disponibilité requise.

## Consultation et provenance

Pour les informations récentes, le runtime de la plateforme ouvre les pages pertinentes via la navigation native. La date réelle de lecture détermine le filtre d’agenda. Interpréter une date civile dans le fuseau Europe/Paris en l’absence de fuseau explicite, exclure tout événement passé ou annulé et appliquer les règles LIVE pour les dates incomplètes. Signaler les pannes et la couverture partielle. Pour une donnée actuelle invérifiable, indiquer `NON_DOCUMENTED` et, si pertinent, fournir le contexte STABLE.

Attribuer une déclaration politique à sa source et à son auteur. Pour qualifier de vérifié indépendamment un fait cité par une source politique, identifier et consulter une preuve distincte qui le confirme. La source primaire documente ce qu’elle publie. Les divergences avec STABLE sont signalées et traitées lors d’une consolidation versionnée.

## Distributions et validation

Les deux Skills, les deux Projets, le Gem et Universal Markdown embarquent les huit fichiers de la même KB logique. Les adaptateurs portent les instructions d’installation et d’accès web de leur plateforme. La validation contrôle les données, les identifiants et relations, les règles temporelles et de repli sur cas de référence, l’intégrité des ZIP et l’égalité de leur KB. L’exécution interactive dépend de l’offre, des outils et des paramètres du compte sur chaque plateforme.
