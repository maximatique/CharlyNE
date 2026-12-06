# CharlyNé v1.5.0 LIVE

Cette release part de `b1a57c355e100f67fa37f4f14eb694669d744d23` sur `main`. Les cinq fichiers distribués de la KB STABLE v1.4.0 correspondent octet pour octet à ceux de la Skill v1.4.0. Le périmètre couvre 115 connaissances, 126 relations, 17 sources et 16 compétences. L’enrichissement doctrinal proposé dans la PR #1 reste un chantier séparé.

La KB LIVE ouvre Agenda, Actualités et Dans les médias avec la navigation native. Quatre sources restent en standby. La consultation utilise la date et l’heure réelles, signale les indisponibilités et les éventuelles divergences avec STABLE et distingue les déclarations politiques des faits vérifiés indépendamment. Le manifeste Drive v1.4.0 est conservé comme référence historique. Aucun service supplémentaire ni clé API IA n’est requis.

## Distributions générées

| Usage | Fichier |
| --- | --- |
| Skill ChatGPT / Codex | [skill.zip](skill.zip) |
| Skill Claude compatible Agent Skills | [charly-claude-skill.zip](charly-claude-skill.zip) |
| Projet ChatGPT | [charly-chatgpt-project.zip](charly-chatgpt-project.zip) |
| Projet Claude | [charly-claude-project.zip](charly-claude-project.zip) |
| Gem Gemini | [charly-gemini-project.zip](charly-gemini-project.zip) |
| Universal Markdown | [charly-universal-project.zip](charly-universal-project.zip) |

Les rapports [toutes distributions](project-validation-report.json) et [Skills](skill-validation-report.json) donnent les empreintes SHA-256, tailles, nombres d’entrées et empreintes des fichiers KB communs. Le `skill.zip` à la racine est la copie de compatibilité de la Skill ChatGPT / Codex.

## Vérifications exécutées

- Compilation avec Python 3.12 et comparaison des résultats de deux compilations successives.
- Intégrité JSON/JSONL, unicité des identifiants, résolution des sources, relations et compétences. Les 40 scénarios de référence historiques ont été vérifiés pour la résolution de leurs identifiants attendus.
- Cohérence des manifestes, conservation du schéma et des contenus STABLE, identité et alias, registre des trois sources actives et des quatre sources standby.
- Six tests unitaires avec cas de référence sur les dates civiles, fins inclusives, heures et fuseaux, changement d’heure, événements passés ou annulés, reports et dates inconnues, indisponibilité, couverture partielle et agenda vide.
- Intégrité CRC, structure, absence de doublons et présence des mêmes fichiers KB dans les six ZIP. Contrôle indépendant avec `unzip -tq`.
- Consultation HTTP le 6 décembre 2026 à 18 h 07 (Paris). Les trois pages actives ont répondu avec le statut 200 et le titre attendu. Les 18 balises horaires publiées dans la réponse HTML de l’agenda étaient postérieures à l’heure de contrôle.

## Limites de validation

Les tests de filtrage et de repli exercent le contrat de consultation sur cas de référence. Les instructions embarquées sont exécutées par l’assistant de chaque plateforme. L’import dans les interfaces natives et les réponses de modèles après installation restent à vérifier. L’accès aux pages peut varier selon la plateforme, la conversation et le site source. Les flux standby sont contrôlés dans le registre. Le cadre légal embarqué reste soumis à la relecture prévue par la spécification.

Maximatique - Bureau NÉ 13 - Aix en Provence

Initiative indépendante de soutiens. Ce site ne dépend ni de Nouvelle Énergie ni de David Lisnard.
