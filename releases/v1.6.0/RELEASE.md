# CharlyNé KB v1.6.0

Release publiée le 2026-12-21T13:39:01+01:00 (Europe/Paris), candidate 0.5.0-rc4, schéma de données 2.0.
Source unique : ce dossier dans maximatique/CharlyNE. Pas de package zip par LLM : les utilisateurs LLM téléchargent les fichiers ci-dessous et utilisent l'instruction copier-coller fournie par David Pocket.

## Fichiers
- `manifest.json` — manifeste, compteurs, empreinte SHA-256, limites connues. À lire en premier.
- `kb-core.json` — base compilée complète : 225 concepts, 200 connaissances (120 actives, 80 propositions), 221 relations, 27 fiches en statut VALIDE, 150 sources, index de métadonnées des 906 extraits (texte intégral hors JSON), 16 compétences, index inversé 1 559 termes.
- `kb-core.jsonl` — même contenu en JSONL.
- `schema.json` — schéma 2.0 du contrat de données.
- `checkings.json` — résultats des contrôles déterministes : 0 checking bloquant en échec.
- `rapport-compilation.md` — rapport complet.

## Limites connues, assumées
- Preuve non prérequis : 28 connaissances actives sans preuve localisée portent le signalement « besoin de sourcer / preuve à rattacher » dans la connaissance même ; 70 au total signalées.
- Rattachement concepts : connaissances 200/200, sources 109/150 (41 signalées), extraits 798/906 (108 signalés). Orphelins portés au manifeste.
- 87 connaissances sans assertion rédigée (titre et statut portés, rien inventé), 52 relations sans source déclarée.
- Écarts chiffres non tranchés portés tels quels dans les fiches (80 / au moins 200 / 200–300 Md€, 400 € par salarié annoncé à qualifier, désendettement conservé).
- Arbitrages restants signalés dans les rapports de lots, jamais choisis en silence.

Initiative indépendante de soutiens. Ce projet ne dépend ni de Nouvelle Énergie ni de David Lisnard.
