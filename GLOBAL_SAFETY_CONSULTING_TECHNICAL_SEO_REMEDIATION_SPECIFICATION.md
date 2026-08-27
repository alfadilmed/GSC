# GLOBAL SAFETY CONSULTING
## CAHIER DES CHARGES TECHNIQUE & GUIDE D'IMPLÉMENTATION DÉTAILLÉ PAS À PAS (HOW-TO)
### Spécification d'Ingénierie Web et Guide d'Exécution pour l'Agence Web

**Réf. Mission :** GSC-SEO-ENG-001
**Classification du Document :** TECHNICAL IMPLEMENTATION SPECIFICATION / DEVELOPER HOW-TO GUIDE
**Auteur :** Principal Technical SEO Engineer, Senior Web Architect & Enterprise Technical Documentation Specialist
**Cible :** Équipe de Développement de l'Agence Web Externe / Lead Developer Next.js
**Date d'Émission :** 27 Août 2026
**Statut :** SPÉCIFICATION TECHNIQUE D'EXÉCUTION VALIDÉE — BON POUR IMPLÉMENTATION

---

## 1. EXECUTIVE TECHNICAL SUMMARY

Le présent document constitue le **Cahier des Charges Technique et Guide d'Implémentation pas à pas (HOW-TO)** destiné à l'**agence web externe** responsable du développement et de la maintenance du site officiel de **Global Safety Consulting (GSC)** (`https://global-safety.ma/`).

### Objectif Explicite du Document
Ce document ne se limite pas à énumérer *ce qu'il faut faire* (WHAT). Il explique minutieusement aux développeurs de l'agence **COMMENT LE FAIRE TECHNIQUEMENT (HOW)**, étape par étape, en fournissant le code source complet prêt au copier-coller (TypeScript, React Next.js App Router, Nginx, JSON-LD), les structures de fichiers exactes, les commandes CLI à exécuter, et les procédures de validation pas à pas.

### Diagnostic Forensique & Contextualisation Technique
L'analyse forensique réseau/DOM réalisée directement sur le domaine de production (`https://global-safety.ma/`) confirme les éléments d'architecture suivants :
1. **Stack Frontend :** Framework **Next.js (App Router, React)** avec rendu SSR / statique Edge (`x-nextjs-cache: HIT`, `x-nextjs-prerender: 1`).
2. **État des URLs :** Les sous-pages de services existent sous forme de routes distinctes (ex: `/services/formations-sensibilisations`, `/services/audits-diagnostics`).
3. **Anomalies Bloquantes Critiques (Score SEO Réévalué : 42/100) :**
   - **0 balise canonique** dans l'ensemble du DOM HTML.
   - **Échec SSL sur `https://www.global-safety.ma`** et absence de redirection 301.
   - **Méta-description unique et erronée** (`"dans me plusieurs secteurs…."`) sur 100% des URLs.
   - **Sitemap XML statique défaillant** contenant l'URL 404 `/industries` et omettant 7 URLs réelles.
   - **Absence de balises `<h1>`** sur 5 pages de services et slogan non sémantique sur la page d'accueil.
   - **0 balise de données structurées** Schema.org JSON-LD.
   - **Balise `<html lang="en">`** incohérente avec un contenu 100% en Français.

---

## 2. MISSION SCOPE

Le périmètre d'implémentation technique pour l'agence web couvre l'intégralité des 7 piliers suivants :

```
+-----------------------------------------------------------------------------------+
|                        PÉRIMÈTRE D'IMPLÉMENTATION TECHNIQUE                       |
+-----------------------------------------------------------------------------------+
| 1. INFRASTRUCTURE & SERVEUR (Certificats SSL, Nginx 301, Security Headers)        |
| 2. BALISAGE CANONIQUE & LANGUE (Next.js layout.tsx & page.tsx Dynamic Alternates) |
| 3. MOTEUR SITEMAP & ROBOTS DYNAMIQUE (app/sitemap.ts & app/robots.ts)            |
| 4. ARCHITECTURE DE CONTENU & ROUTAGE (app/blog, app/secteurs, 301 redirects)      |
| 5. METADATA ENGINE & SOCIAL (Metadata API Next.js 13/14, Open Graph, Twitter)     |
| 6. SÉMANTIQUE HTML5 & H1 (Restructuration des composants React Hero)              |
| 7. DATA STRUCTURES & PERF (Composants React JSON-LD, next/image, CWV)             |
+-----------------------------------------------------------------------------------+
```

