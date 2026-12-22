# CharlyNÉ_KB — La base de connaissances de CharlyNÉ

**Comprendre les propositions de David Lisnard, les expliquer avec clarté et les faire connaître positivement autour de soi.**

CharlyNÉ est né comme un assistant IA conçu pour accompagner les militants de Nouvelle Énergie. Le projet évolue aujourd'hui vers **CharlyKB**, une base de connaissances dédiée, structurée, documentée et régulièrement actualisée, indépendante des assistants IA qui l'utilisent.

Son ambition est de donner aux militants, adhérents et sympathisants les moyens de mieux comprendre les idées, les propositions et la vision de David Lisnard, de répondre aux questions de leur entourage et de participer à des échanges constructifs, avec des informations fiables, contextualisées et sourcées.

## Une base commune, plusieurs usages

CharlyKB constitue le socle documentaire commun pour :

- **CharlyNÉ** : l'assistant IA qui s'appuie sur les connaissances pour expliquer, synthétiser et répondre aux questions.
- **David Pocket** : la boîte à outils du militant, avec ses fiches thématiques, ses questions-réponses, ses guides et ses défis.
- **Les autres assistants IA** : ChatGPT, Claude, Gemini ou toute application capable d'exploiter les données de la KB.
- **Les militants sur le terrain** : pour approfondir un sujet, préparer un échange ou retrouver une source.

La base s'enrichit au fil des publications, des propositions programmatiques, des interventions publiques et des validations du registre de pilotage. Elle permet de retrouver des informations et leurs sources sans dépendre d'un modèle d'IA particulier.

## La connaissance au cœur du projet

Les contenus sont organisés selon trois dimensions simples :

| Dimension | Utilité |
| --- | --- |
| Domaine | Identifier le sujet traité : économie, éducation, institutions, santé, etc. |
| Type | Distinguer une proposition, un concept, un fait, une FAQ, un argumentaire ou un guide. |
| Certitude | Distinguer ce qui est documenté, ce qui reste à confirmer et ce qui n'est pas encore sourcé. |

La KB réunit les sources, les extraits localisés, les connaissances, les relations entre concepts et les fiches de synthèse. Une proposition en cours d'étude ne doit pas être présentée comme une mesure définitivement arrêtée. Un extrait validé n'est pas, à lui seul, une preuve que l'affirmation qu'il rapporte est vraie.

### Dernière version publiée — v1.8.0

État au 22 décembre 2026 :

| Indicateur | Volume |
| --- | ---: |
| Sources actives | 149 |
| Extraits validés | 905 / 906 |
| Concepts | 225 |
| Connaissances | 200 |
| Relations | 221 |
| Fiches validées | 67 |
| Fiches vrai/faux incluses | 40 |

**[Consulter la dernière release](releases/latest/)** · [Notes de version](releases/latest/RELEASE.md) · [Rapport de compilation](releases/latest/rapport-compilation.md)

## Connecter son assistant IA à la dernière release

Les [instructions actuelles des assistants IA](assistants/) imposent la consultation du manifeste GitHub `latest` pour chaque demande nécessitant la KB, puis le chargement de la release compatible et la vérification d'intégrité lorsque les outils le permettent. Elles remplacent le protocole de la KB embarquée des distributions historiques.

- [ChatGPT / Codex](assistants/CHATGPT_INSTRUCTIONS.md)
- [Claude](assistants/CLAUDE_INSTRUCTIONS.md)
- [Gemini](assistants/GEMINI_INSTRUCTIONS.md)
- [Instructions universelles](assistants/INSTRUCTIONS.md)
- [Skill CharlyNÉ](assistants/charly-coach-militant-ne/SKILL.md)

Les assistants déjà installés doivent recevoir ces instructions une fois ; les consultations suivantes utiliseront le manifeste distant si les outils de la plateforme le permettent. Les anciennes archives ne sont pas modifiées.

## Accéder à CharlyKB

Les liens stables pointent vers la dernière version publiée. Les releases versionnées permettent de retrouver les versions historiques.

