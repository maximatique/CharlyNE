# CharlyNé KB — latest (pointeur stable, désigne actuellement v1.7.0)

> URL stable de connexion pour les IA et David Pocket : https://raw.githubusercontent.com/maximatique/CharlyNE/main/releases/latest/manifest.json — lire ce manifeste en premier, vérifier version et empreinte, ne basculer que si la version est plus récente. Chaque nouvelle release met à jour ce dossier `releases/latest/` dans le même geste ; les dossiers versionnés restent l'historique.

Release publiée le 2026-12-21T21:43:07+01:00 (Europe/Paris), candidate 0.5.0-rc6, schéma de données 2.1.
Source unique : ce dossier dans maximatique/CharlyNE. Pas de package zip par LLM : les utilisateurs LLM téléchargent les fichiers ci-dessous et utilisent l'instruction copier-coller fournie par David Pocket.

## Nouveauté v1.7.0
- Ajout de 40 fiches vrai/faux pour les Défis David Pocket (19 vrai / 21 faux), promues Validée par Max le 2026-12-21. Total : 67 fiches en statut VALIDE (27 historiques + 40 vrai/faux).
- Schéma 2.1 : champs vrai/faux `enonce`, `verdict`, `verdict_date`, `justification`, `fiche_liee`, `theme`, `nature_enonce`, `note_circulation`, `concept`, `concepts_lies[]`.
- Aucune fake news documentée avec circulation dans la base : les énoncés faux sont des objections reconstruites ou rapportées, étiquetées comme telles. Arbitrages ouverts non tranchés.

## Fichiers
- `manifest.json` — manifeste, compteurs, empreinte SHA-256, limites connues. À lire en premier.
- `kb-core.json` — base compilée complète : 225 concepts, 200 connaissances (120 actives, 80 propositions), 221 relations, 67 fiches en statut VALIDE, 150 sources, index de métadonnées des 906 extraits (texte intégral hors JSON), 16 compétences, index inversé 1 655 termes.
- `kb-core.jsonl` — même contenu en JSONL.
- `schema.json` — schéma 2.1 du contrat de données.
- `checkings.json` — résultats des contrôles déterministes : 0 checking bloquant en échec.
- `rapport-compilation.md` — rapport complet.

## Limites connues, assumées
- Preuve non prérequis : 28 connaissances actives sans preuve localisée portent le signalement « besoin de sourcer / preuve à rattacher » ; 70 au total signalées.
- Rattachement concepts : connaissances 200/200, sources 109/150 (41 signalées), extraits 798/906 (108 signalés). Orphelins portés au manifeste.
- 87 connaissances sans assertion rédigée, 52 relations sans source déclarée.
- Écarts chiffres non tranchés portés tels quels (80 / au moins 200 / 200–300 Md€, 400 € par salarié annoncé à qualifier, désendettement conservé).

Initiative indépendante de soutiens. Ce projet ne dépend ni de Nouvelle Énergie ni de David Lisnard.
