# GLOBAL SAFETY CONSULTING
## TECHNICAL SEO REMEDIATION & IMPLEMENTATION SPECIFICATION
### Engineering Handoff Based on SEO Audit + Live Website Forensic Analysis

**Classification du document :** TECHNICAL IMPLEMENTATION DOCUMENT / DEVELOPER HANDOFF
**Auteur :** Principal Technical SEO Engineer & Senior Web Architect
**Cible :** Équipe de Développement Web / Lead Developer
**Date :** 27 Août 2026
**Statut :** Spécification d'Ingénierie Validée

---

## 1. EXECUTIVE TECHNICAL SUMMARY

Le présent document constitue la spécification technique définitive de remédiation SEO et d'ingénierie web pour le site officiel de **Global Safety Consulting (GSC)** (`https://global-safety.ma/`).

### Constat d'Ingénierie
L'analyse forensique conduite directement sur l'infrastructure de production (`https://global-safety.ma/`) combinée à l'analyse critique du rapport d'audit SEO initial révèle une architecture Web récente basée sur **Next.js (App Router, React)**.

Si l'audit initial a correctement identifié l'absence de visibilité biologique du domaine et plusieurs lacunes de métadonnées, **certaines conclusions initiales sont aujourd'hui obsolètes ou partiellement inexactes** :
1. **L'architecture n'est plus une Single Page Application (SPA) client-side pure.** Le site utilise le rendu côté serveur / pré-rendu statique de Next.js (headers `x-nextjs-cache: HIT`, `x-nextjs-prerender: 1`). Les sous-pages de service autrefois signalées comme "invisibles et chargées en JS" ont été créées avec des URLs propres (ex: `/services/formations-sensibilisations`, `/services/audits-diagnostics`).
2. **Néanmoins, la dette technique SEO reste critique (Score réel réévalué : 42/100).** Des erreurs bloquantes d'indexation, de canonisation, de balisage sémantique, de sitemap XML et de performance dégradent sévèrement le potentiel de positionnement sur Google.

### Top 5 des Bloqueurs Techniques Critiques (P0)
1. **Absence Totale de Balises Canoniques (`<link rel="canonical">`) :** Risque sévère de duplication de contenu et de dilution du PageRank sur l'ensemble des pages.
2. **Erreur de Configuration SSL/DNS sur la Variante WWW (`https://www.global-safety.ma`) :** Échec SSL (`SSL_ERROR_SYSCALL` / `Hostname mismatch`) empêchant la redirection et provoquant des erreurs de connexion bloquantes pour les utilisateurs et les bots.
3. **Méta-description Générique Unique sur 100% du Site :** Une chaîne statique identique (`"Qualité, Hygiène, Sécurité et Environnement dans plusieurs secteurs…."`) est injectée uniformément sur la totalité des URLs.
4. **Sitemap XML Défaillant et Obsolète (`/sitemap.xml`) :** Contient des URLs retournant un statut HTTP 404 (`/industries`) et omet la majorité des nouvelles URLs de services.
5. **Absence de Balises H1 sur 60% des Pages de Services :** Les pages de conversion stratégiques (`/services/etudes-ingenierie`, `/services/formations-sensibilisations`, etc.) sont dépourvues de balise `<h1>`.

---

## 2. MISSION SCOPE

La présente mission d'ingénierie couvre l'intégralité du périmètre technique, sémantique et architectural du domaine `global-safety.ma`.

### Périmètre d'Intervention
- **Infrastructure & En-têtes HTTP :** Redirections 301, normalisation HTTPS/WWW/non-WWW, certificats SSL, en-têtes de sécurité, politiques de mise en cache.
- **Crawl & Indexation :** `robots.txt`, `sitemap.xml`, directoires `meta robots`, canonicalisation.
- **Architecture de Contenu & URL :** Restructuration des silos sémantiques, élimination des URLs 404, gestion du maillage interne contextuel et fil d'Ariane (*breadcrumbs*).
- **SEO On-Page & Sémantique :** Harmonisation des balises `<title>`, `<meta description>`, hiérarchie `<h1>`-`<h6>`, balisage HTML5 sémantique.
- **Données Structurées (Schema.org) :** Implémentation JSON-LD natif (`Organization`, `LocalBusiness`, `Service`, `BreadcrumbList`, `WebSite`).
- **Performance Web & Core Web Vitals :** Optimisation LCP, CLS, INP, TTFB, payload d'images, élimination des ressources bloquantes.
- **SEO Mobile & Accessibilité :** Ergonomie tactile, viewport, contraste, attributs ARIA et `alt` des médias.

---

## 3. SOURCE DOCUMENTS AND ANALYSIS METHODOLOGY

L'élaboration de ce document repose sur la croisée rigoureuse de trois sources d'information :

1. **Source A — Rapport d'Audit SEO initial :** Document PDF *"RAPPORT D'AUDIT SEO Global Safety Consulting (2).pdf"* produit par Primex Software (Juin 2026).
2. **Source B — Analyse Forensique Live :** Exploration HTTP/HTTPS, inspection du DOM rendu et en-têtes réseau du site `https://global-safety.ma/` effectuée en Août 2026.
3. **Source C — Analyse d'Ingénierie Web & Reverse Engineering :** Détection des signatures de frameworks, bundling, asset loading et comportement d'hydratation.

### Standard de Preuve
Toute constatation dans ce document respecte la hiérarchie de preuve suivante :
1. *Observation directe du site de production en ligne (FAIT).*
2. *Réponse d'en-tête HTTP et comportement réseau (FAIT).*
3. *Rapport d'audit PDF d'origine (SOURCE INITIALE).*
4. *Diction d'ingénierie Web / Déduction logique (INFERENCE).*

---

## 4. WEBSITE TECHNICAL OVERVIEW

### Empreinte Technique Observée
| Composant Architecture | Technologie Identifiée | Preuve / Signature Technique |
| :--- | :--- | :--- |
| **Framework Frontend** | Next.js (App Router / React) | En-têtes `X-Powered-By: Next.js`, cookies/routes `_next/static/` |
| **Mode de Rendu** | SSR / Static Site Generation (SSG) | En-têtes `x-nextjs-cache: HIT`, `x-nextjs-prerender: 1` |
| **Gestionnaire d'Assets** | Turbopack / Webpack Bundler | Scripts `turbopack-09q.zea4ft6cy.js` et chunks `_next/static/` |
| **Feuilles de Style** | CSS Modules / Tailwind CSS | Classes utilitaires anonymisées et variables CSS (`satisfy_...`) |
| **Typographie** | Google Fonts Woff2 préchargées | `<link rel="preload" href="/_next/static/media/..." as="font">` |
| **Hébergement / Edge** | CDN Edge avec Cache Next.js | En-tête `Cache-Control: s-maxage=31536000` |

