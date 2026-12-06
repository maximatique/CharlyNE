# CharlyNé — Coach Nouvelle Énergie

**v1.5.0 LIVE** associe la KB STABLE v1.4.0 à la consultation des pages publiques au moment de la demande. Spécification v1.5, ontologie 0.4.0.

CharlyNé répond via `@charly` et les alias `@charlyné`, `CoachNé`, `Lisnardassistant`, `assitantné`, `Charlyne` et `coachmilitant`. L’identifiant de la Skill et son dossier racine sont `charly-coach-militant-ne`.

Maximatique - Bureau NÉ 13 - Aix en Provence

Initiative indépendante de soutiens. Ce site ne dépend ni de Nouvelle Énergie ni de David Lisnard.

## Connaissances

- **KB STABLE** embarquée à l’identique depuis la v1.4.0 avec 115 connaissances, 126 relations, 17 sources et 16 compétences.
- **KB LIVE** consultée sur les pages Agenda, Actualités et Dans les médias via l’outil web natif de la plateforme. Quatre sources restent en standby. Le registre et les règles de consultation sont livrés dans chaque archive.

Consulter le [registre des sources](src/kb/charly_live_sources.json), les [règles LIVE](src/kb/charly_live.md) et la [spécification v1.5](docs/Specifications_Charly_Coach_militant_NE_v1.5.md).

## Installation

| Distribution | Archive |
| --- | --- |
| Skill ChatGPT / Codex | [skill.zip](releases/v1.5.0/skill.zip) |
| Skill Claude | [charly-claude-skill.zip](releases/v1.5.0/charly-claude-skill.zip) |
| Projet ChatGPT | [charly-chatgpt-project.zip](releases/v1.5.0/charly-chatgpt-project.zip) |
| Projet Claude | [charly-claude-project.zip](releases/v1.5.0/charly-claude-project.zip) |
| Gem Gemini | [charly-gemini-project.zip](releases/v1.5.0/charly-gemini-project.zip) |
| Universal Markdown | [charly-universal-project.zip](releases/v1.5.0/charly-universal-project.zip) |

Pour une Skill, importer son ZIP sur la plateforme ou installer le dossier extrait à l’emplacement dédié aux Skills. Pour un Projet ou Gem, copier `INSTRUCTIONS.md` dans les instructions et joindre les fichiers de `kb/` à la connaissance. Si un importeur filtre les extensions, fournir ces mêmes fichiers en contexte à l’assistant. L’accès LIVE dépend de la navigation autorisée dans la conversation.

## Compilation et vérification

Utiliser Python 3.12.

```sh
python scripts/build_skill_release.py
python scripts/build_project_releases.py
python -m unittest discover -s tests -v
python scripts/validate_release.py
```

Les workflows GitHub Actions reconstruisent les archives et comparent les résultats aux fichiers versionnés. Le [rapport de release](releases/v1.5.0/RELEASE.md) décrit le périmètre des tests et renvoie vers les empreintes des archives. Voir aussi le [CHANGELOG](src/project/CHANGELOG.md), le [BACKLOG](BACKLOG.md) et les [versions précédentes](releases/).