| Ressource | Accès |
| --- | --- |
| Manifeste (version, statistiques, empreinte SHA-256) | [manifest.json](https://raw.githubusercontent.com/maximatique/CharlyNE/main/releases/latest/manifest.json) |
| Base de connaissances complète | [kb-core.json](https://raw.githubusercontent.com/maximatique/CharlyNE/main/releases/latest/kb-core.json) |
| Export des connaissances ligne par ligne | [kb-core.jsonl](https://raw.githubusercontent.com/maximatique/CharlyNE/main/releases/latest/kb-core.jsonl) |
| Schéma des données | [schema.json](releases/latest/schema.json) |
| Contrôles de qualité | [checkings.json](releases/latest/checkings.json) |
| Historique des releases | [releases/](releases/) |

Pour intégrer la KB dans une application ou un assistant IA, lire le manifeste stable, vérifier la version et l'empreinte SHA-256 du contenu canonique hors manifeste, puis charger la base si la version est plus récente que celle en service. Les métadonnées des extraits sont incluses ; leur texte intégral est conservé hors du JSON.

## Une connaissance vivante et traçable

Le principe de gouvernance de CharlyKB est le suivant :

```mermaid
flowchart TD
    A["Sources documentaires"] --> B["Qualification et découpage en extraits"]
    B --> C["Validation et rattachement aux concepts"]
    C --> D["Création et actualisation des connaissances et fiches"]
    D --> E["Compilation et contrôles"]
    E --> F["Release GitHub versionnée"]
    F --> G["CharlyNÉ, David Pocket et autres assistants IA"]
```

Le registre de pilotage assure la traçabilité des sources et des statuts. Les fichiers de connaissance constituent le contenu documentaire. Les contrôles de compilation précèdent la publication GitHub ; les lacunes documentaires restent signalées et les statuts ne sont pas confondus avec le niveau de preuve.

Pour les informations susceptibles d'évoluer, la consultation directe des pages publiques officielles complète la base publiée : [Programme](https://www.unenouvelleenergie.fr/notre-programme/), [Actualités](https://www.unenouvelleenergie.fr/actualites/) et [Agenda](https://www.unenouvelleenergie.fr/agenda/). L'accès à ces pages dépend des capacités de navigation de l'assistant utilisé.

## Historique : l'assistant CharlyNÉ

La première génération de CharlyNÉ était distribuée sous forme de Skill et d'instructions pour assistants IA, avec une KB STABLE embarquée et une KB LIVE consultable.

L'identifiant de la Skill historique reste `charly-coach-militant-ne`. CharlyNÉ répondait notamment via `@charly` et les alias `@charlyné`, `CoachNé`, `Lisnardassistant`, `assitantné`, `Charlyne` et `coachmilitant`.

Les distributions historiques v1.5.0 restent disponibles. Elles ne contiennent pas automatiquement les données de la dernière release CharlyKB.

| Distribution historique v1.5.0 | Archive |
| --- | --- |
| Skill ChatGPT / Codex | [skill.zip](releases/v1.5.0/skill.zip) |
| Skill Claude | [charly-claude-skill.zip](releases/v1.5.0/charly-claude-skill.zip) |
| Projet ChatGPT | [charly-chatgpt-project.zip](releases/v1.5.0/charly-chatgpt-project.zip) |
| Projet Claude | [charly-claude-project.zip](releases/v1.5.0/charly-claude-project.zip) |
| Gem Gemini | [charly-gemini-project.zip](releases/v1.5.0/charly-gemini-project.zip) |
| Universal Markdown | [charly-universal-project.zip](releases/v1.5.0/charly-universal-project.zip) |

Pour une Skill, importer son ZIP sur la plateforme ou installer le dossier extrait à l'emplacement dédié aux Skills. Pour un Projet ou Gem, copier `INSTRUCTIONS.md` dans les instructions et joindre les fichiers de `kb/` à la connaissance. Si un importeur filtre les extensions, fournir ces mêmes fichiers en contexte à l'assistant.

Documentation historique : [registre des sources LIVE](src/kb/charly_live_sources.json), [règles LIVE](src/kb/charly_live.md), [spécification v1.5](docs/Specifications_Charly_Coach_militant_NE_v1.5.md), [rapport de release v1.5.0](releases/v1.5.0/RELEASE.md).

### Compilation des archives historiques

Utiliser Python 3.12.

```sh
python scripts/build_skill_release.py
python scripts/build_project_releases.py
python -m unittest discover -s tests -v
python scripts/validate_release.py
```

Ces scripts et workflows concernent les distributions historiques de l'assistant. Ils ne constituent pas, à eux seuls, le pipeline de production de CharlyKB. Voir aussi le [CHANGELOG historique](src/project/CHANGELOG.md) et le [BACKLOG](BACKLOG.md).

## À propos

CharlyNÉ_KB est une initiative indépendante de soutiens de Nouvelle Énergie, portée par Maximatique à Aix-en-Provence (Bureau NÉ 13). Le projet ne dépend officiellement ni de Nouvelle Énergie ni de David Lisnard et ne parle pas en leur nom.

L'objectif est de favoriser une compréhension éclairée des propositions, des échanges respectueux et une diffusion fidèle des idées, en s'appuyant sur les sources originales et en signalant les incertitudes.

**Maximatique — Aix-en-Provence**
