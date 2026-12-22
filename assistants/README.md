# Instructions actuelles de CharlyNÉ

Ces instructions remplacent le mode de consultation des archives historiques v1.5.0. Elles utilisent le manifeste stable CharlyKB sur GitHub pour toute demande nécessitant la KB. Les versions historiques dans `src/` et `releases/v1.5.0/` restent immuables afin de conserver les anciennes distributions reproductibles.

| Plateforme | Instructions autonomes |
| --- | --- |
| ChatGPT / Codex | [CHATGPT_INSTRUCTIONS.md](CHATGPT_INSTRUCTIONS.md) |
| Claude | [CLAUDE_INSTRUCTIONS.md](CLAUDE_INSTRUCTIONS.md) |
| Gemini | [GEMINI_INSTRUCTIONS.md](GEMINI_INSTRUCTIONS.md) |
| Tout autre assistant | [INSTRUCTIONS.md](INSTRUCTIONS.md) |
| Agent Skill (identité historique) | [SKILL.md](charly-coach-militant-ne/SKILL.md) |

Copier l'intégralité du fichier adapté dans les instructions du Projet/Gem/assistant, ou remplacer la Skill installée par le dossier de même identité. Activer les outils de lecture Web/GitHub si disponibles. Ce dépôt ne modifie pas automatiquement les configurations des assistants déjà installés. Les anciens ZIP demeurent historiques et ne contiennent pas ce nouveau protocole.

## Vérification de l'intégration

- Demander quelle release est en vigueur : l'assistant doit ouvrir le manifeste latest et relever sa version, pas réciter une valeur mémorisée.
- Demander une connaissance précise : l'assistant doit lire le JSON de la même release, retrouver la connaissance et ses références, et indiquer les limites de lecture ou de vérification.
- Avec une copie jointe ancienne, vérifier qu'elle ne supplante pas latest ; si la lecture distante échoue, l'assistant annonce le repli.
- Avec accès Web désactivé, vérifier que l'assistant n'affirme pas avoir consulté la KB distante.
- En cas d'empreinte incohérente, vérifier qu'il refuse la bascule et ne fusionne aucune version.

Le contenu commun des fichiers doit rester identique ; seuls les paragraphes d'adaptation à la plateforme et le frontmatter de la Skill diffèrent.
