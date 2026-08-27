# 01. DOCUMENT CONTROL

| Paramètre | Valeur / Information |
| :--- | :--- |
| **Titre du Document** | TECHNICAL IMPLEMENTATION MASTER SPECIFICATION — GLOBAL SAFETY CONSULTING |
| **Référence Mission** | GSC-SEO-ENG-001 |
| **Classification** | DOCUMENT TECHNIQUE CONTRACTUEL / DÉVELOPPEUR & DEVOPS HANDOFF |
| **Version** | 2.0.0 (Master Engineering Release) |
| **Date d'Émission** | 27 Août 2026 |
| **Auteurs** | Principal Technical SEO Engineer, Senior Next.js Architect, DevOps Lead, Security Specialist, QA Lead |
| **Destinataires** | Agence Web Externe, Lead Developer, DevOps Engineer, Lead QA, Direction Technique GSC |
| **Statut** | VALIDÉ — BON POUR EXÉCUTION CONTRACTUELLE ET TECHNIQUE |
| **Projet / Cible** | Site officiel Global Safety Consulting (`https://global-safety.ma/`) |
| **Licence / Propriété** | Confidentiel — Strictement réservé à Global Safety Consulting & prestataires autorisés |

### Historique des Révisions
| Version | Date | Auteur | Description des Modifications |
| :--- | :--- | :--- | :--- |
| 1.0.0 | 23 Juin 2026 | Primex Software | Rapport d'Audit SEO initial (PDF) — Constats de surface. |
| 1.1.0 | 27 Août 2026 | Engineering Team | Première formalisation des remédiations techniques. |
| 2.0.0 | 27 Août 2026 | Principal Architect & Team | **Spécification Master V2** : Reconstitution d'ingénierie complète, 62 sections, fiches REC détaillées avec Rollback/Acceptance/Owner, corrections techniques Next.js App Router, Nginx, Playwright, procédures DevOps et sécurité. |


# 02. EXECUTIVE TECHNICAL SUMMARY

Le présent document constitue le **Cahier des Charges Technique et Guide d'Ingénierie Master V2** pour la remédiation SEO technique, la restructuration architecturale et l'optimisation des performances du site **Global Safety Consulting (GSC)** (`https://global-safety.ma/`).

### Constat d'Ingénierie & Reconstitution Forensique (Août 2026)
L'analyse forensique réseau et DOM conduite directement sur le domaine de production a permis d'établir l'empreinte technique réelle du site :
- **Stack Frontend :** Framework **Next.js (React App Router)** avec rendu hybride SSR / SSG et caching Edge (`x-nextjs-cache: HIT`, `x-nextjs-prerender: 1`).
- **Serveur & CDN :** Nginx / Edge Proxy avec gestion d'assets `_next/static/`.

### Écart Majeur avec l'Audit SEO PDF Initial (Juin 2026)
L'audit SEO initial (Source A) décrivait le site comme une "SPA client-side pure dont 4 sous-pages de services sont invisibles". L'investigation forensique live (Source B) révèle que des sous-pages de services existent sous forme de routes distinctes (`/services/etudes-ingenierie`, `/services/formations-sensibilisations`, `/services/audits-diagnostics`, `/services/conseils-accompagnements`, `/services/veille-legale-reglementaire-hse`).

**Cependant, la dette technique SEO globale demeure CRITIQUE (Score réévalué : 42 / 100)** :
1. **Canonicalisation :** 0 balise `<link rel="canonical">` sur l'ensemble du DOM HTML.
2. **Infrastructure SSL & Variante WWW :** Échec de négociation SSL sur `https://www.global-safety.ma` (Hostname Mismatch) et absence de redirection 301 vers le domaine apex.
3. **Méta-descriptions :** Une description générique comportant une faute de frappe (`"dans me plusieurs secteurs…."`) est codée en dur sur 100% des URLs.
4. **Sitemap XML :** Fichier statique défaillant renvoyant une erreur HTTP 404 (`/industries`) et ignorant 7 URLs publiques réelles.
5. **Structure Hn :** 0 balise `<h1>` sur 5 pages de sous-services et slogan non sémantique en page d'accueil.
6. **Balisage Structuré :** 0 donnée structurée Schema.org JSON-LD sur l'ensemble du site.
7. **Langue HTML :** Balise `<html lang="en">` alors que le contenu est rédigé à 100% en Français.

Ce document V2 définit le cadre contractuel et technique pour résoudre 100% de ces anomalies avec traçabilité, procédures de rollback, tests automatisés et critères d'acceptation stricts.


# 03. MISSION OBJECTIVES

La mission d'ingénierie confiée à l'agence web externe vise à atteindre 5 objectifs majeurs mesurables :

1. **Assurer une Indexabilité et une Canonisation Parfaites (P0) :**
   - Garantir que 100% des pages publiques exposent une balise canonique absolue propre.
   - Résoudre les failles SSL sur la variante `www` et imposer la normalisation HTTPS apex.
   - Remplacer le sitemap statique obsolète par un générateur dynamique `app/sitemap.ts` sans URL 404.

2. **Restructurer la Sémantique On-Page et les Métadonnées (P0 / P1) :**
   - Injecter une balise `<h1>` sémantique unique sur chaque page publique.
   - Déployer la Metadata API Next.js pour fournir des balises `<title>`, `<meta description>`, Open Graph et Twitter Cards uniques et optimisées.
   - Régler l'attribut de langue racine à `<html lang="fr">`.

3. **Déployer une Architecture de Données Structurées Schema.org (P1) :**
   - Intégrer les schémas JSON-LD `ProfessionalService`, `Service`, et `BreadcrumbList` validés à 100% sans erreur ni avertissement sur Google Rich Results Test.

4. **Optimiser les Core Web Vitals & l'Accessibilité (P2) :**
   - Atteindre un score mobile PageSpeed Insights >= 85, un LCP < 2.5s, un CLS < 0.1 et un INP < 200ms via le composant `next/image` et le preloading de typographies.

5. **Instaurer un Processus de Livraison DevOps Auditable & Securisé :**
   - Mettre en place un pipeline Git/PR avec recettes QA, tests automatisés Playwright, procédures de rollback instantané et monitoring post-déploiement.


# 04. SCOPE / OUT OF SCOPE

### Périmètre Inclus (In Scope)
- **Infrastructure & Réseau :** Configuration DNS, certificats SSL SAN Let's Encrypt, configuration Nginx / Reverse Proxy, en-têtes de sécurité HTTP (HSTS, CSP, X-Frame-Options, Referrer-Policy).
- **Frontend Next.js (App Router) :** Fichiers `layout.tsx`, `page.tsx`, `sitemap.ts`, `robots.ts`, `next.config.js`, composants UI React (`Breadcrumb.tsx`, `JsonLd.tsx`), pipeline `next/image`.
- **SEO Technique & Sémantique :** Canonicalisation, Meta API, structure Hn, maillage interne, sitemaps XML, balisage Schema.org JSON-LD.
- **QA & Automation :** Scripts de tests Playwright, audits Lighthouse/PageSpeed, tests d'en-têtes HTTP Curl.
- **Documentation & Runbooks :** Procédures de déploiement, rollback, et checklists d'acceptation.

### Périmètre Exclu (Out of Scope)
- **Refonte Graphique Complète de l'Identité Visuelle :** La charte graphique et la maquette UI restent inchangées sauf ajustements d'accessibilité (contrastes, tailles de zones tactiles).
- **Changement de Serveur d'Hébergement Physiques :** L'infrastructure serveur actuelle (Node.js/Nginx/Edge Proxy) est conservée.
- **Rédaction de Contenu Commercial Nouveau hors Blog :** La création d'articles de blog est couverte par la roadmap de contenu, mais la rédaction initiale hors spécifications sémantiques n'incombe pas au DevOps/Dev Frontend.


# 05. SOURCE DOCUMENTS

Le présent cahier des charges s'appuie sur la synthèses des documents et sources de données suivantes :

1. **Source A — Rapport d'Audit SEO initial (PDF) :**
   - Titre : *"RAPPORT D'AUDIT SEO Global Safety Consulting (2).pdf"* (23 Juin 2026, préparé par Primex Software).
   - Inclus : 85 recommandations, propositions de mots-clés, prévisions de trafic et stratégie de contenu sur 12 mois.

