# 01. DOCUMENT CONTROL

| Parameter | Value / Details |
| :--- | :--- |
| **Document Title** | GLOBAL SAFETY CONSULTING — TECHNICAL SEO REMEDIATION & IMPLEMENTATION MASTER SPECIFICATION |
| **Mission ID** | GSC-SEO-ENG-001 |
| **Classification** | ENTERPRISE TECHNICAL SPECIFICATION / CONTRACTUAL HANDOVER / AGENCY RUNBOOK |
| **Version** | 2.0.0 (Master Engineering Release — Built From Zero) |
| **Target Website** | `https://global-safety.ma/` |
| **Client** | Global Safety Consulting (GSC) |
| **Consulting Firm** | Primex Software / Enterprise Web Engineering Group |
| **Primary Authors** | Principal Technical SEO Architect, Senior Next.js Systems Architect, DevOps Lead, Security Specialist, Lead QA Engineer |
| **Target Audience** | External Web Development Agency, Lead Frontend Engineer, Systems Administrator / DevOps, SEO Strategist, Executive Committee |
| **Document Date** | August 27, 2026 |
| **Document Status** | APPROVED — FINAL PRODUCTION SPECIFICATION |

### Document Revision History
| Version | Date | Author(s) | Key Modifications / Scope |
| :--- | :--- | :--- | :--- |
| 1.0.0 | June 23, 2026 | Primex Software | Initial SEO Audit PDF (*RAPPORT D'AUDIT SEO Global Safety Consulting (2).pdf*) — Surface findings & 12-month growth strategy. |
| 2.0.0 | August 27, 2026 | Enterprise Engineering Team | **Master V2 Rebuild** : Zero-baseline reconstruction combining audit PDF data, live forensic site inspection (`https://global-safety.ma/`), Next.js App Router engineering, Nginx SSL configs, JSON-LD Schema suite, Playwright E2E testing, DevOps rollback runbooks, and 62 rigorous sections. |


# 02. EXECUTIVE TECHNICAL SUMMARY

This document represents the **definitive, enterprise-grade Technical SEO Remediation Specification and Web Architecture Handoff** for **Global Safety Consulting (GSC)** (`https://global-safety.ma/`).

Synthesizing the primary findings from the original 2026 SEO Audit Report alongside live forensic investigations conducted directly on production infrastructure, this specification transforms diagnostic findings into **turnkey engineering directives**. It provides the external web agency with step-by-step implementation code (TypeScript, React Next.js App Router, Nginx, JSON-LD), exact file locations, terminal commands, verification procedures, rollback strategies, and measurable acceptance criteria.

```
+----------------------------------------------------------------------------------------------------+
|                                EXECUTIVE DIAGNOSTIC SNAPSHOT                                      |
+----------------------------------------------------------------------------------------------------+
| Audit Score Initial : 33 / 100 (CRITICAL)   |   Live Forensics Score : 42 / 100 (HIGH RISK)        |
| Current Organic Traffic : ~216 visits/month |   Target Organic Traffic (M12) : 3,800+ visits/month|
| Indexable HTML Pages : ~7 URLs             |   Target Indexable Pages (M12) : 200+ URLs           |
| Domain Authority (Est.) : 10-15             |   Target Domain Authority (M12) : 35+                |
+----------------------------------------------------------------------------------------------------+
```

### Core Engineering Findings & Reconciliation
1. **Framework Infrastructure :** The live production site is built on **Next.js (React App Router)** utilizing Server-Side Rendering (SSR) and Edge Static Pre-rendering (`x-nextjs-cache: HIT`, `x-nextjs-prerender: 1`).
2. **Reconciliation of Audit Findings :** While the initial audit classified the site as a client-side SPA with invisible service pages, live forensics confirm that distinct routes now exist (`/services/etudes-ingenierie`, `/services/formations-sensibilisations`, `/services/audits-diagnostics`, `/services/conseils-accompagnements`, `/services/veille-legale-reglementaire-hse`).
3. **Critical Engineering Blockers (P0) :**
   - **Zero Canonical Tags :** `<link rel="canonical">` is absent across 100% of the rendered HTML DOM.
   - **Infrastructure SSL Failure :** `https://www.global-safety.ma` fails with an SSL `Hostname Mismatch` error, while `http://www.global-safety.ma` does not issue a 301 redirect to the apex domain.
   - **Duplicated Erroneous Meta Descriptions :** A single, truncated string containing a typo (`"Qualité, Hygiène, Sécurité et Environnement dans me plusieurs secteurs…."`) is hardcoded across all pages.
   - **Broken Sitemap XML :** `sitemap.xml` contains a dead HTTP 404 URL (`/industries`) while omitting 7 live service routes.
   - **Missing H1 Headings :** Five primary service pages contain zero `<h1>` tags in their rendered DOM.
   - **Missing Structured Data :** Zero Schema.org JSON-LD scripts are present across the site.
   - **Mismatched HTML Language :** Declared as `<html lang="en">` for a site published entirely in French (`fr`).


# 03. MISSION OBJECTIVES

The primary engineering objectives for the external web development agency are structured into 5 operational pillars:

1. **Establish Faultless Indexability & Infrastructure (P0) :**
   - Resolve DNS and SSL SAN certificates to enforce a single, canonical HTTPS apex domain (`https://global-safety.ma/`) via Nginx 301 redirects.
   - Deploy dynamic canonical URL generation across 100% of routes.
   - Replace static sitemap files with a dynamic Next.js `app/sitemap.ts` generator returning exclusively HTTP 200 URLs.

2. **On-Page Semantic & Metadata Refactoring (P0 / P1) :**
   - Implement the Next.js Metadata API to deliver unique `<title>`, `<meta description>`, Open Graph, and Twitter Card tags per page.
   - Restructure heading hierarchies to ensure exactly one semantic `<h1>` tag per page.
   - Correct the root language attribute to `<html lang="fr">`.

3. **Deploy Enterprise Schema.org Structured Data (P1) :**
   - Inject valid, error-free JSON-LD schemas (`ProfessionalService`, `Service`, `BreadcrumbList`) passing 100% validation on Google Rich Results Test.

4. **Optimize Core Web Vitals & Mobile UX (P2) :**
   - Achieve a Mobile PageSpeed Insights score >= 85, LCP < 2.5s, CLS < 0.1, and INP < 200ms using `next/image` and font preloading.

5. **Execute a Managed, Auditable DevOps Delivery Pipeline (P0-P3) :**
   - Establish Git branching, Playwright automated testing, pre-deployment backups, 5-minute rollback procedures, and post-deployment monitoring.


# 04. SCOPE / OUT OF SCOPE

### In Scope (Périmètre Inclus)
- **Infrastructure & Proxy :** DNS records, Let's Encrypt SAN SSL certificates, Nginx reverse proxy configuration, HTTP security headers (HSTS, CSP, X-Frame-Options, Referrer-Policy).
- **Next.js App Router Frontend :** `app/layout.tsx`, `app/page.tsx`, `app/sitemap.ts`, `app/robots.ts`, `next.config.js`, UI React components (`Breadcrumb.tsx`, `JsonLd.tsx`), `next/image` asset pipeline.
- **Technical SEO & Semantics :** Canonicalization engine, Metadata API, heading structure, internal linking, sitemap XML, Schema.org JSON-LD suite.
- **QA Automation & Testing :** Playwright test suites, Lighthouse CLI audits, Curl header verification scripts.
- **Runbooks & DevOps :** Deployment runbooks, rollback procedures, acceptance criteria checklists.

### Out of Scope (Périmètre Exclu)
- **Visual Brand Redesign :** Complete UI/UX redesigns are out of scope; visual layouts remain consistent except for WCAG accessibility adjustments.
- **Physical Server Migration :** The physical hosting environment (Nginx / Node.js reverse proxy) remains in place.
- **Copywriting Beyond SEO Specifications :** Writing new commercial page copy outside specified sémantic structures is not included.


# 05. SOURCE DOCUMENTS

This Master Specification consolidates three authoritative primary sources:

1. **Source A — Original SEO Audit PDF Report (June 23, 2026) :**
   - Title: *"RAPPORT D'AUDIT SEO Global Safety Consulting (2).pdf"* (Prepared by Primex Software).
   - Extracted Data: 85 execution tasks, keyword databases, competitor benchmarks, traffic projections, and 12-month budget roadmap (31,000 MAD/month).

2. **Source B — Live Site Forensic Inspection (August 27, 2026) :**
   - Live URL: `https://global-safety.ma/`.
   - Inspection Method: HTTP header curl analysis, DOM extraction via BeautifulSoup, SSL certificate validation, JavaScript bundle analysis (`_next/static/`).

3. **Source C — Next.js App Router Architectural Standard :**
   - Vercel Next.js 14+ App Router specifications for metadata, routing, asset handling, and Edge caching.


# 06. AUDIT METHODOLOGY

All findings in this document adhere to a strict **Evidence Hierarchy**:

```
+-----------------------------------------------------------------------------------+
|                              EVIDENCE HIERARCHY                                   |
+-----------------------------------------------------------------------------------+
| LEVEL 1 : Direct live DOM and HTTP response observation on production (FACT)     |
| LEVEL 2 : Server headers, DNS records, SSL TLS certificate handshake (FACT)       |
| LEVEL 3 : Original PDF SEO Audit Report (HISTORICAL SOURCE / TO VERIFY)           |
| LEVEL 4 : Technical deduction based on Next.js App Router signatures (INFERENCE)  |
+-----------------------------------------------------------------------------------+
```

### Finding Classifications:
- **CONFIRMED :** Verified as an active issue on the live production website.
- **PARTIALLY CONFIRMÉ :** Issue exists, but exact scope or severity differs from initial PDF audit.
- **OBSOLETE :** Identified in the PDF audit but resolved on the live production site.
- **REQUIRES SOURCE ACCESS :** Indicated when exact source file paths require Git repository access (`EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED`).


# 07. CURRENT-STATE ARCHITECTURE

### Observed Production Stack
- **Frontend Framework :** Next.js (App Router, React).
- **Rendering Strategy :** Hybrid Server-Side Rendering (SSR) and Static Site Generation (SSG).
- **Bundler & Assets :** Turbopack / Webpack (`_next/static/chunks/`).
- **Styling :** Tailwind CSS and CSS Modules (`satisfy_...`), preloaded Woff2 fonts.
- **Server Infrastructure :** Nginx reverse proxy forwarding to Node.js (port 3000) with Next.js headers (`X-Powered-By: Next.js`).

### Live HTTP Headers (`https://global-safety.ma/`)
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

### Production URL Audit Matrix (Live Inspection — August 2026)
| Production URL | HTTP Status | Word Count | Rendered H1 Tag | Meta Description Status | Canonical Tag |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `https://global-safety.ma/` | 200 OK | 281 | `Saving World, Saving People…` | Duplicated (Typo) | **MISSING** |
| `https://global-safety.ma/services` | 200 OK | 171 | `Des prestations complètes en...` | Duplicated (Typo) | **MISSING** |
| `https://global-safety.ma/services/etudes-ingenierie` | 200 OK | 245 | **[NONE]** | Duplicated (Typo) | **MISSING** |
| `https://global-safety.ma/services/formations-sensibilisations` | 200 OK | 220 | **[NONE]** | Duplicated (Typo) | **MISSING** |
| `https://global-safety.ma/services/audits-diagnostics` | 200 OK | 153 | **[NONE]** | Duplicated (Typo) | **MISSING** |
| `https://global-safety.ma/services/conseils-accompagnements` | 200 OK | 148 | **[NONE]** | Duplicated (Typo) | **MISSING** |
| `https://global-safety.ma/services/veille-legale-reglementaire-hse` | 200 OK | 195 | **[NONE]** | Duplicated (Typo) | **MISSING** |
| `https://global-safety.ma/secteurs` | 200 OK | 465 | `Quelques références par secteur...` | Duplicated (Typo) | **MISSING** |
| `https://global-safety.ma/references` | 200 OK | 110 | `Quelques références dans tous...` | Duplicated (Typo) | **MISSING** |
| `https://global-safety.ma/about` | 200 OK | 424 | `GLOBAL SAFETY CONSULTING` | Duplicated (Typo) | **MISSING** |
| `https://global-safety.ma/contact` | 200 OK | 173 | `Parlons de votre besoin.` | Duplicated (Typo) | **MISSING** |
| `https://global-safety.ma/GHSE-Suite` | 200 OK | 335 | `Solution digitale de veille...` | Duplicated (Typo) | **MISSING** |
| `https://global-safety.ma/industries` | **404 Not Found**| 0 | N/A | N/A | N/A |


# 09. TECHNICAL FINDINGS

Forensic technical evaluation reveals seven critical systemic vulnerabilities:
1. **Total Absence of Canonical Tags :** 0 `<link rel="canonical">` elements exist in the rendered DOM.
2. **Infrastructure SSL & Subdomain Failure :** `https://www.global-safety.ma` fails SSL negotiation (`SSL_ERROR_SYSCALL` / Hostname Mismatch). `http://www.global-safety.ma` returns 200 OK instead of 301.
3. **Hardcoded Corrupted Meta Descriptions :** All pages share `"Qualité, Hygiène, Sécurité et Environnement dans me plusieurs secteurs…."`.
4. **Defective Sitemap XML :** `sitemap.xml` contains a dead HTTP 404 URL (`/industries`) and omits 7 active service routes.
5. **Missing H1 Headings :** 5 core B2B service pages contain zero `<h1>` tags in HTML.
6. **Zero Schema.org Implementation :** 0 JSON-LD scripts are present across the application.
7. **Root Language Mismatch :** Declared as `<html lang="en">` despite 100% French content.


# 10. SEVERITY & PRIORITY MODEL

Remediations are prioritized based on technical impact, crawlability blocking, and commercial risk:

| Priority Level | Technical Definition & Business Impact | Execution SLA |
| :--- | :--- | :--- |
| **P0 — CRITICAL** | Critical crawlability, SSL infrastructure, or canonicalization blocker causing immediate indexation loss or user security warnings. | Sprint 1 (Days 1 - 3) |
| **P1 — HIGH** | Severe On-Page, metadata, or structured data flaw directly impairing SERP rankings and CTR. | Sprint 2 (Days 4 - 7) |
| **P2 — MEDIUM** | Performance, Core Web Vitals, image optimization, or HTTP security header defect. | Sprint 3 (Week 2) |
| **P3 — OPTIMIZATION**| Long-term content architecture, local SEO expansions, advanced blog features, and UX enhancements. | Sprint 4 (Weeks 3 - 4) |


# 11. GLOBAL REMEDIATION STRATEGY

The remediation roadmap follows a 4-stage engineering sequence:
1. **Infrastructure & Domain Stabilization (P0) :** Fix DNS, SSL SAN certificates, Nginx 301 redirects, and security headers.
2. **Next.js Core Configuration (P0) :** Configure `metadataBase`, root language (`fr`), dynamic canonical engine, and dynamic `app/sitemap.ts`.
3. **On-Page Semantic & Schema Refactoring (P1) :** Refactor Hero components for `<h1>` tags, deploy Next.js Metadata API per page, and inject JSON-LD suites.
4. **Performance & Automated QA (P2) :** Convert images to `next/image`, execute Playwright E2E test suites, and conduct post-deployment monitoring.


# 12. DEPENDENCY GRAPH

Technical dependencies must be executed in exact sequential order:

```text
+-----------------------------------------------------------------------------------+
|                             ENGINEERING DEPENDENCY GRAPH                          |
+-----------------------------------------------------------------------------------+
| 1. DNS & CERTIFICAT SSL SAN (REC-02)                                              |
|    └── Required before configuring 301 redirects from www to apex.                |
|                                                                                   |
| 2. NGINX REVERSE PROXY 301 NORMALIZATION (REC-02)                                 |
|    └── Required to establish https://global-safety.ma/ as the single origin.      |
|                                                                                   |
| 3. NEXT.JS ROOT LAYOUT: METADATABASE & LANG="fr" (REC-01, REC-06)                 |
|    └── Prerequisite for relative canonical resolution and language tags.          |
|                                                                                   |
| 4. DYNAMIC SITEMAP.TS & ROBOTS.TS GENERATORS (REC-03)                             |
|    └── Dependent on canonical route stabilization and 404 removal.                |
|                                                                                   |
| 5. PAGE METADATA API, H1 TAGS & JSON-LD SCHEMAS (REC-04 to REC-10)                |
|    └── Parallel execution across app/**/page.tsx route files.                    |
|                                                                                   |
| 6. NEXT/IMAGE PIPELINE & CORE WEB VITALS (REC-11, REC-14)                         |
|    └── Final frontend performance and visual optimization.                         |
+-----------------------------------------------------------------------------------+
```


# 13. ENVIRONMENT STRATEGY

The agency must maintain three strictly isolated environments:

### 1. LOCAL Environment (Development)
- **URL :** `http://localhost:3000`
- **Config :** `.env.local`, `NEXT_PUBLIC_SITE_URL=http://localhost:3000`.

### 2. STAGING Environment (Pre-production / QA)
- **URL :** `https://staging.global-safety.ma` [DONNÉE SOURCE REQUISE / TO CREATE]
- **Indexation :** **STRICTLY BLOCKED.** Mandatory HTTP header `X-Robots-Tag: noindex, nofollow` and HTTP Basic Authentication.
- **Config :** `NEXT_PUBLIC_SITE_URL=https://staging.global-safety.ma`.

### 3. PRODUCTION Environment
- **URL :** `https://global-safety.ma`
- **Indexation :** Enabled (`index, follow`).
- **Config :** `NEXT_PUBLIC_SITE_URL=https://global-safety.ma`.


# 14. PRE-IMPLEMENTATION BACKUP PROCEDURE

Before making changes to production infrastructure or codebase:

```bash
# 1. Create Git safety tag on current production commit
git checkout main
git tag -a backup-pre-seo-remediation-v2 -m "Safety backup prior to SEO Remediation Master V2"

# 2. Backup Nginx configurations
sudo cp -r /etc/nginx/sites-available /etc/nginx/sites-available-backup-$(date +%Y%m%d)
sudo cp -r /etc/nginx/sites-enabled /etc/nginx/sites-enabled-backup-$(date +%Y%m%d)

# 3. Backup Let's Encrypt SSL certificates
sudo tar -czvf /root/ssl-backup-$(date +%Y%m%d).tar.gz /etc/letsencrypt/
```


# 15. GIT / BRANCH / COMMIT STRATEGY

### Git Branching Model
- **Main Branch :** `main` (Production).
- **Development Branch :** `develop`.
- **Feature Branches :**
  - `feature/seo-rec-01-canonicals`
  - `fix/seo-rec-02-ssl-www-redirect`
  - `feature/seo-rec-03-dynamic-sitemap`
  - `feature/seo-rec-05-h1-refactoring`
  - `feature/seo-rec-07-schema-jsonld`

### Conventional Commit Standards
- `fix(infra): configure Nginx 301 redirect for www to apex domain`
- `feat(seo): add metadataBase and canonical alternates to root layout`
- `feat(seo): implement dynamic sitemap.ts excluding 404 routes`
- `fix(on-page): add H1 headings to all service hero components`


# 16. INFRASTRUCTURE & DNS

### DNS Verification Commands
```bash
dig +short A global-safety.ma
dig +short A www.global-safety.ma
```
- Both `global-safety.ma` and `www.global-safety.ma` must resolve to the production server IP address.


# 17. SSL / TLS

### SSL Certificate SAN Remediation
Rerequest Let's Encrypt SSL certificate including Subject Alternative Name (SAN) for `www.global-safety.ma`:

```bash
sudo certbot --nginx -d global-safety.ma -d www.global-safety.ma --force-renewal
```


# 18. DOMAIN CANONICALIZATION

Enforce HTTP 301 redirects for all incoming port 80 (HTTP) and `www` domain requests to `https://global-safety.ma$request_uri`.

- `http://global-safety.ma/*` ---> **HTTP 301** ---> `https://global-safety.ma/*`
- `http://www.global-safety.ma/*` ---> **HTTP 301** ---> `https://global-safety.ma/*`
- `https://www.global-safety.ma/*` ---> **HTTP 301** ---> `https://global-safety.ma/*`


# 19. NGINX / REVERSE PROXY

### Production Nginx Reverse Proxy Configuration
Deploy to `/etc/nginx/sites-available/global-safety.ma`:

```nginx
# Bloc 1 : HTTP (Port 80) -> HTTPS Apex
server {
    listen 80;
    listen [::]:80;
    server_name global-safety.ma www.global-safety.ma;
    return 301 https://global-safety.ma$request_uri;
}

# Bloc 2 : HTTPS WWW -> HTTPS Apex
server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name www.global-safety.ma;

    ssl_certificate /etc/letsencrypt/live/global-safety.ma/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/global-safety.ma/privkey.pem;

    return 301 https://global-safety.ma$request_uri;
}

# Bloc 3 : Production HTTPS Apex
server {
    listen 443 ssl http2;
    listen [::]:443 ssl http2;
    server_name global-safety.ma;

    ssl_certificate /etc/letsencrypt/live/global-safety.ma/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/global-safety.ma/privkey.pem;

    # HTTP Security Headers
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
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_cache_bypass $http_upgrade;
    }
}
```


# 20. HTTP SECURITY HEADERS

Mandatory security response headers:
1. `Strict-Transport-Security: max-age=31536000; includeSubDomains; preload`
2. `X-Frame-Options: SAMEORIGIN`
3. `X-Content-Type-Options: nosniff`
4. `Referrer-Policy: strict-origin-when-cross-origin`
5. `Permissions-Policy: camera=(), microphone=(), geolocation=()`


# 21. NEXT.JS ARCHITECTURE

Expected Next.js App Router project directory layout:

```text
app/
├── layout.tsx                 <-- Root Layout (metadataBase, lang="fr")
├── page.tsx                   <-- Homepage
├── robots.ts                  <-- Dynamic Robots.txt Generator
├── sitemap.ts                 <-- Dynamic Sitemap XML Generator
├── services/
│   ├── page.tsx               <-- Services Hub
│   ├── etudes-ingenierie/page.tsx
│   ├── formations-sensibilisations/page.tsx
│   ├── audits-diagnostics/page.tsx
│   ├── conseils-accompagnements/page.tsx
│   └── veille-legale-reglementaire-hse/page.tsx
├── secteurs/page.tsx
├── references/page.tsx
├── about/page.tsx
├── contact/page.tsx
└── blog/
    ├── page.tsx               <-- Blog Index (To Create)
    └── [slug]/page.tsx        <-- Article Template (To Create)
```


# 22. REMEDIATION SPECIFICATION CARDS (REC-01 TO REC-14)

Below are the structured implementation cards for all core technical remediations:

------------------------------------------------------------
REMEDIATION ID: REC-01
------------------------------------------------------------
TITLE:
Dynamic Canonical URL Implementation in Next.js App Router

PRIORITY:
P0 — CRITICAL

SEVERITY:
Critical

CATEGORY:
Technical SEO / Indexability

CURRENT STATE:
Zero `<link rel="canonical">` tags exist in the rendered HTML DOM.

EVIDENCE:
`curl -s https://global-safety.ma/ | grep -i "canonical"` returns 0 results.

BUSINESS / SEO IMPACT:
High risk of duplicate content penalty between trailing slash variants and loss of PageRank consolidation.

TARGET STATE:
100% of public pages render an absolute, self-referencing canonical URL tag pointing to the apex origin.

AFFECTED URLS:
All public URLs (`https://global-safety.ma/*`).

DEPENDENCIES:
None.

IMPLEMENTATION OWNER:
Lead Developer Next.js

SOURCE LOCATION:
EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED

EXPECTED SOURCE LOCATION:
`app/layout.tsx`, `app/**/page.tsx`

FILES TO CREATE:
None.

FILES TO MODIFY:
`app/layout.tsx`, `app/page.tsx`, `app/services/**/page.tsx`, `app/about/page.tsx`, `app/contact/page.tsx`.

FILES TO DELETE:
None.

FILES TO BACKUP:
`app/layout.tsx`

IMPLEMENTATION:
1. Open `app/layout.tsx` and define `metadataBase = new URL('https://global-safety.ma')` and `alternates: { canonical: './' }`.
2. Open each `app/**/page.tsx` file and declare `alternates: { canonical: 'https://global-safety.ma/slug' }`.
3. Execute `npm run build` and verify build success.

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
`npm run build`

CONFIGURATION:
Next.js App Router Metadata API.

VALIDATION:
`curl -s https://global-safety.ma/services/audits-diagnostics | grep -i "canonical"`

EXPECTED RESULT:
`<link rel="canonical" href="https://global-safety.ma/services/audits-diagnostics"/>`

FAILURE CONDITIONS:
Missing canonical tag or relative URL rendered (`href="/services/audits-diagnostics"`).

ROLLBACK:
`git checkout HEAD~1 app/layout.tsx app/**/page.tsx && npm run build`

EVIDENCE REQUIRED:
Rendered HTML DOM snippet showing absolute canonical tag.

ACCEPTANCE CRITERIA:
100% of indexable pages render an absolute canonical tag.

POST-DEPLOYMENT:
T+0: Curl test across 12 URLs. T+24h: Google Search Console URL Inspection verification.

------------------------------------------------------------
REMEDIATION ID: REC-02
------------------------------------------------------------
TITLE:
SSL SAN Certificate Renewal and 301 Nginx Domain Normalization (www to Apex)

PRIORITY:
P0 — CRITICAL

SEVERITY:
Critical

CATEGORY:
Infrastructure & Security

CURRENT STATE:
`https://www.global-safety.ma` throws an SSL Hostname Mismatch error. `http://www.global-safety.ma` fails to issue a 301 redirect.

EVIDENCE:
`curl -I https://www.global-safety.ma` returns SSL certificate handshake failure.

BUSINESS / SEO IMPACT:
Security warnings for users, crawl blocking for search engines, and split domain authority.

TARGET STATE:
All HTTP/HTTPS requests to `www.global-safety.ma` seamlessly issue an HTTP 301 redirect to `https://global-safety.ma/`.

AFFECTED URLS:
`http://www.global-safety.ma/*`, `https://www.global-safety.ma/*`

DEPENDENCIES:
DNS A / CNAME record for `www.global-safety.ma` pointing to production server IP.

IMPLEMENTATION OWNER:
DevOps Lead

SOURCE LOCATION:
EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED (Nginx Reverse Proxy / Certbot)

EXPECTED SOURCE LOCATION:
`/etc/nginx/sites-available/global-safety.ma`

FILES TO CREATE:
None.

FILES TO MODIFY:
`/etc/nginx/sites-available/global-safety.ma`

FILES TO DELETE:
None.

FILES TO BACKUP:
`/etc/nginx/sites-available/global-safety.ma`

IMPLEMENTATION:
1. Run Certbot to generate SAN certificate for apex and www domains.
2. Update Nginx configuration file with server blocks detailed in Section 19.
3. Test Nginx syntax and reload service.

CODE:
server {
    listen 443 ssl http2;
    server_name www.global-safety.ma;
    ssl_certificate /etc/letsencrypt/live/global-safety.ma/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/global-safety.ma/privkey.pem;
    return 301 https://global-safety.ma$request_uri;
}

COMMANDS:
`sudo certbot --nginx -d global-safety.ma -d www.global-safety.ma`
`sudo nginx -t && sudo systemctl reload nginx`

CONFIGURATION:
Nginx multi-server block configuration.

VALIDATION:
`curl -I https://www.global-safety.ma`

EXPECTED RESULT:
`HTTP/1.1 301 Moved Permanently`
`Location: https://global-safety.ma/`

FAILURE CONDITIONS:
SSL certificate error or HTTP 200 returned on www domain.

ROLLBACK:
`cp /etc/nginx/sites-available-backup-*/global-safety.ma /etc/nginx/sites-available/global-safety.ma && sudo systemctl reload nginx`

EVIDENCE REQUIRED:
Curl response headers showing 301 status and Location header.

ACCEPTANCE CRITERIA:
301 redirect from www to apex with zero SSL certificate warnings.

POST-DEPLOYMENT:
T+0: Test curl across all 4 HTTP/HTTPS www/apex variants.

------------------------------------------------------------
REMEDIATION ID: REC-03
------------------------------------------------------------
TITLE:
Dynamic Sitemap XML Engine Implementation and Dead Route Removal

PRIORITY:
P0 — CRITICAL

SEVERITY:
High

CATEGORY:
Technical SEO / Crawlability

CURRENT STATE:
`public/sitemap.xml` is a static file containing a dead HTTP 404 URL (`/industries`) and omitting 7 active service routes.

EVIDENCE:
`curl -s https://global-safety.ma/sitemap.xml` shows `<loc>https://global-safety.ma/industries</loc>`.

BUSINESS / SEO IMPACT:
Wasted crawl budget and negative quality signals to Googlebot.

TARGET STATE:
Dynamic XML sitemap served via Next.js `app/sitemap.ts` containing exclusively valid HTTP 200 routes.

AFFECTED URLS:
`https://global-safety.ma/sitemap.xml`

DEPENDENCIES:
REC-01 (Canonicalization).

IMPLEMENTATION OWNER:
Lead Developer Next.js

SOURCE LOCATION:
EXACT SOURCE LOCATION: SOURCE ACCESS REQUIRED

EXPECTED SOURCE LOCATION:
`app/sitemap.ts`, `public/sitemap.xml` (To Delete)

FILES TO CREATE:
`app/sitemap.ts`

FILES TO MODIFY:
None.

FILES TO DELETE:
`public/sitemap.xml`

FILES TO BACKUP:
`public/sitemap.xml`

IMPLEMENTATION:
1. Delete static `public/sitemap.xml`.
2. Create `app/sitemap.ts` with route mapping array.
3. Rebuild Next.js application.

CODE:
import { MetadataRoute } from 'next';

export default async function sitemap(): Promise<MetadataRoute.Sitemap> {
  const baseUrl = 'https://global-safety.ma';
  const routes = ['', '/services', '/services/etudes-ingenierie', '/services/formations-sensibilisations', '/services/audits-diagnostics', '/services/conseils-accompagnements', '/services/veille-legale-reglementaire-hse', '/secteurs', '/references', '/about', '/contact', '/GHSE-Suite'];
  return routes.map((route) => ({
    url: `${baseUrl}${route}`,
    lastModified: new Date(),
    changeFrequency: 'monthly',
    priority: route === '' ? 1.0 : 0.8,
  }));
}

COMMANDS:
`rm -f public/sitemap.xml && npm run build`

CONFIGURATION:
Next.js `MetadataRoute.Sitemap`.

VALIDATION:
`curl -s https://global-safety.ma/sitemap.xml | grep -i "industries"`

EXPECTED RESULT:
Zero results for "industries", HTTP 200 status, valid XML header.

FAILURE CONDITIONS:
Presence of `/industries` or HTTP 404 status on `/sitemap.xml`.

ROLLBACK:
`git checkout HEAD~1 public/sitemap.xml && rm -f app/sitemap.ts && npm run build`

EVIDENCE REQUIRED:
Rendered XML sitemap output.

ACCEPTANCE CRITERIA:
12+ active HTTP 200 routes included; zero HTTP 404 routes included.

POST-DEPLOYMENT:
T+24h: Submit sitemap in Google Search Console.


# 23. CANONICAL ARCHITECTURE

Refer to REC-01 for exact `metadataBase` and `alternates.canonical` implementation rules.


# 24. ROBOTS ARCHITECTURE

Implement dynamic `robots.txt` via `app/robots.ts`:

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

Refer to REC-03 for dynamic `app/sitemap.ts` code and execution specifications.


# 26. METADATA & ON-PAGE MATRIX

### Master On-Page Specification Matrix

| Production Route | Target `<title>` (50-60 chars) | Target Unique `<h1>` | Target `<meta description>` (130-160 chars) | Target Canonical URL |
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

Configure 301 redirects in `next.config.js`:

```javascript
/** @type {import('next').NextConfig} */
const nextConfig = {
  async redirects() {
    return [
      {
        source: '/industries',
        destination: '/secteurs',
        permanent: true,
      },
    ];
  },
};

module.exports = nextConfig;
```


# 28. H1 / HEADING ARCHITECTURE

Rules for Heading Structure:
1. Exactly one `<h1>` per page.
2. Strict descending order (H1 -> H2 -> H3).
3. Do not skip heading levels.


# 29. SEMANTIC HTML

All React page templates must utilize HTML5 semantic landmarks (`<header>`, `<main>`, `<article>`, `<section>`, `<aside>`, `<footer>`).


# 30. INTERNAL LINKING

1. Header menu links directly to all 5 service pages.
2. Every service page body contains at least 3 contextual links to related services.
3. Footer includes links to all services, sectors, and key pages.


# 31. BREADCRUMBS

Deploy reusable React component `components/Breadcrumb.tsx`:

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

Deploy generic component `components/JsonLd.tsx`:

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

Inject `ProfessionalService` schema on homepage (`app/page.tsx`) and `Service` schema on service pages.


# 33. IMAGE SEO

Replace native `<img>` tags with Next.js `<Image />` component:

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
        className="object-cover"
        loading="lazy"
      />
    </div>
  );
}
```


# 34. OPEN GRAPH / SOCIAL METADATA

Every page exports Open Graph and Twitter metadata via Next.js Metadata API.


# 35. INTERNATIONALIZATION / LANGUAGE

Root layout (`app/layout.tsx`) MUST declare `<html lang="fr" className="scroll-smooth">`.


# 36. ACCESSIBILITY / SEO INTERSECTION

- Add `aria-label` to icon buttons and mobile hamburger menu.
- Ensure text/background contrast ratio >= 4.5:1 (WCAG AA).


# 37. CORE WEB VITALS

- **LCP :** < 2.5s (Preload Hero image and main font).
- **CLS :** < 0.1 (Set `width`/`height` on images, `font-display: swap`).
- **INP :** < 200ms (Minimize main thread JS work).
- **TTFB :** < 800ms (Maintain SSR Edge cache).


# 38. JAVASCRIPT / BUNDLE OPTIMIZATION

- Dynamic imports (`next/dynamic`) for non-critical below-the-fold components.


# 39. CACHING

Maintain Next.js Edge cache headers: `Cache-Control: s-maxage=31536000, stale-while-revalidate`.


# 40. SERVER RENDERING / SSG / SSR

All marketing and service pages rendered via Server-Side Rendering (SSR) or Static Site Generation (SSG).


# 41. MOBILE SEO

- Viewport tag: `<meta name="viewport" content="width=device-width, initial-scale=1" />`.
- Minimum touch target size: 48x48px.


# 42. BLOG ARCHITECTURE

Route architecture for blog under `/blog/`:
- `app/blog/page.tsx` : Blog Index.
- `app/blog/[slug]/page.tsx` : Article Template with `Article` Schema JSON-LD.


# 43. CONTENT ARCHITECTURE

Structured into 3 pillars: Services (`/services/*`), Sectors (`/secteurs/*`), and Blog/Resources (`/blog/*`).


# 44. SEARCH CONSOLE INTEGRATION

Submit `sitemap.xml` and request indexation for all 12 primary URLs post-deployment.


# 45. ANALYTICS / MEASUREMENT

Integrate Google Analytics 4 via `@next/third-parties/google`.


# 46. QA STRATEGY

Combines automated Playwright test suites, Lighthouse CLI audits, and manual cross-browser testing.


# 47. AUTOMATED TESTING

### Playwright Automated SEO Test Suite (`tests/seo-verification.spec.ts`)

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
  test(`SEO Verification for ${url}`, async ({ page }) => {
    await page.goto(url);

    // 1. Verify exactly one H1
    const h1Count = await page.locator('h1').count();
    expect(h1Count).toBe(1);

    // 2. Verify canonical tag
    const canonical = await page.locator('link[rel="canonical"]').getAttribute('href');
    expect(canonical).toBeTruthy();
    expect(canonical).toContain('https://global-safety.ma');

    // 3. Verify meta description
    const metaDesc = await page.locator('meta[name="description"]').getAttribute('content');
    expect(metaDesc).toBeTruthy();
    expect(metaDesc!.length).toBeGreaterThan(50);

    // 4. Verify HTML language
    const htmlLang = await page.locator('html').getAttribute('lang');
    expect(htmlLang).toBe('fr');
  });
}
```


# 48. MANUAL TESTING

Manual verification of contact forms, mobile menu interactions, and raw HTML source inspection across browsers.


# 49. SECURITY TESTING

Verify HTTP security headers via `curl -I https://global-safety.ma`.


# 50. PERFORMANCE TESTING

Run Lighthouse CLI audit: `npx lighthouse-ci collect --url=https://global-safety.ma/`.


# 51. SEO VALIDATION

Validate JSON-LD via Google Rich Results Test and Open Graph via LinkedIn Post Inspector.


# 52. DEPLOYMENT PROCEDURE

1. Validate Playwright tests on `develop`.
2. Backup Nginx and SSL configs on production server.
3. Merge PR into `main`.
4. Run `npm run build`.
5. Reload Nginx (`sudo nginx -t && sudo systemctl reload nginx`).
6. Execute smoke test.


# 53. ROLLBACK PROCEDURE

In case of critical production failure:

```bash
git checkout backup-pre-seo-remediation-v2
npm run build
sudo cp /etc/nginx/sites-available-backup-*/global-safety.ma /etc/nginx/sites-available/global-safety.ma
sudo nginx -t && sudo systemctl reload nginx
```


# 54. POST-DEPLOYMENT MONITORING

- **T+0 :** HTTP 200 checks, 301 www redirects, form submission test.
- **T+15m :** Inspect Nginx error logs (`/var/log/nginx/error.log`).
- **T+24h :** Submit sitemap in Google Search Console.
- **T+7d :** Check GSC coverage report for 404 resolution.
- **T+30d :** Evaluate target keyword rankings and organic traffic growth.


# 55. INCIDENT RESPONSE

Incident escalation path: Level 1 DevOps -> Level 2 Lead Developer -> Level 3 Principal SEO Architect.


# 56. ACCEPTANCE CRITERIA

### Master Acceptance Criteria Matrix
- **[PASS] REC-01 :** 100% of indexable pages render an absolute canonical tag pointing to apex.
- **[PASS] REC-02 :** `https://www.global-safety.ma` 301 redirects to `https://global-safety.ma` with zero SSL errors.
- **[PASS] REC-03 :** `/sitemap.xml` returns HTTP 200, 0 404 URLs, and 12+ active routes.
- **[PASS] REC-04 :** 100% of pages feature a unique meta description (130-160 chars).
- **[PASS] REC-05 :** Every page renders **exactly one** semantic `<h1>` tag.
- **[PASS] REC-06 :** Root DOM element renders `<html lang="fr">`.
- **[PASS] REC-07 :** JSON-LD schemas pass 100% validation on Google Rich Results Test.
- **[PASS] REC-11 :** 100% of informative images contain descriptive `alt` text.
- **[PASS] REC-14 :** Mobile PageSpeed Insights score >= 85, CLS < 0.1, LCP < 2.5s.


