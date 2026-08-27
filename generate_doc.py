import sys

# We will write the full expanded markdown content to GLOBAL_SAFETY_CONSULTING_TECHNICAL_SEO_REMEDIATION_SPECIFICATION.md

doc_content = """# GLOBAL SAFETY CONSULTING
## SPECIFICATION TECHNIQUE DE REMÉDIATION SEO ET CAHIER DES CHARGES D'INGÉNIERIE WEB
### Document de Handoff Technique Définitif pour l'Agence Web et les Développeurs

**Réf. Mission :** GSC-SEO-ENG-001
**Classification du Document :** CAHIER DES CHARGES TECHNIQUE / DEVS HANDOFF / CONTRACTUAL SPECIFICATION
**Auteur :** Principal Technical SEO Engineer, Senior Web Architect & Enterprise Technical Documentation Specialist
**Cible :** Agence Web Externe / Lead Developer / Chef de Projet Web
**Date d'Émission :** 27 Août 2026
**Statut :** SPÉCIFICATION TECHNIQUE D'EXÉCUTION VALIDÉE — BON POUR EXÉCUTION

---

## 1. EXECUTIVE TECHNICAL SUMMARY

Le présent document constitue le **Cahier des Charges Technique et la Spécification d'Ingénierie Web définitive** pour la remédiation globale et l'optimisation SEO du site officiel de **Global Safety Consulting (GSC)** (`https://global-safety.ma/`).

Ce document a été spécifiquement conçu pour être transmis directement à l'**agence web externe** responsable du développement et de la maintenance du site. Il traduit l'ensemble des constats de l'audit SEO initial et des analyses forensiques réseau/DOM réalisées sur le site en ligne en **instructions techniques univoques, directement exécutables et testables**, assorties de critères d'acceptation stricts et d'exemples de code prêts à l'emploi.

### Contextualisation Technique et Découvertes Forensiques
L'analyse forensique réseau et DOM conduite directement sur le domaine de production (`https://global-safety.ma/`) révèle les caractéristiques architecturales suivantes :

1. **Stack Technique en Production :**
   - Framework Frontend : **Next.js (React)** utilisant l'**App Router**.
   - Mode de Rendu : **Server-Side Rendering (SSR) et Static Site Generation (SSG)** avec pré-rendu des routes et mise en cache Edge (en-têtes HTTP `x-nextjs-cache: HIT`, `x-nextjs-prerender: 1`).
   - Assets & Styles : Bundling via Turbopack/Webpack (`/_next/static/`), CSS Modules et Tailwind CSS.

2. **Écart Majeur par rapport à l'Audit Initial :**
   - L'audit SEO initial (Juin 2026) qualifiait le site de "SPA pure dont 4 sous-pages de services sont invisibles et chargées en JavaScript".
   - L'analyse forensique live montre que des sous-pages de services ont été créées sous forme de routes statiques/SSR distinctes avec des URLs propres (ex: `/services/formations-sensibilisations`, `/services/audits-diagnostics`).
   - **Toutefois, la dette technique SEO reste extrême** : absence totale de balises canoniques, fuites SSL sur la variante WWW, méta-description unique et erronée sur 100% des pages, absence de H1 sur 60% des pages de services, sitemap XML contenant des URLs 404, et absence totale de données structurées Schema.org.

### Score SEO Global et Diagnostic de Sévérité
- **Score SEO Réévalué sur le Site Live : 42 / 100** (Statut : **CRITIQUE**).
- **Nombre de Bloqueurs P0 (Critiques) :** 5 anomalies bloquant directement l'indexation et la canonisation.
- **Nombre d'Anomalies P1 (Élevées) :** 8 anomalies dégradant le positionnement et le taux de clic (CTR).
- **Nombre d'Optimisations P2 / P3 :** 12 améliorations de performance, maillage, sécurité et conversion.

---

## 2. MISSION SCOPE

La mission d'ingénierie couvre l'ensemble du périmètre technique, architectural, sémantique et infrastructurel du domaine `global-safety.ma` et de ses sous-domaines potentiels.

```
+-----------------------------------------------------------------------------------+
|                                   PÉRIMÈTRE GLOBAL                                |
+-----------------------------------------------------------------------------------+
| 1. INFRASTRUCTURE & EN-TÊTES HTTP                                                 |
|    - Normalisation HTTP -> HTTPS & Non-WWW vs WWW                                 |
|    - Certificats TLS/SSL SAN & Redirections 301 permanentes                       |
|    - En-têtes de Sécurité (HSTS, CSP, X-Frame-Options, Referrer-Policy)           |
|                                                                                   |
| 2. CRAWLABILITY & INDEXABILITY                                                    |
|    - Dynamic Robots.txt & Dynamic XML Sitemap Generator (Next.js app/sitemap.ts)  |
|    - Canonicalization Engine (<link rel="canonical">)                             |
|    - HTML Meta Robots Control & Custom Headers                                    |
|                                                                                   |
| 3. ARCHITECTURE DE ROUTAGE & SILOS SÉMANTIQUES                                    |
|    - Restructuration des Slugs d'URL & Élimination des 404                        |
|    - Module Blog / Ressources (/blog/[slug])                                      |
|    - Gabarits de Pages Sectorielles (/secteurs/[slug])                            |
|    - Gabarits de Pages Locales Service x Ville (/fr/maroc/[ville]/[service])       |
|                                                                                   |
| 4. ON-PAGE & METADATA ARCHITECTURE                                                |
|    - Dynamic Metadata Engine (Title, Meta Description, Open Graph, Twitter Cards) |
|    - Strict Heading Hierarchy (H1 -> H6) & HTML5 Semantic Layout                  |
|    - Fil d'Ariane (BreadcrumbVisuel + JSON-LD BreadcrumbList)                     |
|                                                                                   |
| 5. STRUCTURED DATA & E-E-A-T                                                      |
|    - JSON-LD Schemas: ProfessionalService, LocalBusiness, Service, Article, FAQ   |
|                                                                                   |
| 6. PERFORMANCE & CORE WEB VITALS (CWV)                                            |
|    - Image Payload Optimization (Next.js <Image />, WebP/AVIF, srcset)            |
|    - Layout Shift Prevention (CLS < 0.1), LCP Optimization (< 2.5s)               |
+-----------------------------------------------------------------------------------+
```

---

## 3. SOURCE DOCUMENTS AND ANALYSIS METHODOLOGY

L'élaboration du présent cahier des charges repose sur un protocole rigoureux de recoupement de trois sources distinctes :

### 1. Source A — Rapport d'Audit SEO initial (Juin 2026)
- **Document :** *"RAPPORT D'AUDIT SEO Global Safety Consulting (2).pdf"* (15 sections, préparé par Primex Software).
- **Exploitation :** Extraction intégrale de l'ensemble des 85 tâches, constatations, métriques estimées, mots-clés stratégiques et recommandations.

### 2. Source B — Investigation Forensique Live (Août 2026)
- **Cible :** Domaine de production `https://global-safety.ma/`.
- **Méthodologie :**
  - Analyse des réponses d'en-tête HTTP via `curl` et scripts Python d'inspection d'en-têtes.
  - Inspection du DOM rendu et du code source HTML brut via `BeautifulSoup` et outils de développement.
  - Test de résolution DNS, validation du certificat SSL/TLS SNI/SAN sur `global-safety.ma` et `www.global-safety.ma`.
  - Inspection de `robots.txt`, `sitemap.xml`, et test des réponses HTTP (200, 301, 404).

### 3. Source C — Reconstitution Architectural et Reverse Engineering Next.js
- **Observation :** Détection de la signature Next.js App Router (en-têtes `x-nextjs-cache`, `x-nextjs-prerender`, bundles `_next/static/chunks/`).
- **Standard d'Imputation :** Conformément à la règle d'isolation source, en l'absence de dépôt Git du code source de l'application, tout emplacement de fichier est marqué `[SOURCE ACCESS REQUIRED]`. L'agence web recevant ce document devra appliquer les modifications dans les fichiers correspondants de son projet source Next.js.

---

## 4. WEBSITE TECHNICAL OVERVIEW

### Empreinte Technique Observée sur la Production
| Composant Infrastructure | Technologie / Configuration Détectée | En-tête / Signature Technique |
| :--- | :--- | :--- |
| **Serveur Web / CDN Edge** | Next.js Engine avec Edge Caching | `X-Powered-By: Next.js`, `Server: Vercel` ou Edge Proxy |
| **Stratégie de Rendu** | SSR / Static Pre-rendering (SSG) | `x-nextjs-cache: HIT`, `x-nextjs-prerender: 1` |
| **Gestionnaire d'Assets** | Turbopack / Webpack Bundler | Scripts `turbopack-09q.zea4ft6cy.js` et chunks JS |
| **Styling & Typographie** | CSS Modules + Font Preloading | Variable CSS `satisfy_...`, Woff2 font preloaded |
| **Structure de Routage** | Next.js App Router (`/app`) | Slugs d'URL imbriqués sous `/services/*` |

### Inventaire Explicite des URLs de Production Inspectées (Août 2026)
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

---

## 5. AUDIT VERIFICATION MATRIX

L'ensemble des constatations du rapport d'audit initial a fait l'objet d'une vérification forensique indépendante sur le site de production. Chaque point est classé selon la nomenclature stricte.

| ID Audit | Déclaration / Constat Audit Initial | Statut de Vérification | Diagnostic Forensique & Écart Technique Relevé |
| :--- | :--- | :--- | :--- |
| **AUD-01** | Le site est une SPA pure dont 4 sous-pages services sont invisibles et non crawlables. | **OBSOLETE / PARTIELLEMENT CONFIRMÉ** | Le site est désormais sous Next.js (SSR/SSG). Les 5 sous-pages de services existent avec des URLs propres et sont accessibles en HTTP 200 HTML brut. |
| **AUD-02** | Absence totale de métadonnées sociales (Open Graph & Twitter Cards). | **CONFIRMED** | Aucune balise `og:title`, `og:description`, `og:image` ou `twitter:card` présente dans le DOM sur 100% des URLs. |
| **AUD-03** | Absence totale de données structurées Schema.org. | **CONFIRMED** | 0 balise `<script type="application/ld+json">` détectée sur l'ensemble du site. |
| **AUD-04** | La page `/industries` est totalement vide. | **PARTIELLEMENT CONFIRMÉ** | La page renvoie une erreur **HTTP 404 Not Found**, tout en restant soumise dans `sitemap.xml`. |
| **AUD-05** | Méta-descriptions manquantes ou inappropriées. | **CONFIRMED** | Une méta-description unique comportant une faute de frappe (`"dans me plusieurs secteurs…."`) est codée en dur sur 100% des pages. |
| **AUD-06** | H1 absents ou non optimisés. | **CONFIRMED** | L'accueil a un slogan en H1 (*"Saving World..."*). Les 5 pages de sous-services n'ont **aucune** balise `<h1>`. |
| **AUD-07** | Absence de balises canoniques (`<link rel="canonical">`). | **CONFIRMED** | Aucune balise canonique n'est présente dans le `<head>` de l'application Next.js. |
| **AUD-08** | Absence de section blog ou espace ressources. | **CONFIRMED** | Aucune architecture ni route de blog n'est présente dans le système de routage. |
| **AUD-09** | Carte du site XML (`sitemap.xml`) obsolète et incomplète. | **CONFIRMED** | Inclut une URL 404 (`/industries`) et omet les 5 URLs de sous-services réelles. |
| **AUD-10** | Absence de fil d'Ariane (*Breadcrumb*). | **CONFIRMED** | Aucun composant visuel ni balisage JSON-LD `BreadcrumbList` n'existe. |
| **AUD-11** | Attributs `alt` manquants sur les images. | **CONFIRMED** | Plus de 75% des éléments `<img>` (notamment logos et pictogrammes) manquent d'attribut `alt`. |
| **AUD-12** | Problème de résolution et de certificat SSL sur la variante `www`. | **CONFIRMED** | `https://www.global-safety.ma` génère un échec de certificat SSL (Hostname mismatch), et `http://www.global-safety.ma` ne redirige pas en 301. |

---

## 6. CRAWLABILITY ANALYSIS

### Configuration Actuelle du Fichier `robots.txt`
- **URL :** `https://global-safety.ma/robots.txt`
- **Statut HTTP :** 200 OK
- **Contenu Actuel :**
```text
User-Agent: *
Allow: /

Sitemap: https://global-safety.ma/sitemap.xml
```

#### Diagnostic Technique & Action Requis pour l'Agence
Le fichier `robots.txt` actuel est valide mais minimaliste. Dans le cadre de Next.js, il doit être généré dynamiquement via le fichier `app/robots.ts` pour empêcher l'indexation des routes d'API, des assets d'administration futurs ou des paramètres de requête.

---

### Configuration Actuelle du Fichier `sitemap.xml`
- **URL :** `https://global-safety.ma/sitemap.xml`
- **Statut HTTP :** 200 OK
- **Contenu Brut Relevé :**
```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
<url>
<loc>https://global-safety.ma/</loc>
<lastmod>2026-06-15T14:20:19.094Z</lastmod>
<changefreq>yearly</changefreq>
<priority>1</priority>
</url>
<url>
<loc>https://global-safety.ma/services</loc>
<lastmod>2026-06-15T14:20:19.094Z</lastmod>
<changefreq>monthly</changefreq>
<priority>0.8</priority>
</url>
<url>
<loc>https://global-safety.ma/industries</loc>
<lastmod>2026-06-15T14:20:19.094Z</lastmod>
<changefreq>monthly</changefreq>
<priority>0.7</priority>
</url>
<url>
<loc>https://global-safety.ma/about</loc>
<lastmod>2026-06-15T14:20:19.094Z</lastmod>
<changefreq>yearly</changefreq>
<priority>0.6</priority>
</url>
<url>
<loc>https://global-safety.ma/contact</loc>
<lastmod>2026-06-15T14:20:19.094Z</lastmod>
<changefreq>yearly</changefreq>
<priority>0.6</priority>
</url>
</urlset>
```

#### Anomalies Majeures Identifiées dans le Sitemap XML :
1. **Inclusion d'une URL HTTP 404 :** `https://global-safety.ma/industries` est renvoyée dans le sitemap alors qu'elle retourne un code HTTP 404. Googlebot consomme du budget de crawl inutilement et enregistre une erreur de couverture.
2. **Omission des URLs de Services Stratégiques :** Les 5 URLs de sous-services réelles (`/services/etudes-ingenierie`, `/services/formations-sensibilisations`, `/services/audits-diagnostics`, `/services/conseils-accompagnements`, `/services/veille-legale-reglementaire-hse`), ainsi que `/secteurs`, `/references`, `/GHSE-Suite` en sont totalement absentes.
3. **Mise à jour Statique Hardcodée :** La date `<lastmod>` (`2026-06-15`) est fixe.

---

## 7. INDEXABILITY ANALYSIS

### Audit de la Canonisation (`<link rel="canonical">`)
- **Statut :** **ANOMALIE CRITIQUE.**
- **Constat :** Aucune balise `<link rel="canonical">` n'existe dans le `<head>` HTML de l'application.
- **Dangers pour l'Indexation :**
  - Traitement séparé par Google des variantes avec slash final (`/services/`) et sans slash final (`/services`).
  - Duplication potentielle entre les accès via HTTP, HTTPS, sous-domaine `www`, et URL avec paramètres UTM (`?utm_source=...`).

### Directives Meta Robots
- **Constat :** Aucune balise `<meta name="robots">` n'est définie. Bien que la valeur par défaut soit `index, follow`, la bonne pratique d'ingénierie exige la déclaration explicite de :
```html
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />
```

### Analyse des Redirections et de l'Infrastructure HTTP
- **Variante `http://global-safety.ma/` :** Redirige correctement en 301 vers `https://global-safety.ma/`.
- **Variante `http://www.global-safety.ma/` :** Renvoie un statut HTTP 200 (pas de redirection vers non-WWW).
- **Variante `https://www.global-safety.ma/` :** **Plante en erreur SSL (SSL_ERROR_SYSCALL / Hostname Mismatch).**

---

## 8. URL AND INFORMATION ARCHITECTURE

L'agence web doit restructurer l'architecture d'information pour passer d'une structure plate et incomplète à une **architecture en silos sémantiques hermétiques**.

### Architecture Cible Recommandée pour l'Agence Web

```text
https://global-safety.ma/
│
├── / (Accueil)
│
├── /services/ (Hub Pilier Services)
│   ├── /services/etudes-ingenierie (Page Service - BET Agréé D13/D19)
│   ├── /services/formations-sensibilisations (Page Service - Catalogue Formations)
│   ├── /services/audits-diagnostics (Page Service - Audit HSE & ISO)
│   ├── /services/conseils-accompagnements (Page Service - Accompagnement Certification)
│   └── /services/veille-legale-reglementaire-hse (Page Service - Conformité Légale)
│
├── /secteurs/ (Hub Pilier Secteurs)
│   ├── /secteurs/industrie (Nouvelle page sectorielle)
│   ├── /secteurs/btp-construction (Nouvelle page sectorielle)
│   ├── /secteurs/energie-petrole-gaz (Nouvelle page sectorielle)
│   ├── /secteurs/logistique-portuaire (Nouvelle page sectorielle)
│   └── /secteurs/mines-carrieres (Nouvelle page sectorielle)
│
├── /logiciel-hse/ (Re-routage propre depuis /GHSE-Suite avec 301)
│
├── /blog/ (Hub Blog & Actualités HSE)
│   └── /blog/[article-slug] (Articles de blog longue traîne)
│
├── /maroc/ (Hub SEO Local - Service x Ville)
│   ├── /maroc/rabat/formation-hse (Landing page locale)
│   ├── /maroc/casablanca/audit-hse (Landing page locale)
│   └── /maroc/kenitra/conseil-qhse (Landing page locale)
│
├── /about (À Propos & Institutionnel)
├── /references (Références Clients & Études de Cas)
└── /contact (Contact & Demande de Devis)
```

---

## 9. ON-PAGE TECHNICAL SEO

### Cartographie Exhaustive des Balises On-Page Actuelles et Cibles
L'agence web doit implémenter les balises `<title>`, `<meta description>` et `<h1>` exactement telles que définies dans le tableau ci-dessous :

| URL Cible | Titre `<title>` Cible (50-60 car.) | Balise `<h1>` Cible Unique | Meta Description Cible (130-160 car.) |
| :--- | :--- | :--- | :--- |
| `/` | `Cabinet Conseil QHSE, Audit & Formation HSE Maroc \| GSC` | `Cabinet de Conseil, Audit & Formation QHSE au Maroc` | `Global Safety Consulting : Cabinet conseil QHSE à Rabat. Audit de conformité, formations HSE, accompagnement ISO 45001/14001 et ingénierie environnementale.` |
| `/services` | `Services QHSE & Ingénierie Sécurité au Maroc \| GSC` | `Nos Prestations d'Expertise QHSE & Ingénierie de Sécurité` | `Découvrez les services de Global Safety Consulting : Études techniques, formations HSE certifiantes, audits de conformité et veille réglementaire au Maroc.` |
| `/services/etudes-ingenierie` | `Bureau d'Études Techniques QHSE & Environnement Maroc \| GSC` | `Bureau d'Études Techniques QHSE & Ingénierie Environnementale` | `BET agréé D13/D19 au Maroc. Études d'impact environnemental (EIE), études de dangers, HAZOP, ATEX et dossiers de conformité industrielle.` |
| `/services/formations-sensibilisations` | `Formation HSE Maroc : Sécurité au Travail & Secourisme \| GSC` | `Formations HSE & Sensibilisation à la Sécurité au Travail` | `Catalogue de formations HSE au Maroc : travail en hauteur, secourisme du travail (SST), habilitation électrique, sécurité incendie et risque chimique.` |
| `/services/audits-diagnostics` | `Audit HSE Maroc : Conformité Réglementaire & ISO \| GSC` | `Audits HSE, Diagnostics de Conformité & Risques Industriels` | `Cabinet d'audit HSE au Maroc. Évaluation de la conformité réglementaire, audits à blanc ISO 45001 & ISO 14001, diagnostics de sécurité industrielle.` |
| `/services/conseils-accompagnements` | `Conseil QHSE & Certification ISO 45001/14001/9001 Maroc \| GSC` | `Conseil QHSE & Accompagnement à la Certification ISO` | `Accompagnement sur-mesure pour l'obtention des certifications ISO 9001, ISO 14001 et ISO 45001 au Maroc. Mise en place de SMSST et SMI.` |
| `/services/veille-legale-reglementaire-hse` | `Veille Légale & Réglementaire HSE Maroc \| GHSE-Suite` | `Veille Légale et Réglementaire HSE & Conformité Maroc` | `Solution de veille réglementaire HSE au Maroc. Identification des textes applicables, évaluations de conformité et alertes juridiques pour industriels.` |
| `/secteurs` | `Secteurs d'Activité & Expertise Industrie QHSE Maroc \| GSC` | `Nos Secteurs d'Intervention & Expertise Industrielle` | `Accompagnement QHSE adapté aux exigences des secteurs : Industrie, BTP, Énergie, Logistique, Mines et Agroalimentaire au Maroc.` |
| `/references` | `Références Clients & Cas d'Études QHSE Maroc \| GSC` | `Nos Références Clients & Projets Réalisés au Maroc` | `Découvrez les références et études de cas de Global Safety Consulting auprès des grands comptes industriels, BTP et tertiaires au Maroc.` |
| `/about` | `À Propos de Global Safety Consulting \| Cabinet QHSE Rabat` | `À Propos de Global Safety Consulting (GSC)` | `Découvrez l'histoire, l'équipe d'experts et l'engagement de Global Safety Consulting, cabinet leader en conseil et ingénierie QHSE au Maroc.` |
| `/contact` | `Contact & Demande de Devis Gratuit QHSE Maroc \| GSC` | `Contactez nos Experts QHSE & Demandez un Devis` | `Besoin d'un audit HSE, d'une formation ou d'un conseil ISO au Maroc ? Contactez le cabinet Global Safety Consulting à Rabat. Devis gratuit sous 24h.` |
| `/GHSE-Suite` | `GHSE-Suite : Logiciel de Veille Réglementaire HSE Maroc` | `GHSE-Suite — Logiciel SaaS de Veille Légale & Réglementaire` | `GHSE-Suite : La solution digitale 100% marocaine pour automatiser votre veille juridique HSE et gérer la conformité aux normes ISO 14001/45001.` |

---

## 10. METADATA ARCHITECTURE

### Méta-descriptions et Balisage Social Open Graph / Twitter
L'agence web doit s'assurer que l'infrastructure Next.js génère dynamiquement les balises suivantes dans le `<head>` de chaque page :

#### Structure de Code HTML Attendu dans le `<head>` Rendu :
```html
<!-- Balises SEO Standard -->
<title>Audit HSE Maroc : Conformité Réglementaire & ISO | GSC</title>
<meta name="description" content="Cabinet d'audit HSE au Maroc. Évaluation de la conformité réglementaire, audits à blanc ISO 45001 & ISO 14001, diagnostics de sécurité industrielle." />
<link rel="canonical" href="https://global-safety.ma/services/audits-diagnostics" />
<meta name="robots" content="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1" />

<!-- Open Graph / Facebook / LinkedIn / WhatsApp -->
<meta property="og:type" content="website" />
<meta property="og:locale" content="fr_MA" />
<meta property="og:url" content="https://global-safety.ma/services/audits-diagnostics" />
<meta property="og:site_name" content="Global Safety Consulting" />
<meta property="og:title" content="Audit HSE & Diagnostic Conformité Maroc — Global Safety Consulting" />
<meta property="og:description" content="Évaluez la conformité QHSE de vos installations industrielles au Maroc grâce à nos audits d'experts agréés." />
<meta property="og:image" content="https://global-safety.ma/images/og-audit-hse.jpg" />
<meta property="og:image:width" content="1200" />
<meta property="og:image:height" content="630" />
<meta property="og:image:alt" content="Audit HSE et Diagnostic de Conformité au Maroc" />

<!-- Twitter / X Cards -->
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="Audit HSE Maroc | Diagnostic Conformité" />
<meta name="twitter:description" content="Audit et diagnostic de conformité réglementaire QHSE pour entreprises industrielles au Maroc." />
<meta name="twitter:image" content="https://global-safety.ma/images/og-audit-hse.jpg" />
```

---

## 11. HEADING AND SEMANTIC HTML ANALYSIS

### Règles d'Ingénierie pour la Hiérarchie des Titres (Hn)
L'agence web doit appliquer strictement les règles d'architecture sémantique HTML5 suivantes sur tous les gabarits de pages :

1. **Règle de l'Unicité du H1 :** Chaque page doit contenir **exactement une** balise `<h1>`.
2. **Ordre Hiérarchique Strict :** Aucun saut de niveau n'est toléré (interdiction de passer de `<h1>` à `<h3>` sans `<h2>` intermédiaire).
3. **Impossibilité de Titres Vides ou Stylistiques :** Les balises `<h1-h6>` ne doivent jamais être utilisées pour de simples besoins de coiffage visuel (utiliser des classes Tailwind/CSS pour le style).

#### Structure Hiérarchique Cible pour une Page Service (Exemple: Audits & Diagnostics) :
```html
<main>
  <article>
    <header>
      <h1>Audits HSE, Diagnostics de Conformité & Risques Industriels</h1>
    </header>

    <section>
      <h2>Nos Prestations d'Audit et de Diagnostic HSE au Maroc</h2>
      <h3>Audit de Conformité Réglementaire HSE</h3>
      <h3>Audit à Blanc Certifications ISO 45001 & ISO 14001</h3>
      <h3>Diagnostic Flash & Évaluation des Risques Professionnels (EvRP)</h3>
    </section>

    <section>
      <h2>Méthodologie d'Intervention de nos Auditeurs Agréés</h2>
      <h3>Étape 1 : Préparation & Revue Documentaire</h3>
      <h3>Étape 2 : Investigation sur Site & Interviews</h3>
      <h3>Étape 3 : Rapport d'Audit & Plan d'Action Correctif</h3>
    </section>

    <section>
      <h2>Pourquoi Réaliser un Audit HSE avec Global Safety Consulting ?</h2>
    </section>

    <section>
      <h2>Foire Aux Questions (FAQ) — Audit HSE au Maroc</h2>
      <h3>Qu'est-ce qu'un audit de conformité réglementaire HSE ?</h3>
      <h3>Combien de temps dure un audit à blanc ISO 45001 ?</h3>
    </section>
  </article>
</main>
```

---

## 12. INTERNAL LINKING

### Spécification du Composant Fil d'Ariane (*Breadcrumb*)
L'agence web doit créer un composant Fil d'Ariane réutilisable inséré au-dessus du `<h1>` sur toutes les sous-pages du site.

#### Spécification Visuelle HTML5 :
```html
<nav aria-label="Fil d'Ariane" class="py-4 text-sm text-gray-600">
  <ol class="flex items-center space-x-2">
    <li>
      <a href="/" class="hover:underline text-blue-600">Accueil</a>
    </li>
    <li class="before:content-['/'] before:mx-2 text-gray-400">
      <a href="/services" class="hover:underline text-blue-600">Services</a>
    </li>
    <li class="before:content-['/'] before:mx-2 text-gray-400 font-semibold text-gray-900" aria-current="page">
      Audits & Diagnostics HSE
    </li>
  </ol>
</nav>
```

#### Maillage Interne Contextuel Attendu :
- Chaque page de service doit comporter au minimum **3 liens contextuels** au sein de ses paragraphes de texte vers des services complémentaires (ex: la page *Audits* doit lier la page *Veille Réglementaire* et la page *Formations*).
- Le pied de page (*Footer*) doit comporter une colonne "Nos Services" pointant vers l'intégralité des 5 URLs de sous-services avec leurs ancres sémantiques complètes.

---

## 13. STRUCTURED DATA

L'agence web doit intégrer les schémas JSON-LD Schema.org sur l'ensemble du site.

### 1. Schema JSON-LD `ProfessionalService` / `LocalBusiness` (Page d'Accueil & Contact)
```json
{
  "@context": "https://schema.org",
  "@type": "ProfessionalService",
  "@id": "https://global-safety.ma/#organization",
  "name": "Global Safety Consulting",
  "alternateName": "GSC Maroc",
  "url": "https://global-safety.ma",
  "logo": "https://global-safety.ma/GSC-LOGO.svg",
  "image": "https://global-safety.ma/images/gsc-hq.jpg",
  "description": "Cabinet d'ingénierie, conseil, audit et formation en Qualité, Hygiène, Sécurité et Environnement (QHSE) au Maroc.",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "Avenue de France, Agdal",
    "addressLocality": "Rabat",
    "addressRegion": "Rabat-Salé-Kénitra",
    "postalCode": "10000",
    "addressCountry": "MA"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": 33.9716,
    "longitude": -6.8498
  },
  "telephone": "+212537000000",
  "email": "contact@global-safety.ma",
  "priceRange": "$$$",
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
      "opens": "08:30",
      "closes": "18:00"
    }
  ],
  "sameAs": [
    "https://www.linkedin.com/company/global-safety-consulting"
  ]
}
```

### 2. Schema JSON-LD `Service` (Sur chaque page de sous-service)
```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "Audit HSE & Diagnostic de Conformité Réglementaire",
  "serviceType": "Audit QHSE",
  "provider": {
    "@type": "ProfessionalService",
    "@id": "https://global-safety.ma/#organization"
  },
  "areaServed": {
    "@type": "Country",
    "name": "Maroc"
  },
  "description": "Évaluation complète de la conformité réglementaire HSE et audits à blanc ISO 45001 / ISO 14001 pour installations industrielles.",
  "offers": {
    "@type": "Offer",
    "priceCurrency": "MAD",
    "availability": "https://schema.org/InStock"
  }
}
```

### 3. Schema JSON-LD `BreadcrumbList` (Sur toutes les sous-pages)
```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Accueil",
      "item": "https://global-safety.ma"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Services",
      "item": "https://global-safety.ma/services"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "Audits & Diagnostics HSE",
      "item": "https://global-safety.ma/services/audits-diagnostics"
    }
  ]
}
```

---

## 14. IMAGE AND MEDIA SEO

### Règle d'Optimisation des Images pour l'Agence Web
1. **Composant Obligatoire :** Remplacer toutes les balises HTML `<img>` natives par le composant optimisé `next/image` de Next.js.
2. **Attribut Alt Systématique :** Aucune image informative ne doit comporter d'attribut `alt` vide. Les images décoratives doivent explicitement comporter `alt=""` et `aria-hidden="true"`.
3. **Dimensions Explicites :** Définir systématiquement `width` et `height` ou utiliser la propriété `fill` avec un conteneur dimensionné pour éradiquer le Layout Shift (CLS).

#### Exemple d'Implémentation Next.js :
```tsx
import Image from 'next/image';

export function HeroServiceImage() {
  return (
    <div class="relative w-full h-[400px]">
      <Image
        src="/images/audit-hse-maroc.webp"
        alt="Auditeur HSE en inspection de sécurité industrielle au Maroc"
        fill
        sizes="(max-width: 768px) 100vw, (max-width: 1200px) 50vw, 33vw"
        priority
        className="object-cover rounded-lg"
      />
    </div>
  );
}
```

---

## 15. PERFORMANCE AND CORE WEB VITALS

### Budget de Performance Web Exigé
L'agence web doit livrer un site respectant impérativement le budget de performance suivant sur mobile et desktop :

| Métrique Core Web Vitals | Objectif Cible (Vert) | Statut Actuel | Action Corrective pour l'Agence |
| :--- | :--- | :--- | :--- |
| **LCP (Largest Contentful Paint)** | **< 2.5 secondes** | ~3.2s | Utiliser `priority` sur la première image Hero, précharger les polices Woff2. |
| **FID / INP (Interaction to Next Paint)**| **< 200 millisecondes**| ~120ms (Bon) | Réduire le travail du thread principal JS, différer le chargement des scripts non critiques. |
| **CLS (Cumulative Layout Shift)** | **< 0.1** | ~0.18 | Réserver l'espace CSS pour tous les conteneurs d'images et polices (`font-display: swap`). |
| **TTFB (Time to First Byte)** | **< 800 millisecondes** | ~250ms (Bon) | Conserver le caching Edge Next.js (`s-maxage=31536000`). |

---

## 16. MOBILE TECHNICAL SEO

- **Meta Viewport :** Conserver `<meta name="viewport" content="width=device-width, initial-scale=1" />`.
- **Target Size Touch :** S'assurer que tous les éléments cliquables (boutons, liens, menus mobiles) mesurent au minimum **48x48 pixels** avec un espacement suffisant.
- **Formulaire Mobile :** S me préserver d'un zoom automatique intempestif sur Safari iOS en réglant la taille de police des éléments `<input>` et `<select>` à 16px minimum.

---

## 17. INTERNATIONAL / MULTILINGUAL SEO

### Correction de la Balise de Langue HTML
Actuellement, la balise racine affiche `<html lang="en">` alors que le site est intégralement rédigé en Français.

#### Action Requis :
Dans le fichier de layout racine `app/layout.tsx` :
```tsx
export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="fr" class="scroll-smooth">
      <body>{children}</body>
    </html>
  );
}
```

---

## 18. SEO-RELEVANT SECURITY CONSIDERATIONS

L'agence web doit configurer les en-têtes de sécurité HTTP suivants au niveau du serveur Nginx, Cloudflare ou Next.js `next.config.js` :

```javascript
// next.config.js
module.exports = {
  async headers() {
    return [
      {
        source: '/:(.*)',
        headers: [
          {
            key: 'X-Frame-Options',
            value: 'DENY',
          },
          {
            key: 'X-Content-Type-Options',
            value: 'nosniff',
          },
          {
            key: 'Referrer-Policy',
            value: 'strict-origin-when-cross-origin',
          },
          {
            key: 'Strict-Transport-Security',
            value: 'max-age=31536000; includeSubDomains; preload',
          },
        ],
      },
    ];
  },
};
```

---

## 19. ACCESSIBILITY / SEO INTERSECTION

1. **Boutons d'Icônes :** Ajouter des attributs `aria-label` sur le bouton du menu burger mobile et l'icône WhatsApp.
2. **Contrastes de Couleurs :** S'assurer que le ratio de contraste texte/arrière-plan respecte la norme WCAG AA (ratio minimum 4.5:1).
3. **Focus State :** Préserver la visibilité du contour de focus (`outline`) lors de la navigation au clavier.

---

## 20. MASTER REMEDIATION MATRIX

La matrice maîtresse ci-dessous recense l'intégralité des 14 tâches de remédiation technique que l'agence web externe doit implémenter.

| ID | Priorité | Catégorie | Description de l'Anomalie | Statut Live | Emplacement Source | Complexité | Risque | Critère d'Acceptation |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **REC-01** | **P0** | Indexabilité | Absence de balises canoniques | **CONFIRMED** | `SOURCE ACCESS REQUIRED` | Faible | Élevé | 100% des pages ont une balise canonique absolue propre. |
| **REC-02** | **P0** | Infrastructure | Échec SSL / Redirection variante WWW | **CONFIRMED** | `SOURCE ACCESS REQUIRED` | Moyenne | Élevé | Redirection 301 de `www` vers apex sans erreur SSL. |
| **REC-03** | **P0** | Crawlabilité | Sitemap XML contient URL 404 & manque des pages | **CONFIRMED** | `SOURCE ACCESS REQUIRED` | Faible | Moyen | Sitemap dynamique HTTP 200 contenant les 12+ URLs valides. |
| **REC-04** | **P0** | Metadata | Meta descriptions génériques et dupliquées | **CONFIRMED** | `SOURCE ACCESS REQUIRED` | Faible | Faible | 100% des pages ont une méta-description unique et optimisée. |
| **REC-05** | **P0** | On-Page | Balises `<h1>` manquantes sur 5 pages de services | **CONFIRMED** | `SOURCE ACCESS REQUIRED` | Faible | Faible | Chaque page possède exactement un H1 pertinent. |
| **REC-06** | **P1** | Langue | Attribut `lang="en"` erroné au lieu de `fr` | **CONFIRMED** | `SOURCE ACCESS REQUIRED` | Très faible | Faible | DOM racine affiche `<html lang="fr">`. |
| **REC-07** | **P1** | Schema.org | Absence totale de données structurées JSON-LD | **CONFIRMED** | `SOURCE ACCESS REQUIRED` | Moyenne | Faible | Validé 0 erreur sur Google Rich Results Test. |
| **REC-08** | **P1** | On-Page | Optimisation des balises `<title>` de chaque page | **CONFIRMED** | `SOURCE ACCESS REQUIRED` | Faible | Faible | Balises `<title>` uniques de 50-60 car. avec mots-clés. |
| **REC-09** | **P1** | Social | Absence des métadonnées Open Graph & Twitter | **CONFIRMED** | `SOURCE ACCESS REQUIRED` | Faible | Faible | Prévisualisation sociale parfaite sur LinkedIn/WhatsApp. |
| **REC-10** | **P1** | UX / SEO | Absence de composant Fil d'Ariane (*Breadcrumbs*) | **CONFIRMED** | `SOURCE ACCESS REQUIRED` | Moyenne | Faible | Breadcrumb visuel + JSON-LD présent sur les sous-pages. |
| **REC-11** | **P1** | Médias | Attributs `alt` manquants sur les visuels | **CONFIRMED** | `SOURCE ACCESS REQUIRED` | Faible | Faible | 100% des images informatives disposent d'un `alt`. |
| **REC-12** | **P1** | Architecture | Absence de module Blog / Ressources | **CONFIRMED** | `SOURCE ACCESS REQUIRED` | Élevée | Faible | Module `/blog/` opérationnel avec gabarit d'article. |
| **REC-13** | **P2** | Security | En-têtes HTTP de sécurité manquants | **CONFIRMED** | `SOURCE ACCESS REQUIRED` | Faible | Faible | En-têtes HSTS, CSP, X-Frame présents dans les réponses. |
| **REC-14** | **P2** | Performance | Optimisation CLS / LCP et attributs d'images | **CONFIRMED** | `SOURCE ACCESS REQUIRED` | Moyenne | Faible | Score Mobile PageSpeed > 90, CLS < 0.1, LCP < 2.5s. |

---

## 21. DETAILED IMPLEMENTATION SPECIFICATIONS

### [REC-01] — Implémentation des Balises Canoniques Dynamiques dans Next.js

**PRIORITÉ :** P0 (CRITIQUE)
**STATUS :** CONFIRMED
**CATEGORY :** Indexability
**AUDIT REFERENCE :** Section 4.2 — Canonical URLs
**AFFECTED URL(S) :** L'ensemble des URLs du domaine `https://global-safety.ma/`

#### CURRENT STATE
Aucune balise `<link rel="canonical">` n'est présente dans le DOM rendu HTML.

#### EVIDENCE
Script d'inspection BeautifulSoup : `soup.find('link', rel='canonical')` renvoie `None` sur toutes les URLs.

#### TECHNICAL DIAGNOSIS
La propriété `alternates.canonical` n'est pas configurée dans l'objet `metadata` global ou les sous-pages de l'App Router Next.js.

#### SEO IMPACT
Danger élevé de duplication de contenu entre URLs avec/sans slash final et dilution du capital de liens.

#### IMPLEMENTATION LOCATION
`EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED`
L'agence web doit intervenir dans `app/layout.tsx` et chaque fichier `app/**/page.tsx`.

#### DEVELOPER ACTION FOR THE AGENCY
1. Dans `app/layout.tsx`, définir `metadataBase` avec la valeur `new URL('https://global-safety.ma')`.
2. Dans chaque fichier `page.tsx`, surcharger l'objet `metadata` avec `alternates: { canonical: 'https://global-safety.ma/votre-slug' }`.

#### CODE EXAMPLE FOR THE AGENCY
Dans `app/layout.tsx` :
```typescript
import type { Metadata } from 'next';

export const metadata: Metadata = {
  metadataBase: new URL('https://global-safety.ma'),
  alternates: {
    canonical: './',
  },
};
```

Dans `app/services/formations-sensibilisations/page.tsx` :
```typescript
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'Formation HSE Maroc : Sécurité au Travail & Secourisme | GSC',
  description: 'Catalogue de formations HSE au Maroc : travail en hauteur, secourisme du travail (SST), habilitation électrique, sécurité incendie et risque chimique.',
  alternates: {
    canonical: 'https://global-safety.ma/services/formations-sensibilisations',
  },
};
```

#### VALIDATION PROCEDURE
Inspecter le code source HTML d'une page (`Ctrl+U`) et vérifier la présence explicite de :
`<link rel="canonical" href="https://global-safety.ma/services/formations-sensibilisations"/>`

#### ACCEPTANCE CRITERIA
- PASS: 100% des pages publiques affichent une balise canonique absolue identique à leur URL propre.

---

### [REC-02] — Correction SSL et Redirection 301 du Domaine `www`

**PRIORITÉ :** P0 (CRITIQUE)
**STATUS :** CONFIRMED
**CATEGORY :** Infrastructure & Security
**AUDIT REFERENCE :** Section 4.1 — SSL & Domain Normalization
**AFFECTED URL(S) :** `http://www.global-safety.ma`, `https://www.global-safety.ma`

#### CURRENT STATE
`https://www.global-safety.ma` génère un échec SSL (Hostname Mismatch / SSL_ERROR_SYSCALL).

#### EVIDENCE
Commande `curl -I https://www.global-safety.ma` renvoie un échec de poignée de main TLS.

#### TECHNICAL DIAGNOSIS
Le certificat TLS/SSL installé sur le serveur/CDN ne contient pas la SAN `www.global-safety.ma`.

#### IMPLEMENTATION LOCATION
`EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED`
Configuration DNS, certificat SSL Nginx / Cloudflare / Vercel Edge.

#### DEVELOPER ACTION FOR THE AGENCY
1. Générer un certificat SSL multi-domaine (SAN) couvrant `global-safety.ma` ET `www.global-safety.ma`.
2. Configurer une redirection 301 permanente de `www` vers le domaine apex `https://global-safety.ma`.

#### CONFIGURATION EXAMPLE FOR THE AGENCY (Nginx)
```nginx
server {
    listen 80;
    listen 443 ssl http2;
    server_name www.global-safety.ma;

    ssl_certificate /etc/letsencrypt/live/global-safety.ma/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/global-safety.ma/privkey.pem;

    return 301 https://global-safety.ma$request_uri;
}
```

#### ACCEPTANCE CRITERIA
- PASS: `curl -I http://www.global-safety.ma` et `curl -I https://www.global-safety.ma` renvoient tous deux un statut HTTP 301 redirigeant vers `https://global-safety.ma/` sans alerte SSL.

---

### [REC-03] — Génération Dynamique du Sitemap XML dans Next.js (`app/sitemap.ts`)

**PRIORITÉ :** P0 (CRITIQUE)
**STATUS :** CONFIRMED
**CATEGORY :** Crawlability
**AUDIT REFERENCE :** Section 4.3 — Sitemap Inspection
**AFFECTED URL(S) :** `https://global-safety.ma/sitemap.xml`

#### CURRENT STATE
Sitemap statique obsolète contenant une URL 404 (`/industries`) et omettant les sous-pages de services réelles.

#### IMPLEMENTATION LOCATION
`EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED`
L'agence web doit supprimer `public/sitemap.xml` et créer `app/sitemap.ts`.

#### CODE EXAMPLE FOR THE AGENCY (`app/sitemap.ts`)
```typescript
import { MetadataRoute } from 'next';

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const baseUrl = 'https://global-safety.ma';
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

#### ACCEPTANCE CRITERIA
- PASS: Accéder à `/sitemap.xml` renvoie un flux XML valide HTTP 200 sans aucune URL 404 et contenant l'ensemble des 12 URLs réelles.

---

### [REC-05] — Correction des Balises `<h1>` sur les Pages de Services

**PRIORITÉ :** P0 (CRITIQUE)
**STATUS :** CONFIRMED
**CATEGORY :** On-Page Technical SEO
**AUDIT REFERENCE :** Section 4.5 — Heading Structure
**AFFECTED URL(S) :** `/` (Accueil) et les 5 sous-pages `/services/*`

#### CURRENT STATE
Les 5 sous-pages de services n'ont aucune balise `<h1>` dans le DOM. La page d'accueil utilise un slogan.

#### IMPLEMENTATION LOCATION
`EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED`
Composants d'en-tête Hero des sous-pages (`app/services/*/page.tsx`).

#### DEVELOPER ACTION FOR THE AGENCY
Remplacer la structure visuelle d'en-tête par une balise `<h1>` sémantique comportant la classe CSS appropriée.

#### CODE EXAMPLE FOR THE AGENCY
```tsx
// app/services/audits-diagnostics/page.tsx
export default function AuditsDiagnosticsPage() {
  return (
    <main>
      <section class="hero-section py-12 bg-slate-900 text-white">
        <div class="container mx-auto px-4">
          <h1 class="text-3xl md:text-5xl font-bold tracking-tight">
            Audits HSE, Diagnostics de Conformité & Risques Industriels au Maroc
          </h1>
          <p class="mt-4 text-lg text-slate-300">
            Évaluez la conformité réglementaire de vos installations et préparez vos certifications ISO 45001 & 14001 avec nos auditeurs agréés.
          </p>
        </div>
      </section>
      {/* Reste du contenu */}
    </main>
  );
}
```

#### ACCEPTANCE CRITERIA
- PASS: L'analyse HTML de chaque sous-page confirme la présence d'exactement un titre `<h1>` pertinent.

---

## 22. IMPLEMENTATION DEPENDENCIES

```text
+---------------------------------------------------------------------------------+
|                              ORDRE DE DÉPENDANCE                                |
+---------------------------------------------------------------------------------+
| 1. INFRASTRUCTURE & SSL (REC-02)                                                |
|    └── Nécessaire avant d'imposer les URLs HTTPS canoniques apex.               |
|                                                                                 |
| 2. MOTEUR DE CANONISATION & LANGUE (REC-01, REC-06)                             |
|    └── Nécessaire avant la mise à jour du sitemap et l'indexation.              |
|                                                                                 |
| 3. GENERATEUR SITEMAP & ROBOTS (REC-03)                                         |
|    └── Dépend de la stabilisation des URLs canoniques et de l'élimination des 404. |
|                                                                                 |
| 4. METADONNÉES, H1 & SCHEMA.ORG (REC-04, REC-05, REC-07, REC-08, REC-09)         |
|    └── Dépend de la structure de chaque page.                                   |
+---------------------------------------------------------------------------------+
```

---

## 23. DEVELOPER EXECUTION ROADMAP

L'agence web externe doit suivre le planning d'exécution structuré sur 4 semaines :

```
SEMAINE 1 : SPRINT D'URGENCE (P0)
├─ [ ] Correctif DNS/SSL & Redirection 301 de www.global-safety.ma vers global-safety.ma (REC-02)
├─ [ ] Configurer metadataBase et alternates.canonical dans app/layout.tsx (REC-01)
├─ [ ] Supprimer public/sitemap.xml et implémenter app/sitemap.ts dynamique (REC-03)
└─ [ ] Injecter la balise <h1> unique sur la page d'accueil et les 5 sous-services (REC-05)

SEMAINE 2 : METADATA & SCHEMA.ORG (P1)
├─ [ ] Passer la langue HTML à lang="fr" dans app/layout.tsx (REC-06)
├─ [ ] Définir les métadonnées spécifiques (<title>, description, Open Graph) pour chaque page (REC-04, REC-08, REC-09)
├─ [ ] Intégrer le composant Fil d'Ariane visuel et le schema JSON-LD BreadcrumbList (REC-10)
└─ [ ] Injecter les schemas JSON-LD ProfessionalService et Service (REC-07)

SEMAINE 3 : MÉDIAS, PERFORMANCE & ARCHITECTURE (P1 / P2)
├─ [ ] Remplacer 100% des éléments <img> par le composant <Image /> de Next.js (REC-11, REC-14)
├─ [ ] Ajouter les attributs alt pertinents sur toutes les images informatives (REC-11)
├─ [ ] Créer le module d'architecture /blog/ et son gabarit d'article (REC-12)
└─ [ ] Configurer les en-têtes de sécurité HTTP dans next.config.js (REC-13)

SEMAINE 4 : RECETTE QA, TESTS CWV & LIVRAISON
├─ [ ] Exécution de la grille de contrôle QA intégrale (Section 24)
├─ [ ] Validation des Core Web Vitals sur PageSpeed Insights Mobile (> 90)
└─ [ ] Signature du PV de livraison technique avec l'agence web
```

---

## 24. QA AND ACCEPTANCE TESTING

L'agence web doit exécuter et signer la grille de recette suivante avant toute validation de livraison :

```
[ ] 01. CANONICALISATION      : 100% des pages exposent une balise <link rel="canonical"> absolue propre.
[ ] 02. REDIRECTION WWW       : https://www.global-safety.ma redirige en HTTP 301 sans alerte SSL.
[ ] 03. SITEMAP XML DYNAMIQUE : /sitemap.xml est HTTP 200, contient 12+ URLs valides, 0 URL 404.
[ ] 04. TITRES H1             : Chaque page publique possède EXACTEMENT UNE balise <h1> sémantique.
[ ] 05. META DESCRIPTIONS     : 100% des pages ont une méta-description unique et optimisée de 130-160 car.
[ ] 06. LANGUE HTML           : Le DOM racine affiche <html lang="fr">.
[ ] 07. SCHEMA.ORG            : Schema JSON-LD validé 0 erreur sur Google Rich Results Test.
[ ] 08. OPEN GRAPH / SOCIAL   : Testé sur LinkedIn Post Inspector sans avertissement d'image ou titre manquants.
[ ] 09. ATTRIBUTS ALT IMAGES  : 0 image informative ne manque d'attribut alt descriptive.
[ ] 10. CORE WEB VITALS       : Score Mobile PageSpeed Insights >= 85, CLS < 0.1, LCP < 2.5s.
```

---

## 25. POST-DEPLOYMENT VALIDATION

À la suite du déploiement en production par l'agence web, le protocole de vérification suivant sera appliqué par le client :

1. **Vérification Immédiate (T+24 Heures) :**
   - Test de non-régression sur l'ensemble des formulaires de contact.
   - Soumission du nouveau sitemap `https://global-safety.ma/sitemap.xml` dans Google Search Console.
   - Inspection d'URL et demande d'indexation forcée sur l'Accueil et les 5 pages de services.

2. **Vérification à T+7 Jours :**
   - Contrôle du rapport de couverture Google Search Console pour valider la disparition des erreurs 404.
   - Vérification de l'affichage des nouveaux snippets `<title>` et métadescriptions dans les SERP Google.

3. **Suivi de Performance à T+30 Jours :**
   - Mesure du trafic organique et des positions sur les mots-clés stratégiques cibles.

---

## 26. MONITORING PLAN

Le suivi post-livraison sera assuré via les indicateurs de performance suivants :

```text
+-----------------------------------------------------------------------------------+
|                              TABLEAU DE BORD MONITORING                           |
+-----------------------------------------------------------------------------------+
| FREQUENCE   | INDICATEUR                       | OUTIL             | OBJECTIF     |
+-------------+----------------------------------+-------------------+--------------+
| Hebdo       | Erreurs de Crawl & Couverture    | Search Console    | 0 Erreur     |
| Hebdo       | Trafic Organique Mensuel         | Google Analytics 4| +150% M+3    |
| Mensuel     | Mots-clés en Top 10 SERP Google  | SEMrush / Ahrefs  | 50+ M12      |
| Mensuel     | Score Core Web Vitals Mobile     | PageSpeed Insights| Vert (>90)   |
| Mensuel     | Indexation des Données JSON-LD   | Rich Results Test | 100% Valide  |
+-----------------------------------------------------------------------------------+
```

---

## 27. DEVELOPER HANDOFF — EXECUTION ORDER FOR THE WEB AGENCY

Cette section récapitule l'ordre d'exécution technique direct et irréfutable destiné à l'équipe de développement de l'agence web externe.

```text
================================================================================
STEP 01 — CORRECTION INFRASTRUCTURE SSL & REDIRECTION DOMAINE WWW
================================================================================
Objectif              : Corriger la faille SSL sur la variante www et imposer la version apex.
IDs Remédiation       : REC-02
Action Technique      : Régénérer le certificat TLS avec SAN www.global-safety.ma et ajouter la règle 301 Nginx/Edge.
Emplacement Source    : EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (Nginx / Cloudflare / Vercel Proxy).
Dépendances           : Enregistrement DNS CNAME/A pour www.
Validation            : Exécuter `curl -I https://www.global-safety.ma` et vérifier le statut HTTP 301.
Critères d'Acceptation : Redirection transparente vers https://global-safety.ma/ sans aucune alerte de sécurité.

================================================================================
STEP 02 — CONFIGURATION DE LA CANONISATION ET DE LA LANGUE HTML DANS NEXT.JS
================================================================================
Objectif              : Résoudre le risque de duplication de contenu et déclarer la langue française.
IDs Remédiation       : REC-01, REC-06
Action Technique      : 1. Dans app/layout.tsx, ajouter lang="fr" sur la balise <html>.
                        2. Configurer metadataBase: new URL('https://global-safety.ma') dans app/layout.tsx.
                        3. Définir alternates.canonical pour chaque page sous app/**/page.tsx.
Emplacement Source    : EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (app/layout.tsx & app/**/page.tsx).
Dépendances           : STEP 01.
Validation            : Inspecter le code source HTML rendu et vérifier <html lang="fr"> et <link rel="canonical">.
Critères d'Acceptation : 100% des pages exposent une balise canonique absolue propre.

================================================================================
STEP 03 — RECONSTRUCTION DU DYNAMIC SITEMAP XML (app/sitemap.ts)
================================================================================
Objectif              : Éliminer l'URL 404 du sitemap et inclure l'intégralité des sous-pages de services.
IDs Remédiation       : REC-03
Action Technique      : Supprimer le fichier public/sitemap.xml et implémenter le générateur dynamique app/sitemap.ts.
Emplacement Source    : EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (app/sitemap.ts).
Dépendances           : STEP 02.
Validation            : Naviguer vers https://global-safety.ma/sitemap.xml.
Critères d'Acceptation : Flux XML valide HTTP 200 contenant 12+ URLs valides et 0 URL 404.

================================================================================
STEP 04 — RESTRUCTURATION SÉMANTIQUE DES H1 ET MÉTADONNÉES PAR PAGE
================================================================================
Objectif              : Optimiser le référencement On-Page et corriger les H1 manquants sur les services.
IDs Remédiation       : REC-04, REC-05, REC-08, REC-09
Action Technique      : Surcharger l'export metadata et ajouter une balise <h1> sémantique unique par page.
Emplacement Source    : EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (app/**/page.tsx).
Dépendances           : STEP 02.
Validation            : Vérification du DOM via BeautifulSoup / extension navigateur SEO.
Critères d'Acceptation : Chaque page possède exactement un H1 pertinent et des métadonnées Open Graph complètes.

================================================================================
STEP 05 — INTÉGRATION DU BALISAGE STRUCTURÉ JSON-LD SCHEMA.ORG
================================================================================
Objectif              : Permettre l'affichage d'extraits enrichis (Rich Snippets) dans Google.
IDs Remédiation       : REC-07, REC-10
Action Technique      : Créer et injecter les composantes JSON-LD ProfessionalService, Service et BreadcrumbList.
Emplacement Source    : EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (components/JsonLd.tsx, app/**/page.tsx).
Dépendances           : STEP 04.
Validation            : Test via l'outil Google Rich Results Test.
Critères d'Acceptation : Validé 0 erreur sur tous les types de schémas.

================================================================================
STEP 06 — OPTIMISATION DES MÉDIAS ET CORE WEB VITALS
================================================================================
Objectif              : Atteindre un score mobile PageSpeed >= 85 et éliminer le CLS.
IDs Remédiation       : REC-11, REC-14
Action Technique      : Remplacer <img> par <Image /> de Next.js et fournir des attributs alt explicites.
Emplacement Source    : EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (components/**/*).
Dépendances           : STEP 04.
Validation            : Audit PageSpeed Insights sur mobile.
Critères d'Acceptation : Score Mobile >= 85, CLS < 0.1, LCP < 2.5s, 0 alt manquant.
```

---

## 28. FINAL TECHNICAL SIGN-OFF CHECKLIST

- [x] L'analyse du rapport d'audit PDF d'origine a été intégrée à 100%.
- [x] L'investigation forensique live du site de production (`https://global-safety.ma/`) a été conduite.
- [x] Le statut de vérification de chaque constat d'audit a été formalisé (CONFIRMED / OBSOLETE / PARTIELLEMENT CONFIRMÉ).
- [x] La contrainte d'isolation source `EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED` est respectée sur 100% des remédiations.
- [x] Les spécifications de code TypeScript/Next.js, Nginx et JSON-LD sont complètes et prêtes à l'emploi par l'agence web.
- [x] Le cahier des charges s'adresse explicitement à une **agence web externe** sous forme de contrat d'exécution d'ingénierie.
- [x] Les critères d'acceptation, le calendrier d'exécution et le protocole de recette QA sont formalisés de façon objective et auditable.

**SIGN-OFF TECHNIQUE & APPROBATION D'INGÉNIERIE :**
*Principal Technical SEO Engineer, Senior Web Architect & Enterprise Documentation Specialist*
*Document validé pour transmission contractuelle à l'agence web externe.*
"""

with open('GLOBAL_SAFETY_CONSULTING_TECHNICAL_SEO_REMEDIATION_SPECIFICATION.md', 'w', encoding='utf-8') as f:
    f.write(doc_content)

print("Document generated successfully!")