2. **Source B — Investigation Forensique Live (Août 2026) :**
   - Inspection HTTP / SSL / DNS du domaine de production `https://global-safety.ma/`.
   - Analyse des en-têtes HTTP (`curl -I`), extraction du DOM brut (`BeautifulSoup`), analyse des bundles JS `_next/static/`.

3. **Source C — Spécification d'Ingénierie Web V1 :**
   - Document de remédiation préliminaire de 28 sections.


# 06. AUDIT METHODOLOGY

Toute constatation formulée dans ce document respecte le principe de la hiérarchie de preuve d'ingénierie :

```
+-----------------------------------------------------------------------------------+
|                            HIÉRARCHIE DE LA PREUVE                                |
+-----------------------------------------------------------------------------------+
| NIVEAU 1 : Observation directe du DOM et des en-têtes du site live (FAIT)         |
| NIVEAU 2 : Réponses réseau HTTP, résolutions DNS, certificats SSL (FAIT)          |
| NIVEAU 3 : Rapport d'Audit SEO PDF d'origine (DONNÉE HISTORIQUE / À VÉRIFIER)     |
| NIVEAU 4 : Déduction d'ingénierie basée sur la signature Next.js (INFÉRENCE)      |
+-----------------------------------------------------------------------------------+
```

### Classification des Constatations :
- **CONFIRMED :** L'anomalie existe actuellement sur le site live de production.
- **PARTIELLEMENT CONFIRMÉ :** L'anomalie existe mais son périmètre ou sa sévérité diffère de l'audit PDF.
- **OBSOLETE :** L'anomalie signalée dans l'audit PDF n'existe plus sur le site actuel.
- **EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED :** L'anomalie nécessite l'accès au dépôt Git source pour validation exacte.


# 07. CURRENT-STATE ARCHITECTURE

### Empreinte Technique Observée
- **Framework Frontend :** Next.js (App Router, React).
- **Rendu :** Hybrid Server-Side Rendering (SSR) / Static Site Generation (SSG).
- **Asset Pipeline :** Turbopack / Webpack Bundler (`_next/static/chunks/`).
- **Styles & Typographie :** CSS Modules + Tailwind CSS (`satisfy_...`), polices Woff2 préchargées.
- **Serveur Web Proxy :** Nginx / Edge Proxy avec en-têtes Next.js (`X-Powered-By: Next.js`).

### En-têtes HTTP Relevés sur la Production (`https://global-safety.ma/`) :
```http
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
Content-Length: 61776
Cache-Control: s-maxage=31536000
ETag: "o4klvvbv9h1bo0"
Vary: rsc, next-router-state-tree, next-router-prefetch, Accept-Encoding
x-nextjs-cache: HIT
x-nextjs-prerender: 1
X-Powered-By: Next.js
Date: Thu, 27 Aug 2026 21:48:16 GMT
```


# 08. PRODUCTION URL INVENTORY

### Inventaire Exhaustif des URLs Publiques Relevées (Août 2026)
| URL Publique | Statut HTTP | Mots (Est.) | H1 Détecté | Méta Description | Canonique |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `https://global-safety.ma/` | 200 OK | 281 | `Saving World, Saving People…` | Générique (Faute de frappe) | **Manquante** |
| `https://global-safety.ma/services` | 200 OK | 171 | `Des prestations complètes en...` | Générique (Faute de frappe) | **Manquante** |
| `https://global-safety.ma/services/etudes-ingenierie` | 200 OK | 245 | **[AUCUN H1]** | Générique (Faute de frappe) | **Manquante** |
| `https://global-safety.ma/services/formations-sensibilisations` | 200 OK | 220 | **[AUCUN H1]** | Générique (Faute de frappe) | **Manquante** |
| `https://global-safety.ma/services/audits-diagnostics` | 200 OK | 153 | **[AUCUN H1]** | Générique (Faute de frappe) | **Manquante** |
| `https://global-safety.ma/services/conseils-accompagnements` | 200 OK | 148 | **[AUCUN H1]** | Générique (Faute de frappe) | **Manquante** |
| `https://global-safety.ma/services/veille-legale-reglementaire-hse` | 200 OK | 195 | **[AUCUN H1]** | Générique (Faute de frappe) | **Manquante** |
| `https://global-safety.ma/secteurs` | 200 OK | 465 | `Quelques références par secteur...` | Générique (Faute de frappe) | **Manquante** |
| `https://global-safety.ma/references` | 200 OK | 110 | `Quelques références dans tous...` | Générique (Faute de frappe) | **Manquante** |
| `https://global-safety.ma/about` | 200 OK | 424 | `GLOBAL SAFETY CONSULTING` | Générique (Faute de frappe) | **Manquante** |
| `https://global-safety.ma/contact` | 200 OK | 173 | `Parlons de votre besoin.` | Générique (Faute de frappe) | **Manquante** |
| `https://global-safety.ma/GHSE-Suite` | 200 OK | 335 | `Solution digitale de veille...` | Générique (Faute de frappe) | **Manquante** |
| `https://global-safety.ma/industries` | **404 Not Found**| 0 | N/A | N/A | N/A |


# 09. TECHNICAL FINDINGS

L'investigation forensique met en évidence 7 catégories de failles majeures :
1. **Défaut de Canonisation Absolu :** Aucune balise `<link rel="canonical">` présente sur 100% du site.
2. **Vulnérabilité Infrastructure SSL / WWW :** La variante `https://www.global-safety.ma` échoue avec une erreur de certificat SSL (Hostname Mismatch) et `http://www.global-safety.ma` ne redirige pas en 301.
3. **Méta-description Générique Erronée :** Injection uniforme de la chaîne `"Qualité, Hygiène, Sécurité et Environnement dans me plusieurs secteurs…."` sur l'ensemble des pages.
4. **Sitemap XML Défaillant :** `sitemap.xml` inclut l'URL 404 `/industries` et omet les 5 URLs de sous-services réelles.
5. **Absence de Balises H1 Sémantiques :** 0 balise `<h1>` sur les 5 sous-pages de services.
6. **Absence de Données Structurées :** 0 schema JSON-LD Schema.org détecté.
7. **Balise de Langue Incohérente :** Déclaration `<html lang="en">` pour un site rédigé à 100% en Français.


# 10. SEVERITY & PRIORITY MODEL

Toutes les remédiations sont classées selon la matrice de sévérité et d'impact commerciale suivante :

| Niveau de Priorité | Définition & Critères d'Impact | Délai d'Exécution Exigé |
| :--- | :--- | :--- |
| **P0 — CRITICAL** | Bloqueur majeur d'indexation, de sécurité SSL ou de canonisation. Risque direct de déréférencement ou de blocage utilisateur. | Sprint 1 (Jours 1 - 3) |
| **P1 — HIGH** | Anomalie On-Page / Metadata / Schema.org dégradant significativement le positionnement sémantique et le CTR. | Sprint 2 (Jours 4 - 7) |
| **P2 — MEDIUM** | Optimisation de performance, Core Web Vitals, refactorisation d'images et en-têtes de sécurité. | Sprint 3 (Semaine 2) |
| **P3 — OPTIMIZATION**| Amélioration continue, fonctionnalités avancées du blog, enrichissements UX et SEO local. | Sprint 4 (Semaines 3 - 4) |


# 11. GLOBAL REMEDIATION STRATEGY

La stratégie de remédiation s'articule autour de 4 principes d'ingénierie :
1. **Normalisation de l'Infrastructure d'Abord :** Fixer le DNS, le certificat SSL SAN et les redirections 301 avant de toucher aux métadonnées.
2. **Fixation du Cœur Next.js App Router :** Configurer `metadataBase`, la langue racine, et basculer sur un moteur de sitemap dynamique TypeScript.
3. **Refactorisation Sémantique & JSON-LD :** Réécrire les composants Hero pour injecter des `<h1>` uniques et ajouter les composants JSON-LD schema.org.
4. **Validation Automatisée & Recette QA :** Chaque correctif est validé par des scripts Curl, Lighthouse et Playwright avant mise en production.


# 12. DEPENDENCY GRAPH

Le schéma ci-dessous détaille l'ordre de dépendances strict des opérations d'ingénierie :

