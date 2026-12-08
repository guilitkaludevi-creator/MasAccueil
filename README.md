# MAS Accueil - Guide d installation complet

## Animations de l ecran d accueil

Un halo et une inclinaison legere des icones accompagnent le pointeur sur
ordinateur. Le bouton de connexion famille suit aussi discretement la souris.
Ces effets sont desactives pour les ecrans tactiles et lorsque la preference
de mouvement reduit est activee.

## Structure des fichiers crees

mas-accueil/
- index.html          : Application web corrigee et optimisee
- manifest.json       : PWA manifest (installation navigateur)
- sw.js               : Service Worker (cache + offline)
- icons/              : Icones PWA (72, 96, 128, 192, 256, 512px)
- mas-expo-app/       : Projet Expo pour APK Android
  - App.js            : Composant principal (WebView bridge)
  - app.json          : Config Expo (iOS + Android)
  - eas.json          : Config EAS Build (APK + AAB)
  - package.json      : Dependances
  - babel.config.js
  - assets/           : Icones pour l app native

---

## Option 1 - Installation PWA sur iPhone (Gratuit, immediat)

### Etape 1 : Heberger les fichiers
Deployez le dossier mas-accueil/ sur un serveur HTTPS.

Option gratuite recommandee - Netlify :
1. Allez sur netlify.com -> "Add new site" -> "Deploy manually"
2. Glissez-deposez le dossier mas-accueil/ dans la zone de depot
3. Votre URL sera : https://random-name.netlify.app

### Etape 2 : Installer sur iPhone
1. Ouvrez Safari sur votre iPhone (obligatoire, pas Chrome)
2. Naviguez vers votre URL
3. Tapez l icone Partager (carre avec fleche)
4. Selectionnez "Sur l ecran d accueil"
5. Confirmez avec "Ajouter"

L application apparait avec l icone MAS Accueil sur votre ecran d accueil !

### Etape 3 : Installer sur Android (via Chrome)
1. Ouvrez Chrome sur votre Android
2. Naviguez vers votre URL
3. Chrome affiche une banniere "Installer l application"
4. Ou allez dans le menu -> "Ajouter a l ecran d accueil"

---

## Option 2 - Generer un APK Android (via EAS Build)

### Prerequis
- Node.js (v18+) : nodejs.org
- Compte Expo (gratuit) : expo.dev

### Etape 1 : Heberger l application web
Avant de builder l APK, hebergez votre index.html (Option 1).
Notez votre URL (ex: https://mon-site.netlify.app).

### Etape 2 : Configurer l URL dans App.js
Ouvrez mas-expo-app/App.js et remplacez :
  const APP_URL = 'https://votre-domaine.com/index.html';
Par votre vraie URL.

### Etape 3 : Installer les dependances
  cd mas-expo-app
  npm install

### Etape 4 : Se connecter a Expo
  npx eas-cli login

### Etape 5 : Configurer votre projet EAS
  npx eas-cli init

### Etape 6 : Builder l APK !
  npx eas-cli build --platform android --profile apk

Le build prend environ 5-15 minutes sur les serveurs Expo (gratuit).
Vous recevez un lien de telechargement pour votre APK.

### Etape 7 : Installer l APK sur votre Android
1. Transferez le fichier .apk sur votre Android
2. Activez "Sources inconnues" dans Parametres -> Securite
3. Ouvrez le fichier .apk et installez

---

## Corrections apportees au code HTML

- CSS .btn duplique -> Regles CSS nettoyees
- Toast animation cassee -> visibility + opacity (transitions fluides)
- Notif panel animation -> meme correction
- Zoom clavier iOS -> maximum-scale=1.0, interactive-widget=resizes-content
- Keyboard resize -> visualViewport listener
- eval() dans notifs -> Remplace par registre de fonctions securise
- SW blob URL -> Service Worker externe (sw.js)
- Manifest inline JS -> <link rel="manifest"> dans le <head>
- Icone apple-touch -> Vraie image PNG

---

## Pour servir localement (test rapide)

  cd mas-accueil
  npx serve .

Ouvrez http://localhost:3000 dans votre navigateur.
NOTE: Le Service Worker ne fonctionne qu en HTTPS ou localhost.

---

## Comptes de demonstration

Famille     : famille.demo / demo123
Etablissement: etablissement / mas2026
Direction   : direction / mas2026
Partenaire  : Creez un compte