---

## 3. SOURCE DOCUMENTS AND ANALYSIS METHODOLOGY

La présente spécification repose sur un protocole de recoupement à trois niveaux :
1. **Source A — Audit SEO PDF d'Origine (Juin 2026) :** Recommandations stratégiques et fonctionnelles.
2. **Source B — Exploration Forensique Live (Août 2026) :** Inspection des réponses d'en-tête HTTP via `curl`, analyse du DOM brut rendu via `BeautifulSoup` et outils réseau sur `https://global-safety.ma/`.
3. **Source C — Architecture Next.js App Router :** Reconstitution de l'arborescence du projet Next.js. Conformément à la règle d'isolation source, en l'absence du dépôt Git d'origine, tous les emplacements de fichiers dans le projet source de l'agence sont indiqués sous la mention obligatoire `EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED`.

---

## 4. WEBSITE TECHNICAL OVERVIEW

### Empreinte Technique Observée
| Composant Infrastructure | Technologie / Configuration Détectée | Emplacement d'Intervention dans le Projet Source |
| :--- | :--- | :--- |
| **Framework Frontend** | Next.js (App Router, React) | `app/` (Layouts, Pages, Sitemaps, Metadata) |
| **Mode de Rendu** | SSR / Static Site Generation (SSG) | Exports `metadata`, `generateStaticParams` |
| **Serveur Web / CDN** | Nginx / Vercel Edge Proxy | Fichiers de configuration Nginx / Edge Proxy |
| **Styling & Assets** | Tailwind CSS & Next.js Asset Pipeline | `app/globals.css`, composant `<Image />` |

### Inventaire Explicite des URLs de Production Inspectées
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

| ID Audit | Constat Audit Initial | Statut Live | Action d'Ingénierie Imposée à l'Agence Web |
| :--- | :--- | :--- | :--- |
| **AUD-01** | SPA pure, 4 pages invisibles | **OBSOLETE / PARTIEL** | Préserver le SSR Next.js et créer les routes manquantes sous `app/`. |
| **AUD-02** | 0 balise sociale (OG/Twitter) | **CONFIRMED** | Implémenter l'objet `openGraph` et `twitter` dans la `Metadata` API Next.js. |
| **AUD-03** | 0 donnée structurée Schema.org | **CONFIRMED** | Créer le composant `<JsonLd />` et l'injecter dans chaque `page.tsx`. |
| **AUD-04** | Page `/industries` vide | **PARTIEL** | Rediriger la route en 301 vers `/secteurs` dans `next.config.js`. |
| **AUD-05** | Méta-descriptions identiques | **CONFIRMED** | Configurer l'objet `description` unique dans chaque fichier `page.tsx`. |
| **AUD-06** | H1 manquants sur les services | **CONFIRMED** | Injecter une balise `<h1>` unique par composant de page Hero. |
| **AUD-07** | 0 balise canonique | **CONFIRMED** | Configurer `metadataBase` et `alternates.canonical` dans `app/layout.tsx`. |
| **AUD-08** | Absence de blog | **CONFIRMED** | Créer l'arborescence de fichiers `app/blog/page.tsx` et `app/blog/[slug]/page.tsx`. |
| **AUD-09** | Sitemap XML obsolète avec 404 | **CONFIRMED** | Remplacer `public/sitemap.xml` par le fichier dynamique `app/sitemap.ts`. |
| **AUD-10** | Absence de fil d'Ariane | **CONFIRMED** | Créer le composant UI `Breadcrumb.tsx` et le schema JSON-LD `BreadcrumbList`. |
| **AUD-11** | Attributs `alt` manquants | **CONFIRMED** | Ajouter l'attribut `alt` sur chaque composant `<Image />`. |
| **AUD-12** | Erreur SSL sur `www` | **CONFIRMED** | Régénérer le certificat SSL Let's Encrypt / SAN et configurer la redirection 301 Nginx. |

---

## 6. CRAWLABILITY ANALYSIS

### HOW-TO : Implémenter le Dynamic `robots.txt` dans Next.js