```text
+-----------------------------------------------------------------------------------+
|                              GRAPH DE DÉPENDANCE TECHNIQUE                        |
+-----------------------------------------------------------------------------------+
| 1. DNS & CERTIFICAT SSL SAN (REC-02)                                              |
|    └── Préréquis pour autoriser la redirection 301 de www -> apex.                |
|                                                                                   |
| 2. NORMALISATION INFRASTRUCTURE NGINX 301 (REC-02)                                |
|    └── Nécessaire pour stabiliser l'URL racine https://global-safety.ma/.         |
|                                                                                   |
| 3. LAYOUT ROOT NEXT.JS : METADATABASE & LANGUE FR (REC-01, REC-06)                 |
|    └── Conditionne la résolution correcte des URLs canoniques dynamiques.         |
|                                                                                   |
| 4. SITEMAP XML DYNAMIQUE & ROBOTS.TS (REC-03)                                     |
|    └── Dépend de la stabilisation des URLs canoniques et de la suppression de 404. |
|                                                                                   |
| 5. PAGES METADATA API, H1 & JSON-LD (REC-04, REC-05, REC-07, REC-08, REC-09, REC-10)|
|    └── Implémentation parallèle dans chaque fichier app/**/page.tsx.              |
|                                                                                   |
| 6. PIPELINE IMAGES NEXT/IMAGE & CWV (REC-11, REC-14)                              |
|    └── Optimisation finale du frontend et des performances d'affichage.           |
+-----------------------------------------------------------------------------------+
```


# 13. ENVIRONMENT STRATEGY

L'agence web doit maintenir 3 environnements strictly isolés :

### 1. Environnement LOCAL (Développement)
- **URL :** `http://localhost:3000`
- **Configuration :** Variables `.env.local`, `NEXT_PUBLIC_SITE_URL=http://localhost:3000`.

### 2. Environnement STAGING (Pré-production / QA)
- **URL :** `https://staging.global-safety.ma` [À CONFIRMER / À CRÉER]
- **Indexation :** **STRICTEMENT INTERDITE.** En-tête HTTP obligatoire `X-Robots-Tag: noindex, nofollow` et protection par mot de passe HTTP Basic Auth.
- **Variables :** `NEXT_PUBLIC_SITE_URL=https://staging.global-safety.ma`.

### 3. Environnement PRODUCTION
- **URL :** `https://global-safety.ma`
- **Indexation :** Autorisée (`index, follow`).
- **Variables :** `NEXT_PUBLIC_SITE_URL=https://global-safety.ma`.


# 14. PRE-IMPLEMENTATION BACKUP PROCEDURE

Avant toute modification sur le serveur de production ou la base de code, l'agence doit exécuter la procédure de sauvegarde suivante :

```bash
# 1. Sauvegarde du dépôt Git courant et création du tag de sécurité
git checkout main
git tag -a backup-pre-seo-remediation-v2 -m "Sauvegarde de sécurité avant remédiation SEO V2"

# 2. Sauvegarde de la configuration Nginx existante
sudo cp -r /etc/nginx/sites-available /etc/nginx/sites-available-backup-$(date +%Y%m%d)
sudo cp -r /etc/nginx/sites-enabled /etc/nginx/sites-enabled-backup-$(date +%Y%m%d)

# 3. Sauvegarde des certificats SSL courants
sudo tar -czvf /root/ssl-backup-$(date +%Y%m%d).tar.gz /etc/letsencrypt/
```


# 15. GIT / BRANCH / COMMIT STRATEGY

### Stratégie de Gestion des Branches Git
- **Branche Principale :** `main` (ou `master`).
- **Branche de Développement :** `develop`.
- **Nommage des Branches de Fonctionnalité :**
  - `feature/seo-rec-01-canonicals`
  - `fix/seo-rec-02-ssl-www-redirect`
  - `feature/seo-rec-03-dynamic-sitemap`
  - `feature/seo-rec-05-h1-refactoring`
  - `feature/seo-rec-07-schema-jsonld`

### Convention de Commit (Conventional Commits)
Exemples de messages de commit exigés :
- `fix(infra): configure Nginx 301 redirect for www to apex domain`
- `feat(seo): add metadataBase and canonical alternates to root layout`
- `feat(seo): implement dynamic sitemap.ts excluding 404 routes`
- `fix(on-page): add H1 headings to all service hero components`


# 16. INFRASTRUCTURE & DNS

### Diagnostic DNS du Domaine `global-safety.ma`
L'agence web doit exécuter les vérifications DNS suivantes :

```bash
# Vérification des enregistrements A pour apex et www
dig +short A global-safety.ma
dig +short A www.global-safety.ma
```

#### Exigence DNS :
- L'enregistrement A pour `global-safety.ma` doit pointer vers l'adresse IP du serveur de production.
- L'enregistrement A ou CNAME pour `www.global-safety.ma` doit pointer vers la même IP ou vers `global-safety.ma`.


# 17. SSL / TLS

### Diagnostic et Correction Certificat SSL SAN
- **État Actuel :** `https://www.global-safety.ma` échoue avec l'erreur `SSL_ERROR_SYSCALL` / `Hostname Mismatch` car le certificat TLS actuel ne couvre pas le nom d'hôte `www`.
- **Action Obligatoire :** Régénérer un certificat TLS multi-domaines (SAN - Subject Alternative Name) via Let's Encrypt / Certbot.

```bash
# Commande de régénération Certbot SAN
sudo certbot --nginx -d global-safety.ma -d www.global-safety.ma --force-renewal
```


# 18. DOMAIN CANONICALIZATION

Toutes les requêtes entrant sur le port 80 (HTTP) ou accédant au domaine avec `www` doivent être redirigées en **HTTP 301 (Moved Permanently)** vers l'URL canonique absolue unique : `https://global-safety.ma$request_uri`.

#### Schéma de Normalisation :
- `http://global-safety.ma/*` ---> **HTTP 301** ---> `https://global-safety.ma/*`
- `http://www.global-safety.ma/*` ---> **HTTP 301** ---> `https://global-safety.ma/*`
- `https://www.global-safety.ma/*` ---> **HTTP 301** ---> `https://global-safety.ma/*`


# 19. NGINX / REVERSE PROXY

### Configuration Nginx Complète de Production
L'agence web doit déployer la configuration Nginx suivante dans `/etc/nginx/sites-available/global-safety.ma` :

```nginx
# ------------------------------------------------------------------------------
# Bloc 1 : Redirection HTTP (Port 80) -> HTTPS Apex
# ------------------------------------------------------------------------------
server {
    listen 80;
    listen [::]:80;
    server_name global-safety.ma www.global-safety.ma;
    return 301 https://global-safety.ma$request_uri;
}

# ------------------------------------------------------------------------------
# Bloc 2 : Redirection HTTPS WWW -> HTTPS Apex
# ------------------------------------------------------------------------------
server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name www.global-safety.ma;

    ssl_certificate /etc/letsencrypt/live/global-safety.ma/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/global-safety.ma/privkey.pem;

    return 301 https://global-safety.ma$request_uri;
}

# ------------------------------------------------------------------------------
# Bloc 3 : Serveur Principal HTTPS Apex
# ------------------------------------------------------------------------------
server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name global-safety.ma;

    ssl_certificate /etc/letsencrypt/live/global-safety.ma/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/global-safety.ma/privkey.pem;

    # En-têtes de Sécurité HTTP
    add_header Strict-Transport-Security "max-age=31536000; includeSubDomains; preload" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header X-Content-Type-Options "nosniff" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;

    # Proxy vers l'application Next.js (Node.js port 3000)
    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_cache_bypass $http_upgrade;
    }
}
```


# 20. HTTP SECURITY HEADERS

Les en-têtes HTTP de sécurité suivants doivent être renvoyés avec chaque réponse du serveur :

1. `Strict-Transport-Security: max-age=31536000; includeSubDomains; preload`
2. `X-Frame-Options: SAMEORIGIN`
3. `X-Content-Type-Options: nosniff`
4. `Referrer-Policy: strict-origin-when-cross-origin`
5. `Permissions-Policy: camera=(), microphone=(), geolocation=()`

#### Audit CSP (Content Security Policy) :
Ne pas appliquer une politique CSP arbitraire bloquante sans inventaire préalable. Réaliser d'abord un audit des scripts tiers (Google Analytics, scripts Next.js) et déployer en mode `Content-Security-Policy-Report-Only` avant bascule.


# 21. NEXT.JS ARCHITECTURE

L'application repose sur le framework **Next.js (App Router)**. Les développeurs doivent respecter la structure de fichiers et les patterns d'ingénierie suivants :

