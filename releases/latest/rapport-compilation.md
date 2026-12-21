# Rapport de compilation CharlyKB — candidate du 21 décembre 2026

- Version candidate : 0.5.0-rc6 schéma 2.1 ; release publiée en vigueur : v1.6.0 (rc4). Aucune nouvelle release sans go de Max.
- Statut : candidate locale pour relecture de Max, rien publié, aucun push GitHub.
- Fiches : 67 au total, toutes VALIDE dans les données — 27 historiques + 40 vrai/faux promues Validée le 21 décembre 2026 par Max (« Ok vas y promeut les ») pour les Défis David Pocket (19 vrai, 21 faux), statut Registre conservé dans `status_registre` (44 Validées, 23 À valider). Release proposée : v1.7.0, non publiée sans nouveau go. Champs vrai/faux schéma 2.1 : enonce, verdict, verdict_date, justification, fiche_liee, theme, nature_enonce, note_circulation, concept, concepts_lies. Aucune fake news documentée avec circulation ; objections reconstruites/rapportées étiquetées.
- Preuve non prérequis (décision Max du 21 décembre 2026) : les connaissances sans preuve localisée sont validées telles quelles et portent le signalement « besoin de sourcer / preuve à rattacher » (`preuve_statut`, `preuve_a_rattacher`, `signalement_preuve`). Checking non bloquant, ni dérogation ni contournement. Spec CharlyKB v1.7 alignée le même jour (§1 verrou 3, §2, §8, §13.2, §16, §19), sauvegarde datée avant correction.

## Compteurs

- concepts : 225
- knowledge : 200
- relations : 221
- fiches : 67
- sources : 150
- extraits_registre : 906
- competences : 16
- index_terms : 1655
- knowledge_active_sans_preuve_localisee_signalees : 28
- knowledge_sans_preuve_localisee_signalees : 70
- fiches_valide : 67
- fiches_vrai_faux : 40
- fiches_a_valider : 0
- extraits_index : 906
- orphelins : {'knowledge_sans_concept': 0, 'knowledge_segments_non_reconnus': 106, 'knowledge_avec_segment_non_reconnu': 90, 'knowledge_segments_ambigus': 62, 'knowledge_avec_segment_ambigu': 62, 'sources_sans_concept': 41, 'sources_citees': 117, 'extraits_sans_concept': 108, 'extraits_lies_connaissance_ou_fiche': 83}

## Checkings

| Checking | Bloquant | Verdict | Nombre |
|---|---|---|---|
| Identifiants concepts uniques | oui | OK | 0 |
| Parents ontologie existants | oui | OK | 0 |
| Identifiants sources uniques | oui | OK | 0 |
| Dates sources ISO ou null explicite | non | OK | 0 |
| Extraits : identifiants uniques | oui | OK | 0 |
| Extraits : empreinte SHA-256 et longueur présentes | oui | OK | 0 |
| Extraits : localisateur présent | oui | OK | 0 |
| Identifiants connaissances uniques | oui | OK | 0 |
| Sources citées par les connaissances existantes au Registre | oui | OK | 0 |
| Assertions présentes pour toutes les connaissances | non | ÉCHEC | 87 |
| Aucun ARBITRATION_REQUIRED compilé | oui | OK | 0 |
| Relations : cibles existantes | oui | OK | 0 |
| Relations : aucun doublon | oui | OK | 0 |
| Relations : source déclarée | non | ÉCHEC | 52 |
| Fiches : fichiers retrouvés pour toutes les lignes Registre | oui | OK | 0 |
| Vrai/faux : énoncé, verdict admis, date, justification, fiche liée existante | oui | OK | 0 |
| Vrai/faux : statut VALIDE après promotion Max 2026-12-21 | oui | OK | 0 |
| Rendu militant : aucun identifiant technique dans le corps des fiches | oui | OK | 0 |
| Fake news sans source de circulation documentée refusées | oui | OK | 0 |
| Preuves fiches : extraits cités existants au Registre Extraits | oui | OK | 0 |
| Niveau 1 identique entre YAML et corps lecture | non | OK | 0 |
| Structure fiche type : sections présentes | oui | OK | 0 |
| Statuts fiches : 67 VALIDE dans les données, statut Registre conservé | oui | OK | 0 |
| Preuves localisées : signalement non bloquant (preuve non prérequis, Max 2026-12-21) | non | ÉCHEC | 28 |
| Signalement preuve porté dans chaque connaissance concernée | oui | OK | 0 |
| Concepts référencés : identifiants existants et admis | oui | OK | 0 |
| Rattachement concepts : orphelins signalés, non bloquant (lot 1) | non | ÉCHEC | 10 |
| Index extraits : métadonnées complètes, texte intégral hors JSON | oui | OK | 0 |

## Connaissances dans le JSON

- 200 connaissances embarquées (120 ACTIVE, 80 propositions), champs : id, title, type_format, concepts (identifiants), concepts_path, concepts_non_reconnus, concepts_ambigus, status, travail, assertion, assertion_source, priority, validity_date, updated, proofs, preuve_statut, preuve_a_rattacher, signalement_preuve, fiche_registre, relations.
- Assertions présentes : 113 ; assertion null : 87 (titre et statut portés, jamais inventés).
- Preuves localisées : 130 connaissances ; signalées besoin de sourcer : 70, dont 28 ACTIVE.
- Relations : 221 en adjacence dans `relations` et embarquées dans chaque connaissance.
- Fiches : 67 fiches référençant 137 connaissances distinctes, avec rôles, preuves, questions, manques, niveaux et corps lecture sans identifiant technique.
- Index inversé : 1655 termes vers identifiants connaissances et fiches ; 16 compétences avec connaissances liées.
- Usage LLM : filtrer par statut, type, concept ou index, citer assertion et preuves localisées quand elles existent, afficher le signalement quand `preuve_a_rattacher` est vrai, ne jamais présenter une proposition comme établie.
- Contrat de données schéma 2.0 (lots 1 à 4, 21 décembre 2026) : `knowledge.concepts[]` identifiants de concepts Admis dérivés des libellés reconnus, colonne Registre Concepts_IDs (lot 2, 200/200, segments non tranchables signalés dans `concepts_non_reconnus`) ; `sources.concepts[]` (lot 3, 109/150, 41 incertaines signalées) et `extraits[].concepts[]` (lot 4, 798/906, 108 basse confiance/incertains signalés) depuis les colonnes Concepts du Registre ; index `extraits[]` de métadonnées embarqué (906), texte intégral hors JSON ; connaissances liées portées dans `extraits[].knowledge[]`.
- Orphelins signalés, non bloquant : connaissances sans concept 0/200, segments non reconnus 106, sources sans concept déclaré 41/150, extraits sans concept déclaré 108/906, extraits liés connaissance/fiche 83/906.
- Usage David Pocket : afficher les fiches validées, naviguer par concepts, relations et Voir aussi, chercher dans l'index, montrer manques et signalements en langage humain, sans identifiant technique dans le rendu.
