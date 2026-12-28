# CharlyNe_KB — Manifeste pipeline multi-LLM

Version 1.0.0, 28 décembre 2026. Décision de Max : déclencher le pipeline depuis ChatGPT, Muse ou Grok, application stricte, aucun écart entre LLM.

Version lisible par machine : `CharlyNe_KB-pipeline-manifest.json`, même dossier. Ce manifeste ne remplace pas les spécifications, il les rend exécutables. En cas de contradiction, la spécification courante gouverne et l'agent s'arrête.

## Sources qui font foi

1. Spécification CharlyKB courante, Drive `00_PILOTAGE`, aujourd'hui v1.8.1 : https://docs.google.com/document/d/1PLNaM-7xo6i2eAH_ccvLwcNROTcsX-95/edit?usp=drivesdk&ouid=107455562416942036071&rtpof=true&sd=true
2. Spécification David Pocket courante, aujourd'hui v0.18 : https://docs.google.com/document/d/13Q1EiMXmOUc-r06U2A9bfBH6i3Evxz8EpeU0X7horZI/edit?usp=drivesdk
3. Registre de pilotage, état frais relu avant toute écriture : https://docs.google.com/spreadsheets/d/1v_kIAeD1Wp8t3iB4xjIF8q77axqxpb2b8ogw6fOZK90/edit?usp=drivesdk
4. Release en service : https://raw.githubusercontent.com/maximatique/CharlyNE/main/releases/latest/manifest.json

## Les trois verrous

1. **Une seule source de règles, relue avant d'agir.** Citer les versions utilisées. Jamais de mémoire de conversation. Règle absente, ambiguë ou contredite : arrêt, écart signalé, arbitrage de Max.
2. **Formats et Registre indépendants de l'agent.** Identifiants stables, statuts admis, aucun type, statut ou champ inventé en cours de lot. Écriture par lot tracé, auteur nommé, compteurs avant/après vérifiés par relecture, réversibilité.
3. **Checkings déterministes bloquants.** Échec = pas de snapshot, pas de bascule, pas de publication. Corriger la source ou la règle, jamais la sortie à la main.

## Deux modes, selon l'accès réel

- **Préparation** : pas d'accès en écriture vérifié à Drive, au Registre et à GitHub. L'agent produit un lot candidat complet et le dit. Il ne prétend jamais avoir écrit, promu ou publié.
- **Application** : accès vérifié, état frais relu, exclusivité vérifiée, sauvegarde datée faite. Écriture par lot, relecture de vérification, compilation candidate et checkings.

## Porte A — URL ou fichier

Identifier et étiqueter les doublons sans bloquer, capturer fidèlement selon le type, provenance en chaîne, découper en extraits texte intégral localisés `A_VALIDER`, filtre de pertinence tracé, checkings d'ingestion, propositions de rattachements, connaissances candidates et concepts candidats, contrôle relationnel, validation selon le régime en vigueur, écriture par lot au Registre avec Journal et compteurs, extraits consignés, fiches régénérées depuis les connaissances, compilation uniquement à la publication.

## Porte B — Demande de fiche

Dédupliquer, vérifier la matière, brique manquante = retour porte A, rédiger la candidate au gabarit exact, déclarer les dérivations dans le maître sans copie, checkings du format, validation de Max sur le texte exact, écriture par lot, compilation et publication selon le régime en vigueur.

Pour les objections : format `objection` sur le type `ARGUMENTAIRE`, jamais de type parallèle. Format court en tête, arrière-plan documentaire complet, technique « Pas d'étiquette sans fait », porteurs documentés seulement, défi vrai/faux factuel binaire seulement.

## Interdits

Inventer un fait, un chiffre, une citation, une position, une date, une URL, un statut ou un identifiant. Présenter une objection reconstruite comme une fake news. Nommer un porteur sans source datée. Éditer le kb-core compilé à la main. Supprimer silencieusement. Contourner paywall ou DRM. Conserver un audio ou une vidéo après transcription. Promouvoir, arbitrer ou publier à la place de Max hors régime en vigueur. Afficher un identifiant technique au militant.

## Points d'arrêt

Règle ambiguë, source inaccessible, contradiction ou chiffre en jeu, promotion ou publication à décider, accès non vérifié, checking bloquant en échec, schéma ou compilateur ne connaissant pas le format. Au 28 décembre 2026, le compilateur et le schéma ne connaissent pas encore le format `objection` ni `format_court` : les sept fiches objections validées attendent cette extension avant release.

## Rapport obligatoire

Versions utilisées, mode et accès vérifiés, porte et étapes, objets et statuts, compteurs avant/après, entrée de Journal, checkings et verdicts, signalements, limites et arbitrages demandés, ce qui n'a pas été fait. Ne jamais annoncer une écriture ou une publication non vérifiée par relecture.