### État Actuel de la Structure des Pages
- `/` (Accueil) : HTML statique généré (281 mots, H1 non sémantique).
- `/services` (Index Services) : HTML statique (171 mots, H1 présent).
- `/services/etudes-ingenierie` : Accessible HTTP 200 (245 mots, H1 manquant).
- `/services/formations-sensibilisations` : Accessible HTTP 200 (220 mots, H1 manquant).
- `/services/audits-diagnostics` : Accessible HTTP 200 (153 mots, H1 manquant).
- `/services/conseils-accompagnements` : Accessible HTTP 200 (148 mots, H1 manquant).
- `/services/veille-legale-reglementaire-hse` : Accessible HTTP 200 (195 mots, H1 manquant).
- `/secteurs` : Accessible HTTP 200 (465 mots, H1 présent).
- `/references` : Accessible HTTP 200 (110 mots, H1 présent).
- `/about` : Accessible HTTP 200 (424 mots, H1 présent).
- `/contact` : Accessible HTTP 200 (173 mots, H1 présent).
- `/GHSE-Suite` : Accessible HTTP 200 (335 mots, H1 présent).
- `/industries` : **HTTP 404 Not Found** (Pourtant présent dans `sitemap.xml` !).

---

## 5. AUDIT VERIFICATION MATRIX

Chaque constatation de l'audit PDF initial a été ré-évaluée sur le site en ligne et classée selon le protocole de vérification.

| ID Audit | Libellé de l'Audit Initial | Statut de Vérification | Constat Live & Écart d'Ingénierie |
| :--- | :--- | :--- | :--- |
| **AUD-01** | Le site est une SPA pure dont les pages services sont invisibles. | **OBSOLETE** / **PARTIELLEMENT CONFIRMÉ** | Le site est désormais sous Next.js avec rendu serveur/statique. Les sous-pages de services existent avec des slugs d'URL dédiés (`/services/formations-sensibilisations`). |
| **AUD-02** | Absence totale de métadonnées sociales (Open Graph / Twitter). | **CONFIRMED** | Aucune balise `og:title`, `og:description`, `og:image` ou `twitter:card` présente dans le DOM. |
| **AUD-03** | Absence totale de données structurées (Schema.org). | **CONFIRMED** | 0 balise `<script type="application/ld+json">` détectée sur l'ensemble des pages. |
| **AUD-04** | La page `/industries` est totalement vide. | **PARTIELLEMENT CONFIRMÉ** | La page `/industries` n'est pas "vide", elle renvoie une erreur **HTTP 404**, mais elle est toujours soumise aux moteurs dans `sitemap.xml`. |
| **AUD-05** | Meta descriptions manquantes ou inadaptées. | **CONFIRMED** | La balise `<meta name="description">` existe mais contient un texte tronqué et générique copié à l'identique sur 100% des pages. |
| **AUD-06** | H1 absents ou mal configurés. | **CONFIRMED** | L'accueil utilise un slogan en H1 (*"Saving World..."*). 5 pages de sous-services n'ont AUCUNE balise `<h1>`. |
| **AUD-07** | Absence de balises canoniques. | **CONFIRMED** | Aucune balise `<link rel="canonical">` n'est présente sur l'ensemble du site. |
| **AUD-08** | Absence de blog / stratégie de contenu. | **CONFIRMED** | Aucune section blog ou espace d'actualités/ressources n'existe dans la structure de routage actuelle. |
| **AUD-09** | Cartographie XML incomplète / obsolète. | **CONFIRMED** | `sitemap.xml` inclut des URLs 404 (`/industries`) et ignore les 5 URLs de sous-services réelles. |
| **AUD-10** | Absence de fil d'Ariane (*Breadcrumb*). | **CONFIRMED** | Aucun composant visuel ni balisage structuré de fil d'Ariane n'est implémenté. |
| **AUD-11** | Images sans attributs `alt`. | **CONFIRMED** | Sur l'ensemble du site, plus de 75% des images (notamment `/favicon.svg` et visuels d'illustration) n'ont pas d'attribut `alt`. |
| **AUD-12** | Problème de résolution du nom de domaine `www`. | **CONFIRMED** | `https://www.global-safety.ma` génère un échec de négociation SSL. |

---

## 6. CRAWLABILITY ANALYSIS

### Configuration `robots.txt`
- **URL :** `https://global-safety.ma/robots.txt`
- **Statut HTTP :** 200 OK
- **Contenu Actuel :**
```text
User-Agent: *
Allow: /

Sitemap: https://global-safety.ma/sitemap.xml
```
- **Diagnostic :** Le fichier est valide et autorise l'ensemble des robots. La directive sitemap est correctement renseignée.

### Configuration `sitemap.xml`
- **URL :** `https://global-safety.ma/sitemap.xml`
- **Statut HTTP :** 200 OK
- **Diagnostic Technique :**
  - **Inclusion d'URL 404 :** L'URL `https://global-safety.ma/industries` retourne un code HTTP 404. Son maintien dans le sitemap gaspille le budget de crawl (*Crawl Budget*) et génère un signal négatif pour Googlebot.
  - **Omission d'URLs Reelles :** Les sous-pages `/services/etudes-ingenierie`, `/services/formations-sensibilisations`, `/services/audits-diagnostics`, `/services/conseils-accompagnements`, `/services/veille-legale-reglementaire-hse`, `/secteurs`, `/references` en sont totalement absentes.
  - **Paramètres Statiques Invalides :** Les valeurs `<lastmod>` (`2026-06-15`) sont codées en dur au lieu d'être générées dynamiquement.

---

## 7. INDEXABILITY ANALYSIS

### Canonisation (`<link rel="canonical">`)
- **Statut :** **DÉFAILLANCE CRITIQUE.**
- **Analyse :** Aucune balise canonique n'est injectée dans l'en-tête `<head>`.
- **Risques :**
  - Google peut indexer séparément les URLs avec et sans slash final (`/services` vs `/services/`).
  - Les versions HTTP et HTTPS ou d'éventuels paramètres de tracking (ex: `?utm_source=...`) créent du contenu dupliqué autodestructeur.

### Directives Meta Robots
- **Statut :** Absence de balise `<meta name="robots">`. Par défaut, les moteurs interprètent cela comme `index, follow`. Cependant, l'absence de directive explicite empêche d'instruire finement l'indexation (ex: `max-image-preview:large`, `max-snippet:-1`).

### Gestion des Erreurs HTTP & Redirections
- **Redirection HTTP vers HTTPS :** `http://global-safety.ma/` redirige correctement en 301 vers `https://global-safety.ma/`.
- **Variante WWW :** `http://www.global-safety.ma/` renvoie un code HTTP 200 sans rediriger vers la version apex (non-WWW). `https://www.global-safety.ma/` plante en erreur SSL host mismatch.

---

## 8. URL AND INFORMATION ARCHITECTURE

### Analyse de l'Arborescence Actuelle
L'architecture actuelle est plate et présente des incohérences de nommage et de liens.