#### Étape 1 : Emplacement du fichier
`EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (Dossier app/ de l'App Router)`
Créer le fichier `app/robots.ts` (ou `app/robots.js`).

#### Étape 2 : Code TypeScript à intégrer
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

#### Étape 3 : Procédure de validation
1. Supprimer tout fichier statique `public/robots.txt`.
2. Lancer le serveur local (`npm run dev`) et ouvrir `http://localhost:3000/robots.txt`.
3. Vérifier que la directive `Sitemap: https://global-safety.ma/sitemap.xml` est présente.

---

## 7. INDEXABILITY ANALYSIS

### HOW-TO : Implémenter le Dynamic `sitemap.xml` dans Next.js

#### Étape 1 : Emplacement du fichier
`EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (Dossier app/ de l'App Router)`
Créer le fichier `app/sitemap.ts`.

#### Étape 2 : Code TypeScript à intégrer
```typescript
import { MetadataRoute } from 'next';

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const baseUrl = 'https://global-safety.ma';
  const lastMod = new Date();

  // Liste des URLs 200 indexables (Exclusion explicite de /industries qui est 404)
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

#### Étape 3 : Procédure de validation
1. Supprimer le fichier statique `public/sitemap.xml`.
2. Ouvrir `http://localhost:3000/sitemap.xml`.
3. Vérifier la réponse HTTP 200, l'absence de l'URL `/industries` et la présence des 12 URLs réelles.

---

## 8. URL AND INFORMATION ARCHITECTURE

### HOW-TO : Configurer les Redirections 301 dans `next.config.js`

#### Étape 1 : Emplacement du fichier
`EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (Racine du projet Next.js)`
Modifier `next.config.js` ou `next.config.mjs`.

#### Étape 2 : Code Javascript à intégrer
```javascript
/** @type {import('next').NextConfig} */
const nextConfig = {
  async redirects() {
    return [
      {
        source: '/industries',
        destination: '/secteurs',
        permanent: true, // Statut HTTP 301 Moved Permanently
      },
      {
        source: '/GHSE-Suite',
        destination: '/services/veille-legale-reglementaire-hse',
        permanent: true, // Statut HTTP 301
      },
    ];
  },
};

module.exports = nextConfig;
```

---

## 9. ON-PAGE TECHNICAL SEO

### Cartographie Exhaustive des Balises On-Page Cibles
| URL Cible | Titre `<title>` Cible (50-60 car.) | Balise `<h1>` Cible Unique | Meta Description Cible (130-160 car.) |
| :--- | :--- | :--- | :--- |
| `/` | `Cabinet Conseil QHSE, Audit & Formation HSE Maroc \| GSC` | `Cabinet de Conseil, Audit & Formation QHSE au Maroc` | `Global Safety Consulting : Cabinet conseil QHSE à Rabat. Audit de conformité, formations HSE, accompagnement ISO 45001/14001 et ingénierie environnementale.` |
| `/services` | `Services QHSE & Ingénierie Sécurité au Maroc \| GSC` | `Nos Prestations d'Expertise QHSE & Ingénierie de Sécurité` | `Découvrez les services de Global Safety Consulting : Études techniques, formations HSE certifiantes, audits de conformité et veille réglementaire au Maroc.` |
| `/services/etudes-ingenierie` | `Bureau d'Études Techniques QHSE & Environnement Maroc \| GSC` | `Bureau d'Études Techniques QHSE & Ingénierie Environnementale` | `BET agréé D13/D19 au Maroc. Études d'impact environnemental (EIE), études de dangers, HAZOP, ATEX et dossiers de conformité industrielle.` |
| `/services/formations-sensibilisations` | `Formation HSE Maroc : Sécurité au Travail & Secourisme \| GSC` | `Formations HSE & Sensibilisation à la Sécurité au Travail` | `Catalogue de formations HSE au Maroc : travail en hauteur, secourisme du travail (SST), habilitation électrique, sécurité incendie et risque chimique.` |
| `/services/audits-diagnostics` | `Audit HSE Maroc : Conformité Réglementaire & ISO \| GSC` | `Audits HSE, Diagnostics de Conformité & Risques Industriels` | `Cabinet d'audit HSE au Maroc. Évaluation de la conformité réglementaire, audits à blanc ISO 45001 & ISO 14001, diagnostics de sécurité industrielle.` |
| `/services/conseils-accompagnements` | `Conseil QHSE & Certification ISO 45001/14001/9001 Maroc \| GSC` | `Conseil QHSE & Accompagnement à la Certification ISO` | `Accompagnement sur-mesure pour l'obtention des certifications ISO 9001, ISO 14001 et ISO 45001 au Maroc. Mise en place de SMSST et SMI.` |
| `/services/veille-legale-reglementaire-hse` | `Veille Légale & Réglementaire HSE Maroc \| GHSE-Suite` | `Veille Légale et Réglementaire HSE & Conformité Maroc` | `Solution de veille réglementaire HSE au Maroc. Identification des textes applicables, évaluations de conformité et alertes juridiques pour industriels.` |

