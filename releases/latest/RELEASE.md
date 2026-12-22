# CharlyKB v1.8.0 — 22 décembre 2026

Compilation incrémentale **0.5.0-rc7**, schéma **2.1** inchangé, à partir de la v1.7.0 et de l'état réel du registre.

## Évolution

| Indicateur | v1.7.0 | v1.8.0 |
|---|---:|---:|
| Sources | 150 | 149 |
| Sources actives | 75 | 149 |
| Extraits | 906 | 906 |
| Extraits VALIDE | 262 | 905 |
| Fiches validées au registre | 44 | 67 |
| Connaissances | 200 | 200 |
| Connaissances avec assertion | 113 | 125 |
| Concepts | 225 | 225 |
| Relations | 221 | 221 |
| Fiches | 67 | 67 |
| Vrai/faux | 40 | 40 |

75 sources promues ACTIVE, une source interne retirée. 643 extraits nouvellement validés (641 VALIDE_REFERENCE, 2 A_VALIDER). Contrôle des longueurs et SHA-256 des 643 textes. Une extraction validée n'atteste ni l'attribution audio ni la véracité d'une affirmation. Presse : référence, pas preuve automatique.

12 assertions provenant des fiches KBcore déjà enregistrées PROP-VA-001 à PROP-VA-012 ont été restaurées dans le JSON, avec rattachement aux extraits correspondants ; elles restent Proposition, et leurs références restent A_VALIDER comme preuves. Aucun nouvel identifiant ni brouillon non enregistré n'est ajouté.

## Retrait de source

SRC-SPEC-001 est retirée de la compilation sur décision de Max : 17 connaissances, 1 fiche et 13 relations concernées. Pas de source de substitution inventée. Le calendrier électoral non confirmé n'est plus présenté avec des dates précises. Les relations sans source demeurent non établies. 64 références historiques ont été normalisées vers leur identifiant source enregistré ; 8 références éditoriales de guides hors registre restent référence A_VALIDER.

## Classement simple, contrat inchangé

- Domaine : réutiliser les 12 domaines Admis de l'ontologie et remonter les parents des concepts existants ; plusieurs domaines possibles, sinon non classé. Ne pas réactiver les domaines Dépréciés.
- Type : réutiliser knowledge.type_format (famille avant la barre oblique), fiches.type et fiches.format (vrai-faux prioritaire pour ce format).
- Certitude : distinguer statut éditorial et qualité de preuve. Non documentée si assertion absente ou preuve à rattacher ; À confirmer si proposition, référence seule, statut de preuve non validé, ou attribution non vérifiée ; Établie uniquement si l'assertion est circonscrite et soutenue par une preuve directe suffisamment vérifiée. Le statut VALIDE ne suffit pas. Pour une fiche, ne pas afficher Établie si une affirmation centrale reste à confirmer. Pas de colonnes ou de taxonomie parallèles.

## Compatibilité

Le JSONL est l'export des 200 connaissances, une par ligne. Le manifeste stable et la version historique pointent vers le même contenu hors manifeste ; SHA-256 canonique : c7fca7fb4fb6c789775258066222da2fa6cac8ddc61b41cdb470fe4140797cd8.

## Limites

Compilateur incrémental : corps des fiches et vrai/faux inchangés. 23 statuts de fichiers maîtres restent historiquement A_VALIDER malgré validation du registre. Les maîtres Drive et les spécifications ne sont pas réécrits dans cette publication. 4 brouillons non enregistrés ne sont pas inclus. 5 contrôles non bloquants signalent les manques. Le contrôle de texte ne remplace pas l'écoute des sources audio. Les index de recherche ont été ajustés pour les assertions réintégrées et le calendrier.
