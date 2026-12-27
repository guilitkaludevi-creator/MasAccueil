# Guide de Déploiement Continu sur Hébergeur Certifié HDS v2

> **Important (échéance ANS du 16 mai 2026)** : Les certificats **HDS v1 ne sont plus valides**. Vérifiez toujours le certificat **HDS v2.0 / v2.1** (ISO/IEC 27001:2022, activités 1 à 6, stockage UE/EEE) sur [esante.gouv.fr](https://esante.gouv.fr/services/certification-des-hebergeurs-de-sante).

## Solution recommandée (la plus simple avec `git push` permanent)
**Clever Cloud HDS v2** (PaaS français, activités 1–6) :
1. Souscrire un espace / contrat **HDS v2** (non gratuit — aucun hébergeur HDS v2 n'offre de contrat gratuit).
2. Créer une application **Docker** reliée directement au dépôt GitHub `main` (`Dockerfile` + `nginx.hds.conf` déjà prêts à la racine).
3. Chaque `git push` sur GitHub met automatiquement à jour l'application hébergée : vous gardez un accès et une modification permanents.
4. Migrer les données réelles de production (noms résidents, traitements) hors de Firebase Spark vers une base managée UE certifiée **HDS v2** (PostgreSQL / MongoDB managé Clever Cloud, Scaleway, OVHcloud ou Outscale), avec comptes individuels nominatifs et sauvegardes chiffrées.

## Alternative IaaS économique
**Scaleway HDS v2** / **OVHcloud HDS v2** / **3DS Outscale (SecNumCloud + HDS v2)** :
```bash
docker build -t app-hds:latest .
docker run -d -p 8080:8080 --restart unless-stopped app-hds:latest
```
Vérifier l'endpoint de santé : `GET /health` → `{"status":"ok","hdsReady":true}`.