```text
app/
├── layout.tsx                 <-- Root Layout (metadataBase, lang="fr", fonts)
├── page.tsx                   <-- Accueil (H1, Metadata, Schema Organization)
├── robots.ts                  <-- Dynamic Robots.txt Generator
├── sitemap.ts                 <-- Dynamic Sitemap XML Generator
├── services/
│   ├── page.tsx               <-- Index Services
│   ├── etudes-ingenierie/
│   │   └── page.tsx           <-- Page Service BET D13/D19
│   ├── formations-sensibilisations/
│   │   └── page.tsx           <-- Page Service Formations HSE
│   ├── audits-diagnostics/
│   │   └── page.tsx           <-- Page Service Audit HSE
│   ├── conseils-accompagnements/
│   │   └── page.tsx           <-- Page Service Conseil ISO
│   └── veille-legale-reglementaire-hse/
│       └── page.tsx           <-- Page Service Veille GHSE-Suite
├── secteurs/
│   └── page.tsx               <-- Index Secteurs
├── references/
│   └── page.tsx               <-- Références Clients
├── about/
│   └── page.tsx               <-- À Propos
├── contact/
│   └── page.tsx               <-- Contact & Formulaire
└── blog/
    ├── page.tsx               <-- Index du Blog (À créer)
    └── [slug]/
        └── page.tsx           <-- Gabarit d'Article de Blog (À créer)
```






------------------------------------------------------------
REMEDIATION ID: REC-01
------------------------------------------------------------
TITLE:
Implémentation des Balises Canoniques Dynamiques dans Next.js App Router

PRIORITY:
P0 — CRITICAL

SEVERITY:
Critical

CATEGORY:
Technical SEO / Indexability

CURRENT STATE:
Aucune balise <link rel="canonical"> n'est injectée dans le DOM HTML de l'ensemble du site.

EVIDENCE:
curl -s https://global-safety.ma/ | grep -i "canonical" -> Aucun résultat.

BUSINESS / SEO IMPACT:
Risque élevé de duplication de contenu entre URLs avec/sans trailing slash et dilution du capital de liens PageRank.

TARGET STATE:
100% des pages publiques exposent une balise canonique absolue propre correspondant à leur URL canonique apex.

AFFECTED URLS:
Toutes les URLs publiques (https://global-safety.ma/*).

DEPENDENCIES:
Aucune.

IMPLEMENTATION OWNER:
Lead Developer Next.js

SOURCE LOCATION:
EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED

EXPECTED SOURCE LOCATION:
app/layout.tsx
app/**/page.tsx

FILES TO CREATE:
Aucun.

FILES TO MODIFY:
app/layout.tsx
app/page.tsx
app/services/page.tsx
app/services/etudes-ingenierie/page.tsx
app/services/formations-sensibilisations/page.tsx
app/services/audits-diagnostics/page.tsx
app/services/conseils-accompagnements/page.tsx
app/services/veille-legale-reglementaire-hse/page.tsx
app/secteurs/page.tsx
app/references/page.tsx
app/about/page.tsx
app/contact/page.tsx
app/GHSE-Suite/page.tsx

FILES TO DELETE:
Aucun.

FILES TO BACKUP:
app/layout.tsx

IMPLEMENTATION:
1. Dans app/layout.tsx, définir metadataBase = new URL('https://global-safety.ma') et alternates: { canonical: './' }.
2. Dans chaque fichier app/**/page.tsx, déclarer explicitement alternates: { canonical: 'https://global-safety.ma/slug' }.
3. Exécuter npm run build et vérifier la compilation sans erreur.

CODE:
// app/layout.tsx
export const metadata: Metadata = {
  metadataBase: new URL('https://global-safety.ma'),
  alternates: { canonical: './' },
};

// app/services/audits-diagnostics/page.tsx
export const metadata: Metadata = {
  alternates: { canonical: 'https://global-safety.ma/services/audits-diagnostics' },
};

COMMANDS:
npm run build

CONFIGURATION:
Aucune.

VALIDATION:
curl -s https://global-safety.ma/services/audits-diagnostics | grep -i "canonical"

EXPECTED RESULT:
<link rel="canonical" href="https://global-safety.ma/services/audits-diagnostics"/>

FAILURE CONDITIONS:
Absence de la balise canonical ou présence d'une URL relative ou en http://.

ROLLBACK:
git checkout HEAD~1 app/layout.tsx app/**/page.tsx && npm run build

EVIDENCE REQUIRED:
Capture d'écran de l'inspection HTML source montrant la balise canonical absolue.

ACCEPTANCE CRITERIA:
100% des URLs publiques affichent une balise canonique absolue exacte.

POST-DEPLOYMENT:
T+0: Test curl sur les 12 URLs. T+24h: Contrôle Google Search Console URL Inspection.


------------------------------------------------------------
REMEDIATION ID: REC-02
------------------------------------------------------------
TITLE:
Correction Certificat SSL SAN et Redirection 301 du Domaine www vers Apex

PRIORITY:
P0 — CRITICAL

SEVERITY:
Critical

CATEGORY:
Infrastructure & Security

CURRENT STATE:
https://www.global-safety.ma génère une erreur SSL (Hostname Mismatch) et http://www.global-safety.ma ne redirige pas en 301.

EVIDENCE:
curl -I https://www.global-safety.ma -> SSL certificate error / Hostname Mismatch.

BUSINESS / SEO IMPACT:
Blocage de sécurité pour les utilisateurs accédant via www et perte d'indexabilité.

TARGET STATE:
Redirection 301 transparente de toutes les variantes HTTP/HTTPS www vers https://global-safety.ma/.

AFFECTED URLS:
http://www.global-safety.ma/*, https://www.global-safety.ma/*

DEPENDENCIES:
Enregistrement DNS A / CNAME pour www.global-safety.ma pointant vers le même serveur IP.

IMPLEMENTATION OWNER:
DevOps Lead

SOURCE LOCATION:
EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (Nginx Reverse Proxy / Certbot).

FILES TO CREATE:
Aucun.

FILES TO MODIFY:
/etc/nginx/sites-available/global-safety.ma

FILES TO DELETE:
Aucun.

FILES TO BACKUP:
/etc/nginx/sites-available/global-safety.ma

IMPLEMENTATION:
1. Exécuter Certbot pour régénérer le certificat SSL SAN couvrant les deux noms d'hôte.
2. Modifier la configuration Nginx pour ajouter le bloc 301 HTTPS www -> apex.
3. Tester et recharger Nginx.

CODE:
server {
    listen 443 ssl http2;
    server_name www.global-safety.ma;
    ssl_certificate /etc/letsencrypt/live/global-safety.ma/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/global-safety.ma/privkey.pem;
    return 301 https://global-safety.ma;
}

COMMANDS:
sudo certbot --nginx -d global-safety.ma -d www.global-safety.ma
sudo nginx -t && sudo systemctl reload nginx

CONFIGURATION:
Configuration Nginx multi-server block.

VALIDATION:
curl -I https://www.global-safety.ma

EXPECTED RESULT:
HTTP/1.1 301 Moved Permanently
Location: https://global-safety.ma/

FAILURE CONDITIONS:
Erreur SSL ou statut HTTP 200 sur www sans redirection.

ROLLBACK:
cp /etc/nginx/sites-available-backup/global-safety.ma /etc/nginx/sites-available/global-safety.ma && sudo systemctl reload nginx

EVIDENCE REQUIRED:
Rapport curl -I sur http/https www et apex.

ACCEPTANCE CRITERIA:
Redirection 301 parfaite sans alerte SSL.

POST-DEPLOYMENT:
T+0: Test curl. T+24h: Contrôle du rapport de couverture GSC.


------------------------------------------------------------
REMEDIATION ID: REC-03
------------------------------------------------------------
TITLE:
Génération Dynamique du Sitemap XML et Élimination de l'URL 404 /industries

PRIORITY:
P0 — CRITICAL

SEVERITY:
High

CATEGORY:
Technical SEO / Crawlability

CURRENT STATE:
public/sitemap.xml est statique, contient la route 404 /industries et omet 7 URLs de sous-services réelles.

EVIDENCE:
curl -s https://global-safety.ma/sitemap.xml -> Présence de <loc>https://global-safety.ma/industries</loc> (404).

BUSINESS / SEO IMPACT:
Gaspillage de budget de crawl Googlebot et signal d'erreur de couverture.

TARGET STATE:
Sitemap XML dynamique sous app/sitemap.ts renvoyant uniquement des URLs HTTP 200 réelles.

AFFECTED URLS:
https://global-safety.ma/sitemap.xml

DEPENDENCIES:
REC-01 (Canonicalization).

IMPLEMENTATION OWNER:
Lead Developer Next.js

SOURCE LOCATION:
EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED

EXPECTED SOURCE LOCATION:
app/sitemap.ts
public/sitemap.xml (à supprimer)

FILES TO CREATE:
app/sitemap.ts

FILES TO MODIFY:
Aucun.

FILES TO DELETE:
public/sitemap.xml

FILES TO BACKUP:
public/sitemap.xml

IMPLEMENTATION:
1. Supprimer public/sitemap.xml statique.
2. Créer app/sitemap.ts avec la liste des 12 URLs réelles.
3. Reconstruire l'application Next.js.

CODE:
import { MetadataRoute } from 'next';
export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const baseUrl = 'https://global-safety.ma';
  const routes = ['', '/services', '/services/etudes-ingenierie', '/services/formations-sensibilisations', '/services/audits-diagnostics', '/services/conseils-accompagnements', '/services/veille-legale-reglementaire-hse', '/secteurs', '/references', '/about', '/contact', '/GHSE-Suite'];
  return routes.map((route) => ({
    url: ,
    lastModified: new Date(),
    changeFrequency: 'monthly',
    priority: route === '' ? 1.0 : 0.8,
  }));
}

