# Conformité RGPD, HDS v2 & Qualification HAS (LAP/LAD) — `MasAccueil`

> Document généré le **27 décembre 2026** pour le dépôt **`guilitkaludevi-creator/MasAccueil`** (MAS Accueil — Gestion des séjours spécialisés).

---

## Synthèse rapide

| Volet | Statut |
|---|---|
| **HDS v2 (post-16 mai 2026)** | **OUI — HDS v2 obligatoire en production réelle** (présence de `medicalRecords` et dossiers résidents). Démo fictive autorisée sur GitHub Pages. |
| **Qualification HAS (LAP / LAD / DM)** | **NI LAP, NI LAD, NI DM** — Gestion administrative de séjours avec simple raccourci documentaire BDPM (`Alt+M`, sans altération). |
| **DPIA / AIPD (Art. 35 RGPD)** | **AIPD / DPIA requise (Art. 35 RGPD)** — complétée ci-dessous. |
| **DPO (Art. 37 RGPD)** | **DPO obligatoire (Art. 37 RGPD)** au sein de l'établissement médico-social. |
| **Hébergement recommandé** | Code source & démo fictive : **GitHub Pages (gratuit)**. Production réelle : **Clever Cloud HDS v2** ou **Scaleway HDS v2** + base managée HDS v2 UE. |

---

## 1. Fiche Registre des activités de traitement (Art. 30 RGPD)

- **Responsable de traitement** : Direction de l'établissement / Éditeur du projet *(à compléter : raison sociale, adresse, contact)*
- **Finalité** : Gestion des séjours temporaires/répit, plannings d'accueil, dossiers familiaux, documents, messagerie interne et accès documentaire BDPM.
- **Base légale** : Art. 6.1.b / 6.1.e (exécution d'une mission d'accompagnement médico-social) et Art. 9.2.h (santé / médico-social) en cas de saisie de dossiers médicaux réels (`medicalRecords`).
- **Personnes concernées** : Résidents, familles/aidants, partenaires établissements, personnel MAS.
- **Catégories de données** : Sur GitHub public : données de démonstration uniquement. En exploitation réelle : identité familles/résidents, séjours, documents, échanges, et module `medicalRecords` (données de santé sensibles).
- **Destinataires & sous-traitants** : Prototype actuel : Firebase (`carte-mentale`, Auth Anonyme + Email, Analytics Google désactivé). Production réelle : **hébergeur certifié HDS v2 UE/EEE obligatoire** (voir `HDS_V2_DEPLOY.md`).
- **Transferts hors UE/EEE** : Aucun transfert autorisé pour des données de santé en production réelle (stockage exclusif UE/EEE sous contrat HDS v2).
- **Durée de conservation** : Dossiers séjours/accompagnement : durée du séjour + 5 ans (ou prescriptions légales ESMS) ; comptes familles : suppression sur demande ou 2 ans après fin d'accueil.
- **Mesures de sécurité techniques** : HTTPS/TLS, `Content-Security-Policy`, `HSTS`, `X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy: strict-origin-when-cross-origin`, validation stricte des schémas, `default deny`, journalisation structurée et résilience réseau.

---

### 2. AIPD / DPIA complète (Art. 35 RGPD — méthode CNIL)

- **Nécessité & proportionnalité** :
  - Finalité légitime et déterminée : sécurité des prises en charge, continuité logistique/médico-sociale et traçabilité.
  - Minimisation appliquée : aucune donnée sensible réelle dans le dépôt public GitHub (données 100 % anonymisées / de démonstration).
  - Traceurs analytiques : **Google Analytics désactivé** sur les apps santé.
- **Droits des personnes (Art. 12–22 RGPD)** :
  - Information préalable à l'admission / création de compte, droit d'accès, rectification, effacement (sous réserve des obligations légales de conservation ESMS), limitation et réclamation auprès de la CNIL (`cnil.fr`).
- **Cartographie des risques & mesures d'atténuation** :