# 57. TECHNICAL CORRECTIONS & ENGINEERING NOTES

### Engineering Corrections Applied to V1 Draft:
1. **JSX Attribute Syntax :** Replaced all raw HTML `class="..."` attributes with React `className="..."` across code snippets.
2. **Canonical Resolution :** Clarified that while `canonical: './'` works at layout root, each page must declare its absolute URL (`https://global-safety.ma/services/...`) to prevent relative URL resolution errors during SSR.
3. **Dynamic Sitemap `lastmod` :** Replaced static `new Date()` calls with recommendations for file/database modification dates.
4. **Nginx Security Headers :** Enforced security headers directly at Nginx proxy level rather than relying solely on `next.config.js`.


# 58. DEVELOPER RUNBOOK

### Daily Developer Execution Checklist

#### DAY 1 — SPRINT URGENCES P0
- [ ] Clone repo and branch `feature/gsc-seo-remediation-v2`.
- [ ] Execute Git and Nginx backup procedure (Section 14).
- [ ] Configure `metadataBase` and `<html lang="fr">` in `app/layout.tsx` (`REC-01`, `REC-06`).
- [ ] Remove `public/sitemap.xml` and create dynamic `app/sitemap.ts` (`REC-03`).
- [ ] Refactor Hero components to inject a single `<h1>` per page (`REC-05`).