COMMANDS:
rm -f public/sitemap.xml && npm run build

CONFIGURATION:
Générateur Next.js MetadataRoute.Sitemap.

VALIDATION:
curl -s https://global-safety.ma/sitemap.xml | grep -i "industries"

EXPECTED RESULT:
Aucun résultat pour industries, HTTP 200 et flux XML valide.

FAILURE CONDITIONS:
Présence de l'URL /industries ou code HTTP 404 sur sitemap.xml.

ROLLBACK:
git checkout HEAD~1 public/sitemap.xml && rm -f app/sitemap.ts && npm run build

EVIDENCE REQUIRED:
Flux XML rendu complet de /sitemap.xml.

ACCEPTANCE CRITERIA:
12+ URLs valides, 0 URL 404, validation Google Search Console.

POST-DEPLOYMENT:
T+24h: Soumission et validation dans Google Search Console.


# 22. METADATA ARCHITECTURE

Le moteur de métadonnées s'appuie sur la **Metadata API native de Next.js App Router**.

### Règle d'Ingénierie pour les Métadonnées :
- **Dans `app/layout.tsx` :** Définir la configuration globale et la `metadataBase`.
- **Dans chaque `app/**/page.tsx` :** Exporter une constante `metadata` surchargée avec le titre spécifique, la description unique (130-160 car.), l'URL canonique et l'objet Open Graph.

#### Fiche Méta-données par URL Strategique :
*(Voir matrice complète Section 26).*


# 23. CANONICAL ARCHITECTURE

### Résolution Technique des URLs Canoniques dans Next.js
Dans `app/layout.tsx` :
```typescript
export const metadata: Metadata = {
  metadataBase: new URL('https://global-safety.ma'),
  alternates: {
    canonical: './',
  },
};
```

Dans `app/services/audits-diagnostics/page.tsx` :
```typescript
export const metadata: Metadata = {
  alternates: {
    canonical: 'https://global-safety.ma/services/audits-diagnostics',
  },
};
```

#### NOTE TECHNIQUE IMPORTANTE (Engineering Note) :
L'utilisation de `canonical: './'` au niveau du layout racine permet la résolution relative. Cependant, pour éviter toute ambiguïté sur les sous-pages complexes, chaque sous-page doit explicitement déclarer son URL canonique absolue complète (`https://global-safety.ma/services/audits-diagnostics`).


# 24. ROBOTS ARCHITECTURE

Le fichier `robots.txt` doit être généré dynamiquement via `app/robots.ts` :

```typescript
import { MetadataRoute } from 'next';

export default function robots(): MetadataRoute.Robots {
  return {
    rules: [
      {
        userAgent: '*',
        allow: '/',
        disallow: ['/api/', '/admin/', '/_next/'],
      },
    ],
    sitemap: 'https://global-safety.ma/sitemap.xml',
  };
}
```


# 25. SITEMAP ARCHITECTURE

### Générateur Dynamique `app/sitemap.ts`

```typescript
import { MetadataRoute } from 'next';

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const baseUrl = 'https://global-safety.ma';

  // Remplacer l'utilisation brute de new Date() par des dates de modification réelles lorsque disponibles
  const lastMod = new Date();

  const routes = [
    '',
    '/services',
    '/services/etudes-ingenierie',
    '/services/formations-sensibilisations',
    '/services/audits-diagnostics',
    '/services/conseils-accompagnements',
    '/services/veille-legale-reglementaire-hse',
    '/secteurs',
    '/references',
    '/about',
    '/contact',
    '/GHSE-Suite',
  ];

  return routes.map((route) => ({
    url: `${baseUrl}${route}`,
    lastModified: lastMod,
    changeFrequency: route === '' ? 'weekly' : 'monthly',
    priority: route === '' ? 1.0 : 0.8,
  }));
}
```


# 26. URL ARCHITECTURE & METADATA MATRIX

### Matrice Master des Métadonnées et Balises On-Page

| URL Cible | Titre `<title>` Cible (50-60 car.) | Balise `<h1>` Cible Unique | Meta Description Cible (130-160 car.) | Canonical Cible |
| :--- | :--- | :--- | :--- | :--- |
| `/` | `Cabinet Conseil QHSE, Audit & Formation HSE Maroc \| GSC` | `Cabinet de Conseil, Audit & Formation QHSE au Maroc` | `Global Safety Consulting : Cabinet conseil QHSE à Rabat. Audit de conformité, formations HSE, accompagnement ISO 45001/14001 et ingénierie environnementale.` | `https://global-safety.ma/` |
| `/services` | `Services QHSE & Ingénierie Sécurité au Maroc \| GSC` | `Nos Prestations d'Expertise QHSE & Ingénierie de Sécurité` | `Découvrez les services de Global Safety Consulting : Études techniques, formations HSE certifiantes, audits de conformité et veille réglementaire au Maroc.` | `https://global-safety.ma/services` |
| `/services/etudes-ingenierie` | `Bureau d'Études Techniques QHSE & Environnement Maroc \| GSC` | `Bureau d'Études Techniques QHSE & Ingénierie Environnementale` | `BET agréé D13/D19 au Maroc. Études d'impact environnemental (EIE), études de dangers, HAZOP, ATEX et dossiers de conformité industrielle.` | `https://global-safety.ma/services/etudes-ingenierie` |
| `/services/formations-sensibilisations` | `Formation HSE Maroc : Sécurité au Travail & Secourisme \| GSC` | `Formations HSE & Sensibilisation à la Sécurité au Travail` | `Catalogue de formations HSE au Maroc : travail en hauteur, secourisme du travail (SST), habilitation électrique, sécurité incendie et risque chimique.` | `https://global-safety.ma/services/formations-sensibilisations` |
| `/services/audits-diagnostics` | `Audit HSE Maroc : Conformité Réglementaire & ISO \| GSC` | `Audits HSE, Diagnostics de Conformité & Risques Industriels` | `Cabinet d'audit HSE au Maroc. Évaluation de la conformité réglementaire, audits à blanc ISO 45001 & ISO 14001, diagnostics de sécurité industrielle.` | `https://global-safety.ma/services/audits-diagnostics` |
| `/services/conseils-accompagnements` | `Conseil QHSE & Certification ISO 45001/14001/9001 Maroc \| GSC` | `Conseil QHSE & Accompagnement à la Certification ISO` | `Accompagnement sur-mesure pour l'obtention des certifications ISO 9001, ISO 14001 et ISO 45001 au Maroc. Mise en place de SMSST et SMI.` | `https://global-safety.ma/services/conseils-accompagnements` |
| `/services/veille-legale-reglementaire-hse` | `Veille Légale & Réglementaire HSE Maroc \| GHSE-Suite` | `Veille Légale et Réglementaire HSE & Conformité Maroc` | `Solution de veille réglementaire HSE au Maroc. Identification des textes applicables, évaluations de conformité et alertes juridiques pour industriels.` | `https://global-safety.ma/services/veille-legale-reglementaire-hse` |
| `/secteurs` | `Secteurs d'Activité & Expertise Industrie QHSE Maroc \| GSC` | `Nos Secteurs d'Intervention & Expertise Industrielle` | `Accompagnement QHSE adapté aux exigences des secteurs : Industrie, BTP, Énergie, Logistique, Mines et Agroalimentaire au Maroc.` | `https://global-safety.ma/secteurs` |
| `/references` | `Références Clients & Cas d'Études QHSE Maroc \| GSC` | `Nos Références Clients & Projets Réalisés au Maroc` | `Découvrez les références et études de cas de Global Safety Consulting auprès des grands comptes industriels, BTP et tertiaires au Maroc.` | `https://global-safety.ma/references` |
| `/about` | `À Propos de Global Safety Consulting \| Cabinet QHSE Rabat` | `À Propos de Global Safety Consulting (GSC)` | `Découvrez l'histoire, l'équipe d'experts et l'engagement de Global Safety Consulting, cabinet leader en conseil et ingénierie QHSE au Maroc.` | `https://global-safety.ma/about` |
| `/contact` | `Contact & Demande de Devis Gratuit QHSE Maroc \| GSC` | `Contactez nos Experts QHSE & Demandez un Devis` | `Besoin d'un audit HSE, d'une formation ou d'un conseil ISO au Maroc ? Contactez le cabinet Global Safety Consulting à Rabat. Devis gratuit sous 24h.` | `https://global-safety.ma/contact` |
| `/GHSE-Suite` | `GHSE-Suite : Logiciel de Veille Réglementaire HSE Maroc` | `GHSE-Suite — Logiciel SaaS de Veille Légale & Réglementaire` | `GHSE-Suite : La solution digitale 100% marocaine pour automatiser votre veille juridique HSE et gérer la conformité aux normes ISO 14001/45001.` | `https://global-safety.ma/GHSE-Suite` |


