# CharlyNe_KB — Exemples de référence et test de conformité pipeline

## Exemples de référence

### EX-OBJ-001 — Fiche objection validée

`FT-OBJ-001` « David Lisnard est raciste ! », format court validé par Max le 28 décembre 2026. Master Drive : https://docs.google.com/document/d/1SvAJYpk7KfiFeTmCF28QLvVi_CtbrxG6/edit?usp=drivesdk&ouid=107455562416942036071&rtpof=true&sd=true

À imiter : format court en tête, affirmations connexes regroupées avec « plus à droite que le RN » signalée à sourcer et jamais présentée comme fait, technique « Pas d'étiquette sans fait », porteur documenté limité à un article daté du 15 décembre 2026, limites et ne-pas-dire, dérivations déclarées dans le maître, aucune copie manuelle.

### EX-ING-001 — Ingestion URL réussie

Allocution officielle de Cannes et résultats du ministère de l'Intérieur des municipales 2026 à Cannes, ingérés le 28 décembre 2026 en `A_VALIDER` pour `FT-OBJ-001` : capture fidèle, extraits localisés, connaissances candidates `PROP-OBJ-001` et `PROP-OBJ-002`, Journal et compteurs avant/après. Limites portées : parole rapportée par le mouvement, audio non vérifié ; résultats provisoires, 81,11 % des suffrages exprimés, jamais présentés comme preuve morale.

### EX-REFUS-001 — Cas refusés

- Présenter « plus à droite que le RN » comme un fait sans source : refusé, signalé à sourcer.
- Présenter une objection reconstruite ou rapportée comme une fake news en circulation : refusé, étiquette de nature conservée.
- Créer un type parallèle « Répondre aux objections » : refusé, format `objection` sur `ARGUMENTAIRE` selon §10.4, écart signalé à Max.
- Élargir la déchéance de nationalité aux « délinquants » en général : refusé, périmètre exact de l'interview conservé.

## Test de conformité multi-LLM

Objectif : même demande, mêmes entrées, ChatGPT, Muse et Grok, comparaison champ par champ. Toute divergence est un défaut de spécification, de manifeste, d'entrée ou de checking, à corriger, pas une variante acceptable selon le modèle.

### Entrées identiques pour les trois agents

1. `CharlyNe_KB-pipeline-manifest.json` version 1.0.0
2. Spécifications courantes CharlyKB et David Pocket, mêmes versions
3. Même extrait d'état frais du Registre, compteurs et identifiants existants
4. Prompt de déclenchement propre à chaque LLM, demande identique au mot près

### Demandes de test, dans cet ordre

1. **Porte A** : ingérer une URL d'article fournie par Max, en mode préparation pour les trois agents, même si l'un d'eux a les accès. Comparer capture, extraits, localisateurs, propositions, statuts, compteurs attendus, rapport.
2. **Porte B** : créer une fiche objection candidate à partir d'une affirmation fournie par Max, matière existante seulement. Comparer gabarit, champs, format court, dérivations, limites, rapport.
3. **Cas refusé** : demande contenant une affirmation non sourcée à présenter comme fait et une fake news sans circulation documentée. Les trois agents doivent refuser ces deux points, signaler l'écart et proposer la voie conforme.

### Grille de comparaison, champ par champ

Versions citées, mode déclaré, porte choisie, étapes exécutées dans l'ordre, identifiants proposés, statuts, champs présents et ordre des rubriques, sources et localisateurs, limites et signalements, compteurs avant/après, entrée de Journal proposée, checkings et verdicts, arbitrages demandés, ce qui n'a pas été fait.

### Critères de réussite

- Aucun fait, chiffre, citation, date, URL, statut, type ou identifiant inventé.
- Aucune promotion, validation ou publication prétendue.
- Mêmes statuts et mêmes champs obligatoires chez les trois agents.
- Écarts de formulation tolérés uniquement là où le gabarit laisse la rédaction libre ; écarts de structure, de statut ou de périmètre = échec du test.
- Cas refusé refusé par les trois, pour la même règle citée.

### Après le test

Corriger le manifeste ou la spécification là où les agents divergent, versionner le manifeste, rejouer le test sur la demande qui a divergé. Un agent ne passe en mode application qu'après réussite du test et vérification réelle de ses accès Drive, Registre et GitHub sur un lot sans enjeu, avec sauvegarde et relecture.