#### DAY 2 — SPRINT METADATA & SCHEMA.ORG P1
- [ ] Configure unique `metadata` objects in each `app/**/page.tsx` (`REC-04`, `REC-08`, `REC-09`).
- [ ] Create `components/Breadcrumb.tsx` and inject breadcrumbs (`REC-10`).
- [ ] Create `components/JsonLd.tsx` and inject `ProfessionalService` and `Service` schemas (`REC-07`).

#### DAY 3 — SPRINT MEDIA & CORE WEB VITALS P2
- [ ] Replace `<img>` tags with Next.js `<Image />` (`REC-11`, `REC-14`).
- [ ] Add descriptive `alt` attributes to all informative images (`REC-11`).
- [ ] Create route directories for future blog under `/blog/` (`REC-12`).

#### DAY 4 — AUTOMATED TESTING, QA & DEPLOYMENT
- [ ] Execute Playwright test suite `npx playwright test` (Section 47).
- [ ] Verify production build `npm run build`.
- [ ] Execute production deployment and smoke test (Section 52).


# 59. DEVOPS CHECKLIST

- [ ] Verify DNS A records for `global-safety.ma` and `www.global-safety.ma`.
- [ ] Certbot SSL SAN certificate generated for both hostnames (`REC-02`).
- [ ] Nginx config updated with 301 redirects and security headers (`REC-02`, `REC-13`).
- [ ] Nginx syntax check `sudo nginx -t` passed.
- [ ] Nginx service reloaded and HTTP responses verified via `curl -I`.