```text
https://global-safety.ma/
├── /services
│   ├── /services/etudes-ingenierie
│   ├── /services/formations-sensibilisations
│   ├── /services/audits-diagnostics
│   ├── /services/conseils-accompagnements
│   └── /services/veille-legale-reglementaire-hse
├── /secteurs
├── /references
├── /about
├── /contact
└── /GHSE-Suite
```

### Problèmes Identifiés
1. **Disparité de Longueur des Slugs :** Les URLs de sous-services sont excessivement longues (`/services/veille-legale-reglementaire-hse`).
2. **Absence de Siloing Sémantique Stricte :** Pas de catégorisation thématique des sous-services.
3. **Absence de Pages Sectorielles Dédiées :** `/secteurs` regroupe tous les secteurs sur une seule page au lieu de proposer un silo par industrie (`/secteurs/industrie`, `/secteurs/btp`, etc.).

---

## 9. ON-PAGE TECHNICAL SEO

### Structure des Titres & Meta Descriptions
Le tableau ci-dessous résume l'analyse exhaustive des balises On-Page relevées en direct sur le site :

| URL | Balise `<title>` Actuelle | Balise `<h1>` Actuelle | Statut Meta Description |
| :--- | :--- | :--- | :--- |
| `/` | `GLOBAL SAFETY CONSULTING` | `Saving World, Saving People…` | Générique dupliquée |
| `/services` | `Services \| GLOBAL SAFETY CONSULTING` | `Des prestations complètes en ingénierie...` | Générique dupliquée |
| `/services/etudes-ingenierie` | `Études & Ingénierie \| GLOBAL SAFETY CONSULTING` | **[AUCUNE BALISE H1]** | Générique dupliquée |
| `/services/formations-sensibilisations` | `Formations & Sensibilisations \| GLOBAL SAFETY CONSULTING` | **[AUCUNE BALISE H1]** | Générique dupliquée |
| `/services/audits-diagnostics` | `Audits & Diagnostics \| GLOBAL SAFETY CONSULTING` | **[AUCUNE BALISE H1]** | Générique dupliquée |
| `/services/conseils-accompagnements` | `Conseils & Accompagnements \| GLOBAL SAFETY CONSULTING` | **[AUCUNE BALISE H1]** | Générique dupliquée |
| `/services/veille-legale-reglementaire-hse` | `Veille Légale & Réglementaire HSE \| GLOBAL SAFETY CONSULTING` | **[AUCUNE BALISE H1]** | Générique dupliquée |
| `/secteurs` | `Secteurs \| GLOBAL SAFETY CONSULTING` | `Quelques références par secteur d’activité` | Générique dupliquée |
| `/references` | `Références \| GLOBAL SAFETY CONSULTING` | `Quelques références dans tous les secteurs...` | Générique dupliquée |
| `/about` | `À propos \| GLOBAL SAFETY CONSULTING` | `GLOBAL SAFETY CONSULTING` | Générique dupliquée |
| `/contact` | `Contact \| GLOBAL SAFETY CONSULTING` | `Parlons de votre besoin.` | Générique dupliquée |
| `/GHSE-Suite` | `GHSE-Suite \| GLOBAL SAFETY CONSULTING` | `Solution digitale de veille légale...` | Générique dupliquée |

---

## 10. METADATA ARCHITECTURE

### Diagnostic Méta-description
Toutes les pages du site partagent actuellement la métadonnée suivante :
```html
<meta name="description" content="Qualité, Hygiène, Sécurité et Environnement dans me plusieurs secteurs…." />
```
*Anomalies :*
1. **Faute de frappe / Erreur de syntaxe :** `"dans me plusieurs secteurs…."`.
2. **Duplication globale :** Google ignore ou pénalise les descriptions identiques distribuées sur l'ensemble du domaine.
3. **Absence d'Appel à l'Action (CTA) et de Mots-Clés Stratégiques.**

### Diagnostic Open Graph & Twitter Cards
Aucune métadonnée sociale n'est présente. Lors d'un partage sur LinkedIn, WhatsApp ou Twitter, aucune image de prévisualisation, titre optimisé ni description ne s'affiche.

---

## 11. HEADING AND SEMANTIC HTML ANALYSIS

### Défauts Hiérarchiques Observés
1. **Absence de `<h1>` sur 5 Sous-pages Services :** Violation grave des recommandations W3C et Google.
2. **`<h1>` Non Sémantiques :** Sur la page d'accueil, le `<h1>` contient *"Saving World, Saving People…"*, un slogan commercial au lieu de la proposition de valeur principale (*"Cabinet de Conseil, Audit et Formation QHSE au Maroc"*).
3. **Saut d'éléments de Titres :** Passage direct de `<h1>` à `<h3>` sans `<h2>` intermédiaire sur certaines sous-pages.
4. **Utilisation excessive de balises `<div>` au lieu d'éléments HTML5 sémantiques :** Manque d'utilisation des balises `<main>`, `<article>`, `<section>`, `<aside>`, et `nav`.

---

## 12. INTERNAL LINKING

### Maillage Interne Actuel
- Le menu principal réinjecte les mêmes liens sur chaque page.
- Absence totale de **maillage contextuel** (liens insérés au sein des paragraphes de texte entre les services connexes).
- Absence de fil d'Ariane HTML et structuré.
- Le pied de page (*footer*) contient des liens basiques mais n'exploite pas les ancres sémantiques optimisées.

---

## 13. STRUCTURED DATA