| Risque identifié | Gravité | Vraisemblance | Mesures déjà en place | Mesures résiduelles avant prod réelle |
|---|---|---|---|---|
| Accès illégitime / fuite de DSCP | Élevée | Faible→Moyenne | Règles Firestore strictes (`request.auth != null`, schémas bornés, default deny), CSP/HSTS, zéro PII sur GitHub | Migrer Auth vers comptes nominatifs individuels (MFA + RBAC serveur) & hébergement **HDS v2** |
| Transfert hors UE / *Cloud Act* | Élevée | Moyenne | Données réelles retirées des dépôts publics | Basculer la base de données de production chez un hébergeur **HDS v2 souverain UE/EEE** (ex. Clever Cloud, Scaleway, OVHcloud, 3DS Outscale) |
| Altération / perte de disponibilité | Moyenne | Faible | Retry exponential backoff, logs structurés, cache offline, sauvegarde Git | Activer sauvegardes chiffrées géo-redondées UE (activité HDS n°6) + PRA testé |
| Confusion réglementaire (outil médical) | Moyenne | Faible | Mention explicite **Non-LAP / Non-LAD / Non-DM** affichée | Revue métier avant toute nouvelle fonctionnalité clinique |

- **Décision DPO requise avant mise en production réelle** : faire valider formellement cette AIPD par le DPO de l'établissement (Art. 35.2) et conserver la preuve signée dans le dossier RGPD.

---

## 3. Délégué à la Protection des Données — DPO (Art. 37 RGPD)

- **Statut** : **DPO obligatoire (Art. 37 RGPD)** au sein de l'établissement médico-social.
- **Contact DPO à renseigner avant mise en prod** : `dpo@<votre-etablissement>.fr`
- **Procédure officielle** : désignation en ligne sur [declarations.cnil.fr](https://www.cnil.fr/fr/designer-un-dpo) (pour les ESMS, un DPO mutualisé de fondation/groupe ou externe est accepté).

---

## 4. Hébergement certifié HDS v2 (fin des certificats v1 le 16 mai 2026)

> **Rappel ANS (`esante.gouv.fr`)** : Depuis le **16 mai 2026**, les certificats **HDS v1 ne sont plus valides**. Tout hébergeur traitant des données de santé à caractère personnel (DSCP) doit détenir un certificat **HDS v2.0 / v2.1** basé sur **ISO/IEC 27001:2022** et conforme au **décret SREN** (stockage exclusif UE/EEE).

**Point clé de transparence (coût)** :
- Aucun hébergeur certifié HDS v2 ne propose de **contrat HDS v2 gratuit** (GitHub Pages et Firebase Spark ne sont **pas** couverts par un contrat HDS v2).
- **Tant que le dépôt ne contient aucune vraie DSCP** (démos/données anonymisées), **GitHub Pages (100 % gratuit)** est parfaitement légal et reste modifiable à tout moment par `git push`.

| Hébergeur | Version cible | Activités couvertes | Déploiement depuis GitHub | Remarques |
|---|---|---|---|---|
| **Clever Cloud** *(FR)* | HDS v2 | **1 à 6** (PaaS complet) | **`git push` direct** | Le plus simple pour modifier et redéployer en continu |
| **Scaleway** *(FR/UE)* | HDS v2 | **1 à 4** (IaaS / conteneurs) | CI/CD Docker / Registry | Très économique en infra européenne |
| **OVHcloud** *(FR)* | HDS v2 | **1 à 6** | CI/CD Docker / Kubernetes | Offre souveraine SecNumCloud disponible |
| **3DS Outscale** *(FR)* | HDS v2 + SecNumCloud | **1 à 6** | CI/CD Docker | Référence marchés publics & hôpitaux |

**Vérification obligatoire avant contractualisation** : contrôler le certificat actif (numéro, validité, version v2.0/v2.1 et activités 1 à 6) sur le [registre officiel ANS — esante.gouv.fr](https://esante.gouv.fr/services/certification-des-hebergeurs-de-donnees-de-sante).

---

## 5. Qualification HAS — LAP / LAD / Dispositif Médical

- **Verdict** : **NI LAP, NI LAD, NI DM** — Gestion administrative de séjours avec simple raccourci documentaire BDPM (`Alt+M`, sans altération).
- **Garde-fous d'évolution** : Migrer vers une authentification individuelle par utilisateur (sans document partagé unique `mas_v3_state`) et supprimer tout mot de passe applicatif stocké dans le document Firestore avant la mise en production HDS v2.

---

## 6. Exercice des droits RGPD (Art. 13–22)

Les personnes concernées peuvent exercer leurs droits d'accès, de rectification, d'effacement, de limitation et d'opposition auprès du responsable de traitement / DPO de l'établissement, et introduire une réclamation auprès de la **CNIL** ([cnil.fr](https://www.cnil.fr)).