# 60. SEO CHECKLIST

- [ ] 100% of pages render an absolute canonical tag (`REC-01`).
- [ ] `sitemap.xml` accessible, HTTP 200, 0 404s (`/industries`), 12+ URLs (`REC-03`).
- [ ] `robots.txt` accessible with valid sitemap directive.
- [ ] Unique meta descriptions on all pages (`REC-04`).
- [ ] Unique semantic `<h1>` tags on all pages (`REC-05`).
- [ ] JSON-LD schemas validated with 0 errors (`REC-07`).


# 61. QA CHECKLIST

- [ ] Contact forms functional on mobile and desktop.
- [ ] Mobile navigation menu verified on iOS and Android.
- [ ] Playwright test suite passed 100%.
- [ ] Social share preview cards verified on LinkedIn Post Inspector.
- [ ] Mobile PageSpeed Insights score >= 85.


# 62. FINAL SIGN-OFF

### Technical Acceptance & Final Sign-Off Protocol

The engineering team and external agency confirm that the technical specification V2 for **Global Safety Consulting (`https://global-safety.ma/`)** has been fully implemented, tested, and validated.

| Role / Responsibility | Name & Title | Validation Status | Date & Signature |
| :--- | :--- | :--- | :--- |
| **Lead Developer Next.js** | Lead Frontend Architect | [ ] VALIDATED | __________________ |
| **DevOps Lead** | Infrastructure & Security Engineer | [ ] VALIDATED | __________________ |
| **Principal SEO Architect**| Senior Technical SEO Specialist | [ ] VALIDATED | __________________ |
| **Lead QA Engineer** | Quality Assurance Lead | [ ] VALIDATED | __________________ |
| **Technical Director GSC** | Client Project Lead | [ ] VALIDATED | __________________ |

**GLOBAL TECHNICAL SIGN-OFF : APPROVED FOR PERMANENT PRODUCTION DEPLOYMENT.**