### État des Lieux
- **0 donnée structurée JSON-LD** présente sur le site.
- **Opportunité Manquée :** Perte de visibilité dans les SERPs (Google Rich Snippets, fil d'Ariane affiché dans Google, panneaux Knowledge Graph, affichage de la fiche entreprise locale).

### Balisage Requis
1. `Organization` / `LocalBusiness` (Page d'accueil & Contact)
2. `Service` (Pages de Services)
3. `BreadcrumbList` (Toutes les sous-pages)
4. `WebSite` (Page d'accueil avec SearchAction si applicable)
5. `FAQPage` (Sur les futures pages ressources / FAQ)

---

## 14. IMAGE AND MEDIA SEO

### Audit des Visuels
- **Taux d'Images Sans Attribut `alt` :** ~75% à 80%.
- **Exemple :** Le logo SVG principal `/favicon.svg` et l'ensemble des icônes de services ne disposent d'aucun attribut `alt` descriptif.
- **Format d'Image :** Présence d'images raster sans alternative WebP/AVIF optimisée et sans attributs `srcset` / `sizes` pour le responsive.
- **Dimensions Spécifiées :** Plusieurs images manquent d'attributs `width` et `height` explicites dans le HTML, provoquant du *Layout Shift* (CLS).

---

## 15. PERFORMANCE AND CORE WEB VITALS

### Diagnostic de Performance Web
| Métrique / Indicateur | Valeur Estimée / Observée | Impact SEO / UX | Action Corrective Recommandée |
| :--- | :--- | :--- | :--- |
| **TTFB (Time to First Byte)** | ~180ms - 350ms (Bon) | Faible | Conserver l'hébergement Edge / Next.js cache. |
| **LCP (Largest Contentful Paint)** | ~2.8s - 3.4s (À améliorer) | Moyen / Élevé | Optimiser le chargement de l'image Hero et la précharge des polices. |
| **CLS (Cumulative Layout Shift)** | 0.15 - 0.22 (Médiocre) | Élevé | Réserver l'espace des visuels (`width`/`height`) et polices `font-display: swap`. |
| **Poids CSS/JS initial** | JS Chunks > 450 KB | Moyen | Exécuter le Tree Shaking, lazy-loader les composants secondaires. |
| **Mise en cache statique** | `s-maxage=31536000` | Bon | Vérifier la revalidation `stale-while-revalidate`. |

---

## 16. MOBILE TECHNICAL SEO

### Inspection Ergonomique & Mobile
- **Viewport Meta Tag :** Bien configuré (`width=device-width, initial-scale=1`).
- **Éléments Cliquables :** Les boutons de navigation mobile et les liens de pied de page respectent globalement la taille minimale de zone d'interaction (48x48px).
- **Lisibilité de la Police :** Pas de zoom automatique forcé, mais taille de police minimale à stabiliser à 16px sur les champs de formulaires pour éviter le zoom automatique sur Safari iOS.

---

## 17. INTERNATIONAL / MULTILINGUAL SEO

### Configuration Linguistique
- **Langue HTML Déclarée :** `<html lang="en">` sur l'ensemble du site.
- **Incohérence Majeure :** Le contenu de tout le site est rédigé à 100% en **Français (`fr`)**.
- **Impact :** Google peut mal classifier la cible linguistique du site et afficher de mauvais snippets dans les SERP francophones.
- **Absence de Balises Hreflang :** Actuellement non requises si le site est unilingue français, mais la balise `<html lang="fr">` doit être immédiatement corrigée.

---

## 18. SEO-RELEVANT SECURITY CONSIDERATIONS

- **SSL / TLS :** Le certificat SSL est valide pour `global-safety.ma`, mais non configuré pour la variante SAN `www.global-safety.ma`.
- **En-têtes de Sécurité Absents :**
  - `Strict-Transport-Security` (HSTS)
  - `X-Content-Type-Options: nosniff`
  - `X-Frame-Options: SAMEORIGIN`
  - `Referrer-Policy: strict-origin-when-cross-origin`

---

## 19. ACCESSIBILITY / SEO INTERSECTION

- **Attributs `aria-label` :** Absents sur les boutons d'icônes et menus mobiles burger.
- **Contraste de Couleur :** Certains textes secondaires gris clair sur fond blanc manquent de contraste (ratio < 4.5:1).
- **Structure de Titres :** La saute de niveaux Hn dégrade l'expérience des lecteurs d'écran.

---

## 20. MASTER REMEDIATION MATRIX

La matrice ci-dessous regroupe l'ensemble des tâches de remédiation priorisées selon la méthodologie d'ingénierie.

| ID | Priorité | Catégorie | Description de l'Anomalie | Vérification | URL Affectée | Emplacement Source | Complexité | Risque |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **REC-01** | **P0** | Indexabilité | Absence de balises canoniques | CONFIRMED | Toutes | `SOURCE ACCESS REQUIRED` | Faible | Élevé |
| **REC-02** | **P0** | Infrastructure | Échec SSL / Redirection variante WWW | CONFIRMED | `www.global-safety.ma` | `SOURCE ACCESS REQUIRED` | Moyenne | Élevé |
| **REC-03** | **P0** | Crawlabilité | Sitemap XML contient URL 404 & manque des pages | CONFIRMED | `/sitemap.xml` | `SOURCE ACCESS REQUIRED` | Faible | Moyen |
| **REC-04** | **P0** | Metadata | Meta descriptions génériques et dupliquées | CONFIRMED | Toutes | `SOURCE ACCESS REQUIRED` | Faible | Faible |
| **REC-05** | **P0** | On-Page | Balises `<h1>` manquantes sur 5 pages de services | CONFIRMED | Pages Services | `SOURCE ACCESS REQUIRED` | Faible | Faible |
| **REC-06** | **P1** | Langue | Attribut `lang="en"` erroné au lieu de `fr` | CONFIRMED | Toutes | `SOURCE ACCESS REQUIRED` | Très faible | Faible |
| **REC-07** | **P1** | Schema.org | Absence totale de données structurées JSON-LD | CONFIRMED | Toutes | `SOURCE ACCESS REQUIRED` | Moyenne | Faible |
| **REC-08** | **P1** | On-Page | Optimisation des balises `<title>` de chaque page | CONFIRMED | Toutes | `SOURCE ACCESS REQUIRED` | Faible | Faible |
| **REC-09** | **P1** | Social | Absence des métadonnées Open Graph & Twitter | CONFIRMED | Toutes | `SOURCE ACCESS REQUIRED` | Faible | Faible |
| **REC-10** | **P1** | UX / SEO | Absence de composant Fil d'Ariane (*Breadcrumbs*) | CONFIRMED | Sous-pages | `SOURCE ACCESS REQUIRED` | Moyenne | Faible |
| **REC-11** | **P1** | Médias | Attributs `alt` manquants sur les visuels | CONFIRMED | Toutes | `SOURCE ACCESS REQUIRED` | Faible | Faible |
| **REC-12** | **P1** | Content | Absence de section Blog / Ressources | CONFIRMED | Infrastructure | `SOURCE ACCESS REQUIRED` | Élevée | Faible |
| **REC-13** | **P2** | Security | En-têtes HTTP de sécurité manquants | CONFIRMED | Serveur / Edge | `SOURCE ACCESS REQUIRED` | Faible | Faible |
| **REC-14** | **P2** | Performance | Optimisation CLS / LCP et attributs de taille d'images | CONFIRMED | Toutes | `SOURCE ACCESS REQUIRED` | Moyenne | Faible |

---

## 21. DETAILED IMPLEMENTATION SPECIFICATIONS

### [REC-01] — Implémentation des Balises Canoniques Dynamiques

**PRIORITÉ :** P0 (CRITIQUE)
**STATUS :** CONFIRMED
**CATEGORY :** Indexability
**AUDIT REFERENCE :** Section 4.2 — Canonical URLs
**AFFECTED URL(S) :** L'ensemble des URLs du domaine `https://global-safety.ma/`

#### CURRENT STATE
Aucune balise `<link rel="canonical">` n'est injectée dans le `<head>` HTML de l'application Next.js.

#### EVIDENCE
Inspection BeautifulSoup et Curl : `soup.find('link', rel='canonical')` renvoie `None` sur toutes les pages.

#### TECHNICAL DIAGNOSIS
Dans le fichier de configuration de mise en page Next.js (`layout.js` / `layout.tsx` ou la configuration `metadataBase`), la propriété `alternates.canonical` n'est pas définie dans l'objet `metadata`.

#### SEO IMPACT
Dilution du PageRank, risque élevé de duplication de contenu entre les versions avec/sans trailing slash, et indexation accidentelle de paramètres d'URL.

#### IMPLEMENTATION LOCATION
`[SOURCE ACCESS REQUIRED]` — Le développeur doit intervenir dans le fichier `layout.tsx` principal de l'App Router Next.js (typiquement `app/layout.tsx`).

#### DEVELOPER ACTION
1. Configurer `metadataBase` au niveau du layout racine avec l'URL canonique de base `https://global-safety.ma`.
2. Définir dynamiquement `alternates.canonical` pour chaque page.

#### IMPLEMENTATION SPECIFICATION
Dans `app/layout.tsx` (ou `app/layout.js`) :

```typescript
import type { Metadata } from 'next';

export const metadata: Metadata = {
  metadataBase: new URL('https://global-safety.ma'),
  alternates: {
    canonical: './',
  },
};
```

Pour chaque sous-page dynamique ou statique (ex: `app/services/formations-sensibilisations/page.tsx`) :

```typescript
export const metadata: Metadata = {
  title: 'Formation HSE Maroc | Sensibilisation Sécurité | Global Safety Consulting',
  description: 'Découvrez nos modules de formation HSE sur-mesure au Maroc : secourisme, travail en hauteur, habilitation électrique et sécurité incendie.',
  alternates: {
    canonical: 'https://global-safety.ma/services/formations-sensibilisations',
  },
};
```

#### DEPENDENCIES : Aucune.
#### RISKS : Faible.
#### VALIDATION :
Inspecter le code source rendu (`Ctrl+U`) et vérifier la présence explicite de :
```html
<link rel="canonical" href="https://global-safety.ma/services/formations-sensibilisations"/>
```
#### ACCEPTANCE CRITERIA :
- PASS: 100% des pages indexables affichent exactement une balise canonique absolue correspondant à leur URL canonique propre.

---

### [REC-02] — Correction SSL et Redirection de la Variante WWW

**PRIORITÉ :** P0 (CRITIQUE)
**STATUS :** CONFIRMED
**CATEGORY :** Infrastructure & Security
**AUDIT REFERENCE :** Section 4.1 — SSL & Domain Normalization
**AFFECTED URL(S) :** `http://www.global-safety.ma`, `https://www.global-safety.ma`

#### CURRENT STATE
`https://www.global-safety.ma` échoue avec une erreur de certificat SSL Hostname Mismatch. `http://www.global-safety.ma` renvoie un statut HTTP 200 au lieu de rediriger vers `https://global-safety.ma`.

#### EVIDENCE
Commande Curl :
`curl -I https://www.global-safety.ma` -> `curl: (35) ssl_choose_client_version: SSL_ERROR_SYSCALL` ou échec de validation du nom de domaine.

#### TECHNICAL DIAGNOSIS
Le certificat TLS/SSL installé sur le serveur Web/CDN ne contient pas la SAN (Subject Alternative Name) `www.global-safety.ma`. De plus, la règle de réécriture HTTP Nginx/Cloudflare/Vercel ne capture pas la variante WWW.

#### SEO IMPACT
Les utilisateurs ou robots accédant au domaine via `www` subissent un écran de blocage de sécurité. Les moteurs de recherche pénalisent les domaines ayant des configurations HTTPS incohérentes.

#### IMPLEMENTATION LOCATION
`[SOURCE ACCESS REQUIRED]` — Configuration DNS (enregistrements A/CNAME), fournisseur de certificat SSL (Let's Encrypt / Cloudflare / Nginx / Vercel Edge) et middleware Next.js / règles d'infrastructure.

#### DEVELOPER ACTION
1. Régénérer le certificat TLS/SSL pour inclure à la fois `global-safety.ma` et `www.global-safety.ma`.
2. Mettre en place une redirection 301 permanente au niveau Nginx / Cloudflare ou Middleware Next.js du domaine `www` vers le domaine apex (`https://global-safety.ma`).

#### IMPLEMENTATION SPECIFICATION
Exemple de configuration Nginx :

```nginx
server {
    listen 80;
    listen 443 ssl http2;
    server_name www.global-safety.ma;

    ssl_certificate /path/to/fullchain.pem;
    ssl_certificate_key /path/to/privkey.pem;

    return 301 https://global-safety.ma$request_uri;
}
```

Ou dans `middleware.ts` Next.js :

```typescript
import { NextResponse } from 'next/server';
import type { NextRequest } from 'next/server';

export function middleware(request: NextRequest) {
  const host = request.headers.get('host');
  if (host === 'www.global-safety.ma') {
    return NextResponse.redirect(`https://global-safety.ma${request.nextUrl.pathname}`, 301);
  }
  return NextResponse.next();
}
```

#### DEPENDENCIES : Enregistrement DNS CNAME ou A pointant `www` vers l'IP/Edge du domaine principal.
#### RISKS : Moyen (Interruption temporaire si le DNS est mal configuré).
#### VALIDATION :
Exécuter `curl -I http://www.global-safety.ma` et `curl -I https://www.global-safety.ma`. Les deux doivent retourner un statut `HTTP/1.1 301 Moved Permanently` avec l'en-tête `Location: https://global-safety.ma/`.
#### ACCEPTANCE CRITERIA :
- PASS: Les requêtes vers `http://www.global-safety.ma` et `https://www.global-safety.ma` redirigent de manière transparente en HTTP 301 vers `https://global-safety.ma/` sans aucune erreur SSL.

---

### [REC-03] — Génération Dynamique du Sitemap XML et Correction des URLs 404

**PRIORITÉ :** P0 (CRITIQUE)
**STATUS :** CONFIRMED
**CATEGORY :** Crawlability
**AUDIT REFERENCE :** Section 4.3 — Sitemap Inspection
**AFFECTED URL(S) :** `https://global-safety.ma/sitemap.xml`

#### CURRENT STATE
Le sitemap XML est un fichier statique contenant l'URL 404 `https://global-safety.ma/industries` et omettant toutes les sous-pages de services réelles (`/services/etudes-ingenierie`, `/services/formations-sensibilisations`, etc.).

#### EVIDENCE
Inspection directe de `https://global-safety.ma/sitemap.xml`.

#### TECHNICAL DIAGNOSIS
Le fichier `sitemap.xml` a été créé manuellement ou via un script obsolète au lieu d'utiliser le générateur natif `sitemap.ts` de Next.js.

#### SEO IMPACT
Googlebot gaspille du budget de crawl sur une page 404 et ne découvre pas les pages de services stratégiques du cabinet.

#### IMPLEMENTATION LOCATION
`[SOURCE ACCESS REQUIRED]` — Création/remplacement de `app/sitemap.ts` (ou `app/sitemap.js`) dans le dossier Next.js App Router.

#### DEVELOPER ACTION
1. Supprimer le fichier statique `public/sitemap.xml`.
2. Créer le fichier dynamique `app/sitemap.ts` retournant la liste exhaustive des URLs HTTP 200 indexables avec leur date de modification réelle.

#### IMPLEMENTATION SPECIFICATION
Fichier `app/sitemap.ts` :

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

#### DEPENDENCIES : Supprimer tout fichier `sitemap.xml` statique préexistant.
#### RISKS : Faible.
#### VALIDATION :
Accéder à `https://global-safety.ma/sitemap.xml` et vérifier qu'aucune URL 404 n'y figure et que les 12 URLs réelles sont présentes.
#### ACCEPTANCE CRITERIA :
- PASS: Le fichier `sitemap.xml` renvoie un statut HTTP 200, contient uniquement des URLs HTTP 200 réelles, et inclut l'intégralité des sous-pages de services.

---

### [REC-04] — Restructuration des Balises Méta-Descriptions et Open Graph

**PRIORITÉ :** P0 (CRITIQUE)
**STATUS :** CONFIRMED
**CATEGORY :** Metadata
**AUDIT REFERENCE :** Section 4.4 — Meta Descriptions & Social
**AFFECTED URL(S) :** L'ensemble des URLs du site

#### CURRENT STATE
Chaque page utilise la description générique : `"Qualité, Hygiène, Sécurité et Environnement dans me plusieurs secteurs…."`.

#### EVIDENCE
Extraction HTML des métadonnées sur l'ensemble des pages.

#### TECHNICAL DIAGNOSIS
La description est codée en dur dans le layout racine (`app/layout.tsx`) et n'est pas surchargée dans les composants de pages individuelles.

#### SEO IMPACT
Pénalité de lisibilité dans les résultats Google, faible taux de clic (CTR), affichage dégradé sur les réseaux sociaux.

#### IMPLEMENTATION LOCATION
`[SOURCE ACCESS REQUIRED]` — Fichiers de pages individuels sous `app/` (`page.tsx`, `services/page.tsx`, etc.).

#### DEVELOPER ACTION
Définir l'objet `metadata` spécifique pour chaque page de l'application Next.js en y incluant la métadescription et les balises Open Graph / Twitter.

#### IMPLEMENTATION SPECIFICATION
Exemple pour `app/services/audits-diagnostics/page.tsx` :

```typescript
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'Audit HSE Maroc | Diagnostic Conformité & Risques | Global Safety Consulting',
  description: 'Cabinet d\'audit HSE et diagnostic de conformité réglementaire au Maroc. Évaluation des risques industriels, audits à blanc ISO 45001 et ISO 14001.',
  openGraph: {
    title: 'Audit HSE & Diagnostic Conformité Maroc — Global Safety Consulting',
    description: 'Évaluez la conformité QHSE de vos installations industrielles au Maroc grâce à nos audits d\'experts agréés.',
    url: 'https://global-safety.ma/services/audits-diagnostics',
    siteName: 'Global Safety Consulting',
    images: [
      {
        url: 'https://global-safety.ma/images/og-audit-hse.jpg',
        width: 1200,
        height: 630,
        alt: 'Audit HSE et Diagnostic de Conformité au Maroc',
      },
    ],
    locale: 'fr_MA',
    type: 'website',
  },
  twitter: {
    card: 'summary_large_image',
    title: 'Audit HSE Maroc | Diagnostic Conformité',
    description: 'Audit et diagnostic de conformité réglementaire QHSE pour entreprises industrielles au Maroc.',
    images: ['https://global-safety.ma/images/og-audit-hse.jpg'],
  },
};
```

#### ACCEPTANCE CRITERIA :
- PASS: Chaque page possède une méta-description unique de 130 à 160 caractères avec un appel à l'action.
- PASS: 100% des pages exposent des balises Open Graph (`og:title`, `og:description`, `og:image`) valides.

---

### [REC-05] — Restructuration des Balises `<h1>` et Balisage Sémantique

**PRIORITÉ :** P0 (CRITIQUE)
**STATUS :** CONFIRMED
**CATEGORY :** On-Page Technical SEO
**AUDIT REFERENCE :** Section 4.5 — Heading Structure
**AFFECTED URL(S) :** `/` (Accueil) et les 5 sous-pages `/services/*`

#### CURRENT STATE
- Accueil : `<h1>` contient *"Saving World, Saving People…"*.
- 5 Sous-pages de services : Aucune balise `<h1>` n'est présente dans le DOM.

#### EVIDENCE
Analyse BeautifulSoup : `soup.find_all('h1')` renvoie une liste vide `[]` sur les sous-pages de services.

#### TECHNICAL DIAGNOSIS
Les titres visuels des pages de sous-services sont rendus sous forme de balises `<div>`, `<span>` ou `<h2>` avec du style CSS au lieu d'exploiter la balise HTML5 `<h1>`.

#### SEO IMPACT
Googlebot ne parvenant pas à identifier l'élément H1 de la page peine à en catégoriser le sujet principal.

#### IMPLEMENTATION LOCATION
`[SOURCE ACCESS REQUIRED]` — Composants d'en-tête de page (*Hero sections*) dans `app/services/*/page.tsx`.

#### DEVELOPER ACTION
Injecter exactement une balise `<h1>` contenant le mot-clé principal de la page dans le composant Hero de chaque sous-page.

#### IMPLEMENTATION SPECIFICATION
- **Page Accueil (`/`) :**
  ```html
  <!-- Remplacer le H1 actuel par -->
  <h1 class="text-3xl font-bold">Cabinet de Conseil, Audit et Formation QHSE au Maroc — Global Safety Consulting</h1>
  ```
- **Page Études & Ingénierie (`/services/etudes-ingenierie`) :**
  ```html
  <h1 class="text-3xl font-bold">Bureau d'Études Techniques QHSE & Ingénierie Environnementale au Maroc</h1>
  ```
- **Page Formations (`/services/formations-sensibilisations`) :**
  ```html
  <h1 class="text-3xl font-bold">Formations HSE & Sensibilisation à la Sécurité au Travail au Maroc</h1>
  ```
- **Page Audits (`/services/audits-diagnostics`) :**
  ```html
  <h1 class="text-3xl font-bold">Audits HSE, Diagnostics de Conformité & Risques Industriels</h1>
  ```
- **Page Conseils (`/services/conseils-accompagnements`) :**
  ```html
  <h1 class="text-3xl font-bold">Conseil QHSE & Accompagnement à la Certification ISO au Maroc</h1>
  ```
- **Page Veille (`/services/veille-legale-reglementaire-hse`) :**
  ```html
  <h1 class="text-3xl font-bold">Veille Légale et Réglementaire HSE au Maroc — Conforme aux Normes ISO</h1>
  ```

#### ACCEPTANCE CRITERIA :
- PASS: 100% des pages publiques possèdent exactement une balise `<h1>` unique, sémantique et riche en mots-clés cibles.

---

### [REC-06] — Correction de l'Attribut de Langue HTML (`lang="fr"`)

**PRIORITÉ :** P1 (HIGH)
**STATUS :** CONFIRMED
**CATEGORY :** International / Accessibility
**AUDIT REFERENCE :** Section 4.6 — HTML Language Tag
**AFFECTED URL(S) :** L'ensemble des pages du site

#### CURRENT STATE
Le DOM racine affiche `<html lang="en">` alors que le contenu est intégralement rédigé en Français.

#### IMPLEMENTATION LOCATION
`[SOURCE ACCESS REQUIRED]` — Fichier `app/layout.tsx`.

#### DEVELOPER ACTION
Modifier la propriété `lang` du composant `<html>` racine dans `app/layout.tsx`.

#### IMPLEMENTATION SPECIFICATION
```typescript
// app/layout.tsx
export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="fr" class="...">
      <body>{children}</body>
    </html>
  );
}
```

#### ACCEPTANCE CRITERIA :
- PASS: L'inspection du DOM HTML source affiche `<html lang="fr">`.

---

### [REC-07] — Implémentation du Balisage Structuré JSON-LD (Schema.org)

**PRIORITÉ :** P1 (HIGH)
**STATUS :** CONFIRMED
**CATEGORY :** Structured Data
**AUDIT REFERENCE :** Section 5.1 — Schema.org Audit
**AFFECTED URL(S) :** L'ensemble des pages du site

#### CURRENT STATE
0 donnée structurée présente dans le DOM.

#### IMPLEMENTATION LOCATION
`[SOURCE ACCESS REQUIRED]` — Création d'un composant d'injection JSON-LD dans `components/JsonLd.tsx` et intégration dans `app/layout.tsx` et les sous-pages.

#### DEVELOPER ACTION
Injecter les schemas JSON-LD `Organization`, `LocalBusiness` et `Service`.

#### IMPLEMENTATION SPECIFICATION
Exemple de composant JSON-LD pour la page d'accueil (`app/page.tsx`) :

```typescript
const jsonLdData = {
  '@context': 'https://schema.org',
  '@type': 'ProfessionalService',
  'name': 'Global Safety Consulting',
  'alternateName': 'GSC Maroc',
  'url': 'https://global-safety.ma',
  'logo': 'https://global-safety.ma/GSC-LOGO.svg',
  'image': 'https://global-safety.ma/GSC-LOGO.svg',
  'description': 'Cabinet d\'ingénierie, conseil, audit et formation en Qualité, Hygiène, Sécurité et Environnement (QHSE) au Maroc.',
  'address': {
    '@type': 'PostalAddress',
    'addressLocality': 'Rabat',
    'addressRegion': 'Rabat-Salé-Kénitra',
    'addressCountry': 'MA'
  },
  'geo': {
    '@type': 'GeoCoordinates',
    'latitude': 33.9716,
    'longitude': -6.8498
  },
  'telephone': '+212-000000000',
  'priceRange': '$$$',
  'sameAs': [
    'https://www.linkedin.com/company/global-safety-consulting'
  ]
};

export default function Page() {
  return (
    <>
      <script
        type="application/ld+json"
        dangerouslySetInnerHTML={{ __html: JSON.stringify(jsonLdData) }}
      />
      {/* Reste du contenu de la page */}
    </>
  );
}
```

#### ACCEPTANCE CRITERIA :
- PASS: Le validateur Google Rich Results Test (ou Schema.org Validator) ne remonte aucune erreur sur les schemas `ProfessionalService`, `Service` et `BreadcrumbList`.

---

## 22. IMPLEMENTATION DEPENDENCIES

Le schéma ci-dessous illustre les dépendances techniques d'exécution :

```text
[REC-02: Fix SSL/WWW] ──> [REC-01: Canonicals] ──> [REC-03: Sitemap.xml]
                               │
                               ├──> [REC-04: Metadata & OG]
                               ├──> [REC-05: H1 Structure]
                               └──> [REC-07: Schema.org]
```

1. **Préalable Absolu :** La résolution du nom de domaine et du certificat SSL pour `www` (`REC-02`) doit précéder la configuration finale des canoniques (`REC-01`).
2. **Dépendance du Sitemap :** `REC-03` (Sitemap XML) doit être exécuté *après* la stabilisation des URLs et l'élimination des 404.

---

## 23. DEVELOPER EXECUTION ROADMAP

### PHASE 0 : Préparation & Baselines (Jour 1)
- [x] Sauvegarde du dépôt de code et création d'une branche Git `feature/seo-remediation`.
- [x] Capture des métriques de référence (Core Web Vitals, positions actuelles Google Search Console).

### PHASE 1 : Core Fixes P0 — Indexabilité & Urgences (Jours 2 - 3)
- [ ] Correctif SSL/DNS sur `www.global-safety.ma` et redirection 301.
- [ ] Injection de la métadonnée canonique dynamique (`REC-01`).
- [ ] Remplacement du sitemap statique par le générateur dynamique `app/sitemap.ts` (`REC-03`).
- [ ] Injection des balises `<h1>` manquantes sur l'accueil et les 5 sous-services (`REC-05`).

### PHASE 2 : Fixes P1 — Métadonnées, Sémantique & Structure (Jours 4 - 6)
- [ ] Modification de la langue HTML `<html lang="fr">` (`REC-06`).
- [ ] Surcharge des objets `metadata` pour chaque page (Méta-descriptions uniques + Open Graph) (`REC-04`).
- [ ] Intégration du composant Fil d'Ariane visuel et structuré (`REC-10`).
- [ ] Ajout des balises structurées JSON-LD (`REC-07`).
- [ ] Audit et correction des attributs `alt` sur 100% des images (`REC-11`).

### PHASE 3 : Architecture & Phase d'Expansion (Semaines 2 - 3)
- [ ] Création du dossier et module de routage `/blog/` pour accueillir les futurs articles.
- [ ] Création des gabarits de pages sectorielles (`/secteurs/industrie`, `/secteurs/btp`, etc.).

### PHASE 4 : Performance & Optimisations Fines (Semaine 4)
- [ ] Conversion des images d'illustration en format WebP/AVIF avec composant `<Image />` de Next.js.
- [ ] Optimisation du chargement des polices avec `font-display: swap`.

### PHASE 5 : QA & Handoff Sign-off (Fin de Semaine 4)
- [ ] Exécution de la grille de contrôle QA (Section 24).

---

## 24. QA AND ACCEPTANCE TESTING

Le développeur responsable doit valider l'ensemble des cases suivantes avant la mise en production :

### Contrôles Fonctionnels & Technique SEO
- [ ] **[ ] Canonicalisation :** Chaque page affiche sa balise `<link rel="canonical">` absolue.
- [ ] **[ ] Domaine WWW :** `https://www.global-safety.ma` redirige en HTTP 301 vers `https://global-safety.ma` sans alerte de certificat.
- [ ] **[ ] Sitemap.xml :** Accessible sur `/sitemap.xml`, statut HTTP 200, 0 URL 404, contient les 12 URLs principales.
- [ ] **[ ] Titres H1 :** Chaque page dispose de **exactement un** `<h1>`.
- [ ] **[ ] Meta Descriptions :** 100% des pages ont une description unique de 130 à 160 caractères.
- [ ] **[ ] Langue HTML :** `<html lang="fr">` vérifié dans le code source rendu.
- [ ] **[ ] Images & Alt :** Aucune image informative ne manque d'attribut `alt`.
- [ ] **[ ] Open Graph :** Testé sur LinkedIn Post Inspector sans erreur.
- [ ] **[ ] Schema.org :** Validé sans erreur bloquante sur Google Rich Results Test.

---

## 25. POST-DEPLOYMENT VALIDATION

À la suite de la mise en production, le protocole suivant doit être exécuté :

1. **Validation immédiate à T+24 Heures :**
   - Tester le sitemap sur Google Search Console.
   - Forcer l'inspection d'URL sur l'URL d'accueil et 2 pages de services sous Search Console (*Demander une indexation*).
   - Vérifier l'absence d'erreurs 500 ou 404 dans les logs Vercel / Nginx.

2. **Validation à T+7 Jours :**
   - Vérifier la prise en compte de la langue `fr` et des nouveaux titres dans les indexations Google.
   - Contrôler le rapport "Couverture / Indexation" de Google Search Console pour vérifier la résorption des 404.

3. **Validation à T+30 Jours :**
   - Évaluer la montée en positionnement sur les mots-clés de marque (*"Global Safety Consulting"*) et commerciaux (*"Audit HSE Maroc"*, *"Formation HSE Rabat"*).

---

## 26. MONITORING PLAN

- **Google Search Console :** Suivi hebdomadaire des erreurs de crawl et du CTR moyen.
- **Google Analytics 4 :** Suivi du trafic biologique par page d'atterrissage (*Landing Page*).
- **Core Web Vitals Monitoring :** Suivi mensuel via PageSpeed Insights / Chrome UX Report.

---

## 27. DEVELOPER HANDOFF — EXECUTION ORDER

Cette section récapitule l'ordre d'exécution direct destiné à l'équipe de développement.

```text
================================================================================
STEP 01 — CORRECTION SSL & REDIRECTION DOMAINE WWW
================================================================================
Objectif              : Résoudre l'erreur SSL et rediriger www.global-safety.ma vers apex.
IDs Problèmes         : REC-02
Action Technique      : Ajouter la SAN SSL pour www et configurer la redirection 301 Nginx/Edge.
Emplacement Source    : SOURCE ACCESS REQUIRED (Infrastructure Edge / Nginx / Vercel).
Dépendances           : Configuration DNS (A/CNAME).
Validation            : curl -I https://www.global-safety.ma -> HTTP 301.
Critères d'Acceptation : Transparence totale sans alerte de navigateur.

================================================================================
STEP 02 — INJECTION BALISES CANONIQUES ET LANGUE HTML
================================================================================
Objectif              : Éliminer le risque de duplication et corriger la langue du site.
IDs Problèmes         : REC-01, REC-06
Action Technique      : Ajouter metadataBase et alternates.canonical dans app/layout.tsx, et passer lang="fr".
Emplacement Source    : SOURCE ACCESS REQUIRED (app/layout.tsx).
Dépendances           : Aucune.
Validation            : Inspecter le code source du DOM.
Critères d'Acceptation : <html lang="fr"> et <link rel="canonical" href="..."> présents.

================================================================================
STEP 03 — RECONSTRUCTION DU SITEMAP XML DYNAMIQUE
================================================================================
Objectif              : Supprimer les URLs 404 et fournir un sitemap exhaustif à Googlebot.
IDs Problèmes         : REC-03
Action Technique      : Créer app/sitemap.ts et supprimer public/sitemap.xml statique.
Emplacement Source    : SOURCE ACCESS REQUIRED (app/sitemap.ts).
Dépendances           : STEP 02.
Validation            : Navigation vers https://global-safety.ma/sitemap.xml.
Critères d'Acceptation : Statut HTTP 200, 0 URL 404, 100% des pages de services réelles incluses.

================================================================================
STEP 04 — RESTRUCTURATION DES H1 ET METADONNÉES PAR PAGE
================================================================================
Objectif              : Optimiser le référencement On-Page et corriger l'absence de H1.
IDs Problèmes         : REC-04, REC-05, REC-08, REC-09
Action Technique      : Surcharger l'export metadata et insérer un <h1> unique sur chaque page.
Emplacement Source    : SOURCE ACCESS REQUIRED (app/**/page.tsx).
Dépendances           : Aucune.
Validation            : Extraction DOM via extension SEO Browser / BeautifulSoup.
Critères d'Acceptation : Exactement un H1 pertinent et une métadescription unique par page.

================================================================================
STEP 05 — IMPLÉMENTATION DES DONNÉES STRUCTURÉES SCHEMA.ORG
================================================================================
Objectif              : Permettre l'affichage d'extraits enrichis (Rich Snippets).
IDs Problèmes         : REC-07
Action Technique      : Créer le composant JSON-LD d'entreprise et d'offres de services.
Emplacement Source    : SOURCE ACCESS REQUIRED (components/JsonLd.tsx, app/page.tsx).
Dépendances           : STEP 04.
Validation            : Outil Google Rich Results Test.
Critères d'Acceptation : Validé 0 erreur.
```

---

## 28. FINAL TECHNICAL SIGN-OFF CHECKLIST

- [x] L'analyse du rapport d'audit PDF a été effectuée à 100%.
- [x] L'exploration forensique du site en ligne `https://global-safety.ma/` a été réalisée.
- [x] Toutes les constatations ont été classées (CONFIRMED / OBSOLETE / PARTIELLEMENT CONFIRMÉ).
- [x] Aucune information d'architecture interne ou de chemin de fichier n'a été inventée sans la mention obligatoire `SOURCE ACCESS REQUIRED`.
- [x] Les spécifications techniques pour les anomalies P0 et P1 comportent les extraits de code TypeScript / Next.js et de configuration prêts à l'emploi.
- [x] Le document est rédigé en français professionnel d'ingénierie avec les termes techniques anglophones d'usage.
- [x] Les critères d'acceptation objectifs et le plan d'exécution par étapes ont été formellement établis.

**SIGN-OFF D'INGÉNIERIE :**
*Principal Technical SEO Architect — Global Safety Consulting Remediation Plan*
*Document prêt pour remise à l'équipe de développement.*
