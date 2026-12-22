# Rapport de compilation CharlyKB v1.8.0

Date : 2026-12-22T18:11:44+01:00. Source : registre courant, snapshot v1.7.0, 12 assertions de maîtres existants.

## Contrôles

- OK — Concepts : identifiants uniques
- OK — Concepts : concordance des identifiants registre
- OK — Sources : identifiants uniques
- OK — Sources : concordance des identifiants registre
- OK — Extraits : identifiants uniques
- OK — Extraits : concordance des identifiants registre
- OK — Connaissances : identifiants uniques
- OK — Connaissances : concordance des identifiants registre
- OK — Fiches : identifiants uniques
- OK — Fiches : concordance des identifiants registre
- OK — Sources : statuts identiques au registre
- OK — Extraits : statuts, empreintes et longueurs identiques au registre : 643 validations nouvelles : intégrité texte/empreinte contrôlée ; les autres empreintes sont reprises de v1.7.0.
- OK — Extraits : localisateur présent, texte intégral hors JSON
- OK — Ontologie : parents existants, cycles absents
- OK — Concepts référencés : identifiants admis
- OK — Connaissances : statuts identiques au registre
- OK — Aucun ARBITRATION_REQUIRED compilé
- OK — Source retirée : aucune référence résiduelle
- OK — Sources citées par les connaissances existantes
- OK — Sources des preuves fiches : référence canonique ou référence éditoriale explicitement non validée : 8 références éditoriales historiques hors registre, non probantes.
- OK — Extraits cités : identifiants existants
- OK — Relations : cibles, origines et sources existantes
- OK — Relations : aucun doublon
- OK — Relations : copie locale concordante
- OK — Fiches : statuts validés concordants
- OK — Vrai/faux : énoncé, verdict admis, date, justification, fiche liée existante
- OK — Corps des fiches et contenu vrai/faux inchangés depuis v1.7.0 : Contrôles de rendu et de contenu hérités de v1.7.0 ; aucun reformatage ni réécriture.
- OK — Signalement preuve porté dans chaque connaissance concernée
- ÉCHEC NON BLOQUANT — Assertions présentes pour toutes les connaissances (75) : 12 assertions des fiches KBcore existantes réintégrées sans promotion de statut.
- ÉCHEC NON BLOQUANT — Relations : source déclarée (65) : Relations sans source conservées comme non établies.
- ÉCHEC NON BLOQUANT — Connaissances ACTIVE : preuve localisée (29) : Preuve non prérequis, signalement conservé.
- ÉCHEC NON BLOQUANT — Rattachement concepts : orphelins signalés (149) : Pas de rattachement inventé. Segments historiques non reconnus/ambigus conservés.
- ÉCHEC NON BLOQUANT — Fichiers des fiches : statut historique distinct du registre (23) : Méta-données des maîtres non modifiées par la compilation.
- OK — Validation du schéma JSON 2.1 : Validation des contraintes présentes dans le schéma versionné.

**Bloquants en échec : 0. Non bloquants en échec : 5.**

## Traçabilité

Connaissances concernées par le retrait : NE-CAL-01, CHARLY-METH-014, CHARLY-METH-005, CHARLY-METH-013, CHARLY-METH-010, CHARLY-METH-003, CHARLY-METH-007, CHARLY-METH-008, CHARLY-METH-009, CHARLY-METH-001, CHARLY-METH-002, CHARLY-METH-006, CHARLY-METH-004, CHARLY-METH-011, CHARLY-METH-012, CHARLY-METH-015, CHARLY-METH-016.
Fiche : FT-FAQ-001.
Relations : CHARLY-METH-003 RELATED_TO CHARLY-METH-002 ; CHARLY-METH-004 RELATED_TO CHARLY-METH-012 ; CHARLY-METH-007 RELATED_TO CHARLY-METH-008 ; CHARLY-METH-008 RELATED_TO CHARLY-METH-010 ; CHARLY-METH-009 RELATED_TO CHARLY-METH-004 ; CHARLY-METH-010 RELATED_TO CHARLY-METH-005 ; CHARLY-METH-011 SUPPORTS CHARLY-METH-002 ; CHARLY-METH-012 SUPPORTS CHARLY-METH-002 ; CHARLY-METH-013 IMPLEMENTS CHARLY-METH-005 ; CHARLY-METH-014 PART_OF NE-CAL-01 ; CHARLY-METH-015 IMPLEMENTS CHARLY-METH-001 ; CHARLY-METH-016 SUPPORTS CHARLY-METH-015 ; NE-CAL-01 RELATED_TO CHARLY-METH-006.
Références historiques corrigées : 64.
Assertions réintégrées : PROP-VA-001, PROP-VA-002, PROP-VA-003, PROP-VA-004, PROP-VA-005, PROP-VA-006, PROP-VA-007, PROP-VA-008, PROP-VA-009, PROP-VA-010, PROP-VA-011, PROP-VA-012.
Empreinte canonique hors manifeste : c7fca7fb4fb6c789775258066222da2fa6cac8ddc61b41cdb470fe4140797cd8.

La compilation ne modifie pas les statuts de preuve sur la seule base d'une validation d'extrait. Les fichiers maîtres Drive ne sont pas mis à jour par ce commit. Les 4 brouillons non enregistrés sont exclus.