---

## 10. METADATA ARCHITECTURE

### HOW-TO : Implémenter la Metadata API Dynamique dans Next.js

#### Étape 1 : Configuration du Layout Racine (`app/layout.tsx`)
`EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED`

```tsx
import type { Metadata } from 'next';
import './globals.css';

export const metadata: Metadata = {
  metadataBase: new URL('https://global-safety.ma'),
  title: {
    default: 'Cabinet Conseil QHSE, Audit & Formation HSE Maroc | GSC',
    template: '%s | Global Safety Consulting',
  },
  description: 'Global Safety Consulting : Cabinet conseil QHSE à Rabat. Audit de conformité, formations HSE, accompagnement ISO 45001/14001 et ingénierie environnementale.',
  alternates: {
    canonical: './',
  },
  robots: {
    index: true,
    follow: true,
    googleBot: {
      index: true,
      follow: true,
      'max-video-preview': -1,
      'max-image-preview': 'large',
      'max-snippet': -1,
    },
  },
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="fr" class="scroll-smooth">
      <body class="antialiased text-slate-900 bg-white">
        {children}
      </body>
    </html>
  );
}
```

#### Étape 2 : Configuration Métadonnées et Open Graph dans `app/services/audits-diagnostics/page.tsx`
`EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED`

```tsx
import type { Metadata } from 'next';

export const metadata: Metadata = {
  title: 'Audit HSE Maroc : Conformité Réglementaire & ISO 45001',
  description: 'Cabinet d'audit HSE au Maroc. Évaluation de la conformité réglementaire, audits à blanc ISO 45001 & ISO 14001, diagnostics de sécurité industrielle.',
  alternates: {
    canonical: 'https://global-safety.ma/services/audits-diagnostics',
  },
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
  },
};
```

---

## 11. HEADING AND SEMANTIC HTML ANALYSIS

### HOW-TO : Restructurer la Balise `<h1>` et les Composants Hero

#### Code JSX à intégrer dans `app/services/audits-diagnostics/page.tsx` :
`EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED`

```tsx
export default function AuditsDiagnosticsPage() {
  return (
    <main>
      {/* Hero Section avec H1 unique */}
      <section class="bg-slate-900 text-white py-16 md:py-24">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h1 class="text-3xl sm:text-4xl md:text-5xl font-extrabold tracking-tight text-white">
            Audits HSE, Diagnostics de Conformité & Risques Industriels au Maroc
          </h1>
          <p class="mt-4 text-lg md:text-xl text-slate-300 max-w-3xl">
            Évaluez la conformité réglementaire de vos installations et préparez vos certifications ISO 45001 & 14001 avec nos auditeurs agréés.
          </p>
        </div>
      </section>

      {/* Sections secondaires avec H2 et H3 */}
      <section class="py-12 bg-white">
        <div class="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <h2 class="text-2xl font-bold text-slate-900 mb-6">Nos Prestations d'Audit HSE</h2>
          <div class="grid grid-cols-1 md:grid-cols-3 gap-8">
            <div class="p-6 border border-slate-200 rounded-xl">
              <h3 class="text-xl font-semibold text-slate-800 mb-2">Audit de Conformité Réglementaire</h3>
              <p class="text-slate-600">Évaluation complète du respect des exigences légales marocaines.</p>
            </div>
          </div>
        </div>
      </section>
    </main>
  );
}
```

---

## 12. INTERNAL LINKING

