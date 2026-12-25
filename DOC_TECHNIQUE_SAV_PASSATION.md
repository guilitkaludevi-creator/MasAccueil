# Documentation Technique, SAV & Passation — MAS Accueil Séjours (`MasAccueil`)

> **Version du document** : 1.0 (Décembre 2026 — Upgrade Liquid Glass & Bento V45, SW `mas-accueil-v4`)  
> **Référent technique / Passation** : **Guilit KALUSEVI** — [`guilitkaludevi@gmail.com`](mailto:guilitkaludevi@gmail.com) — [LinkedIn](https://www.linkedin.com/in/guilit-kalusevi/)

---

## 1. Fiche d'identité

| Champ | Valeur |
|---|---|
| **Nom de l'application** | MAS Accueil — Gestion des séjours spécialisés (`MasAccueil`) |
| **Type** | Application web monopage (SPA) & Progressive Web App (PWA) installable (compatible wrapper Expo Android WebView) |
| **URL de production (GitHub Pages)** | `https://guilitkaludevi-creator.github.io/MasAccueil/` |
| **Dépôt Git / branche live** | `MasAccueil` — branche `main` |
| **Backend Cloud (BaaS)** | Google Firebase — projet **`carte-mentale`** |
| **Base de données** | Cloud Firestore — document `appData/mas_v3_state` |
| **Stockage fichiers** | Firebase Storage — bucket `carte-mentale.firebasestorage.app` |
| **Analytics** | Firebase Analytics (`measurementId: G-3PZCW1GNBH`) |
| **Service Worker / Cache actif** | `sw.js` — `CACHE_NAME = 'mas-accueil-v4'` |
| **Manifeste PWA** | `manifest.json` (icônes vectorielles SVG inline — zéro 404 sur GitHub Pages) |
| **Thèmes visuels** | Dual Apple Liquid Glass (Yadokari 0.1) + Bento (Admin V45) : **Obsidienne Polaire** (sombre) & **Givre Céleste** (clair), choix persisté dans `localStorage['mas_theme']` |
| **Personas cibles** | 1. **Familles** de résidents (priorité smartphone, gros boutons ≥ 44px, chaleur & clarté)<br>2. **Établissement MAS** (encadrement accueil, planning Bento, validation, QR check-in)<br>3. **Direction** (KPIs, graphiques Chart.js, satisfaction, exports CSV/JSON)<br>4. **Établissements Partenaires** (réservation hébergements, carte réseau, documents) |
| **Langues supportées** | Français (`fr`), English (`en`), العربية (`ar` avec support `dir="rtl"`) |
| **Contact SAV / Passation** | **Guilit KALUSEVI** — `guilitkaludevi@gmail.com` — `https://www.linkedin.com/in/guilit-kalusevi/` |

---

## 2. Architecture & arborescence

### 2.1 Arborescence réelle du dépôt GitHub (`MasAccueil/`)

```text
MasAccueil/
├── index.html                        # SPA complète (HTML + CSS Liquid Glass/Bento + JS ES Module + Firebase v10.12.2)
├── sw.js                             # Service Worker PWA externe (mas-accueil-v4, stratégies de cache + fallback offline)
├── manifest.json                     # Manifeste PWA (standalone, raccourcis, icônes SVG inline sans 404)
├── README.md                         # Guide d'installation historique (PWA iOS/Android & pipeline Expo EAS APK)
├── build.py                          # Script Python historique de migration locale (NE PAS relancer tel quel)
└── DOC_TECHNIQUE_SAV_PASSATION.md    # Présente documentation technique, SAV et passation
```

> **Note importante sur `build.py`** : Ce script pointe vers un ancien chemin local (`C:\Users\g.kalusevi\Downloads\index.html`) et écrit dans un autre dossier (`mas-accueil\index.html`). Il est conservé à titre d'archive historique. **Toute évolution se fait directement dans `index.html`, `sw.js` et `manifest.json`.**

> **Note sur les dossiers `icons/` et `mas-expo-app/` décrits dans `README.md`** : Ces deux dossiers ne sont pas versionnés dans le dépôt GitHub actuel.
> - Pour la PWA web, `manifest.json` et `<link rel="apple-touch-icon">` embarquent des icônes **SVG inline** afin d'éviter toute erreur HTTP 404 sur GitHub Pages.
> - Pour générer un APK Android via **Expo EAS Build**, créer le projet `mas-expo-app/` séparément (voir §4.3) et y fournir des icônes PNG (`192x192`, `512x512`).

### 2.2 Architecture technique frontend

```text
Navigateur / PWA iOS & Android / WebView Expo
  ├── index.html (App Shell 100dvh, Safe-Area top/bottom, Dual Theme Liquid Glass)
  │     ├── Chargement immédiat : Firebase SDK v10.12.2 (app, firestore, storage, analytics)
  │     ├── Chargement à la demande (lazy loadScriptOnce / loadStyleOnce) :
  │     │     ├── Chart.js v4.4.1       → vue Direction > Graphiques (dir-charts)
  │     │     ├── Leaflet v1.9.4        → vues Carte réseau (fam-map / part-map / dir-map)
  │     │     ├── QRCode v1.5.3         → génération QR check-in
  │     │     └── html5-qrcode          → scan QR établissement (etab-checkin)
  │     └── Persistance hybride :
  │           ├── Cloud Firestore (onSnapshot temps réel + updateDoc incrémental par clé)
  │           ├── Firebase Storage (pièces justificatives PDF/images/DOC)
  │           └── localStorage (mas_v3_state, mas_v3_session, mas_theme, mas_install_dismissed)
  └── sw.js (Service Worker v4)
        ├── NETWORK ONLY          → firebaseio.com, firestore/storage/identitytoolkit/cloudfunctions
        ├── CACHE FIRST           → fonts.googleapis.com, fonts.gstatic.com, gstatic/firebasejs, picsum, qrserver
        └── STALE WHILE REVALIDATE→ origine GitHub Pages (./, ./index.html, ./manifest.json)
```

### 2.3 Points forts UX / Accessibilité intégrés (Upgrade v4)
- **Mobile-native strict** : `viewport-fit=cover, interactive-widget=resizes-content` (sans `user-scalable=no` ni blocage du zoom), `100dvh`, `overscroll-behavior: none/contain`, `font-size: 16px` minimum sur tous les champs (`input`, `select`, `textarea`), `touch-action: manipulation`, `user-select: none` uniquement sur les contrôles.
- **Floating Glass Dock mobile** : barre de navigation flottante en verre dépoli avec `env(safe-area-inset-bottom)` et indicateur actif en pilule arrondie.
- **Mouvement fluide & maîtrisé** : transitions `440–480ms cubic-bezier(0.22, 1, 0.36, 1)` (opacité + `translateY(10px)` + `scale(0.985)` + `blur(4px)`), révélations échelonnées non bloquantes (`50ms`), feedback `:active { transform: scale(0.97) }`, tous les `:hover` strictement protégés par `@media (hover: hover) and (pointer: fine)`.
- **Accessibilité** : respect complet de `prefers-reduced-motion: reduce` (fondu simple 200ms sans transform/blur) et `prefers-reduced-transparency: reduce` (surfaces opaques contrastées).
- **Sécurité notifications** : suppression de `eval()` dans `readNotif()`, remplacé par un parseur strict (`runSafeNotifAction`) limitant l'exécution aux appels `navigateTo(...)` et `selectThread(...)`.

---

## 3. Modèle Firebase (`carte-mentale`), Auth & RBAC réel tiré du code

### 3.1 Configuration Firebase (réelle — `index.html`)

```javascript
const firebaseConfig = {
  apiKey: "AIzaSyBNhB3aahE4PQxuurCwxDbcSLz_z-tz13U",
  authDomain: "carte-mentale.firebaseapp.com",
  projectId: "carte-mentale",
  storageBucket: "carte-mentale.firebasestorage.app",
  messagingSenderId: "1083162290894",
  appId: "1:1083162290894:web:3571d991d8e2f0edf07e9f",
  measurementId: "G-3PZCW1GNBH"
};
```

> **Note de sécurité** : L'`apiKey` Firebase web est publique par design (identifiant de projet). La sécurité effective repose **uniquement** sur les règles `firestore.rules` et `storage.rules` côté console Firebase (ne jamais modifier `firestore.rules` à la légère depuis un poste local).

### 3.2 Schéma Firestore réel — document unique `appData/mas_v3_state`

La synchronisation repose sur `onSnapshot(doc(db, 'appData', 'mas_v3_state'))`. À chaque écriture (`saveState()`), l'application :
1. Sauvegarde immédiatement l'état complet dans `localStorage['mas_v3_state']`.
2. Calcule le diff JSON clé par clé par rapport à `_syncedFieldsJson`.
3. Envoie uniquement les clés modifiées via `updateDoc(stateDocRef, changed)` (avec fallback `setDoc(..., { merge: true })`).

| Clé racine | Type | Rôle métier & structure |
|---|---|---|
| `services` | Array | 4 services par défaut (`appartement` cap. 4, `jour` cap. 12, `repit-adulte` cap. 8, `repit-enfant` cap. 6) : `{ id, icon, name, desc, capacity, occupied }` |
| `reservations` | Array | Demandes de séjour : `{ id, service, start, end, status (pending\|accepted\|refused\|completed\|active), familyId, familyName, residentName, role, partnerName, motif, besoins[], notes, docs{} }` |
| `residents` | Array | Dossiers résidents & quotas annuels : `{ id, name, age, type, threshold, used, unit, familyId }` |
| `events` | Array | Activités / ateliers : `{ id, title, date, time, duration, service, participants }` |
| `planning` | Object | Jours fermés / annotations planning par date |
| `notifications` | Array | Max 80 notifications récentes : `{ id, title, msg, type, role, action, ts, read }` |
| `families` | Array | Comptes familles : `{ id, login, pwd, name, resident, phone, email, created }` |
| `partners` | Array | Comptes partenaires : `{ id, org, type, contact, phone, email, login, pwd, created }` |
| `documents` | Array | Métadonnées des pièces déposées : `{ id, name, ext, url (Firebase Storage), category, status (pending\|validated\|rejected), uploadedAt, familyId, partnerId, rejectReason? }` |
| `admissions` | Array | Dossiers d'admission |
| `etabCredentials` | Object | Identifiants établissement : `{ id, pwd }` |
| `dirCredentials` | Object | Identifiants direction : `{ id, pwd }` |
| `sentReminders` | Array | Clés de rappels déjà envoyés (`"{resId}:7"`, `"{resId}:1"`) pour éviter les doublons |
| `messages` | Array | Messages internes : `{ id, threadId, from, fromName, text, ts }` |
| `threads` | Array | Fils de discussion : `{ id, key, participants[], lastMsg, lastTs, unreadFor{} }` |
| `photos` | Array | Galerie photo (`url` externe ou **data URL base64** si upload local via `FileReader`) : `{ id, url, caption, date, residentId, familyId, uploadedBy }` |
| `reviews` | Array | Avis & satisfaction (1–5 étoiles) : `{ id, reservationId, familyId, familyName, rating, comment, service, date }` |
| `medicalRecords` | Object | Dossier médical indexé par `residentId` : `{ bloodType, doctor, allergies[], treatments[], emergencyContacts[], notes }` |
| `checkins` | Array | Historique QR Check-in / Check-out |
| `partnerLocations` | Array | Coordonnées GPS des établissements partenaires (`id, name, type, lat, lng, color`) |
| `lang` | String | Langue active (`fr` \| `en` \| `ar`) |
| `_seeded_v4` | Boolean | Drapeau d'initialisation unique des données de démonstration |

### 3.3 Firebase Storage

Chemin réel d'upload dans `uploadToFirebase()` :
```text
mas-documents/{session.role}/{session.id}/{timestamp}_{nom_fichier}
```
Extensions acceptées dans `#fileInput` : `.pdf`, `.jpg`, `.jpeg`, `.png`, `.doc`, `.docx`.

### 3.4 Authentification & RBAC réel

L'application utilise actuellement une **authentification applicative côté client** (session persistée dans `localStorage['mas_v3_session']`) avec 4 rôles distincts :

| Rôle (`session.role`) | Identifiant démo / défaut | Mot de passe défaut | Vues autorisées (`navConfigs`) |
|---|---|---|---|
| `family` | `famille.demo` *(+ auto-inscription)* | `demo123` | `fam-home`, `fam-calendar`, `fam-book`, `fam-tracking`, `fam-messages`, `fam-gallery`, `fam-medical`, `fam-reviews`, `fam-map`, `fam-documents`, `fam-notifications` |
| `etablissement` | `etablissement` | `mas2026` | `etab-dashboard`, `etab-reservations`, `etab-residents`, `etab-checkin`, `etab-messages`, `etab-gallery`, `etab-planning`, `etab-documents`, `etab-activities`, `etab-reviews`, `etab-notifications` |
| `direction` | `direction` | `mas2026` | `dir-dashboard`, `dir-analytics`, `dir-charts`, `dir-map`, `dir-reviews`, `dir-export`, `dir-notifications` |
| `partenaire` | Auto-inscription | Défini à l'inscription | `part-home`, `part-book`, `part-reservations`, `part-messages`, `part-map`, `part-documents`, `part-notifications` |

> **Recommandation majeure pré-production (données réelles de santé / RGPD)** : En l'état, `etabCredentials`, `dirCredentials`, `families[].pwd` et `partners[].pwd` résident en clair dans le document Firestore `appData/mas_v3_state`, et Firebase Auth (`getAuth`) n'est pas utilisé. **Avant tout usage réel avec des données médicales (`medicalRecords`), migrer impérativement vers Firebase Authentication + Custom Claims RBAC + règles Firestore par `uid`/rôle + découpage en sous-collections.**

---

## 4. Déploiement GitHub Pages + cache SW + APK Expo

### 4.1 Déploiement Web (GitHub Pages)

L'hébergement est assuré automatiquement par GitHub Pages à partir de la branche `main`.

```powershell
# Vérification syntaxe JS + SW + JSON avant tout push
node --check .\sw.js
git status
git add index.html sw.js manifest.json DOC_TECHNIQUE_SAV_PASSATION.md
git commit -m "feat(ui): Liquid Glass upgrade & SW v4"
git push origin main
```

Le site live `https://guilitkaludevi-creator.github.io/MasAccueil/` est généralement mis à jour en 30 à 90 secondes après le `git push`.

> **Sécurité déploiement** : Ce dépôt n'est pas déployé via Firebase Hosting pour son interface web. Ne **jamais** exécuter `firebase deploy` nu ou `firebase deploy --only firestore` depuis ce poste.

### 4.2 Procédure obligatoire d'incrément du cache Service Worker (`sw.js`)

À **chaque** modification d'`index.html` ou `manifest.json` :
1. Ouvrir `sw.js` et incrémenter `CACHE_NAME` (ex. `'mas-accueil-v4'` → `'mas-accueil-v5'`).
2. Mettre à jour les messages de log `[SW] Installing MAS Accueil v5...`.
3. Pousser sur `main`.
4. Grâce à l'écouteur `updatefound` ajouté dans `initPWA()`, les navigateurs détectent automatiquement le nouveau SW, lui envoient `{ type: 'SKIP_WAITING' }`, et `activate` supprime tous les anciens caches (`name !== CACHE_NAME`).

### 4.3 Génération d'un APK Android via Expo EAS (procédure documentée dans `README.md`)

1. Prérequis : Node.js 18+ et un compte Expo (`expo.dev`).
2. Créer ou récupérer le dossier `mas-expo-app/` contenant un `WebView` pointant vers :
   ```javascript
   const APP_URL = 'https://guilitkaludevi-creator.github.io/MasAccueil/';
   ```
3. Installer les dépendances et lancer le build EAS :
   ```powershell
   cd mas-expo-app
   npm install
   npx eas-cli login
   npx eas-cli init
   npx eas-cli build --platform android --profile apk
   ```
4. Télécharger l'APK produit (5 à 15 min) et l'installer sur terminal Android (après autorisation sources inconnues ou via MDM établissement).
5. **Astuce maintenance** : comme l'APK encapsule l'URL GitHub Pages, toute mise à jour web/CSS/JS/SW est répercutée sans rebuilder l'APK (sauf changement d'icône native, de permissions Android ou d'URL).

---

## 5. Maintenance préventive MCO / sauvegardes

| Fréquence | Tâche MCO | Action précise |
|---|---|---|
| **Hebdomadaire** | Sauvegarde métier complète | Se connecter en **Direction** → **Export** → télécharger **Rapport complet JSON** (`rapport_MAS.json`) et **Réservations CSV** (`reservations_MAS.csv`). Archiver dans un espace sécurisé chiffré. |
| **Mensuelle** | Contrôle taille document Firestore | Dans Firebase Console → `carte-mentale` → Firestore → `appData/mas_v3_state`. **Seuil critique : 1 MiB (1 048 576 octets)** maximum par document Firestore ! Attention aux photos ajoutées en base64 dans `state.photos`. |
| **Mensuelle** | Contrôle notifications & `localStorage` | `state.notifications` est plafonné automatiquement à 80 entrées. Vérifier les erreurs éventuelles de quota Firebase Storage / Firestore dans la console Google Cloud. |
| **Trimestrielle** | Vérification CDN & dépendances | Tester l'ouverture des 4 vues lazy-loaded : Graphiques (`chart.js@4.4.1`), Carte (`leaflet@1.9.4`), QR Code (`qrcode@1.5.3`) et Scanner (`html5-qrcode`). Vérifier la compatibilité Firebase SDK `10.12.2`. |
| **Immédiat / Annuel** | Rotation des identifiants | Changer `etabCredentials.pwd` (`mas2026`) et `dirCredentials.pwd` (`mas2026`), et désactiver/renommer le compte `famille.demo` en contexte de production réelle. |
| **Avant chaque release** | Bump SW + tests viewport | Incrémenter `CACHE_NAME` dans `sw.js`, vérifier zéro erreur JS console et zéro débordement horizontal en `1440×900` et `390×844`. |

---

## 6. Runbook SAV — Top 8 incidents

### Incident 1 : Cache PWA bloqué / l'utilisateur voit encore l'ancienne version après mise à jour
- **Symptômes** : Nouveau bouton de thème absent, ancien style affiché sur iPhone/Android PWA ou navigateur bureau.
- **Cause** : Ancien Service Worker ou cache `mas-accueil-v3` encore actif en mémoire.
- **Résolution** :
  1. Vérifier que `CACHE_NAME` a bien été incrémenté dans `sw.js` et déployé sur GitHub Pages.
  2. Sur desktop : `Ctrl+Shift+R` ou DevTools → *Application → Service Workers → Unregister* puis *Storage → Clear site data*.
  3. Sur iPhone PWA : fermer totalement l'app (swipe vers le haut), rouvrir avec connexion active, attendre 5 secondes et fermer/rouvrir une seconde fois. En dernier recours, supprimer l'icône de l'écran d'accueil et la réajouter depuis Safari.
  4. Côté support développeur : envoyer `{ type: 'CLEAR_CACHE' }` via `MessageChannel` au SW ou incrémenter encore `CACHE_NAME`.

### Incident 2 : Réservation bloquée, refusée ou compteur `occupied` incohérent
- **Symptômes** : Un service affiche « Complet » alors qu'un séjour a été annulé/terminé, ou une demande reste bloquée en `pending`.
- **Cause** : `svc.occupied` est incrémenté à l'acceptation (`Math.min(capacity, occupied + 1)`) et décrémenté uniquement lors du passage en `completed`. Un refus ou une édition manuelle ne décrémente pas si la réservation avait déjà été acceptée.
- **Résolution** :
  1. Ouvrir Firebase Console → Firestore → `appData/mas_v3_state`.
  2. Recompter les réservations réellement en `status: 'accepted'` ou `'active'` pour le service concerné.
  3. Ajuster le champ `services[i].occupied` manuellement et demander aux utilisateurs de recharger la page.
  4. Vérifier également les `reservations` en doublon (même `familyId`, même `start`/`end`, même `service`).

### Incident 3 : Mode hors ligne ou perte de synchronisation Firestore temps réel (`onSnapshot`)
- **Symptômes** : Les modifications faites par une famille n'apparaissent pas chez l'établissement, ou page « Vous êtes hors ligne » affichée.
- **Cause** : Coupure réseau mobile, réseau Wi-Fi établissement filtrant `firestore.googleapis.com`, ou règles Firestore expirées/rejetant l'accès.
- **Résolution** :
  1. Vérifier l'accès direct à `https://firestore.googleapis.com` depuis le terminal (test proxy/pare-feu).
  2. Ouvrir la console DevTools → vérifier l'absence d'erreur `permission-denied` ou `Failed to fetch`.
  3. Les requêtes Firebase sont explicitement **Network Only** dans `sw.js` : dès le retour du réseau, recharger la page force une resynchronisation complète via `onSnapshot`.
  4. Attention : si un utilisateur travaille hors ligne, `localStorage['mas_v3_state']` conserve son dernier état local mais risque d'être écrasé par `remoteState` à la reconnexion. Faire un export/copie si saisie critique effectuée hors ligne.

### Incident 4 : Famille bloquée à la connexion (identifiant/mot de passe rejeté ou écran figé)
- **Symptômes** : Message « Identifiant ou mot de passe incorrect. » ou session bloquée sur un ancien compte.
- **Cause** : Erreur de casse/espace dans l'identifiant, mot de passe oublié, ou état `localStorage['mas_v3_session']` corrompu.
- **Résolution** :
  1. Vérifier l'entrée correspondante dans Firestore `appData/mas_v3_state.families` (champs `login` et `pwd`).
  2. Communiquer ou réinitialiser le champ `pwd` dans Firestore (et recommander à la famille de ne plus utiliser `demo123`).
  3. Si l'interface reste bloquée sur un écran blanc ou un ancien profil : vider `localStorage.removeItem('mas_v3_session')` et `localStorage.removeItem('mas_v3_state')` (ou Effacer les données du site pour `guilitkaludevi-creator.github.io`) puis se reconnecter.

### Incident 5 : Échec d'upload de document PDF/photo dans Firebase Storage
- **Symptômes** : Barre de progression bloquée à 0 %, toast « Erreur upload ».
- **Cause** : Extension non supportée, fichier trop lourd, connexion instable, ou règle `storage.rules` bloquant le chemin `mas-documents/...`.
- **Résolution** :
  1. Vérifier l'extension (`.pdf`, `.jpg`, `.jpeg`, `.png`, `.doc`, `.docx` uniquement) et compresser l'image/PDF (< 5 Mo recommandé).
  2. Contrôler le message exact affiché dans le toast et les règles du bucket `carte-mentale.firebasestorage.app`.
  3. Tester sur un autre réseau (4G/5G vs Wi-Fi filtré) pour écarter un blocage SSL/proxy de l'établissement.

### Incident 6 : Carte Leaflet, graphiques Chart.js ou scanner QR ne se chargent pas
- **Symptômes** : Zone vide sur la carte, graphiques absents ou erreur « Scanner indisponible ».
- **Cause** : Les 4 librairies sont chargées à la demande depuis `cdn.jsdelivr.net` et `unpkg.com` ; échec si l'utilisateur est hors ligne au premier accès ou bloqué par un pare-feu/bloqueur de contenu. Sur mobile, le scanner QR nécessite en plus l'autorisation caméra **en HTTPS**.
- **Résolution** :
  1. Vérifier l'accès à `https://cdn.jsdelivr.net` et `https://unpkg.com`.
  2. Vérifier que le site est ouvert en `https://` et que la permission caméra est accordée dans les réglages Safari/Chrome (pour `etab-checkin`).
  3. Rafraîchir la vue concernée (`navigateTo`) après rétablissement du réseau : `loadScriptOnce` supprime automatiquement l'entrée échouée du cache mémoire pour permettre un nouvel essai.

### Incident 7 : Notifications ou messagerie non rafraîchies / clic notification sans effet
- **Symptômes** : Badge non lu bloqué ou clic sur une notification de message qui n'ouvre pas le fil.
- **Cause** : Ancien format d'action ou conflit de synchronisation `notifications[]`.
- **Résolution** :
  1. Utiliser « Tout marquer lu » dans la cloche de notifications pour réinitialiser les compteurs locaux et distants.
  2. Depuis la version v4, `readNotif()` n'utilise plus `eval()` et exécute de façon sécurisée `navigateTo('<vue>')` et `selectThread('<id>')`. Vérifier que l'action stockée dans Firestore correspond bien à ces motifs.
  3. Si une saisie dans `#msgInput` semble perturbée, s'assurer que le navigateur exécute bien la dernière version (`sw.js` `mas-accueil-v4`).

### Incident 8 : Erreur Firestore `Document exceeds maximum size` (limite 1 MiB atteinte)
- **Symptômes** : Erreurs `Firestore save err` en console ; les nouvelles réservations ou messages ne sont plus partagés entre appareils.
- **Cause** : L'ajout de photos via `#fileInput` dans la galerie (`uploadCategory === 'gallery-photo'`) convertit l'image en **data URL base64** stockée directement dans `state.photos[]` à l'intérieur du document unique `appData/mas_v3_state`. Quelques photos haute résolution dépassent rapidement **1 MiB**.
- **Résolution** :
  1. Exporter immédiatement un JSON de sauvegarde depuis **Direction → Export** (tant que l'état local est complet).
  2. Dans Firebase Console → Firestore → `appData/mas_v3_state`, supprimer les entrées `photos[]` volumineuses en base64 (les remplacer par des URL externes compressées ou Firebase Storage).
  3. Recharger l'application pour vérifier la reprise de `updateDoc()`.
  4. **Correctif durable recommandé** : faire passer l'upload galerie par `uploadToFirebase()` (Storage) au lieu de `FileReader.readAsDataURL()`.

---

## 7. Checklist de passation post-départ

- [ ] **Accès GitHub** : transférer la propriété ou ajouter le mainteneur comme `Admin` sur le dépôt `MasAccueil` (vérifier GitHub Pages actif sur `main`).
- [ ] **Accès Firebase Console** : ajouter le mainteneur en `Owner`/`Editor` sur le projet `carte-mentale` (Firestore, Storage, Analytics, Billing/Quotas).
- [ ] **Accès Expo / EAS (si APK utilisé)** : transférer l'organisation Expo et le keystore Android de signature EAS.
- [ ] **Rotation des secrets applicatifs** : modifier les identifiants par défaut `etablissement` / `mas2026` et `direction` / `mas2026` ; décider du maintien ou retrait de `famille.demo`.
- [ ] **Chantier sécurité RGPD (prioritaire si données réelles)** : planifier la migration vers Firebase Authentication + règles Firestore/Storage granulaires + migration des photos galerie base64 vers Firebase Storage.
- [ ] **Sauvegarde de référence** : effectuer et archiver un export complet `rapport_MAS.json` + tous les CSV avant passation définitive.
- [ ] **Validation bout en bout sur smartphone réel (iOS Safari + Android Chrome)** :
  - [ ] Connexion Famille, bascule thème Clair/Sombre (« Givre Céleste » / « Obsidienne Polaire »), persistance après rechargement.
  - [ ] Création d'une réservation de test (wizard complet) et validation côté Établissement.
  - [ ] Envoi/réception d'un message + clic notification.
  - [ ] Vérification des exports CSV/JSON côté Direction.
  - [ ] Vérification installation PWA et présence de `CACHE_NAME = 'mas-accueil-v4'` dans DevTools.
- [ ] **Contact de transition enregistré** : **Guilit KALUSEVI** — [`guilitkaludevi@gmail.com`](mailto:guilitkaludevi@gmail.com) — [linkedin.com/in/guilit-kalusevi](https://www.linkedin.com/in/guilit-kalusevi/)