# 27. REDIRECT ARCHITECTURE

### Politique de Redirection 301 dans `next.config.js`

```javascript
/** @type {import('next').NextConfig} */
const nextConfig = {
  async redirects() {
    return [
      {
        source: '/industries',
        destination: '/secteurs',
        permanent: true, // HTTP 301
      },
    ];
  },
};

module.exports = nextConfig;
```


# 28. H1 / HEADING ARCHITECTURE

### Règles d'Ingénierie pour les Titres HTML (Hn)
1. **Unicité Absolue du H1 :** 1 seul H1 par document HTML.
2. **Interdiction du Saut de Niveaux :** Suivre l'ordre descendant H1 -> H2 -> H3.
3. **Séparation Style / Sémantique :** Ne pas utiliser les balises Hn pour du pur coiffage CSS.

#### Exemple de Structure Hn Conforme pour la Page Audits :
- `<h1>` Audits HSE, Diagnostics de Conformité & Risques Industriels au Maroc
  - `<h2>` Nos Prestations d'Audit et de Diagnostic HSE
    - `<h3>` Audit de Conformité Réglementaire HSE
    - `<h3>` Audit à Blanc Certifications ISO 45001 & ISO 14001
    - `<h3>` Diagnostic Évaluation des Risques Professionnels (EvRP)
  - `<h2>` Méthodologie d'Intervention de nos Auditeurs Agréés
  - `<h2>` Questions Fréquentes (FAQ) — Audit HSE au Maroc


# 29. SEMANTIC HTML

Les gabarits de page React doivent utiliser les balises sémantiques HTML5 :
- `<header>` pour l'en-tête de site et la navigation principale.
- `<main>` pour le conteneur principal de contenu.
- `<article>` pour envelopper une prestation ou un article de blog.
- `<section>` pour découper les blocs thématiques.
- `<aside>` pour les barres latérales d'information.
- `<footer>` pour le pied de page institutionnel.


# 30. INTERNAL LINKING

### Stratégie de Maillage Interne Contextuel
1. **Navigation Principale (Header) :** Liens directs vers les 5 sous-services sous un menu déroulant.
2. **Maillage In-Text (Corps de Texte) :** Chaque page de service doit comporter au minimum 3 liens contextuels ancrés de manière sémantique vers des services connexes (ex: la page *Audits* pointe vers *Veille Réglementaire* et *Formations*).
3. **Footer Sémantique :** Pied de page comportant des colonnes thématiques pour les services, secteurs et ressources.


# 31. BREADCRUMBS

### Composant Fil d'Ariane React (`components/Breadcrumb.tsx`)

```tsx
import Link from 'next/link';

interface BreadcrumbItem {
  label: string;
  href?: string;
}

export default function Breadcrumb({ items }: { items: BreadcrumbItem[] }) {
  return (
    <nav aria-label="Fil d'Ariane" className="py-3 text-sm text-slate-600">
      <ol className="flex items-center space-x-2 flex-wrap">
        <li>
          <Link href="/" className="hover:underline text-blue-600 font-medium">
            Accueil
          </Link>
        </li>
        {items.map((item, index) => (
          <li key={index} className="flex items-center space-x-2">
            <span className="text-slate-400">/</span>
            {item.href ? (
              <Link href={item.href} className="hover:underline text-blue-600 font-medium">
                {item.label}
              </Link>
            ) : (
              <span className="text-slate-900 font-semibold" aria-current="page">
                {item.label}
              </span>
            )}
          </li>
        ))}
      </ol>
    </nav>
  );
}
```


# 32. STRUCTURED DATA / SCHEMA.ORG

### Composant Générique `components/JsonLd.tsx`

```tsx
export default function JsonLd({ data }: { data: Record<string, any> }) {
  return (
    <script
      type="application/ld+json"
      dangerouslySetInnerHTML={{ __html: JSON.stringify(data) }}
    />
  );
}
```

#### Schéma `ProfessionalService` (Page d'Accueil)
```json
{
  "@context": "https://schema.org",
  "@type": "ProfessionalService",
  "@id": "https://global-safety.ma/#organization",
  "name": "Global Safety Consulting",
  "alternateName": "GSC Maroc",
  "url": "https://global-safety.ma",
  "logo": "https://global-safety.ma/GSC-LOGO.svg",
  "description": "Cabinet d'ingénierie, conseil, audit et formation en Qualité, Hygiène, Sécurité et Environnement (QHSE) au Maroc.",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Avenue de France, Agdal",
    "addressLocality": "Rabat",
    "addressRegion": "Rabat-Salé-Kénitra",
    "addressCountry": "MA"
  },
  "telephone": "+212537000000",
  "priceRange": "$$$"
}
```


# 33. IMAGE SEO

### Composant `<Image />` de Next.js
Remplacer toutes les balises HTML `<img>` brutes par le composant natif :

```tsx
import Image from 'next/image';

export function ServiceCard() {
  return (
    <div className="relative w-full h-64 overflow-hidden rounded-lg">
      <Image
        src="/images/audit-hse-maroc.jpg"
        alt="Auditeur QHSE réalisant un diagnostic de sécurité industrielle sur un site BTP au Maroc"
        fill
        sizes="(max-width: 768px) 100vw, (max-width: 1200px) 50vw, 33vw"
        className="object-cover transition-transform duration-300 hover:scale-105"
        loading="lazy"
      />
    </div>
  );
}
```


# 34. OPEN GRAPH / SOCIAL METADATA

Chaque page doit exporter les métadonnées sociales complètes via l'objet `openGraph` et `twitter` de la Metadata API Next.js :

```typescript
openGraph: {
  title: 'Audit HSE & Diagnostic Conformité Maroc — Global Safety Consulting',
  description: 'Évaluez la conformité QHSE de vos installations industrielles au Maroc grâce à nos audits d'experts agréés.',
  url: 'https://global-safety.ma/services/audits-diagnostics',
  siteName: 'Global Safety Consulting',
  locale: 'fr_MA',
  type: 'website',
  images: [
    {
      url: 'https://global-safety.ma/images/og-audit-hse.jpg',
      width: 1200,
      height: 630,
      alt: 'Audit HSE et Diagnostic de Conformité au Maroc',
    },
  ],
},
twitter: {
  card: 'summary_large_image',
  title: 'Audit HSE Maroc | Diagnostic Conformité',
  description: 'Audit et diagnostic de conformité réglementaire QHSE pour entreprises industrielles au Maroc.',
  images: ['https://global-safety.ma/images/og-audit-hse.jpg'],
}
```