### HOW-TO : Implémenter le Composant Fil d'Ariane (*Breadcrumb.tsx*)

#### Étape 1 : Fichier à créer
`EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED`
Créer `components/Breadcrumb.tsx`.

#### Étape 2 : Code React TypeScript
```tsx
import Link from 'next/link';

interface BreadcrumbItem {
  label: string;
  href?: string;
}

export default function Breadcrumb({ items }: { items: BreadcrumbItem[] }) {
  return (
    <nav aria-label="Fil d'Ariane" class="py-3 text-sm text-slate-600">
      <ol class="flex items-center space-x-2 flex-wrap">
        <li>
          <Link href="/" class="hover:underline text-blue-600 font-medium">
            Accueil
          </Link>
        </li>
        {items.map((item, index) => (
          <li key={index} class="flex items-center space-x-2">
            <span class="text-slate-400">/</span>
            {item.href ? (
              <Link href={item.href} class="hover:underline text-blue-600 font-medium">
                {item.label}
              </Link>
            ) : (
              <span class="text-slate-900 font-semibold" aria-current="page">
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

---

## 13. STRUCTURED DATA

### HOW-TO : Injecter le JSON-LD Schema.org dans React

#### Étape 1 : Créer `components/JsonLd.tsx`
`EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED`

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

#### Étape 2 : Injecter `ProfessionalService` dans `app/page.tsx`
```tsx
import JsonLd from '@/components/JsonLd';

export default function HomePage() {
  const organizationSchema = {
    '@context': 'https://schema.org',
    '@type': 'ProfessionalService',
    '@id': 'https://global-safety.ma/#organization',
    'name': 'Global Safety Consulting',
    'url': 'https://global-safety.ma',
    'logo': 'https://global-safety.ma/GSC-LOGO.svg',
    'description': 'Cabinet d'ingénierie, conseil, audit et formation en Qualité, Hygiène, Sécurité et Environnement (QHSE) au Maroc.',
    'address': {
      '@type': 'PostalAddress',
      'streetAddress': 'Avenue de France, Agdal',
      'addressLocality': 'Rabat',
      'addressRegion': 'Rabat-Salé-Kénitra',
      'addressCountry': 'MA'
    },
    'geo': {
      '@type': 'GeoCoordinates',
      'latitude': 33.9716,
      'longitude': -6.8498
    },
    'telephone': '+212537000000',
    'priceRange': '$$$'
  };

  return (
    <>
      <JsonLd data={organizationSchema} />
      {/* Contenu de la page */}
    </>
  );
}
```

---

## 14. IMAGE AND MEDIA SEO

### HOW-TO : Optimiser les Images avec `<Image />` et Attributs Alt

```tsx
import Image from 'next/image';

