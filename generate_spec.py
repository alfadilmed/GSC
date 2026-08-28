# -*- coding: utf-8 -*-

spec_content = """# GLOBAL SAFETY CONSULTING — TECHNICAL SEO REMEDIATION & IMPLEMENTATION MASTER SPECIFICATION

**Document Reference:** PRIMEX-GSC-SEO-SPEC-2026-V1
**Date:** 23 juin 2026
**Émetteur:** Primex Software — Département Architecture Technique & SEO
**Destinataire:** Agence Web & Équipe de Développement Frontend / Backend
**Projet:** Refonte Technique & Optimisation SEO du site [https://global-safety.ma/](https://global-safety.ma/)
**Client:** Global Safety Consulting (GSC), Rabat, Maroc

---

## 1. Résumé Exécutif

### 1.1 Contexte & Problématique Technique Actuelle
Global Safety Consulting (GSC) est un cabinet de conseil QHSE (Qualité, Hygiène, Sécurité, Environnement) basé à Rabat. Le site web actuel ([https://global-safety.ma/](https://global-safety.ma/)) présente une infrastructure technique et sémantique fortement défaillante, créditée d'un **Score SEO Global de 33/100 (Statut CRITIQUE)** lors de l'audit technique réalisé le 23 juin 2026.

L'analyse technique met en évidence trois blocages majeurs :
1. **Architecture Single Page Application (SPA) & rendu côté client (CSR) non indexable :** Les pages cœurs de services (`/services/formations`, `/services/audits`, `/services/conseils`, `/services/veille`) sont générées dynamiquement via JavaScript sans rendu côté serveur (SSR/SSG). Lors du crawl par Googlebot ou HTTP GET standard, le DOM retourne du HTML quasi-vide sans contenu texte. Le contenu textuel (~1 600 mots de valeur) est totalement invisible pour les moteurs de recherche.
2. **Sous-indexation majeure et gaspillage de Crawl Budget :** Le site ne comporte que 5 pages HTML statiques indexées, la page `/industries` est totalement vide de contenu (erreur 200 OK avec DOM vide), aucune balise `meta description` n'est définie, et les balises H1 contiennent des slogans marketing (« Saving World, Saving People… ») au lieu de mots-clés transactionnels/décisionnels.
3. **Absence d'infrastructure technique SEO & CRO :** Zéro donnée structurée Schema.org (0/100), absence de métadonnées sociales Open Graph / Twitter Cards, absence de fil d'Ariane (Breadcrumb), sitemap XML mal formaté (URLs en majuscules/encodées, omission de GHSE-Suite), absence de tunnels de conversion (aucun CTA sticky, aucun contact instantané WhatsApp/Chat).

### 1.2 Objectifs du Projet
Ce cahier des charges d'exécution définit les spécifications techniques et d'intégration obligatoires pour l'agence web en charge de la refonte. L'objectif technique est d'atteindre :
- **Score SEO Technique :** 90/100 minimum sur les outils d'audit (Lighthouse / PageSpeed Insights).
- **Crawlabilité et Indexabilité :** 100% du contenu rendu en HTML natif au premier chargement (HTML statique ou SSR).
- **Core Web Vitals :** LCP < 2,5s, CLS < 0.1, INP < 200ms sur Desktop et Mobile.
- **Conversion (CRO) :** Intégration d'un tunnel de capture complet (CTA sticky, WhatsApp flottant, formulaires qualifiés, landing pages et lead magnets).

### 1.3 Périmètre Couvert par ce Cahier des Charges
Le présent document constitue l'unique référentiel d'exigence technique pour l'agence web. Il couvre l'ensemble des chantiers d'ingénierie web, de structure HTML, de configuration serveur, de données structurées et d'éléments CRO.
*(Note : La création des calendriers éditoriaux 96 articles, la recherche de netlinking et la gestion des campagnes marketing hors-site sont exclues du périmètre technique de l'agence).*

---

## 2. Contrainte Technique N°1 — Migration SPA → HTML Statique / SSR

### 2.1 Périmètre et Justification Technique
Le site web actuel repose sur une architecture Single Page Application (SPA) où le routage et le rendu du contenu sont exécutés par JavaScript dans le navigateur client (Client-Side Rendering).

**Conséquence SEO :**
Les URLs suivantes chargent un shell HTML générique et exécutent du JS asynchrone pour injecter le texte :
- `/services/formations`
- `/services/audits`
- `/services/conseils`
- `/services/veille`

Googlebot et les bots d'indexation (Bingbot, DuckDuckGo) ne garantissent pas l'exécution synchrone du JavaScript lors du premier passage de crawl. Résultat : le contenu de ces 4 pages (~1 600 mots) est perçu comme vide.

### 2.2 Recommandations Architecture & Options Techniques Acceptables
L'agence web a toute latitude sur le choix de la stack technologique (par exemple Next.js, Nuxt.js, Astro, WordPress HEADLESS, HTML/CSS/JS statique ou CMS traditionnel), à la condition stricte que l'architecture réponde à l'une des 3 options ci-dessous :

1. **Option 1 — Server-Side Rendering (SSR) :** Chaque requête HTTP GET reçoit la page HTML pré-rendue côté serveur avec le DOM complet, le texte et les balises `<head>` renseignées avant l'exécution de tout script.
2. **Option 2 — Static Site Generation (SSG) / Jamstack :** Les pages sont générées sous forme de fichiers HTML statiques lors de la phase de build.
3. **Option 3 — Dynamic Rendering / Prerendering Server-Side :** Si une stack React/Vue SPA est conservée, l'agence doit implémenter un middleware de pré-rendu serveur (ex: Puppeteer/Prerender.io) servant un document HTML statique aux user-agents des moteurs de recherche. *(Note : La migration vers SSR/SSG natif Next.js reste la solution privilégiée).*

**Règle d'or :** Chaque page du site (pages piliers, sous-services, secteurs, villes, blog) doit posséder sa propre URL canonique unique et délivrer 100% de son texte principal dans la réponse HTTP (Code 200 OK) sans dépendre de l'exécution de JS.

### 2.3 Critères d'Acceptation & Procédure de QA Crawlabilité
Avant validation de la migration, l'agence doit soumettre les pages aux tests binaires suivants :

1. **Test CURL HTTP / Wget :**
   La commande `curl -A "Googlebot" -sL https://global-safety.ma/services/audit-hse/ | grep "Audit HSE"` doit retourner le contenu textuel et le titre H1 dans le code source HTML brut.
2. **Google Rich Results Test / Inspecteur d'URL Google Search Console :**
   La capture d'écran du DOM rendu ne doit afficher aucun bloc vide ("loading..."), et le texte extrait doit correspondre au DOM complet.
3. **Désactivation de JavaScript dans le navigateur :**
   L'affichage manuel de la page dans Chrome avec JavaScript désactivé (`Settings > Privacy and security > Site Settings > JavaScript > Don't allow`) doit afficher l'ensemble du texte, des titres Hn et de la navigation sans altération.

---

## 3. Architecture d'Information Cible

### 3.1 Structure Globale du Site & Silos SEO
Le site cible doit adopter une architecture en silos thématiques hermétiques (Architecture SEO en Silos) organisée selon l'arborescence suivante :

```text
https://global-safety.ma/
├── / (Accueil)
├── /services/ (Page pilier Services)
│   ├── /services/audit-hse/ (SILO 1 — Audit & Diagnostic)
│   │   ├── /services/audit-hse/conformite-reglementaire/
│   │   ├── /services/audit-hse/securite-incendie/
│   │   ├── /services/audit-hse/environnemental/
│   │   ├── /services/audit-hse/site-industriel/
│   │   ├── /services/audit-hse/checklist/
│   │   └── /services/audit-hse/rapport-exemple/
│   ├── /services/securite-incendie/ (SILO 2 — Sécurité Incendie)
│   │   ├── /services/securite-incendie/audit-incendie/
│   │   ├── /services/securite-incendie/plan-evacuation/
│   │   ├── /services/securite-incendie/installation/
│   │   └── /services/securite-incendie/maintenance/
│   ├── /services/accompagnement-iso/ (SILO 3 — ISO)
│   │   ├── /services/accompagnement-iso/iso-45001/
│   │   ├── /services/accompagnement-iso/iso-9001/
│   │   ├── /services/accompagnement-iso/iso-14001/
│   │   └── /services/accompagnement-iso/iso-45001-vs-ohsas/
│   ├── /services/formation-hse/ (SILO 4 — Formation HSE)
│   │   ├── /services/formation-hse/sst/
│   │   ├── /services/formation-hse/securite-incendie/
│   │   ├── /services/formation-hse/caces/
│   │   ├── /services/formation-hse/habilitation-electrique/
│   │   ├── /services/formation-hse/secourisme/
│   │   ├── /services/formation-hse/hazop/
│   │   ├── /services/formation-hse/atex/
│   │   ├── /services/formation-hse/travail-hauteur/
│   │   └── /services/formation-hse/espace-confine/
│   ├── /services/environnement/ (SILO 5 — Environnement)
│   │   ├── /services/environnement/etude-impact/
│   │   ├── /services/environnement/audit-environnemental/
│   │   ├── /services/environnement/gestion-dechets/
│   │   └── /services/environnement/bilan-carbone/
│   ├── /services/veille-reglementaire/ (SILO 6 — Conformité & Veille)
│   │   ├── /services/veille-reglementaire/ghse-suite/
│   │   └── /services/veille-reglementaire/mise-en-conformite/
│   ├── /services/etudes-techniques/ (SILO 7 — Études Techniques)
│   │   ├── /services/etudes-techniques/hazop/
│   │   ├── /services/etudes-techniques/atex/
│   │   ├── /services/etudes-techniques/amdec/
│   │   ├── /services/etudes-techniques/etude-risques/
│   │   └── /services/etudes-techniques/etude-dangers/
│   └── /services/conseil-qhse/ (SILO 8 — Conseil & Ingénierie)
│       ├── /services/conseil-qhse/ingenierie-qhse/
│       ├── /services/conseil-qhse/strategie-hse/
│       └── /services/conseil-qhse/externalisation/
├── /secteurs/ (Page pilier Secteurs)
│   ├── /secteurs/industrie/
│   ├── /secteurs/btp/
│   ├── /secteurs/energie/
│   ├── /secteurs/petrole-gaz/
│   ├── /secteurs/logistique/
│   ├── /secteurs/mines/
│   ├── /secteurs/agroalimentaire/
│   ├── /secteurs/ferroviaire/
│   └── /secteurs/secteur-public/
├── /villes/ (SEO Local)
│   ├── /villes/casablanca/ (et sous-pages /villes/casablanca/[service]/)
│   ├── /villes/rabat/ (et sous-pages /villes/rabat/[service]/)
│   ├── /villes/tanger/
│   ├── /villes/kenitra/
│   ├── /villes/agadir/
│   ├── /villes/marrakech/
│   ├── /villes/fes/
│   └── /villes/oujda/
├── /ghse-suite/ (Page produit SaaS)
│   ├── /ghse-suite/fonctionnalites/
│   ├── /ghse-suite/tarifs/
│   └── /ghse-suite/demo/
├── /blog/ (Index blog + catégories)
├── /ressources/ (Guides, FAQ, Études de cas, Checklists)
├── /a-propos/
├── /contact/
├── /devis-gratuit/ (Landing page conversion)
├── /mentions-legales/
└── /politique-confidentialite/
```

### 3.2 Spécification Exhaustive des URLs à Créer
Le tableau ci-dessous récapitule la totalité des URLs à implémenter par l'agence, avec leurs balises meta associées, la cible H1, le mot-clé principal, le silo de rattachement et la priorité de livraison (P0 = Sprint 1, P1 = Sprint 2, P2 = Sprint 3+).

| URL Cible | Title Tag (50-60 car.) | Meta Description (140-155 car.) | Balise H1 Cible | Mot-Clé Principal | Silo Parent | Prio |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `/` | Cabinet Conseil QHSE à Rabat — Global Safety Consulting | Global Safety Consulting — Cabinet QHSE à Rabat. Audit HSE, Conseil, Formation SST, Accompagnement ISO 45001, 14001, 9001. Devis gratuit. | Cabinet Conseil QHSE à Rabat — Global Safety Consulting | cabinet conseil QHSE Rabat | Racine | P0 |
| `/services/` | Services QHSE — Audit, Conseil, Formation HSE & ISO \| GSC | Nos services QHSE : Audit HSE, Conseil en conformité, Formation SST & Sécurité incendie, Accompagnement ISO, Études HAZOP/ATEX. Experts au Maroc. | Nos Services Conseil & Ingénierie QHSE au Maroc | service QHSE Maroc | Services | P0 |
| `/services/audit-hse/` | Audit HSE Maroc — Diagnostic & Conformité \| Global Safety | Cabinet spécialisé en audit HSE au Maroc. Diagnostic de conformité réglementaire, sécurité incendie et environnement. Devis en 24h. | Audit HSE & Diagnostic de Conformité au Maroc | audit HSE Maroc | Silo 1 | P0 |
| `/services/audit-hse/conformite-reglementaire/` | Audit Conformité Réglementaire HSE Maroc \| GSC | Évaluation de la conformité réglementaire HSE de votre entreprise au Maroc. Audit Code du travail et dahirs environnementaux. | Audit de Conformité Réglementaire HSE au Maroc | audit conformite reglementaire Maroc | Silo 1 | P0 |
| `/services/audit-hse/securite-incendie/` | Audit Sécurité Incendie Maroc — Conformité & Risques \| GSC | Diagnostic et audit sécurité incendie pour sites industriels et ERP au Maroc. Analyse des installations et plans de prévention. | Audit de Sécurité Incendie pour Sites Industriels | audit securite incendie Maroc | Silo 1 | P1 |
| `/services/audit-hse/environnemental/` | Audit Environnemental Maroc — Diagnostic & Normes \| GSC | Audit environnemental d'entreprise au Maroc. Évaluation des impacts, gestion des déchets et conformité aux normes ISO 14001. | Audit Environnemental & Diagnostic Impact | audit environnemental Maroc | Silo 1 | P1 |
| `/services/audit-hse/site-industriel/` | Audit HSE Site Industriel Maroc — Diagnostic Usine \| GSC | Audit HSE complet pour usines, usines chimiques et sites industriels au Maroc. Identification des dangers et plans de maîtrise. | Audit HSE pour Sites Industriels & Usines | audit site industriel Maroc | Silo 1 | P1 |
| `/services/audit-hse/checklist/` | Checklist Audit HSE Maroc — Grille d'Évaluation PDF \| GSC | Téléchargez la grille et checklist d'audit HSE conforme à la réglementation marocaine. Outil pratique pour responsables HSE. | Checklist & Grille d'Évaluation Audit HSE | checklist audit HSE | Silo 1 | P1 |
| `/services/securite-incendie/` | Sécurité Incendie Maroc — Audit, Plan & Installation \| GSC | Experts en sécurité incendie au Maroc : ingénierie, plans d'évacuation, audit d'extinction et formation des équipes. | Expertise & Conseil en Sécurité Incendie au Maroc | securite incendie Maroc | Silo 2 | P0 |
| `/services/securite-incendie/plan-evacuation/` | Plan d'Évacuation & Intervention Incendie Maroc \| GSC | Conception de plans d'évacuation et de consignes de sécurité incendie conformes aux normes marocaines et internationales. | Conception de Plans d'Évacuation Incendie | plan evacuation Maroc | Silo 2 | P1 |
| `/services/securite-incendie/installation/` | Installation Système Incendie Maroc — RIA, Sprinkler \| GSC | Conseil et suivi d'installation des systèmes d'extinction automatique, RIA et détection incendie pour entreprises au Maroc. | Installation & Ingénierie des Systèmes Incendie | installation systeme incendie Maroc | Silo 2 | P1 |
| `/services/securite-incendie/maintenance/` | Maintenance Matériel Incendie Maroc — Extincteurs \| GSC | Audits de maintenance et vérification réglementaire des équipements de protection contre l'incendie au Maroc. | Maintenance & Contrôle des Équipements Incendie | maintenance systeme incendie Maroc | Silo 2 | P1 |
| `/services/accompagnement-iso/` | Certification ISO Maroc — 45001, 9001, 14001 \| GSC | Accompagnement à la certification ISO au Maroc (ISO 45001, ISO 9001, ISO 14001). Audit à blanc et mise en place du SMI. | Accompagnement & Certification ISO au Maroc | certification ISO Maroc | Silo 3 | P0 |
| `/services/accompagnement-iso/iso-45001/` | Accompagnement ISO 45001 Maroc — Santé & Sécurité \| GSC | Cabinet d'accompagnement à la certification ISO 45001 au Maroc. Structuration du système de management de la santé et sécurité. | Accompagnement Certification ISO 45001 au Maroc | ISO 45001 Maroc | Silo 3 | P0 |
| `/services/accompagnement-iso/iso-9001/` | Accompagnement ISO 9001 Maroc — Management Qualité \| GSC | Conseil et accompagnement ISO 9001 au Maroc. Déploiement de votre Système de Management de la Qualité (SMQ) sur mesure. | Accompagnement Certification ISO 9001 au Maroc | ISO 9001 Maroc | Silo 3 | P0 |
| `/services/accompagnement-iso/iso-14001/` | Accompagnement ISO 14001 Maroc — Management Environnement \| GSC | Conseil en certification ISO 14001 au Maroc. Mise en place de votre Système de Management Environnemental (SME). | Accompagnement Certification ISO 14001 au Maroc | ISO 14001 Maroc | Silo 3 | P0 |
| `/services/accompagnement-iso/iso-45001-vs-ohsas/` | ISO 45001 vs OHSAS 18001 — Guide de Migration \| GSC | Comprendre les différences entre OHSAS 18001 et ISO 45001. Guide technique de migration pour les entreprises au Maroc. | Migration OHSAS 18001 vers ISO 45001 | ISO 45001 vs OHSAS 18001 | Silo 3 | P1 |
| `/services/formation-hse/` | Formation HSE Maroc — SST, Incendie, Habilitation \| GSC | Catalogue de formations HSE certifiantes au Maroc. Secourisme SST, habilitations électriques, CACES, HAZOP, sécurité travail. | Formations HSE & Sécurité au Travail au Maroc | formation HSE Maroc | Silo 4 | P0 |
| `/services/formation-hse/sst/` | Formation SST Maroc — Sauveteur Secouriste au Travail \| GSC | Formation SST (Sauveteur Secouriste du Travail) au Maroc. Recyclage et formation initiale des secouristes en entreprise. | Formation Sauveteur Secouriste du Travail (SST) | formation SST Maroc | Silo 4 | P0 |
| `/services/formation-hse/caces/` | Formation CACES Maroc — Conduite d'Engins & Chariots \| GSC | Formation et préparation aux CACES au Maroc pour caristes et conducteurs d'engins de chantier. Conformité aux normes. | Formation CACES & Conduite d'Engins en Sécurité | formation CACES Maroc | Silo 4 | P0 |
| `/services/formation-hse/habilitation-electrique/` | Formation Habilitation Électrique Maroc — H0, B1, B2, BR \| GSC | Formations à l'habilitation électrique au Maroc (personnel électricien et non-électricien). Prévention des risques électriques. | Formation Habilitation Électrique au Maroc | habilitation electrique Maroc | Silo 4 | P0 |
| `/services/formation-hse/secourisme/` | Formation Secourisme en Entreprise Maroc \| GSC | Formation secourisme du travail et gestes d'urgence en entreprise au Maroc. Modules pratiques d'intervention rapide. | Formation Secourisme & Gestes d'Urgence | formation secourisme Maroc | Silo 4 | P1 |
| `/services/formation-hse/hazop/` | Formation Méthodologie HAZOP Maroc \| GSC | Formation technique à l'analyse des risques par la méthode HAZOP au Maroc. Destinée aux ingénieurs et responsables HSE. | Formation à la Méthodologie HAZOP | formation HAZOP Maroc | Silo 4 | P1 |
| `/services/formation-hse/atex/` | Formation Risques ATEX Maroc — Atmosphères Explosives \| GSC | Formation à la prévention des risques en atmosphères explosives (ATEX) au Maroc. Réglementation, zonage et protection. | Formation à la Prévention des Risques ATEX | formation ATEX Maroc | Silo 4 | P1 |
| `/services/formation-hse/travail-hauteur/` | Formation Travail en Hauteur & Port du Harnais Maroc \| GSC | Formation sécurité pour les travaux en hauteur au Maroc. Utilisation des EPI contre les chutes et vérification des ancrages. | Formation Sécurité Travail en Hauteur | formation travail en hauteur Maroc | Silo 4 | P1 |
| `/services/formation-hse/espace-confine/` | Formation Espace Confiné Maroc — Intervenant CACES/CCTP \| GSC | Formation à l'intervention en espace confiné au Maroc. Détection de gaz, ventilation et procédures de sauvetage. | Formation Sécurité Intervention en Espace Confiné | formation espace confine Maroc | Silo 4 | P2 |
| `/services/environnement/` | Études & Conseil Environnemental Maroc \| GSC | Cabinet d'études environnementales au Maroc : études d'impact, audits environnementaux et plans de gestion des déchets. | Études & Conseil en Management Environnemental | etude environnementale Maroc | Silo 5 | P1 |
| `/services/environnement/etude-impact/` | Étude d'Impact Sur l'Environnement (EIE) Maroc \| GSC | Réalisation d'études d'impact environnemental (EIE) au Maroc selon la loi 12-03. Dossiers d'acceptabilité environnementale. | Étude d'Impact sur l'Environnement (EIE) au Maroc | etude d impact environnemental Maroc | Silo 5 | P1 |
| `/services/environnement/gestion-dechets/` | Gestion & Traitement des Déchets Industriels Maroc \| GSC | Conseil en gestion et valorisation des déchets industriels (banals et dangereux) au Maroc. Conformité loi 28-00. | Conseil en Gestion des Déchets Industriels | gestion dechets industriels Maroc | Silo 5 | P1 |
| `/services/environnement/bilan-carbone/` | Bilan Carbone & Empreinte Environnementale Maroc \| GSC | Réalisation du bilan carbone et calcul des émissions de GES pour entreprises au Maroc. Stratégie de décarbonation. | Réalisation de Bilan Carbone & Décarbonation | bilan carbone Maroc | Silo 5 | P1 |
| `/services/veille-reglementaire/` | Veille Réglementaire HSE Maroc — Plateforme GHSE \| GSC | Service de veille légale et réglementaire HSE au Maroc. Suivi automatique du Bulletin Officiel et Textes Juridiques HSE. | Veille Réglementaire & Juridique HSE au Maroc | veille reglementaire HSE Maroc | Silo 6 | P1 |
| `/services/veille-reglementaire/ghse-suite/` | GHSE-Suite — Logiciel SaaS Veille Réglementaire HSE \| GSC | Découvrez GHSE-Suite, la plateforme marocaine de gestion et conformité réglementaire HSE. Démo gratuite en ligne. | GHSE-Suite : Logiciel de Veille Réglementaire HSE | GHSE-Suite | Silo 6 | P0 |
| `/services/veille-reglementaire/mise-en-conformite/` | Plan de Mise en Conformité HSE Maroc \| GSC | Accompagnement pas à pas pour la mise en conformité réglementaire HSE de votre site industriel au Maroc. | Plan de Mise en Conformité Réglementaire HSE | mise en conformite HSE Maroc | Silo 6 | P1 |
| `/services/etudes-techniques/` | Études Techniques HSE Maroc — HAZOP, ATEX, AMDEC \| GSC | Ingénierie des risques et études techniques HSE au Maroc. HAZOP, HAZID, études ATEX et dossiers de sécurité usine. | Études Techniques HSE & Ingénierie des Risques | etude HAZOP Maroc | Silo 7 | P1 |
| `/services/etudes-techniques/hazop/` | Étude HAZOP Maroc — Analyse des Risques Procédés \| GSC | Réalisation d'études HAZOP pour installations industrielles et de procédés au Maroc. Animateurs HAZOP certifiés. | Étude HAZOP & Analyse des Risques Procédés | etude HAZOP Maroc | Silo 7 | P1 |
| `/services/etudes-techniques/atex/` | Étude & Zonage ATEX Maroc — Document Relatif (DRPCE) \| GSC | Études de zonage ATEX et rédaction du DRPCE pour usines au Maroc. Évaluation des risques d'explosion. | Études & Zonage de Risques ATEX | etude ATEX Maroc | Silo 7 | P1 |
| `/services/etudes-techniques/amdec/` | Étude AMDEC Maroc — Analyse des Modes de Défaillance \| GSC | Étude AMDEC produit, processus et moyen de production au Maroc. Défaillances et criticité des équipements. | Étude AMDEC Processus & Équipements | etude AMDEC Maroc | Silo 7 | P2 |
| `/services/etudes-techniques/etude-risques/` | Évaluation & Document Unique des Risques (DUERP) Maroc \| GSC | Réalisation et mise à jour du document unique d'évaluation des risques professionnels (DUERP) au Maroc. | Évaluation des Risques Professionnels & DUERP | etude de risques Maroc | Silo 7 | P1 |
| `/services/etudes-techniques/etude-dangers/` | Étude de Dangers pour Établissements Classés Maroc \| GSC | Réalisation des études de dangers pour Établissements Classés pour la Protection de l'Environnement (ECPE) au Maroc. | Étude de Dangers pour Établissements Classés | etude de dangers Maroc | Silo 7 | P1 |
| `/services/conseil-qhse/` | Conseil QHSE Maroc — Externalisation & Ingénierie \| GSC | Accompagnement conseil QHSE stratégique et opérationnel pour entreprises au Maroc. Mise à disposition d'experts HSE. | Conseil & Ingénierie QHSE au Maroc | conseil QHSE Maroc | Silo 8 | P0 |
| `/services/conseil-qhse/ingenierie-qhse/` | Ingénierie QHSE & Assistance à Maîtrise d'Ouvrage Maroc \| GSC | AMO et ingénierie QHSE pour projets de construction et d'aménagement industriel au Maroc. | Ingénierie & Assistance à Maîtrise d'Ouvrage QHSE | ingenierie QHSE Maroc | Silo 8 | P1 |
| `/services/conseil-qhse/strategie-hse/` | Elaboration de Stratégie & Feuille de Route HSE \| GSC | Conseil de direction pour la définition de politique et culture sécurité QHSE d'entreprise au Maroc. | Conseil en Stratégie & Culture Sécurité HSE | strategie HSE entreprise Maroc | Silo 8 | P2 |
| `/secteurs/` | Secteurs d'Activité — Conseil QHSE Industrie, BTP \| GSC | Solutions de conseil QHSE adaptées aux enjeux de chaque secteur : Industrie, BTP, Énergie, Mines, Pétrole & Gaz au Maroc. | Solutions QHSE par Secteur d'Activité | conseil QHSE industrie Maroc | Secteurs | P0 |
| `/secteurs/industrie/` | Conseil QHSE Industrie & Usines au Maroc \| GSC | Accompagnement QHSE dédié aux usines et sites industriels au Maroc. Sécurité des procédés, conformité et ISO. | Conseil QHSE pour le Secteur Industriel | conseil QHSE industrie Maroc | Secteurs | P0 |
| `/secteurs/btp/` | Conseil & Sécurité HSE BTP / Construction Maroc \| GSC | Services HSE pour chantiers de BTP et génie civil au Maroc. Coordination SPS, plans de prévention et contrôle. | Sécurité HSE & Coordination SPS dans le BTP | securite HSE BTP Maroc | Secteurs | P0 |
| `/secteurs/energie/` | Conseil QHSE Énergie & EnR au Maroc \| GSC | Ingénierie des risques et conformité QHSE pour les acteurs de l'énergie et des énergies renouvelables au Maroc. | Conseil QHSE pour le Secteur de l'Énergie | QHSE energie Maroc | Secteurs | P1 |
| `/secteurs/petrole-gaz/` | Conseil QHSE Oil & Gas / Pétrole & Gaz Maroc \| GSC | Études de dangers, HAZOP et sécurité incendie pour l'industrie pétrolière et gazière au Maroc. | Ingénierie HSE pour l'Industrie Pétrole & Gaz | QHSE petrole gaz Maroc | Secteurs | P1 |
| `/secteurs/logistique/` | Sécurité HSE Logistique & Entrepôts Maroc \| GSC | Prévention des risques professionnels et sécurité incendie pour plates-formes logistiques au Maroc. | Conseil QHSE pour la Logistique & Entrepôts | QHSE logistique Maroc | Secteurs | P1 |
| `/secteurs/mines/` | Conseil QHSE Sector Mining & Mines au Maroc \| GSC | Accompagnement sécurité, risques majeurs et études environnementales pour l'industrie minière au Maroc. | Ingénierie HSE & Risques pour le Secteur Minier | QHSE mines Maroc | Secteurs | P2 |
| `/secteurs/agroalimentaire/` | Conformité QHSE & HACCP Agroalimentaire Maroc \| GSC | Conseil en sécurité des aliments et santé au travail pour l'industrie agroalimentaire au Maroc. | Conseil QHSE & Hygiène Agroalimentaire | QHSE agroalimentaire Maroc | Secteurs | P2 |
| `/villes/casablanca/` | Cabinet QHSE Casablanca — Audit, Formation & ISO \| GSC | Cabinet de conseil QHSE à Casablanca. Audit HSE, formation SST, certification ISO 45001 pour entreprises casablancaises. | Cabinet Conseil QHSE à Casablanca | cabinet QHSE Casablanca | Villes | P0 |
| `/villes/rabat/` | Cabinet QHSE Rabat — Siege Global Safety Consulting \| GSC | Siège de Global Safety Consulting à Rabat Agdal. Expert audit HSE, conseils ISO et formations sécurité au travail. | Cabinet Conseil QHSE à Rabat | cabinet QHSE Rabat | Villes | P0 |
| `/villes/tanger/` | Cabinet QHSE Tanger — Audit & Formation Industrie \| GSC | Prestations QHSE à Tanger et Tanger Med. Audit usine, formation SST et accompagnement ISO pour la zone franche. | Cabinet Conseil QHSE à Tanger | cabinet QHSE Tanger | Villes | P0 |
| `/villes/kenitra/` | Conseil QHSE Kénitra — Zone Franche & Industrie \| GSC | Audit HSE et formations sécurité à Kénitra (Atlantic Free Zone). Accompagnement ISO 45001 et ISO 14001. | Conseil & Audit QHSE à Kénitra | cabinet QHSE Kenitra | Villes | P1 |
| `/villes/agadir/` | Cabinet QHSE Agadir — Audit & Environnement \| GSC | Conseil QHSE, études d'impact environnemental et formations sécurité incendie pour entreprises à Agadir. | Cabinet Conseil QHSE à Agadir | cabinet QHSE Agadir | Villes | P1 |
| `/villes/marrakech/` | Cabinet QHSE Marrakech — Sécurité & Conformité \| GSC | Conseil et formations HSE à Marrakech. Audits de sécurité incendie et accompagnement certification ISO. | Cabinet Conseil QHSE à Marrakech | cabinet QHSE Marrakech | Villes | P1 |
| `/ghse-suite/` | GHSE-Suite — Plateforme Digitale Veille HSE Maroc \| GSC | Automatisez votre veille réglementaire et légale HSE au Maroc avec GHSE-Suite. Tableau de bord et conformité en temps réel. | GHSE-Suite : La Solution Digitale de Veille HSE | GHSE-Suite | Produit | P0 |
| `/devis-gratuit/` | Demande de Devis Gratuit QHSE \| Global Safety Consulting | Obtenez un devis gratuit en 24h pour vos besoins en audit HSE, formation SST, certification ISO ou étude technique au Maroc. | Obtenez Votre Devis QHSE Gratuit en 24h | devis QHSE Maroc | Conversion | P0 |
| `/a-propos/` | Notre Cabinet QHSE à Rabat — Expertise HSE \| GSC | Présentation de Global Safety Consulting, cabinet d'ingénierie et de conseil QHSE à Rabat. Équipe, valeurs et références. | À Propos de Global Safety Consulting | cabinet QHSE | Institutionnel | P1 |
| `/contact/` | Contactez-nous — Devis Gratuit QHSE \| Global Safety | Contactez nos experts QHSE à Rabat. Devis gratuit et réponse garantie sous 24h. Adresse Agdal, téléphone et e-mail. | Contactez Nos Experts QHSE à Rabat | contact cabinet QHSE | Institutionnel | P0 |
| `/mentions-legales/` | Mentions Légales \| Global Safety Consulting Maroc | Mentions légales et informations juridiques du site global-safety.ma, édité par la société Global Safety Consulting à Rabat. | Mentions Légales | mentions legales GSC | Légal | P0 |
| `/politique-confidentialite/` | Politique de Confidentialité \| Global Safety Consulting | Politique de protection des données personnelles et de traitement informatique de Global Safety Consulting (Loi 09-08). | Politique de Confidentialité & Données | politique confidentialite | Légal | P0 |

---

## 4. Spécifications Techniques On-Page

### 4.1 Métadonnées & Structure Hn

#### Règles strictes pour les balises Title :
- **Longueur :** Strictement entre 50 et 60 caractères (pour éviter la tronquature dans les SERPs).
- **Structure :** `[Mot-clé principal] [Ville/Maroc] — [Action/Précision] | Global Safety Consulting` (ou `GSC`).
- **Interdiction :** Aucun title ne doit être générique (ex: "Services") ni vide.

#### Règles strictes pour les Meta Descriptions :
- **Longueur :** Strictement entre 140 et 155 caractères.
- **Structure :** Doit intégrer le mot-clé principal, un avantage concurrentiel, et un Call-To-Action explicite ("Devis gratuit", "Réponse sous 24h").

#### Structure Hn Cible Page par Page (Exemple d'application pour la Page d'Accueil & Pages Piliers) :

```text
[PAGE D'ACCUEIL /]
H1: Cabinet Conseil QHSE à Rabat — Global Safety Consulting
  H2: Audit HSE & Diagnostic de Sécurité au Maroc
    H3: Audit de conformité réglementaire
    H3: Diagnostic sécurité site industriel
    H3: Évaluation des risques professionnels
  H2: Conseil QHSE & Accompagnement ISO (45001, 9001, 14001)
    H3: Accompagnement ISO 45001 (Santé & Sécurité)
    H3: Accompagnement ISO 14001 (Environnement)
    H3: Accompagnement ISO 9001 (Qualité)
  H2: Formations HSE & Sécurité au Travail
    H3: Formation SST (Sauveteur Secouriste du Travail)
    H3: Formations sécurité incendie et Habilitations électriques
    H3: Formations techniques HAZOP / ATEX
  H2: Études Techniques & Ingénierie des Risques
    H3: Études HAZOP / HAZID & Études ATEX
    H3: Études d'impact environnemental (EIE)
  H2: Nos Secteurs d'Intervention Privilégiés
    H3: Industrie, BTP, Énergie & Pétrole/Gaz
  H2: GHSE-Suite — Plateforme de Veille Réglementaire Digitale
  H2: Nos Références & Témoignages Clients au Maroc
```

### 4.2 Maillage Interne (Checklist QA 5 Règles)
L'agence doit programmer les liens internes dynamiques ou statiques en se conformant à la checklist binaire suivante :

- [ ] **Règle 1 — Pages Piliers de Silo :** Contient des liens descendant vers 100% de ses pages secondaires du même silo, 2 à 3 liens transversaux vers d'autres piliers, 3 à 5 liens vers des articles du blog, et 1 lien direct vers `/devis-gratuit/`.
- [ ] **Règle 2 — Pages Secondaires de Silo :** Contient 1 lien remontant vers sa page pilier, 2 à 3 liens vers des pages sœurs du même silo, 1 à 2 liens transversaux, et 1 bouton vers `/devis-gratuit/`.
- [ ] **Règle 3 — Articles de Blog :** Contient 1 lien contextuel vers la page pilier concernée, 1 lien vers un sous-service, 1 lien d'ancrage vers un Lead Magnet (PDF), et 1 CTA devis.
- [ ] **Règle 4 — Page d'Accueil :** Contient un bloc de maillage vers les 8 pages piliers de services, les 8 pages sectorielles, et les 5 derniers articles du blog.
- [ ] **Règle 5 — Footer Riche :** Liste l'intégralité des 8 services principaux, les 8 secteurs et les 8 villes sous forme de colonnes de liens HTML texte (interdiction d'utiliser des menudropdowns cachés non crawlabiles).

### 4.3 Données Structurées (Schema.org JSON-LD Prêtes à Copier-Coller)

#### 1. Schema Organization (A insérer dans le `<head>` de toutes les pages)
```json
{
  "@context": "https://schema.org",
  "@type": "Organization",
  "name": "Global Safety Consulting",
  "alternateName": "GSC",
  "url": "https://global-safety.ma",
  "logo": "https://global-safety.ma/images/logo-gsc.webp",
  "description": "Cabinet de conseil QHSE à Rabat. Audit HSE, Conseil, Formation SST, Accompagnement ISO 45001, 14001, 9001.",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "68, Av Fal Ould Oumeir, Agdal",
    "addressLocality": "Rabat",
    "postalCode": "10000",
    "addressCountry": "MA"
  },
  "telephone": "+212-661-259-326",
  "email": "contact@global-safety.ma",
  "sameAs": [
    "https://www.linkedin.com/company/global-safety-consulting",
    "https://www.facebook.com/globalsafetyconsulting",
    "https://www.instagram.com/globalsafetyconsulting",
    "https://www.youtube.com/@globalsafetyconsulting"
  ]
}
```

#### 2. Schema LocalBusiness (À insérer sur la Page d'Accueil `/` et `/contact/`)
```json
{
  "@context": "https://schema.org",
  "@type": "LocalBusiness",
  "name": "Global Safety Consulting",
  "image": "https://global-safety.ma/images/og-image.jpg",
  "priceRange": "$$",
  "address": {
    "@type": "PostalAddress",
    "streetAddress": "68, Av Fal Ould Oumeir, Agdal",
    "addressLocality": "Rabat",
    "postalCode": "10000",
    "addressCountry": "MA"
  },
  "geo": {
    "@type": "GeoCoordinates",
    "latitude": 34.0132,
    "longitude": -6.8326
  },
  "openingHoursSpecification": {
    "@type": "OpeningHoursSpecification",
    "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
    "opens": "09:00",
    "closes": "18:00"
  },
  "telephone": "+212-661-259-326"
}
```

#### 3. Schema Service (À insérer dynamiquement sur chaque page service)
```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "Audit HSE au Maroc",
  "description": "Audit complet de conformité HSE pour sites industriels au Maroc. Évaluation des risques, diagnostic sécurité, plan d'action.",
  "provider": {
    "@type": "Organization",
    "name": "Global Safety Consulting",
    "url": "https://global-safety.ma"
  },
  "areaServed": {
    "@type": "Country",
    "name": "Maroc"
  },
  "serviceType": "Audit HSE"
}
```

#### 4. Schema FAQPage (À insérer sur les pages de services, FAQ et articles avec FAQ)
```json
{
  "@context": "https://schema.org",
  "@type": "FAQPage",
  "mainEntity": [
    {
      "@type": "Question",
      "name": "Qu'est-ce qu'un audit HSE ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Un audit HSE est une évaluation systématique de la conformité d'une entreprise aux normes de hygiène, sécurité et environnement."
      }
    },
    {
      "@type": "Question",
      "name": "Combien coûte un audit HSE au Maroc ?",
      "acceptedAnswer": {
        "@type": "Answer",
        "text": "Le coût d'un audit HSE dépend de la taille du site et du secteur d'activité. Contactez Global Safety Consulting pour un devis gratuit sous 24h."
      }
    }
  ]
}
```

#### 5. Schema BreadcrumbList (À insérer sur l'ensemble des pages profondes)
```json
{
  "@context": "https://schema.org",
  "@type": "BreadcrumbList",
  "itemListElement": [
    {
      "@type": "ListItem",
      "position": 1,
      "name": "Accueil",
      "item": "https://global-safety.ma/"
    },
    {
      "@type": "ListItem",
      "position": 2,
      "name": "Services",
      "item": "https://global-safety.ma/services/"
    },
    {
      "@type": "ListItem",
      "position": 3,
      "name": "Audit HSE",
      "item": "https://global-safety.ma/services/audit-hse/"
    }
  ]
}
```

#### 6. Schema Article (À insérer sur chaque article de blog)
```json
{
  "@context": "https://schema.org",
  "@type": "Article",
  "headline": "Guide complet ISO 45001 au Maroc 2026",
  "author": {
    "@type": "Organization",
    "name": "Global Safety Consulting"
  },
  "publisher": {
    "@type": "Organization",
    "name": "Global Safety Consulting",
    "logo": {
      "@type": "ImageObject",
      "url": "https://global-safety.ma/images/logo-gsc.webp"
    }
  },
  "datePublished": "2026-07-01",
  "dateModified": "2026-07-01",
  "image": "https://global-safety.ma/images/blog/iso-45001-guide.jpg"
}
```

### 4.4 Canonicals, Open Graph & Twitter Cards

#### Balise Canonical (Obligatoire sur 100% des URLs) :
Chaque page doit inclure sa propre balise canonical explicite (minuscules, sans trailing slash incohérent) :
```html
<link rel="canonical" href="https://global-safety.ma/services/audit-hse/" />
```

#### Métadonnées Sociales Open Graph & Twitter Cards (Exemple pour `/services/audit-hse/`) :
```html
<!-- Open Graph / Facebook / LinkedIn -->
<meta property="og:type" content="website" />
<meta property="og:url" content="https://global-safety.ma/services/audit-hse/" />
<meta property="og:title" content="Audit HSE Maroc — Diagnostic & Conformité | Global Safety Consulting" />
<meta property="og:description" content="Cabinet spécialisé en audit HSE au Maroc. Diagnostic de conformité réglementaire, sécurité incendie et environnement. Devis en 24h." />
<meta property="og:image" content="https://global-safety.ma/images/og-audit-hse.jpg" />
<meta property="og:locale" content="fr_FR" />
<meta property="og:site_name" content="Global Safety Consulting" />

<!-- Twitter Cards -->
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:url" content="https://global-safety.ma/services/audit-hse/" />
<meta name="twitter:title" content="Audit HSE Maroc — Diagnostic & Conformité | Global Safety Consulting" />
<meta name="twitter:description" content="Cabinet spécialisé en audit HSE au Maroc. Diagnostic de conformité réglementaire, sécurité incendie et environnement. Devis en 24h." />
<meta name="twitter:image" content="https://global-safety.ma/images/og-audit-hse.jpg" />
```

---

## 5. Spécifications Techniques Infrastructure

### 5.1 Sitemap XML
Le sitemap doit être généré dynamiquement à la racine du serveur sur `https://global-safety.ma/sitemap.xml`.
- **Règles d'écriture :** Uniquement des URLs en minuscules, encodage propre sans espace ni `%20`.
- **Fréquence & Priorité :**
  - Accueil (`/`) : `changefreq: daily`, `priority: 1.0`
  - Pages Piliers Services (`/services/audit-hse/`, etc.) & GHSE-Suite : `changefreq: weekly`, `priority: 0.9`
  - Pages Secondaires Services, Secteurs & Villes : `changefreq: monthly`, `priority: 0.8`
  - Articles de Blog : `changefreq: monthly`, `priority: 0.7`
  - Pages Légales : `changefreq: yearly`, `priority: 0.3`

### 5.2 Robots.txt Recommandé
L'agence doit déployer le fichier `robots.txt` exact suivant à la racine :

```text
User-agent: *
Allow: /
Disallow: /api/
Disallow: /admin/
Disallow: /_next/
Disallow: /private/

# Sitemap location
Sitemap: https://global-safety.ma/sitemap.xml
```

### 5.3 Core Web Vitals — Objectifs Chiffrés & Checklist d'Optimisation

| Métrique CWV | Objectif Cible | Action Technique Obligatoire pour l'Agence |
| :--- | :--- | :--- |
| **LCP** (Largest Contentful Paint) | **< 2.5s** | Charger l'image Héro avec `priority` / `rel="preload"`. Pas de lazy-loading sur l'image au-dessus de la ligne de flottaison. |
| **CLS** (Cumulative Layout Shift) | **< 0.1** | Définir les attributs `width` et `height` explicites sur 100% des images et conteneurs d'iframes. |
| **INP** (Interaction to Next Paint) | **< 200ms** | Minifier les scripts JS, découper le long task JS (< 50ms) et différer les scripts tiers (analytics/pixels). |

#### Checklist d'Optimisation de Performance Web :
1. **Conversion des images :** 100% des images au format WebP ou AVIF.
2. **Lazy Loading :** Attribut `loading="lazy"` obligatoire sur toutes les images sous la ligne de flottaison.
3. **Minification & Compression :** Minification automatique CSS/JS et activation de la compression Gzip ou Brotli au niveau serveur (Nginx/Apache/Cloudflare).
4. **Mise en cache HTTP :** Configurer les en-têtes `Cache-Control: public, max-age=31536000, immutable` sur les assets statiques.
5. **CDN :** Intégration du domaine sur Cloudflare (DNS / Proxy CDN).

### 5.4 Gestion des Images
- **Attribut ALT :** Interdiction stricte d'omettre l'attribut `alt`. Chaque image doit comporter un texte descriptif incluant le mot-clé de la page.
- **Formats :** WebP/AVIF avec fallback PNG/JPG.
- **Nommage des fichiers :** Noms explicites sans majuscule ni espace (ex: `audit-hse-site-industriel-maroc.webp`).

---

## 6. Spécifications UX / CRO (Conversion Rate Optimization)

### 6.1 Refonte de la Navigation Header & Footer

#### Header (Menu Principal Sticky) :
- Logo GSC (cliquable vers `/`).
- Navigation :
  - **Services** (Menu déroulant survol/clic listant les 8 piliers).
  - **Secteurs** (Menu déroulant listant les 8 secteurs).
  - **GHSE-Suite** (Lien direct mis en valeur avec badge "SaaS").
  - **SEO Local / Villes** (Menu déroulant "Nos Implantations").
  - **Ressources / Blog**.
  - **À Propos**.
- **CTA Principal en Nav Header :** Bouton vert/bleu bien visible : `"Demander un Devis"` (lien vers `/devis-gratuit/`).

#### Correction de la Page `/industries` :
- L'URL `/industries` actuelle (page vide) doit être redirigée par redirection permanente **301** vers `/secteurs/`. La nouvelle page `/secteurs/` doit présenter les fiches descriptives complètes des 8 secteurs.

#### Footer Riche (4 colonnes textuelles) :
- Colonne 1 : À propos GSC + Coordonnées (Adresse Agdal, Tél, Email) + Réseaux sociaux.
- Colonne 2 : Nos Services QHSE (8 liens).
- Colonne 3 : Vos Secteurs d'Activité (8 liens).
- Colonne 4 : Implantations Maroc (Casablanca, Rabat, Tanger, Kénitra, Agadir, Marrakech, Fès, Oujda).
- Ligne du bas : Mentions Légales | Politique de Confidentialité | Copyright 2026 GSC.

### 6.2 Éléments Flottants & Conversion Instantanée
1. **CTA Sticky Bas d'Écran (Mobile & Desktop) :** Bannière fixe en bas d'écran avec le texte `"Besoin d'un devis QHSE sous 24h ?"` + Bouton `"Demander un Devis Gratuit"`.
2. **Bouton WhatsApp Flottant :** Widget en bas à droite (icône officielle WhatsApp, couleur `#25D366`) qui ouvre un tchat direct vers `+212661259326` avec le message pré-rempli : `"Bonjour, je souhaite obtenir des informations sur vos prestations QHSE."`.
3. **Module Chat en Ligne :** Intégration de l'outil Tidio ou Chatra s'déclenchant après 15s de session.

### 6.3 Formulaires Qualifiés & Landing Pages de Conversion

#### Formulaire de Devis Qualifié (À déployer sur `/devis-gratuit/` et en bas de pages services) :
- Champs requis :
  - `Nom & Prénom` (Text input, obligatoire)
  - `Email professionnel` (Email input, obligatoire)
  - `Téléphone / WhatsApp` (Tel input, obligatoire)
  - `Nom de la Société` (Text input, obligatoire)
  - `Service Souhaité` (Dropdown select, obligatoire : *Audit HSE / Formation HSE / Certification ISO / Sécurité Incendie / Études Techniques / Environnement / Veille Réglementaire / Autre*)
  - `Budget Estimé` (Dropdown : *< 10 000 MAD / 10 000 - 50 000 MAD / 50 000 - 100 000 MAD / > 100 000 MAD*)
  - `Délai de Réalisation` (Dropdown : *Immédiat (< 2 semaines) / 1 à 3 mois / > 3 mois*)
  - `Description du Besoin` (Textarea, optionnel)
  - Bouton Submit : `"Obtenir mon Devis Gratuit (Réponse sous 24h)"`
  - Reassurance sous le bouton : *"Données confidentielles — Conformité Loi 09-08 — Pas de spam"*.

#### Landing Pages de Conversion à Créer par l'Agence :
- `/devis-gratuit/` (Formulaire complet de devis).
- `/audit-gratuit/` (Formulaire de demande d'ébauche d'audit).
- `/demo-ghse-suite/` (Formulaire de démo du logiciel SaaS).

#### Lead Magnets à Intégrer :
L'agence doit prévoir un composant "Capture d'Email / Lead Magnet" téléchargeable sur les pages de blog et ressources :
1. *Guide ISO 45001 complet PDF* (Emplacement: `/ressources/guides/iso-45001/`).
2. *Checklist Audit HSE PDF* (Emplacement: `/ressources/checklists/audit-hse/`).
3. *Modèle DUERP Word/PDF* (Emplacement: `/ressources/guides/duerp/`).

### 6.4 Preuve Sociale & Éléments de Réassurance
L'agence doit intégrer dans la page d'accueil et les gabarits de service :
- **Bandeau Logos Clients :** Carousel ou grille de 15-20 logos d'entreprises/industries majeures au Maroc.
- **Bloc Témoignages :** Minimum 5 avis clients structurés avec nom, poste, entreprise et note 5 étoiles.
- **Compteurs Chiffres Clés :**
  - `+150` Audits & Projets Réalisés
  - `+50` Entreprises Accompagnées
  - `100%` Conformité Réglementaire
  - `24h` Délais Moyen de Réponse
- **Badge Google Reviews :** Widget affichant la note Google Business (ex: 4.9/5 stars).

---

## 7. Pages Légales et Conformité

L'agence web doit créer et intégrer deux pages légales complètes, obligatoires pour la conformité réglementaire au Maroc (Loi n° 09-08 relative à la protection des personnes physiques à l'égard du traitement des données à caractère personnel) :

1. `/mentions-legales/` : Contenant la raison sociale (Global Safety Consulting), l'adresse du siège (68, Av Fal Ould Oumeir, Agdal, Rabat), le numéro de téléphone, l'email, le nom du directeur de publication, l'hébergeur du site, et la déclaration CNDP.
2. `/politique-confidentialite/` : Détaillant les modalités de collecte des données via les formulaires, la durée de conservation des données, les droits d'accès/rectification, et la politique de cookies.

---

## 8. Plan de Migration et Priorisation (Backlog Technique & Effort)

Le backlog ci-dessous découpe le travail d'ingénierie web en 3 sprints de livraison avec l'estimation exacte des charges en heures de développement :

### Sprint 1 (Semaines 1-2) — P0 : Correctifs Critiques & Socle SEO (Effort Total : 87h)
| # | Tâche Technique | Priorité | Effort (h) | Métier Responsable |
| :--- | :--- | :--- | :--- | :--- |
| 1 | Redirection 301 de `/industries` vers `/secteurs/` et création gabarit secteur | P0 | 4h | Développeur Frontend |
| 2 | Implémentation du système de balises Title et Meta Descriptions dynamiques | P0 | 4h | Développeur Backend |
| 3 | Refonte de la structure Hn sur la page d'accueil et gabarits | P0 | 6h | Développeur Frontend |
| 4 | Optimisation du Title de la page d'accueil | P0 | 1h | Développeur Frontend |
| 5 | Ajout de la page `/ghse-suite/` et correction du sitemap XML (XML valide) | P0 | 3h | Développeur Backend |
| 6 | Migration SPA → SSR/HTML statique pour les 4 pages services de base | P0 | 16h | Architecte Web / Dev |
| 7 | Implémentation des 6 schémas Schema.org JSON-LD (Organization, Local, etc.) | P0 | 8h | Développeur Backend |
| 8 | Intégration des balises canonicals automatiques sur 100% des URLs | P0 | 2h | Développeur Backend |
| 9 | Intégration des balises Open Graph et Twitter Cards | P0 | 4h | Développeur Frontend |
| 10 | Nettoyage des URLs (suppression majuscules `%20`, réécriture propre) | P0 | 2h | Développeur Backend |
| 11 | Ajout des attributs `alt` manquants sur toutes les images existantes | P0 | 4h | Intégrateur / Dev |
| 12 | Création de la Landing Page `/devis-gratuit/` avec formulaire qualifié | P0 | 6h | Développeur Frontend |
| 13 | Création du header sticky + CTA Devis + WhatsApp flottant | P0 | 3h | Développeur Frontend |
| 14 | Création des 8 pages piliers de Services (Gabarits & Contenu initial) | P0 | 24h | Intégrateur / Dev |

### Sprint 2 (Semaines 3-4) — P1 : Architecture Profonde & CRO (Effort Total : 106h)
| # | Tâche Technique | Priorité | Effort (h) | Métier Responsable |
| :--- | :--- | :--- | :--- | :--- |
| 15 | Création des 20+ pages secondaires de services (Audit, ISO, Formation, Incendie) | P1 | 48h | Intégrateur Web |
| 16 | Intégration du maillage interne automatisé / composant de maillage | P1 | 8h | Développeur Backend |
| 17 | Refonte de la page `/contact/` avec carte Google Maps interactive | P1 | 4h | Développeur Frontend |
| 18 | Intégration des composants de preuve sociale (Logos, Témoignages, Compteurs) | P1 | 6h | Intégrateur / Dev |
| 19 | Déploiement du Fil d'Ariane (Breadcrumb HTML + Schema.org) | P1 | 4h | Développeur Frontend |
| 20 | Création des pages légales (`/mentions-legales/`, `/politique-confidentialite/`) | P1 | 4h | Intégrateur Web |
| 21 | Création de la structure du Blog (`/blog/`, catégories, pagination, filtres) | P1 | 8h | Développeur Frontend |
| 22 | Intégration du module de capture Lead Magnets (modales et formulaires PDF) | P1 | 6h | Développeur Frontend |
| 23 | Intégration du Chat en ligne (Tidio) + Trigger automatisé | P1 | 2h | Développeur Frontend |
| 24 | Optimisation Core Web Vitals (WebP, Compression Brotli, CDN Cloudflare) | P1 | 8h | SysAdmin / Dev |
| 25 | Création des 3 premières pages locales (`/villes/casablanca/`, `/rabat/`, `/tanger/`) | P1 | 8h | Intégrateur Web |

### Sprint 3 (Mois 2-3) — P2 : SEO Local Profond & Fonctionnalités Avancées (Effort Total : 76h)
| # | Tâche Technique | Priorité | Effort (h) | Métier Responsable |
| :--- | :--- | :--- | :--- | :--- |
| 26 | Déploiement des pages locales secondaires (Kénitra, Agadir, Marrakech, Fès, Oujda) | P2 | 24h | Intégrateur Web |
| 27 | Déploiement de la matrice croisée Villes × Services (97 sous-pages locales) | P2 | 32h | Intégrateur Web |
| 28 | Création de la section `/ressources/` (FAQ, Études de cas) | P2 | 12h | Développeur Frontend |
| 29 | Mise en place d'un système A/B Testing sur les CTA de conversion | P2 | 8h | Développeur Frontend |

---

## 9. Livrables Attendus de l'Agence Web

À l'issue de la prestation, l'agence web retenue doit obligatoirement fournir à Primex Software et GSC les livrables suivants :

1. **Code Source & Dépôt :** Accès complet au dépôt Git (GitHub / GitLab) du code source refondu du site.
2. **Couverture de Pages :** Déploiement effectif de l'intégralité de la structure d'URLs spécifiée à la section 3 (minimum 60+ URLs uniques au Sprint 2, 100+ URLs au Sprint 3).
3. **Rapport d'Indexabilité HTML Brut :** Preuve que 100% des URLs retournent leur contenu textuel en HTML statique ou SSR au premier chargement.
4. **Validation des Données Structurées :** Rapport de validation à 0 erreur / 0 avertissement sur le *Google Rich Results Test* pour les schémas Organization, LocalBusiness, Service, FAQPage, BreadcrumbList et Article.
5. **Rapport de Performance PageSpeed Insights :**
   - Score Performance Desktop : **>= 90/100**
   - Score Performance Mobile : **>= 85/100**
   - Validation conforme des Core Web Vitals (LCP < 2.5s, CLS < 0.1, INP < 200ms).
6. **Sitemap XML & Search Console :** Fichier `sitemap.xml` propre soumis sans erreur dans Google Search Console.
7. **Guide de Prise en Main CMS :** Documentation technique expliquant comment rédiger et publier de nouveaux articles de blog et pages de services sans dégrader le SEO technique.

---

## 10. Critères de Recette (Definition of Done)

Pour valider le PV de recette technique et débloquer la livraison, Primex Software appliquera la checklist binaire binaire (Fait / Non Fait) ci-dessous :

### Checklist 1 — Technique & Rendu (Pass/Fail)
- [ ] **Rendu HTML :** JavaScript désactivé, 100% des titres H1-H3 et paragraphes sont visibles dans le DOM.
- [ ] **URLs Propres :** Aucune URL ne comporte de majuscule, d'espace encodé `%20` ou d'extension type `.php` / `.html`.
- [ ] **Redirections :** La page `/industries` renvoie une redirection 301 vers `/secteurs/`.
- [ ] **Sitemap :** Le fichier `/sitemap.xml` est valide, ne contient que des URLs HTTP 200 et inclut `/ghse-suite/`.
- [ ] **Robots.txt :** Le fichier `/robots.txt` est présent à la racine et pointe vers la bonne URL de sitemap.
- [ ] **Canonical :** 100% des pages possèdent une balise `rel="canonical"` auto-référente exact.

### Checklist 2 — Contenu On-Page & Balisage (Pass/Fail)
- [ ] **Titles :** Chaque page dispose d'une balise Title unique comprise entre 50 et 60 caractères.
- [ ] **Meta Descriptions :** 100% des pages possèdent une meta description unique entre 140 et 155 caractères.
- [ ] **Balise H1 :** Strictement UNE SEULE balise H1 par page, contenant le mot-clé principal spécifié.
- [ ] **Images Alt :** 100% des images possèdent un attribut `alt` renseigné et pertinent.
- [ ] **Breadcrumb :** Le fil d'Ariane est physiquement affiché sur toutes les pages sauf l'accueil et est balisé en JSON-LD.

### Checklist 3 — UX, CRO & Tunnels (Pass/Fail)
- [ ] **Header Sticky :** Le menu reste visible au scroll avec le bouton CTA `"Demander un Devis"`.
- [ ] **WhatsApp :** Le bouton WhatsApp flottant est fonctionnel sur Mobile et Desktop.
- [ ] **Formulaire :** Le formulaire `/devis-gratuit/` contient les champs de qualification de budget et de service et transmet l'email avec succès.
- [ ] **Reassurance :** Les logos clients et témoignages sont visibles sur la page d'accueil.

### Checklist 4 — Performance (Pass/Fail)
- [ ] **Format Images :** 100% des images servies sont au format WebP ou AVIF.
- [ ] **PageSpeed :** Score PageSpeed Insights Desktop >= 90/100.

---

## 11. Annexes

### Annexe 1 — Glossaire des Mots-Clés Prioritaires P0 par Silo

| Silo | Mot-Clé Principal | Volume / Intention | URL Cible Dédiée |
| :--- | :--- | :--- | :--- |
| **Silo 1 : Audit** | `audit HSE Maroc` | Commerciale / Transactionnelle | `/services/audit-hse/` |
| **Silo 1 : Audit** | `audit conformite reglementaire Maroc` | Transactionnelle | `/services/audit-hse/conformite-reglementaire/` |
| **Silo 2 : Incendie** | `securite incendie Maroc` | Commerciale / Transactionnelle | `/services/securite-incendie/` |
| **Silo 2 : Incendie** | `plan evacuation Maroc` | Transactionnelle | `/services/securite-incendie/plan-evacuation/` |
| **Silo 3 : ISO** | `certification ISO Maroc` | Commerciale / Transactionnelle | `/services/accompagnement-iso/` |
| **Silo 3 : ISO** | `ISO 45001 Maroc` | Transactionnelle | `/services/accompagnement-iso/iso-45001/` |
| **Silo 3 : ISO** | `ISO 9001 Maroc` | Transactionnelle | `/services/accompagnement-iso/iso-9001/` |
| **Silo 3 : ISO** | `ISO 14001 Maroc` | Transactionnelle | `/services/accompagnement-iso/iso-14001/` |
| **Silo 4 : Formation** | `formation HSE Maroc` | Commerciale / Transactionnelle | `/services/formation-hse/` |
| **Silo 4 : Formation** | `formation SST Maroc` | Transactionnelle | `/services/formation-hse/sst/` |
| **Silo 4 : Formation** | `formation CACES Maroc` | Transactionnelle | `/services/formation-hse/caces/` |
| **Silo 4 : Formation** | `habilitation electrique Maroc` | Transactionnelle | `/services/formation-hse/habilitation-electrique/` |
| **Silo 5 : Environnement** | `etude d impact environnemental Maroc` | Commerciale / Transactionnelle | `/services/environnement/etude-impact/` |
| **Silo 6 : Veille** | `GHSE-Suite` | Marque / SaaS | `/services/veille-reglementaire/ghse-suite/` |
| **Silo 7 : Études** | `etude HAZOP Maroc` | Commerciale / Technique | `/services/etudes-techniques/hazop/` |
| **Silo 7 : Études** | `etude ATEX Maroc` | Commerciale / Technique | `/services/etudes-techniques/atex/` |
| **Silo 8 : Conseil** | `conseil QHSE Maroc` | Commerciale / Transactionnelle | `/services/conseil-qhse/` |
| **SEO Local** | `cabinet QHSE Casablanca` | Locale / Commerciale | `/villes/casablanca/` |
| **SEO Local** | `cabinet QHSE Rabat` | Locale / Commerciale | `/villes/rabat/` |

---

### Annexe 2 — Exemple de Page Locale Complète (Casablanca) comme Gabarit d'Intégration

**URL :** `/villes/casablanca/` (ou sous-page `/villes/casablanca/audit-hse/`)
**Title :** `Cabinet QHSE Casablanca — Audit, Formation & ISO | GSC`
**Meta description :** `Cabinet de conseil QHSE à Casablanca par Global Safety Consulting. Audit HSE, formation SST, accompagnement ISO 45001 pour industriels. Devis gratuit 24h.`
**H1 :** `Cabinet Conseil QHSE à Casablanca — Audit, Formation & Conformité`

#### Structure de Contenu HTML Cible pour l'Intégrateur :

```html
<article class="page-locale">
  <!-- Breadcrumb -->
  <nav aria-label="breadcrumb" class="breadcrumb">
    <ol itemscope itemtype="https://schema.org/BreadcrumbList">
      <li itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">
        <a itemprop="item" href="https://global-safety.ma/"><span itemprop="name">Accueil</span></a>
        <meta itemprop="position" content="1" />
      </li>
      <li itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">
        <a itemprop="item" href="https://global-safety.ma/villes/"><span itemprop="name">Villes</span></a>
        <meta itemprop="position" content="2" />
      </li>
      <li itemprop="itemListElement" itemscope itemtype="https://schema.org/ListItem">
        <span itemprop="name">Casablanca</span>
        <meta itemprop="position" content="3" />
      </li>
    </ol>
  </nav>

  <!-- Hero Section -->
  <header class="hero-locale">
    <h1>Cabinet Conseil QHSE à Casablanca — Audit, Formation & Conformité</h1>
    <p class="lead">Global Safety Consulting accompagne les entreprises et industries de la région Grand Casablanca dans leur mise en conformité réglementaire, la certification ISO et la sécurité au travail.</p>
    <a href="/devis-gratuit/" class="btn btn-primary">Demander un Devis Gratuit à Casablanca</a>
  </header>

  <!-- Section 1 : Problématique Locale -->
  <section class="content-block">
    <h2>Pourquoi Réaliser un Audit & Accompanement QHSE à Casablanca ?</h2>
    <p>Casablanca, capitale économique du Maroc et premier pôle industriel du pays, concentre les plus grandes zones d'activités (Aïn Sebaâ, Tit Mellil, Sidi Bernoussi, Mohammedia). Les exigences réglementaires en matière de sécurité du travail et de protection de l'environnement y sont particulièrement appliquées par les autorités et les inspecteurs du travail.</p>
  </section>

  <!-- Section 2 : Nos Prestations à Casablanca -->
  <section class="services-locaux">
    <h2>Nos Services QHSE pour les Entreprises Casablancaises</h2>
    <div class="grid-services">
      <div class="card-service">
        <h3>Audit HSE & Diagnostic de Conformité</h3>
        <p>Évaluation complète de vos installations industrielles à Casablanca par rapport au Code du travail marocain.</p>
        <a href="/services/audit-hse/">Découvrir nos audits HSE</a>
      </div>
      <div class="card-service">
        <h3>Accompagnement Certification ISO 45001, 9001 & 14001</h3>
        <p>Mise en place de votre Système de Management Intégré (SMI) jusqu'à l'obtention de la certification.</p>
        <a href="/services/accompagnement-iso/">Découvrir nos offres ISO</a>
      </div>
      <div class="card-service">
        <h3>Formations HSE & Secourisme SST</h3>
        <p>Formations de vos équipes sur site à Casablanca : SST, Habilitations électriques, CACES et Secourisme.</p>
        <a href="/services/formation-hse/">Voir le catalogue formation</a>
      </div>
    </div>
  </section>

  <!-- Section 3 : Secteurs d'Activité à Casablanca -->
  <section class="secteurs-locaux">
    <h2>Secteurs Industriels Couverts dans le Grand Casablanca</h2>
    <ul>
      <li>Industrie Automobile (Sous-traitants et équipementiers)</li>
      <li>Industrie Agroalimentaire & Pharmeceutique</li>
      <li>BTP, Construction et Équipements d'Infrastructures</li>
      <li>Logistique, Plateformes Multimodales & Entrepôts</li>
      <li>Chimie, Parachimie et Pétrole/Gaz</li>
    </ul>
  </section>

  <!-- Section 4 : Reassurance & Références -->
  <section class="reassurance-locale">
    <h2>Pourquoi Choisir Global Safety Consulting à Casablanca ?</h2>
    <ul>
      <li><strong>Proximité & Intervention Rapide :** Déplacement de nos auditeurs sous 24 à 48h dans toute la région.</li>
      <li><strong>Experts Certifiés :** Consultation délivrée par des ingénieurs certifiés IRCA et universitaires HSE.</li>
      <li><strong>Logiciel GHSE-Suite Inclus :** Accès à notre plateforme de veille réglementaire marocaine.</li>
    </ul>
  </section>

  <!-- Section 5 : FAQ Locale -->
  <section class="faq-locale">
    <h2>Foire Aux Questions — Conseil QHSE à Casablanca</h2>
    <div class="faq-item">
      <h3>Quels sont les délais d'intervention pour un audit HSE à Casablanca ?</h3>
      <p>Nos auditeurs interviennent sur votre site dans le Grand Casablanca sous 48 heures après validation du devis.</p>
    </div>
    <div class="faq-item">
      <h3>Disposez-vous d'une équipe de formateurs SST certifiés à Casablanca ?</h3>
      <p>Oui, nous dispensons les formations SST en intra-entreprise directement dans vos locaux à Casablanca.</p>
    </div>
  </section>

  <!-- CTA de Fin de Page -->
  <footer class="cta-bottom">
    <h2>Besoin d'un Conseil ou d'un Devis QHSE à Casablanca ?</h2>
    <p>Contactez nos équipes d'ingénieurs au <strong>+212 661 259-326</strong> ou demandez votre devis en ligne.</p>
    <a href="/devis-gratuit/" class="btn btn-secondary">Obtenir mon Devis Gratuit</a>
  </footer>
</article>
```

---
"""

with open('GSC_TECHNICAL_SEO_MASTER_SPEC.md', 'w', encoding='utf-8') as f:
    f.write(spec_content.strip())

print("GSC_TECHNICAL_SEO_MASTER_SPEC.md generated successfully!")