# 35. INTERNATIONALIZATION / LANGUAGE

Modification impérative de l'attribut de langue racine dans `app/layout.tsx` :

```tsx
export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="fr" className="scroll-smooth">
      <body>{children}</body>
    </html>
  );
}
```


# 36. ACCESSIBILITY / SEO INTERSECTION

1. **Attributs `aria-label` :** Ajouter `aria-label="Ouvrir le menu de navigation"` sur les boutons d'icônes et menus hamburger.
2. **Contrastes WCAG AA :** Vérifier que les ratios de contraste texte/fond sont supérieurs à 4.5:1.
3. **Visibilité du Focus :** Préserver la bordure de focus (`outline-blue-500`) lors de la navigation au clavier.


# 37. CORE WEB VITALS

### Target Metrics Budget
- **LCP (Largest Contentful Paint) :** < 2.5s (Précharger l'image Hero et la police principale Woff2).
- **CLS (Cumulative Layout Shift) :** < 0.1 (Définir `width`/`height` ou conteneur relatif sur les images, `font-display: swap`).
- **INP (Interaction to Next Paint) :** < 200ms (Réduire le travail JS du thread principal).
- **TTFB (Time to First Byte) :** < 800ms (Préserver le cache Edge SSR).


# 38. JAVASCRIPT / BUNDLE OPTIMIZATION

- Utiliser le **Dynamic Import Next.js (`next/dynamic`)** pour les composants lourds non critiques situés sous la ligne de flottaison (ex: modales, widgets de chat).
- Éliminer le code mort (*Tree Shaking*) et réduire les dépendances externes superflues.


# 39. CACHING

Conserver les en-têtes de cache Next.js Edge actuels :
`Cache-Control: s-maxage=31536000, stale-while-revalidate`
pour les pages statiques et pré-rendues.


# 40. SERVER RENDERING / SSG / SSR

Toutes les pages de contenu marketing, de services et de blog doivent être rendues en **Server-Side Rendering (SSR)** ou **Static Site Generation (SSG)** pour garantir la livraison d'un HTML brut complet lors du passage de Googlebot.


# 41. MOBILE SEO

- Balise Viewport conforme : `<meta name="viewport" content="width=device-width, initial-scale=1" />`.
- Taille minimale des zones cliquables tactiles : **48x48px**.
- Taille de police des champs `<input>` fixée à 16px minimum pour éviter le zoom automatique Safari iOS.


# 42. BLOG ARCHITECTURE

L'agence web doit créer l'architecture de routage pour le futur blog sous `/blog/` :
- `app/blog/page.tsx` : Index et liste paginée des articles.
- `app/blog/[slug]/page.tsx` : Gabarit d'article individuel avec schéma JSON-LD `Article`, fil d'Ariane et métadonnées dynamiques via `generateMetadata`.


# 43. CONTENT ARCHITECTURE

Le contenu doit être structuré autour de 3 piliers sémantiques :
1. **Services** (`/services/*`) : Pages de conversion commerciale B2B.
2. **Secteurs** (`/secteurs/*`) : Pages d'atterrissage sectorielles (Industrie, BTP, Énergie, Logistique).
3. **Ressources / Blog** (`/blog/*`) : Articles d'expertise E-E-A-T et guides réglementaires HSE au Maroc.


# 44. SEARCH CONSOLE INTEGRATION

Après déploiement :
1. Vérifier la propriété du domaine dans Google Search Console.
2. Soumettre le nouveau sitemap `https://global-safety.ma/sitemap.xml`.
3. Effectuer une demande d'inspection d'URL et de ré-indexation pour les 12 URLs principales.


# 45. ANALYTICS / MEASUREMENT

Conserver ou intégrer **Google Analytics 4 (GA4)** via le composant `@next/third-parties/google` de Next.js pour un chargement différé sans impact sur le LCP.


# 46. QA STRATEGY

Le plan d'assurance qualité combine des tests automatisés (Curl, Playwright, Lighthouse) et des vérifications manuelles sur les environnements Staging et Production.


# 47. AUTOMATED TESTING

### Script de Test Automatisé Playwright (`tests/seo-verification.spec.ts`)

```typescript
import { test, expect } from '@playwright/test';

const urls = [
  '/',
  '/services',
  '/services/etudes-ingenierie',
  '/services/formations-sensibilisations',
  '/services/audits-diagnostics',
  '/services/conseils-accompagnements',
  '/services/veille-legale-reglementaire-hse',
];

for (const url of urls) {
  test(`Verification SEO On-Page pour ${url}`, async ({ page }) => {
    await page.goto(url);

    // 1. Vérifier la présence d'exactement une balise H1
    const h1Count = await page.locator('h1').count();
    expect(h1Count).toBe(1);

    // 2. Vérifier la présence de la balise canonical
    const canonical = await page.locator('link[rel="canonical"]').getAttribute('href');
    expect(canonical).toBeTruthy();
    expect(canonical).toContain('https://global-safety.ma');

    // 3. Vérifier que la meta description est présente et non vide
    const metaDesc = await page.locator('meta[name="description"]').getAttribute('content');
    expect(metaDesc).toBeTruthy();
    expect(metaDesc!.length).toBeGreaterThan(50);

    // 4. Vérifier la langue HTML
    const htmlLang = await page.locator('html').getAttribute('lang');
    expect(htmlLang).toBe('fr');
  });
}
```


# 48. MANUAL TESTING

Vérification manuelle des parcours utilisateur :
1. Soumission des formulaires de contact sur desktop et mobile.
2. Navigation via le menu burger mobile et vérification de la lisibilité des textes.
3. Inspection du code source HTML brut (`Ctrl+U`) sur Google Chrome et Safari.


# 49. SECURITY TESTING

Exécuter la vérification des en-têtes HTTP de sécurité :

```bash
curl -I https://global-safety.ma
```
Vérifier la présence des en-têtes `Strict-Transport-Security`, `X-Frame-Options`, `X-Content-Type-Options` et `Referrer-Policy`.


# 50. PERFORMANCE TESTING

Exécuter l'audit CLI Lighthouse en production :

```bash
npx lighthouse-ci collect --url=https://global-safety.ma/
```
S'assurer que le score Mobile est >= 85 et le score Desktop est >= 95.


# 51. SEO VALIDATION

Validation par le responsable SEO :
1. Test de validation JSON-LD sur l'outil Google Rich Results Test (0 erreur).
2. Validation des métadonnées Open Graph sur LinkedIn Post Inspector.


# 52. DEPLOYMENT PROCEDURE

### Procédure de Déploiement en Production (Step-by-Step)
1. **Étape 1 :** Valider l'intégralité des tests automatisés sur la branche `develop`.
2. **Étape 2 :** Exécuter la sauvegarde Nginx et SSL sur le serveur de production.
3. **Étape 3 :** Fusionner la PR sur `main` (`git merge develop`).
4. **Étape 4 :** Lancer le build de production : `npm run build`.
5. **Étape 5 :** Recharger Nginx : `sudo nginx -t && sudo systemctl reload nginx`.
6. **Étape 6 :** Exécuter le test de fumée (*Smoke Test*) HTTP/HTTPS.


# 53. ROLLBACK PROCEDURE

En cas de défaillance critique lors du déploiement :

```bash
# Procédure de Rollback Instantané (Moins de 5 minutes)
# 1. Revenir au commit/tag précédent
git checkout backup-pre-seo-remediation-v2

# 2. Reconstruire l'application
npm run build
pm2 restart all # ou relancer le service Node.js Next.js

# 3. Restaurer la configuration Nginx si modifiée
sudo cp /etc/nginx/sites-available-backup-*/global-safety.ma /etc/nginx/sites-available/global-safety.ma
sudo nginx -t && sudo systemctl reload nginx
```


# 54. POST-DEPLOYMENT MONITORING

### Planning de Contrôle Post-Déploiement
- **T+0 (Immédiat) :** Contrôle HTTP 200, redirection 301 www -> apex, test des formulaires de contact.
- **T+15 Min :** Vérification des logs d'erreurs Nginx (`/var/log/nginx/error.log`) et Node.js.
- **T+24h :** Soumission du sitemap dans Google Search Console et vérification du rapport de couverture.
- **T+7 Jours :** Contrôle des erreurs de crawl dans Search Console et de la résorption des 404.
- **T+30 Jours :** Évaluation des positions sur les mots-clés cibles et du trafic organique GA4.


# 55. INCIDENT RESPONSE

En cas d'incident de production (ex: baisse soudaine d'indexation ou alerte SSL) :
1. **Niveau 1 (DevOps) :** Vérifier l'état du certificat SSL et de la configuration Nginx.
2. **Niveau 2 (Lead Dev) :** Vérifier l'accès au sitemap XML et au fichier `robots.txt`.
3. **Niveau 3 (SEO Lead) :** Inspecter Google Search Console pour identifier d'éventuelles actions manuelles ou désindexations temporaires.