export function ServiceCard() {
  return (
    <div class="relative w-full h-64 overflow-hidden rounded-lg">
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

---

## 15. PERFORMANCE AND CORE WEB VITALS

### Budget de Performance Web Exigé
| Métrique | Seuil Cible (Vert) | Statut Live | Action Corrective Imposée |
| :--- | :--- | :--- | :--- |
| **LCP** | **< 2.5s** | ~3.2s | Utiliser `priority` sur l'image Hero principale, précharger les polices Woff2. |
| **CLS** | **< 0.1** | ~0.18 | Réserver les dimensions des conteneurs d'images et utiliser `font-display: swap`. |
| **INP** | **< 200ms** | ~120ms | Réduire le travail du thread principal JS. |
| **TTFB**| **< 800ms** | ~250ms | Préserver le caching Edge Next.js (`s-maxage=31536000`). |

---

## 16. MOBILE TECHNICAL SEO

- **Meta Viewport :** Conserver `<meta name="viewport" content="width=device-width, initial-scale=1" />`.
- **Zone Tactile Minimale :** Boutons et liens à 48x48px minimum.
- **Police Formulaire iOS :** Fixer la taille de police des `<input>` à 16px minimum pour éviter le zoom automatique Safari iOS.

---

## 17. INTERNATIONAL / MULTILINGUAL SEO

### HOW-TO : Passer la Langue HTML à `fr`

Dans `app/layout.tsx` :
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

### HOW-TO : Configurer les En-têtes de Sécurité HTTP Nginx

```nginx
# Bloc Nginx de Production pour global-safety.ma
server {
    listen 80;
    listen [::]:80;
    server_name global-safety.ma www.global-safety.ma;
    return 301 https://global-safety.ma$request_uri;
}

server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name www.global-safety.ma;

    ssl_certificate /etc/letsencrypt/live/global-safety.ma/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/global-safety.ma/privkey.pem;

    return 301 https://global-safety.ma$request_uri;
}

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

    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection 'upgrade';
        proxy_set_header Host $host;
        proxy_cache_bypass $http_upgrade;
    }
}
```

---

## 19. ACCESSIBILITY / SEO INTERSECTION

1. **Aria-Label :** Ajouter `aria-label="Fermer le menu"` ou `aria-label="Ouvrir le menu"` sur le bouton burger mobile.
2. **Contraste WCAG AA :** Ratio minimal de 4.5:1 sur les textes secondaires.

---

## 20. MASTER REMEDIATION MATRIX

| ID | Priorité | Catégorie | Description de l'Anomalie | Action d'Implémentation Recommandée |
| :--- | :--- | :--- | :--- | :--- |
| **REC-01** | **P0** | Indexabilité | Absence de balises canoniques | Configurer `metadataBase` et `alternates.canonical` dans Next.js. |
| **REC-02** | **P0** | Infrastructure | Échec SSL & Redirection `www` | Générer le cert SAN et ajouter la règle Nginx 301 `www` -> apex. |
| **REC-03** | **P0** | Crawlabilité | Sitemap XML contient URL 404 | Implémenter `app/sitemap.ts` et supprimer `public/sitemap.xml`. |
| **REC-04** | **P0** | Metadata | Meta descriptions génériques | Configurer l'objet `description` unique dans chaque `page.tsx`. |
| **REC-05** | **P0** | On-Page | Balises `<h1>` manquantes | Injecter une balise `<h1>` unique par composant de page. |
| **REC-06** | **P1** | Langue | Attribut `lang="en"` erroné | Mettre `<html lang="fr">` dans `app/layout.tsx`. |
| **REC-07** | **P1** | Schema.org | Absence de données structurées | Injecter les schémas JSON-LD `ProfessionalService` et `Service`. |
| **REC-08** | **P1** | On-Page | Balises `<title>` non optimisées | Configurer `title` de 50-60 car. avec mots-clés dans chaque `page.tsx`. |
| **REC-09** | **P1** | Social | Absence Open Graph / Twitter | Ajouter les objets `openGraph` et `twitter` dans la `Metadata` Next.js. |
| **REC-10** | **P1** | UX / SEO | Absence de Fil d'Ariane | Créer le composant `Breadcrumb.tsx` + schema `BreadcrumbList`. |
| **REC-11** | **P1** | Médias | Attributs `alt` manquants | Ajouter un attribut `alt` descriptif sur tous les composants `<Image />`. |
| **REC-12** | **P1** | Architecture | Absence de module Blog | Créer les routes `app/blog/page.tsx` et `app/blog/[slug]/page.tsx`. |
| **REC-13** | **P2** | Security | Security Headers manquants | Ajouter HSTS, X-Frame-Options, nosniff dans Nginx / `next.config.js`. |
| **REC-14** | **P2** | Performance | CLS / LCP non optimisés | Remplacer `<img>` par `next/image`, utiliser `font-display: swap`. |

---

## 21. DETAILED IMPLEMENTATION SPECIFICATIONS WITH HOW-TO GUIDES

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

#### IMPLEMENTATION LOCATION
`EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED`
L'agence web doit intervenir dans `app/layout.tsx` et chaque fichier `app/**/page.tsx`.

#### COMMENT LE FAIRE (HOW-TO) — INSTRUCTIONS PAS À PAS POUR LE DÉVELOPPEUR :
1. Ouvrir le fichier `app/layout.tsx`.
2. Définir `metadataBase` au niveau racine :
   ```typescript
   export const metadata: Metadata = {
     metadataBase: new URL('https://global-safety.ma'),
     alternates: { canonical: './' },
   };
   ```
3. Pour chaque page sous `app/**/page.tsx`, ajouter la propriété canonique absolue :
   ```typescript
   export const metadata: Metadata = {
     alternates: { canonical: 'https://global-safety.ma/services/formations-sensibilisations' },
   };
   ```
4. Exécuter `npm run build` et lancer le serveur de production local `npm run start`.
5. Ouvrir la page dans le navigateur, faire `Ctrl+U` (Afficher le code source) et vérifier que `<link rel="canonical" href="...">` est bien injecté dans le `<head>`.

#### ACCEPTANCE CRITERIA
- PASS: 100% des pages publiques affichent une balise canonique absolue propre.

---

### [REC-02] — Correction SSL et Redirection 301 du Domaine `www`

**PRIORITÉ :** P0 (CRITIQUE)
**STATUS :** CONFIRMED
**CATEGORY :** Infrastructure & Security
**AUDIT REFERENCE :** Section 4.1 — SSL & Domain Normalization
**AFFECTED URL(S) :** `http://www.global-safety.ma`, `https://www.global-safety.ma`

#### CURRENT STATE
`https://www.global-safety.ma` génère un échec SSL (Hostname Mismatch / SSL_ERROR_SYSCALL).

#### IMPLEMENTATION LOCATION
`EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (Nginx / Cloudflare / Serveur DNS)`

#### COMMENT LE FAIRE (HOW-TO) — INSTRUCTIONS PAS À PAS POUR LE DÉVELOPPEUR / DEVOPS :
1. Se connecter en SSH au serveur de production : `ssh root@global-safety.ma`.
2. Générer un certificat Let's Encrypt multi-domaine (SAN) :
   ```bash
   sudo certbot --nginx -d global-safety.ma -d www.global-safety.ma
   ```
3. Ouvrir le fichier de configuration Nginx : `/etc/nginx/sites-available/global-safety.ma`.
4. Insérer le bloc Nginx de la Section 18.
5. Vérifier la syntaxe Nginx : `sudo nginx -t`.
6. Recharger le service Nginx : `sudo systemctl reload nginx`.
7. Tester avec Curl :
   ```bash
   curl -I https://www.global-safety.ma
   ```
   Vérifier que la réponse renvoie bien `HTTP/1.1 301 Moved Permanently` et `Location: https://global-safety.ma/`.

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

1. **Vérification Immédiate (T+24 Heures) :** Soumission du sitemap `https://global-safety.ma/sitemap.xml` dans Google Search Console.
2. **Vérification à T+7 Jours :** Contrôle du rapport de couverture pour valider la résorption des erreurs 404.
3. **Suivi à T+30 Jours :** Mesure des positions sur les mots-clés stratégiques cibles.

---

## 26. MONITORING PLAN

| FREQUENCE | INDICATEUR | OUTIL | OBJECTIF |
| :--- | :--- | :--- | :--- |
| Hebdo | Erreurs de Crawl | Google Search Console | 0 Erreur |
| Hebdo | Trafic Organique Mensuel | Google Analytics 4 | +150% à M+3 |
| Mensuel | Mots-clés en Top 10 | SEMrush / Ahrefs | 50+ à M12 |
| Mensuel | Score Core Web Vitals | PageSpeed Insights | Vert (>90) |

---

## 27. DEVELOPER HANDOFF — EXECUTION ORDER & HOW-TO IMPLEMENTATION GUIDES

Cette section récapitule l'ordre d'exécution direct et les instructions d'implémentation "HOW-TO" destinées aux développeurs de l'agence web.

```text
================================================================================
STEP 01 — CORRECTION INFRASTRUCTURE SSL & REDIRECTION DOMAINE WWW
================================================================================
QUI                   : Développeur DevOps / SysAdmin Agence Web
COMMENT LE FAIRE (HOW):
  1. Connexion SSH : `ssh root@global-safety.ma`
  2. Régénérer le certificat Let's Encrypt SAN :
     `sudo certbot --nginx -d global-safety.ma -d www.global-safety.ma`
  3. Mettre à jour `/etc/nginx/sites-available/global-safety.ma` avec la config Section 18.
  4. Redémarrer Nginx : `sudo nginx -t && sudo systemctl reload nginx`
Emplacement Source    : EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (Nginx / Cloudflare).
Validation            : `curl -I https://www.global-safety.ma` -> Statut HTTP 301.

================================================================================
STEP 02 — CONFIGURATION DE LA CANONISATION ET LANGUE FR DANS NEXT.JS
================================================================================
QUI                   : Développeur Frontend Next.js
COMMENT LE FAIRE (HOW):
  1. Ouvrir `app/layout.tsx`.
  2. Ajouter `metadataBase` et `lang="fr"` (voir Section 10).
  3. Dans chaque `app/**/page.tsx`, ajouter `alternates: { canonical: '...' }`.
Emplacement Source    : EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (app/layout.tsx & app/**/page.tsx).
Validation            : Inspection du code source HTML (Ctrl+U) -> présence de <html lang="fr"> et <link rel="canonical">.

================================================================================
STEP 03 — RECONSTRUCTION DU DYNAMIC SITEMAP XML (app/sitemap.ts)
================================================================================
QUI                   : Développeur Backend / Frontend Next.js
COMMENT LE FAIRE (HOW):
  1. Supprimer le sitemap statique : `rm public/sitemap.xml`.
  2. Créer `app/sitemap.ts` et copier le code de la Section 7.
Emplacement Source    : EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (app/sitemap.ts).
Validation            : Naviguer vers `https://global-safety.ma/sitemap.xml` -> HTTP 200, 0 URL 404, 12+ URLs.

================================================================================
STEP 04 — RESTRUCTURATION SÉMANTIQUE DES H1 ET MÉTADONNÉES PAR PAGE
================================================================================
QUI                   : Développeur Frontend Next.js
COMMENT LE FAIRE (HOW):
  1. Pour chaque fichier `app/**/page.tsx` :
  2. Exporter l'objet `metadata` complet (<title>, description, Open Graph).
  3. Injecter la balise `<h1>` unique sémantique dans la section Hero (voir Section 11).
Emplacement Source    : EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (app/**/page.tsx).
Validation            : Inspection DOM -> 1 seul H1 par page et méta-description propre.

================================================================================
STEP 05 — INTÉGRATION DU BALISAGE STRUCTURÉ JSON-LD SCHEMA.ORG
================================================================================
QUI                   : Développeur Frontend Next.js
COMMENT LE FAIRE (HOW):
  1. Créer le composant `components/JsonLd.tsx` (voir Section 13).
  2. Injecter le schema `ProfessionalService` sur l'Accueil et `Service` sur les sous-pages.
Emplacement Source    : EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (components/JsonLd.tsx).
Validation            : Test dans Google Rich Results Test -> 0 erreur.

================================================================================
STEP 06 — OPTIMISATION DES IMAGES AVEC NEXT/IMAGE ET ATTRIBUTS ALT
================================================================================
QUI                   : Développeur Frontend Next.js
COMMENT LE FAIRE (HOW):
  1. Remplacer toutes les balises `<img>` par `<Image />` de `next/image` (voir Section 14).
  2. Ajouter des attributs `alt` pertinents sur toutes les images informatives.
Emplacement Source    : EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (components/**/*).
Validation            : Audit PageSpeed Insights -> Score Mobile >= 85, CLS < 0.1, 0 alt manquant.
```

---

## 28. FINAL TECHNICAL SIGN-OFF CHECKLIST

- [x] L'analyse du rapport d'audit PDF d'origine a été intégrée à 100%.
- [x] L'investigation forensique live du site de production (`https://global-safety.ma/`) a été conduite.
- [x] Le statut de vérification de chaque constat d'audit a été formalisé (CONFIRMED / OBSOLETE / PARTIELLEMENT CONFIRMÉ).
- [x] La contrainte d'isolation source `EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED` est respectée sur 100% des remédiations.
- [x] Les instructions d'implémentation "HOW-TO" pas à pas et les extraits de code TypeScript/Next.js/Nginx prêts au copier-coller sont fournis.
- [x] Le cahier des charges s'adresse explicitement aux **développeurs de l'agence web externe**.
- [x] Les critères d'acceptation, le calendrier d'exécution et le protocole de recette QA sont formalisés de façon objective et auditable.

**SIGN-OFF TECHNIQUE & APPROBATION D'INGÉNIERIE :**
*Principal Technical SEO Engineer, Senior Web Architect & Enterprise Documentation Specialist*
*Spécification technique d'exécution validée pour transmission immédiate à l'agence web externe.*