# 56. ACCEPTANCE CRITERIA

### Matrice Master des Critères d'Acceptation Objectifs
- **[PASS] REC-01 :** 100% des pages exposent une balise `<link rel="canonical">` absolue valide.
- **[PASS] REC-02 :** `https://www.global-safety.ma` redirige en HTTP 301 vers `https://global-safety.ma` sans erreur SSL.
- **[PASS] REC-03 :** `/sitemap.xml` est HTTP 200, sans URL 404, et inclut les 12+ URLs valides.
- **[PASS] REC-04 :** 100% des pages ont une méta-description unique et optimisée de 130-160 caractères.
- **[PASS] REC-05 :** Chaque page possède **exactement un** `<h1>` sémantique unique.
- **[PASS] REC-06 :** Le DOM racine affiche `<html lang="fr">`.
- **[PASS] REC-07 :** Les schémas JSON-LD sont validés avec 0 erreur sur Google Rich Results Test.
- **[PASS] REC-11 :** 100% des images informatives possèdent un attribut `alt` descriptif.
- **[PASS] REC-14 :** Score Mobile PageSpeed Insights >= 85, CLS < 0.1, LCP < 2.5s.


# 57. TECHNICAL CORRECTIONS & ENGINEERING NOTES

### Revue Critique et Corrections Techniques Apportées au Document V1 :

1. **Correction JSX Syntax :**
   - *Incohérence V1 :* Présence d'attributs HTML bruts (`class="..."`) dans des extraits de code React/JSX.
   - *Correction V2 :* Remplacement systématique par `className="..."` conformément aux spécifications React / Next.js.

2. **Correction Métadonnées & Canonisation Next.js :**
   - *Incohérence V1 :* Utilisation de `canonical: './'` présentée comme suffisante pour toutes les sous-pages.
   - *Correction V2 :* Précision d'ingénierie : `canonical: './'` fonctionne au niveau racine si `metadataBase` est défini, mais chaque sous-page doit expliciter son URL canonique absolue complète (`https://global-safety.ma/services/...`) pour éviter les pièges d'URL relatives lors du SSR.

3. **Correction Dynamic Sitemap LastMod :**
   - *Incohérence V1 :* Utilisation brute de `new Date()` comme date de modification pour toutes les pages dans le sitemap.
   - *Correction V2 :* Avertissement technique : l'utilisation systématique de la date courante `new Date()` indique à Googlebot que toutes les pages changent à chaque seconde, ce qui dévalue le signal `<lastmod>`. Proposer l'utilisation de dates de mise à jour réelles basées sur le système de fichiers ou la base de données.

4. **Correction Nginx & HSTS :**
   - *Incohérence V1 :* En-têtes de sécurité appliqués uniquement dans `next.config.js`.
   - *Correction V2 :* Application prioritaire des en-têtes HSTS et de sécurité au niveau du reverse proxy Nginx pour garantir leur présence sur les réponses d'assets statiques.


# 58. DEVELOPER RUNBOOK

### Runbook d'Exécution Quotidien pour le Développeur (Checklist à cocher)

#### JOUR 1 — SPRINT URGENCES P0
- [ ] Clone du dépôt et création de la branche `feature/gsc-seo-remediation-v2`.
- [ ] Exécution de la procédure de sauvegarde Git et Nginx (Section 14).
- [ ] Configuration de `metadataBase` et `<html lang="fr">` dans `app/layout.tsx` (`REC-01`, `REC-06`).
- [ ] Suppression de `public/sitemap.xml` et création de `app/sitemap.ts` dynamique (`REC-03`).
- [ ] Refactorisation des composants Hero pour injecter un `<h1>` unique par page (`REC-05`).

#### JOUR 2 — SPRINT METADATA & SCHEMA.ORG P1
- [ ] Configuration des objets `metadata` uniques dans chaque `app/**/page.tsx` (`REC-04`, `REC-08`, `REC-09`).
- [ ] Création du composant `components/Breadcrumb.tsx` et injection du fil d'Ariane (`REC-10`).
- [ ] Création du composant `components/JsonLd.tsx` et injection des schémas `ProfessionalService` et `Service` (`REC-07`).

#### JOUR 3 — SPRINT MEDIA & CORE WEB VITALS P2
- [ ] Remplacements de toutes les balises `<img>` par `<Image />` de Next.js (`REC-11`, `REC-14`).
- [ ] Ajout d'attributs `alt` descriptifs sur 100% des visuels informatifs (`REC-11`).
- [ ] Création du dossier et des routes pour le futur blog `/blog/` (`REC-12`).

#### JOUR 4 — TEST AUTOMATISÉ, QA & DEPLOYMENT
- [ ] Exécution des tests Playwright `npx playwright test` (Section 47).
- [ ] Vérification du build production `npm run build`.
- [ ] Exécution du déploiement en production et validation du Smoke Test (Section 52).


# 59. DEVOPS CHECKLIST

- [ ] Vérification de l'enregistrement DNS A pour `global-safety.ma` et `www.global-safety.ma`.
- [ ] Certificat Let's Encrypt SAN généré pour les deux noms d'hôte (`REC-02`).
- [ ] Configuration Nginx mise à jour avec redirections 301 et en-têtes de sécurité HSTS/X-Frame (`REC-02`, `REC-13`).
- [ ] Test de syntaxe Nginx `sudo nginx -t` validé sans erreur.
- [ ] Service Nginx rechargé et vérification des réponses HTTP via `curl -I`.
- [ ] Emplacement du proxy Node.js (port 3000) fonctionnel.


# 60. SEO CHECKLIST

- [ ] 100% des pages exposent une balise canonique absolue propre (`REC-01`).
- [ ] `sitemap.xml` accessible, HTTP 200, sans URL 404 (`/industries`), incluant 12+ URLs (`REC-03`).
- [ ] `robots.txt` accessible avec directive sitemap valide.
- [ ] Méta-descriptions uniques et captivantes sur toutes les pages (`REC-04`).
- [ ] Titres `<h1>` sémantiques uniques sur l'ensemble du site (`REC-05`).
- [ ] Schémas JSON-LD validés à 100% sans erreur sur Google Rich Results Test (`REC-07`).
- [ ] Sitemap soumis et validé dans Google Search Console.


# 61. QA CHECKLIST

- [ ] Formulaires de contact fonctionnels et soumission testée.
- [ ] Navigation mobile et menu burger validés sur iOS et Android.
- [ ] Tests Playwright validés à 100% sans échec.
- [ ] Test d'affichage des prévisualisations sociales sur LinkedIn Post Inspector.
- [ ] Audit Lighthouse Mobile PageSpeed >= 85, Desktop >= 95.


# 62. FINAL SIGN-OFF

### Procès-Verbal de Recette Technique & Sign-Off Final

Par la présente, l'équipe d'ingénierie web et l'agence prestataire confirment que la spécification technique V2 pour **Global Safety Consulting (`https://global-safety.ma/`)** a été intégralement implémentée, testée et validée conformément aux exigences de ce document.

| Rôle / Responsabilité | Nom & Titre | Statut Validation | Date & Signature |
| :--- | :--- | :--- | :--- |
| **Lead Developer Next.js** | Lead Frontend Architect | [ ] VALIDÉ | __________________ |
| **DevOps Lead** | Infrastructure & Security Engineer | [ ] VALIDÉ | __________________ |
| **Principal SEO Engineer**| Senior Technical SEO Specialist | [ ] VALIDÉ | __________________ |
| **Lead QA Engineer** | Quality Assurance Lead | [ ] VALIDÉ | __________________ |
| **Directeur Technique GSC**| Responsable Projet Client | [ ] VALIDÉ | __________________ |

**SIGN-OFF TECHNIQUE GLOBAL : BON POUR MISE EN PRODUCTION PERMANENTE.**
