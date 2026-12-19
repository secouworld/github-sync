# 🔗 Synchronisation — Projets GitHub

Fichier de traçage et de synchronisation des projets GitHub.

Léger (markdown uniquement), trié par catégorie, lisible directement sur GitHub.
Uniquement du markdown, du code et des prompts. Aucun fichier volumineux.

---

## 📑 Table des matières

- [📋 Vue d'ensemble](#-vue-densemble)
- [👔 Tous les métiers — Dépôt central](#-tous-les-métiers--dépôt-central)
  - [Tableau récapitulatif par secteur](#tableau-récapitulatif-par-secteur)
  - [Détail par secteur — métiers et idées de logiciels](#détail-par-secteur---métiers-et-idees-de-logiciels)
  - [Précautions de conception](#précautions-de-conception)
- [🎮 Consoles, domaines et catégories complémentaires](#-consoles-domaines-et-catégories-complémentaires)
- [📦 Dépôts détaillés (tableau)](#-dépôts-détaillés-tableau)
- [💻 Scripts de synchronisation et création de dépôts](#-scripts-de-synchronisation-et-création-de-dépôts)
- [🤖 Prompts IA](#-prompts-ia)
- [📅 Historique des synchronisations](#-historique-des-synchronisations)
- [⚙️ Comment utiliser ce fichier](#-comment-utiliser-ce-fichier)

---

## 📋 Vue d'ensemble

| Champ | Valeur |
|-------|--------|
| Propriétaire | `@secouworld` |
| Dernière mise à jour | `2026-12-18` |
| Total dépôts détectés (publics du compte) | `73` |
| Total dépôts du compte (publics et privés) | `75` |
| Dépôts ciblés uniques | `72` |
| Dépôts cibles publics présents | `72` |
| Dépôts cibles absents | `0` |
| Catégories de classement couvertes | `3` (Autre, Logiciel, Utilitaires) |
| Groupes de la liste canonique | `5` (15 consolidés, 26 métiers, 8 consoles, 7 domaines/documentation, 14 variantes) + `Secouba-diedhiou` + `politique` |
| Répartition par classement | `Autre: 7; Logiciel: 46; Utilitaires: 19` |
| Structures locales disponibles (préparées ou préexistantes) | `72 / 72` |
| Copies de contenu dans `sources-ouvertes` | `71 / 71 dépôts-catégories uniques` (75 dossiers locaux au total; 4 dossiers hérités/doublons conservés; dépôt personnel `Secouba-diedhiou` non copié) |
| Statut | `72 dépôts cibles publics vérifiés; aucun dépôt cible absent au relevé du 2026-12-18` |

## 👔 Tous les métiers — Dépôt central

Objectif : **un dépôt par secteur de métier**, ou **un dépôt central couvrant tous les métiers**, pour développer des logiciels, outils et applications qui améliorent chaque profession.

Chaque métier listé ci-dessous inclut :
- ✅ Une case à cocher pour marquer le dépôt créé
- 💡 Des idées de logiciels / outils à développer

---

### Tableau récapitulatif par secteur

| # | Secteur | Métiers principaux | Dépôt créé ? | Idée logiciel principale |
|---|---------|-------------------|--------------|--------------------------|
| 1 | Santé & Médical | Médecin, Infirmier, Dentiste, Pharmacien, Kinésithérapeute | [x] | Dossier patient numérique, prise de rendez-vous |
| 2 | Éducation & Enseignement | Professeur, Directeur, Formateur, Aide-soignant scolaire | [x] | ENT, gestion des notes, emploi du temps |
| 3 | Justice & Droit | Avocat, Juge, Greffier, Notaire, Huissier | [x] | Gestion de dossiers juridiques, e-signature |
| 4 | Administration & Fonction publique | Agent administratif, Maire, Préfecture, Douane | [x] | Démarches en ligne, guichet unique |
| 5 | Finance & Comptabilité | Comptable, Auditeur, Trésorier, Analyste financier | [x] | Facturation, gestion de paie, déclaration fiscale |
| 6 | Commerce & Vente | Vendeur, Caissier, Responsable magasin, Acheteur | [x] | Caisse enregistreuse, stock, fidélité client |
| 7 | Industrie & Manufacturing | Ouvrier, Régleur, Chef d'atelier, Quality manager | [x] | Gestion de production, maintenance préventive |
| 8 | BTP & Construction | Maçon, Électricien, Plombier, Architecte, Conducteur de travaux | [x] | Devis, chantier, suivi de chantier, BIM |
| 9 | Transport & Logistique | Chauffeur, Livreur, Magasinier, Transitier | [x] | Suivi de flotte, optimisation de tournées |
| 10 | Agriculture, Pêche, Forêt | Agriculteur, Éleveur, Viticulteur, Pêcheur, Bûcheron | [x] | Gestion de parcelle, suivi du bétail, météo agricole |
| 11 | Énergie & Environnement | Technicien éolien, Électricien réseau, Éboueur, Recycleur | [x] | Gestion de consommation, tri des déchets, énergies renouvelables |
| 12 | Informatique & Numérique | Développeur, Sysadmin, Data analyst, Cybersécurité | [x] | Outils de dev, monitoring, sécurité, IA |
| 13 | Média, Communication, Arts & Culture | Journaliste, Graphiste, Musicien, Acteur, Conservateur | [x] | CMS, montage vidéo, diffusion, billetterie |
| 14 | Hôtellerie, Restauration, Tourisme | Réceptionniste, Serveur, Chef cuisinier, Guide touristique | [x] | Réservation en ligne, PMS, gestion de salle |
| 15 | Services à la personne & Social | Aide à domicile, Assistant social, Éducateur, Baby-sitter | [x] | Planning d'interventions, suivi de bénéficiaires |
| 16 | Sécurité, Défense, Police, Pompier | Policier, Gendarme, Pompier, Agent de sécurité, Militaire | [x] | Rapport d'intervention, gestion de patrouille |
| 17 | Recherche & Science | Chercheur, Ingénieur de recherche, Labo, Technicien de labo | [x] | Gestion de laboratoire, publication, données de recherche |
| 18 | Ingénierie & Architecture | Ingénieur civil, Dessinateur, Urbaniste, Géomètre | [x] | CAO/DAO, calcul de structure, plan d'urbanisme |
| 19 | Immobilier | Agent immobilier, Gestionnaire de syndic, Diagnostiqueur | [x] | Gestion de biens, location, syndic de copropriété |
| 20 | RH & Recrutement | Chargé de recrutement, Responsable RH, Paie, Formateur | [x] | ATS, gestion des congés, évaluation des compétences |
| 21 | Marketing & Publicité | Chef de produit, Community manager, Graphiste, SEO | [x] | Campagnes publicitaires, réseaux sociaux, analytics |
| 22 | Artisanat & Métiers d'art | Cordonnier, Tapissier, Bijoutier, Céramiste, Sellier | [x] | Gestion d'atelier, catalogue, vente en ligne artisanale |
| 23 | Sport & Loisir | Entraîneur, Sportif, Arbitre, Gérant de salle, Animateur | [x] | Gestion de club, suivi sportif, réservation de créneaux |
| 24 | Religion & Spiritualité | Prêtre, Pasteur, Imam, Rabbin, Aumônier | [x] | Gestion de paroisse, dons, agenda liturgique |
| 25 | Aéronautique & Espace | Pilote, Contrôleur aérien, Mécanicien aéronautique, Astronaute | [x] | Plan de vol, maintenance aéronautique, suivi météo |
| 26 | Maritime & Fluvial | Marin, Capitaine, Dockworker, Pêcheur maritime, Sauveteur | [x] | Gestion de port, navigation, suivi de cargaison |

---


### Détail par secteur — métiers et idées de logiciels

#### 1️⃣ Santé & Médical

**Métiers :** Médecin généraliste, Spécialiste, Chirurgien, Infirmier, Infirmière, Dentiste, Pharmacien, Préparateur en pharmacie, Kinésithérapeute, Ostéopathe, Sage-femme, Auxiliaire de vie, Ambulancier, Laborantin, Orthophoniste, Psychologue, Psychiatre.

**Idées de logiciels :**
- Dossier médical partagé (DMP) simplifié
- Prise de rendez-vous en ligne avec rappels automatiques
- Gestion des ordonnances et renouvellement
- Télémédecine et visioconférence sécurisée
- Facturation et télétransmission (Sécurité sociale, mutuelles)
- Gestion de stock de médicaments en officine

**Statut dépôt :** [x] `https://github.com/secouworld/sante-medical`

---

#### 2️⃣ Éducation & Enseignement

**Métiers :** Professeur des écoles, Collège, Lycée, Professeur d'université, Directeur d'établissement, CPE, AED, Formateur, Aide éducateur, Bibliothécaire scolaire, Conseiller d'orientation.

**Idées de logiciels :**
- Espace numérique de travail (ENT) pour école/collège/lycée
- Cahier de texte numérique et emploi du temps
- Gestion des notes, moyennes et bulletins
- Plateforme de cours en ligne (LMS)
- Communication parents-enseignants
- Gestion des absences et retards

**Statut dépôt :** [x] `https://github.com/secouworld/education-enseignement`

---

#### 3️⃣ Justice & Droit

**Métiers :** Avocat, Avoué, Juge, Greffier, Notaire, Huissier de justice, Expert judiciaire, Médiateur, Conciliateur, Clerc de notaire, Avocat d'affaires.

**Idées de logiciels :**
- Gestion de dossiers juridiques et procédures
- E-signature de contrats et actes notariés
- Veille juridique et jurisprudence
- Agenda d'audiences et rendez-vous clients
- Facturation d'honoraires et time-tracking
- Archivage sécurisé de documents juridiques

**Statut dépôt :** [x] `https://github.com/secouworld/justice-droit`

---

#### 4️⃣ Administration & Fonction publique

**Métiers :** Agent administratif, Secrétaire de mairie, Attaché territorial, Directeur général des services, Agent de préfecture, Douanier, Inspector des impôts, Postier.

**Idées de logiciels :**
- Guichet unique de démarches administratives en ligne
- Gestion d'état civil (naissance, mariage, décès)
- Délibérations et conseil municipal
- Gestion des budgets publics et marchés publics
- Correspondance administrative et archivage
- Accueil du public et prise de rendez-vous mairie

**Statut dépôt :** [x] `https://github.com/secouworld/administration-publique`

---

#### 5️⃣ Finance & Comptabilité

**Métiers :** Comptable, Expert-comptable, Commissaire aux comptes, Trésorier, Analyste financier, Gestionnaire de paie, Contrôleur de gestion, Courtier, Banquier, Conseiller en gestion de patrimoine.

**Idées de logiciels :**
- Comptabilité générale et analytique
- Facturation et suivi des paiements
- Gestion de la paie et déclarations sociales
- Déclaration fiscale (TVA, IS, IR)
- Tableau de bord financier et reporting
- Gestion de portefeuille et investissements

**Statut dépôt :** [x] `https://github.com/secouworld/finance-compta`

---

#### 6️⃣ Commerce & Vente

**Métiers :** Vendeur, Vendeuse, Caissier, Responsable de magasin, Acheteur, Commercial, Représentant, Négociateur, Merchandiser, Conseiller de vente.

**Idées de logiciels :**
- Caisse enregistreuse (POS) et terminal de paiement
- Gestion de stock et inventaire
- Programme de fidélité client et CRM
- Ventes en ligne (e-commerce) et click-and-collect
- Analyse des ventes et prévisions
- Gestion des fournisseurs et approvisionnements

**Statut dépôt :** [x] `https://github.com/secouworld/commerce-vente`

---

#### 7️⃣ Industrie & Manufacturing

**Métiers :** Ouvrier d'usine, Opérateur de machine, Régleur, Chef d'atelier, Responsable qualité, Maintenance industrielle, Cariste, Conducteur de ligne, Opérateur CN.

**Idées de logiciels :**
- Gestion de production (GPAO) et ordonnancement
- Maintenance préventive et curative des machines
- Contrôle qualité et traçabilité des lots
- Gestion des matières premières et approvisionnement
- Tableau de bord de performance industrielle (OEE)
- Gestion des déchets industriels et recyclage

**Statut dépôt :** [x] `https://github.com/secouworld/industrie-manufacturing`

---

#### 8️⃣ BTP & Construction

**Métiers :** Maçon, Électricien, Plombier, Chauffagiste, Carreleur, Peintre, Couvreur, Charpentier, Architecte, Conducteur de travaux, Dessinateur, Géomètre.

**Idées de logiciels :**
- Devis et facturation BTP
- Planning de chantier et suivi d'avancement
- Modélisation BIM (Building Information Modeling)
- Gestion des sous-traitants et artisans
- Devis de matériaux et fournisseurs
- Respect des normes de sécurité et diagnostics

**Statut dépôt :** [x] `https://github.com/secouworld/btp-construction`

---

#### 9️⃣ Transport & Logistique

**Métiers :** Chauffeur routier, Livreur, Magasinier, Cariste, Transitier, Commissaire de transport, Logisticien, Préparateur de commande, Coordinateur transport.

**Idées de logiciels :**
- Gestion de flotte de véhicules et géolocalisation
- Optimisation de tournées de livraison
- Suivi de colis et traçabilité
- Gestion d'entrepôt (WMS) et préparation de commande
- Lettres de voiture et documents de transport
- Gestion des carburants et péages

**Statut dépôt :** [x] `https://github.com/secouworld/transport-logistique`

---

#### 🔟 Agriculture, Pêche, Forêt

**Métiers :** Agriculteur, Éleveur, Viticulteur, Arboriculteur, Maraîcher, Pêcheur, Bûcheron, Sylviculteur, Apiculteur, Ouvrier agricole.

**Idées de logiciels :**
- Gestion de parcelle et suivi des cultures
- Gestion du bétail et traçabilité animale
- Prévisions météorologiques agricoles
- Gestion des stocks d'intrants (semences, engrais, aliments)
- Vente directe (circuits courts) et AMAP
- Gestion des aides PAC et déclarations agricoles

**Statut dépôt :** [x] `https://github.com/secouworld/agriculture-peche-foret`

---

#### 1️⃣1️⃣ Énergie & Environnement

**Métiers :** Technicien éolien, Technicien solaire, Électricien réseau, Éboueur, Agent de déchetterie, Conseiller en énergie, Hydrologue, Évaluateur environnemental.

**Idées de logiciels :**
- Suivi de consommation d'énergie (électricité, gaz, eau)
- Gestion de production d'énergie renouvelable
- Tri des déchets et gestion de déchetterie
- Analyse d'empreinte carbone
- Gestion de stations d'épuration
- Diagnostic de performance énergétique (DPE)

**Statut dépôt :** [x] `https://github.com/secouworld/energie-environnement`

---

#### 1️⃣2️⃣ Informatique & Numérique

**Métiers :** Développeur, Développeuse, Sysadmin, Administrateur système, Data analyst, Data scientist, Expert en cybersécurité, DevOps, Support informatique, Webmaster, UX/UI designer.

**Idées de logiciels :**
- Outils de développement (IDE, CI/CD, Git)
- Monitoring et supervision d'infrastructure
- Sauvegarde et récupération de données
- Antivirus et détection d'intrusion
- Gestion de projet agile (Kanban, Scrum)
- Outils d'IA et de machine learning

**Statut dépôt :** [x] `https://github.com/secouworld/informatique-numerique`

---

#### 1️⃣3️⃣ Média, Communication, Arts & Culture

**Métiers :** Journaliste, Rédacteur, Graphiste, Photographe, Monteur vidéo, Musicien, Acteur, Réalisateur, Conservateur de musée, Bibliothécaire, Community manager.

**Idées de logiciels :**
- CMS et publication d'articles en ligne
- Montage vidéo et post-production
- Gestion de droits d'auteur et diffusion
- Billetterie pour spectacles et expositions
- Gestion de collections muséales
- Réseaux sociaux et community management

**Statut dépôt :** [x] `https://github.com/secouworld/media-communication-arts`

---

#### 1️⃣4️⃣ Hôtellerie, Restauration, Tourisme

**Métiers :** Réceptionniste, Serveur, Serveuse, Chef cuisinier, Chef de rang, Sommelier, Guide touristique, Femme de chambre, Directeur d'hôtel, Animateur touristique.

**Idées de logiciels :**
- Réservation en ligne et channel manager
- PMS (Property Management System) hôtelier
- Gestion de salle et prise de commande restauration
- Inventaire de cave et gestion des stocks cuisine
- Planning du personnel hôtelier
- Office de tourisme et recommandations locales

**Statut dépôt :** [x] `https://github.com/secouworld/hotellerie-restauration-tourisme`

---

#### 1️⃣5️⃣ Services à la personne & Social

**Métiers :** Aide à domicile, Auxiliaire de vie, Assistant social, Éducateur spécialisé, Éducateur de jeunes enfants, Baby-sitter, Aide ménagère, Accompagnant personnes handicapées.

**Idées de logiciels :**
- Planning d'interventions à domicile
- Suivi de bénéficiaires et dossiers sociaux
- Gestion des aides et allocations
- Coordination entre travailleurs sociaux
- Téléassistance et alertes
- Gestion de crèche et accueil petite enfance

**Statut dépôt :** [x] `https://github.com/secouworld/services-personne-social`

---

#### 1️⃣6️⃣ Sécurité, Défense, Police, Pompier

**Métiers :** Policier, Gendarme, Pompier, Agent de sécurité privée, Militaire, Surveillant pénitentiaire, Sapeur-pompier, Opérateur de centre d'appels d'urgence.

**Idées de logiciels :**
- Rapport d'intervention numérique
- Gestion de patrouille et géolocalisation des équipes
- Gestion des appels d'urgence (17, 18, 112)
- Gestion des preuves et scellés
- Planning des gardes et astreintes
- Formation et simulation d'intervention

**Statut dépôt :** [x] `https://github.com/secouworld/securite-defense`

---

#### 1️⃣7️⃣ Recherche & Science

**Métiers :** Chercheur, Chercheuse, Ingénieur de recherche, Technicien de laboratoire, Chercheur CNRS, Postdoctorant, Ingénieur d'études, Chercheur médical.

**Idées de logiciels :**
- Gestion de laboratoire et échantillons
- Protocoles expérimentaux et traçabilité
- Publication scientifique et bibliographie
- Analyse de données de recherche
- Gestion de projets de recherche et subventions
- Collaboration entre laboratoires

**Statut dépôt :** [x] `https://github.com/secouworld/recherche-science`

---

#### 1️⃣8️⃣ Ingénierie & Architecture

**Métiers :** Ingénieur civil, Ingénieur structure, Dessinateur projeteur, Urbaniste, Géomètre-expert, Ingénieur fluides, Dessinateur CAO/DAO, Topographe.

**Idées de logiciels :**
- CAO/DAO et modélisation 3D
- Calcul de structure et simulation
- Plan d'urbanisme et zonage
- Gestion de chantiers et suivi de travaux
- Devis de matériaux et métrés
- Conformité aux normes de construction

**Statut dépôt :** [x] `https://github.com/secouworld/ingenierie-architecture`

---

#### 1️⃣9️⃣ Immobilier

**Métiers :** Agent immobilier, Gestionnaire de syndic, Diagnostiqueur immobilier, Promoteur, Administrateur de biens, Expert immobilier.

**Idées de logiciels :**
- Gestion de biens à louer et à vendre
- Transactions immobilières et compromis
- Gestion de syndic de copropriété
- Diagnostics techniques (DPE, amiante, plomb)
- Estimation immobilière et comparaison marché
- Gestion des loyers et charges locatives

**Statut dépôt :** [x] `https://github.com/secouworld/immobilier`

---

#### 2️⃣0️⃣ RH & Recrutement

**Métiers :** Chargé de recrutement, Responsable RH, Gestionnaire de paie, Formateur, Responsable formation, Coach en carrière, Mediateur du travail.

**Idées de logiciels :**
- ATS (Applicant Tracking System) et gestion des candidatures
- Gestion des congés et absences
- Évaluation des compétences et entretiens annuels
- Plan de formation et e-learning
- Gestion de la paie et bulletins de salaire
- Onboarding des nouveaux salariés

**Statut dépôt :** [x] `https://github.com/secouworld/rh-recrutement`

---

#### 2️⃣1️⃣ Marketing & Publicité

**Métiers :** Chef de produit, Community manager, Graphiste, Spécialiste SEO, Chargé de communication, Attaché de presse, Planificateur média.

**Idées de logiciels :**
- Campagnes publicitaires et display
- Gestion des réseaux sociaux et programmation
- Analyse de trafic web et SEO
- Emailing et newsletters
- Création graphique et charte graphique
- Mesure de ROI et tableaux de bord marketing

**Statut dépôt :** [x] `https://github.com/secouworld/marketing-publicite`

---

#### 2️⃣2️⃣ Artisanat & Métiers d'art

**Métiers :** Cordonnier, Tapissier, Bijoutier, Céramiste, Sellier, Verrier, Relieur, Ébéniste, Luthier, Maroquinier, Tourneur sur bois.

**Idées de logiciels :**
- Gestion d'atelier et commande sur mesure
- Catalogue de créations artisanales
- Vente en ligne et marketplaces artisanales
- Gestion des matières premières et fournisseurs
- Devis et facturation artisanale
- Planning des expositions et marchés

**Statut dépôt :** [x] `https://github.com/secouworld/artisanat-metiers-art`

---

#### 2️⃣3️⃣ Sport & Loisir

**Métiers :** Entraîneur sportif, Sportif professionnel, Arbitre, Gérant de salle de sport, Animateur sportif, Professeur d'EPS, Guide de montagne, Moniteur de ski.

**Idées de logiciels :**
- Gestion de club sportif et adhésions
- Suivi des performances sportives et entraînements
- Réservation de créneaux et terrains
- Gestion de compétitions et tournois
- Billetterie pour événements sportifs
- Gestion de salle de fitness et abonnements

**Statut dépôt :** [x] `https://github.com/secouworld/sport-loisir`

---

#### 2️⃣4️⃣ Religion & Spiritualité

**Métiers :** Prêtre, Pasteur, Imam, Rabbin, Aumônier, Moine, Nonne, Catéchiste, Responsable de communauté religieuse.

**Idées de logiciels :**
- Gestion de paroisse et registres (baptême, mariage, enterrement)
- Agenda liturgique et messes
- Dons et quêtes en ligne
- Gestion des membres et bénévoles
- Diffusion de prêches et sermons en ligne
- Gestion de cimetières et concessions

**Statut dépôt :** [x] `https://github.com/secouworld/religion-spiritualite`

---

#### 2️⃣5️⃣ Aéronautique & Espace

**Métiers :** Pilote de ligne, Contrôleur aérien, Mécanicien aéronautique, Agent d'escale, Navetteur, Ingénieur aérospatial, Astronaute.

**Idées de logiciels :**
- Plan de vol et navigation aérienne
- Gestion de maintenance aéronautique
- Suivi météo aérien et NOTAM
- Gestion des slots aéroportuaires
- Formation simulateur de vol
- Gestion de cargaison et bagages

**Statut dépôt :** [x] `https://github.com/secouworld/aeronautique-espace`

---

#### 2️⃣6️⃣ Maritime & Fluvial

**Métiers :** Marin, Capitaine de navire, Ouvrier portuaire, Dockworker, Pêcheur maritime, Sauveteur en mer, Conducteur de péniche, Agent maritime.

**Idées de logiciels :**
- Gestion de port et amarrage
- Navigation et cartes maritimes
- Gestion de cargaison et conteneurs
- Suivi de flotte de pêche et quotas
- Sécurité maritime et sauvetage
- Gestion de péniche fluviale et écluses

**Statut dépôt :** [x] `https://github.com/secouworld/maritime-fluvial`

---

### Précautions de conception

Les idées du registre ne sont pas des logiciels métier déjà implémentés. Tout prototype doit être évalué par des personnes compétentes avant usage réel; utiliser des données fictives et des services gratuits, et vérifier les lois, licences et coûts applicables.

- **Santé :** ne pas déposer de données patient réelles; exiger une revue de sécurité et de conformité avant tout usage clinique.
- **Éducation :** utiliser des données fictives; protéger les informations des élèves, notamment celles des mineurs.
- **Justice :** ne pas publier de documents de clients ni de dossiers réels; vérifier les règles juridiques de la juridiction.
- **Administration :** prévoir l’accessibilité, la confidentialité et la protection des données personnelles.
- **Finance :** faire vérifier les règles comptables, fiscales et sociales avant tout usage opérationnel.
- **Commerce :** limiter les données personnelles des clients et documenter leur durée de conservation.
- **Industrie :** ne pas piloter de machine ou de procédé avec un prototype non validé.
- **BTP :** faire vérifier les calculs, plans et exigences de sécurité par des professionnels qualifiés.
- **Transport :** réduire la collecte des données de localisation et contrôler les accès.
- **Agriculture, pêche et forêt :** distinguer les données mesurées des estimations et indiquer les sources.
- **Énergie et environnement :** documenter les unités, sources et incertitudes des mesures.
- **Informatique et numérique :** limiter les outils à des environnements autorisés et des usages défensifs.
- **Médias, communication, arts et culture :** vérifier les droits sur les textes, images, sons et vidéos; ne pas redistribuer de contenus sans autorisation.
- **Hôtellerie, restauration et tourisme :** protéger les coordonnées, réservations et préférences des clients.
- **Services à la personne et social :** traiter les données sensibles avec des accès restreints et une conservation minimale.
- **Sécurité, défense, police et secours :** ne publier aucune information opérationnelle, personnelle ou classifiée.
- **Recherche et science :** respecter le consentement, les règles de partage et l’intégrité des données; anonymiser lorsque requis.
- **Ingénierie et architecture :** faire valider les calculs et décisions techniques par des personnes qualifiées.
- **Immobilier :** protéger les coordonnées, dossiers locatifs et informations financières.
- **RH et recrutement :** protéger les candidatures; ne pas automatiser une décision d’embauche sans contrôle humain.
- **Marketing et publicité :** respecter le consentement et les règles applicables au suivi publicitaire.
- **Artisanat et métiers d’art :** vérifier les droits sur les motifs, plans et contenus partagés.
- **Sport et loisir :** protéger les données de santé, de localisation et celles des mineurs.
- **Religion et spiritualité :** préserver la confidentialité des membres et le caractère volontaire des informations.
- **Aéronautique et espace :** ne pas utiliser de prototype pour la navigation, la maintenance critique ou la sécurité sans certification et validation spécialisées.
- **Maritime et fluvial :** ne pas utiliser de prototype pour la navigation ou le sauvetage sans validation professionnelle et conformité aux normes applicables.

---

## 🎮 Consoles, domaines et catégories complémentaires

Liste canonique des 46 dépôts non métiers. `configuration` et `pays-du-monde` sont classés Autre conformément au critère explicite.

### 🎮 Consoles de jeux — 8 familles

| Domaine | Dépôt | Catégorie finale | Description | État GitHub |
|---------|--------|------------------|-------------|-------------|
| Arcade | `emulation-arcade` | Utilitaires | Ressources et outils de gestion pour les systèmes d’arcade. | ✅ Public vérifié — guide sourcé, licence MIT et branche main confirmés |
| Atari | [emulation-atari](https://github.com/secouworld/emulation-atari) | Utilitaires | Ressources et outils de gestion pour les systèmes Atari. | ✅ Public vérifié — tutoriel Stella/Atari 2600, guide sourcé, branche main (`a888f47`) |
| Multi-systèmes | [emulation-multi](https://github.com/secouworld/emulation-multi) | Logiciel | Interface de gestion à concevoir pour des bibliothèques multi-systèmes. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`eb87044`) |
| NeoGeo | `emulation-neogeo` | Utilitaires | Ressources et outils de gestion pour les systèmes NeoGeo. | ✅ Public vérifié — guide sourcé, licence MIT et branche main confirmés |
| Nintendo | `emulation-nintendo` | Utilitaires | Ressources et outils de gestion pour les systèmes Nintendo. | ✅ Public vérifié — guide sourcé, licence MIT et branche main confirmés |
| PlayStation | [emulation-playstation](https://github.com/secouworld/emulation-playstation) | Utilitaires | Ressources et outils de gestion pour les systèmes PlayStation. | ✅ Public vérifié — tutoriel PCSX2/PS2, guide sourcé, branche main (`58a85c8`) |
| Sega | `emulation-sega` | Utilitaires | Ressources et outils de gestion pour les systèmes Sega. | ✅ Public vérifié — guide sourcé, licence MIT et branche main confirmés |
| Xbox | `emulation-xbox` | Utilitaires | Ressources et outils de gestion pour les systèmes Xbox. | ✅ Public vérifié — guide sourcé, licence MIT et branche main confirmés |

### 💻 Domaines informatiques et documentation — 7 noms

| Domaine | Dépôt | Catégorie finale | Description | État GitHub |
|---------|--------|------------------|-------------|-------------|
| Documentation & Autre | [documentation-autre](https://github.com/secouworld/documentation-autre) | Autre | Documentation et ressources générales pour les projets informatiques. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`4565bd9`) |
| Hardware & Électronique | [hardware-electronique](https://github.com/secouworld/hardware-electronique) | Utilitaires | Outils pratiques et ressources pour le matériel et l’électronique. | ✅ Public vérifié — tutoriel KiCad et fiche de revue CAO; pas de circuit prêt à fabriquer (`c620fba`) |
| IA & Machine Learning | [ia-machine-learning](https://github.com/secouworld/ia-machine-learning) | Logiciel | Projets et ressources logicielles autour de l’IA et de l’apprentissage automatique. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`3ed8872`) |
| Mobile & Applications | [mobile-applications](https://github.com/secouworld/mobile-applications) | Logiciel | Projets d’applications mobiles et ressources associées. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`4b7394f`) |
| Multimédia & Graphisme | [multimedia-graphisme](https://github.com/secouworld/multimedia-graphisme) | Logiciel | Projets logiciels pour la création multimédia et graphique. | ✅ Public vérifié — tutoriel Krita, brief réutilisable, guide sourcé et branche main (`d3bcf01`) |
| Sécurité & Réseau | [securite-reseau](https://github.com/secouworld/securite-reseau) | Utilitaires | Outils défensifs et documentation pour la sécurité et les réseaux. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`5c82972`) |
| Système & OS | [systeme-os](https://github.com/secouworld/systeme-os) | Utilitaires | Outils utilitaires pour l’administration et l’observation des systèmes. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`b1e373a`) |

### 🧩 Noms consolidés — 15 entrées

| Domaine | Dépôt | Catégorie finale | Description | État GitHub |
|---------|--------|------------------|-------------|-------------|
| Applications Android & PC | [apps-android-pc](https://github.com/secouworld/apps-android-pc) | Logiciel | Projet logiciel de découverte et d’organisation d’applications mobiles et de bureau. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`645dd49`) |
| Autre | [autre-divers](https://github.com/secouworld/autre-divers) | Autre | Ressources diverses qui ne relèvent d’aucune catégorie dédiée. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`78bbea5`) |
| Commerce & Crypto | [commerce-crypto](https://github.com/secouworld/commerce-crypto) | Logiciel | Plateforme de consultation pour les activités commerciales et le suivi informatif des crypto-actifs et ETF. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`57151d3`) |
| Configuration | `configuration` | Autre | Ressources documentaires et modèles de configuration système. | ✅ Public vérifié — tutoriel chezmoi, fiche de contrôle dotfiles et licence publiée (`193d4ad`) |
| Émulateurs | `emulateurs` | Utilitaires | Ressources et outils de gestion pour l’émulation multi-systèmes. | ✅ Public vérifié — guide RetroArch/GPL vérifié et licence publiée |
| Espace & Occultisme | [espace-occultisme](https://github.com/secouworld/espace-occultisme) | Autre | Ressources documentaires de référence sur l’astronomie et les thèmes ésotériques. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`5fb26e6`) |
| Films & Vidéos | [films-videos](https://github.com/secouworld/films-videos) | Logiciel | Application à concevoir pour organiser un catalogue de films et de vidéos. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`6bafcac`) |
| Livres & Musique | [livres-musique](https://github.com/secouworld/livres-musique) | Logiciel | Application à concevoir pour organiser livres, albums et bibliothèques numériques. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`53868f0`) |
| Outils / Scripts | `outils-scripts` | Utilitaires | Collection de petits outils et scripts réutilisables. | ✅ Public vérifié — guide sourcé chezmoi/MIT et licence publiée |
| Pays du monde | [pays-du-monde](https://github.com/secouworld/pays-du-monde) | Autre | Ressources documentaires de référence sur les pays du monde. | ✅ Public vérifié — fiches partielles Canada, France, Royaume-Uni et États-Unis; couverture mondiale incomplète |
| Recherche & Veille | [recherche-veille](https://github.com/secouworld/recherche-veille) | Utilitaires | Outils utilitaires de recherche documentaire et de veille. | ✅ Public vérifié — guide de veille, modèle CSV et ressources libres (`ff5b909`) |
| Réseaux sociaux | [reseaux-sociaux](https://github.com/secouworld/reseaux-sociaux) | Logiciel | Outils de gestion et d’analyse des réseaux sociaux. | ✅ Public vérifié — calendrier éditorial local et export CSV, aucun accès réseau; cinq tests réussis (`ed18901`) |
| Télé & Radio | [tele-radio](https://github.com/secouworld/tele-radio) | Logiciel | Application à concevoir pour consulter programmes télévisés, radios et podcasts. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`a8c1f06`) |
| Téléchargement | [telechargement](https://github.com/secouworld/telechargement) | Utilitaires | Outils de gestion de téléchargements légitimes et de fichiers. | ✅ Public vérifié — guide Winget et script de vérification SHA-256 (`ff4ac77`) |
| Web / Site | [web-site](https://github.com/secouworld/web-site) | Logiciel | Le monde de Secouworld : portail interactif et annuaire de raccourcis publics classés. | ✅ Pages en ligne; 142 raccourcis filtrables avec résultats de contrôle HTTP; aucun lien direct de paiement |

### 🔎 Variantes détaillées — 14 entrées

| Domaine | Dépôt | Catégorie finale | Description | État GitHub |
|---------|--------|------------------|-------------|-------------|
| Applications Android | [apps-android](https://github.com/secouworld/apps-android) | Logiciel | Projets d’applications et d’outils pour l’écosystème Android. | ✅ Public vérifié — guide F-Droid, fiche d’évaluation; aucun APK redistribué (`b2f1d10`) |
| Applications PC | [apps-pc](https://github.com/secouworld/apps-pc) | Logiciel | Projets d’applications pour ordinateurs personnels. | ✅ Public vérifié — tutoriel Calc et modèle CSV testé (`cbc3c29`) |
| Conseillé | [categorie-conseille](https://github.com/secouworld/categorie-conseille) | Autre | Guides et sélections de ressources et de produits recommandés. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`ac58bb9`) |
| Commerce | [commerce-electronique](https://github.com/secouworld/commerce-electronique) | Logiciel | Espace de projets pour le commerce en ligne et les marketplaces. | ✅ Public vérifié — catalogue interactif fictif, tutoriel et fiche; aucune transaction (`8810348`) |
| Crypto & ETF | [crypto-etf](https://github.com/secouworld/crypto-etf) | Utilitaires | Outils de suivi informatif des crypto-actifs et ETF. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`49b8aa2`) |
| Espace | [espace-astronomie](https://github.com/secouworld/espace-astronomie) | Logiciel | Projets logiciels dédiés à l’astronomie et à l’observation spatiale. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`e086bc3`) |
| Films | [films-videotheque](https://github.com/secouworld/films-videotheque) | Logiciel | Application à concevoir pour cataloguer une vidéothèque personnelle. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`d0001e3`) |
| Livres | [livres-bibliotheque](https://github.com/secouworld/livres-bibliotheque) | Logiciel | Application à concevoir pour gérer une bibliothèque numérique. | ✅ Public vérifié — guide calibre, fiche de lecture et droits; aucun livre distribué (`d0e507f`) |
| Musique | [musique-audiotheque](https://github.com/secouworld/musique-audiotheque) | Logiciel | Projets logiciels pour organiser des bibliothèques musicales. | ✅ Public vérifié — tutoriel MusicBrainz Picard, fiche de lot audio; aucun média distribué (`0088370`) |
| Occulte | [occulte-esoterisme](https://github.com/secouworld/occulte-esoterisme) | Autre | Ressources documentaires sur l’ésotérisme et les pratiques associées. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`7ffd18d`) |
| Radio | [radio-webradio](https://github.com/secouworld/radio-webradio) | Logiciel | Projet logiciel pour organiser une webradio et ses programmes. | ✅ Public vérifié — conducteur hors ligne avec calcul horaire et export CSV, aperçu local et 4 tests (`c64b58a`) |
| Sites web | [sites-web](https://github.com/secouworld/sites-web) | Logiciel | Projets logiciels pour la création et la gestion de sites web. | ✅ Public vérifié — modèle statique offline responsive, recherche locale testée; guide de démarrage et tests sans dépendance (`f2f94d3`) |
| Télé | [tele-guide](https://github.com/secouworld/tele-guide) | Logiciel | Projet logiciel de guide des programmes et contenus télévisés. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`88b88a5`) |
| Vidéos | [videos-platforme](https://github.com/secouworld/videos-platforme) | Logiciel | Projets logiciels autour de la création et de la gestion vidéo. | ✅ Public vérifié — guide sourcé, licence MIT et branche main (`de16cc2`) |

### 🌍 Bibliothèque politique et dépôt préexistant

| Domaine | Dépôt | Catégorie | Description | État GitHub |
|---------|--------|-----------|-------------|-------------|
| Politique | [politique](https://github.com/secouworld/politique) | Logiciel | Chronologie sourcée des présidents et dirigeants; corpus français partiel, couverture à compléter. | ✅ Public vérifié — 25 entrées France + 80 périodes britanniques; filtres interactifs et export CSV des résultats avec sources; [GitHub Pages](https://secouworld.github.io/politique/) HTTP 200 |
| Site personnel | [Secouba-diedhiou](https://github.com/secouworld/Secouba-diedhiou) | Logiciel | Dépôt préexistant à préserver sans génération ni push automatique. | ✅ Public vérifié — clone local propre; aucun contenu modifié |

Classements opérationnels non spécifiés par l’utilisateur : `commerce-crypto` = Logiciel (plateforme de consultation retenue comme livrable principal); `espace-occultisme` = Autre (collection documentaire retenue).

## 📦 Dépôts détaillés (tableau)

Inventaire canonique de 72 noms uniques, trié alphabétiquement au sein de chaque catégorie. Au relevé du 2026-12-18, les 72 dépôts cibles sont publics; aucun n’est absent. Les statuts détaillés distinguent les créations vérifiées, les dépôts préexistants et les contenus locaux.

Choix éditoriaux non attribués à l’utilisateur : `commerce-crypto` est classé Logiciel, avec une plateforme de consultation comme livrable principal; `espace-occultisme` est classé Autre, comme collection documentaire et de ressources.

### Références open source par catégorie Boxshelf

Chaque référence s’ouvre uniquement après clic. Les dépôts, licences et fichiers de licence ont été vérifiés le 2026-12-17; les sources et URLs de preuve figurent dans le [manifeste](sources-ouvertes/02-web-site/open-source-projects.tsv). Ces projets sont des exemples pertinents, pas une liste exhaustive. Aucun renvoi HTTP 301/302 n’est utilisé.

| Catégorie | Projet de référence | Licence vérifiée | Dépôt officiel | Fichier de licence |
|-----------|--------------------|------------------|----------------|--------------------|
| Métiers | ERPNext | GPL-3.0 | [frappe/erpnext](https://github.com/frappe/erpnext) | [license.txt](https://github.com/frappe/erpnext/blob/develop/license.txt) |
| Consoles | RetroArch | GPL-3.0 | [libretro/RetroArch](https://github.com/libretro/RetroArch) | [COPYING](https://github.com/libretro/RetroArch/blob/master/COPYING) |
| Domaines | Visual Studio Code | MIT | [microsoft/vscode](https://github.com/microsoft/vscode) | [LICENSE.txt](https://github.com/microsoft/vscode/blob/main/LICENSE.txt) |
| Commerce | Saleor | BSD-3-Clause | [saleor/saleor](https://github.com/saleor/saleor) | [LICENSE](https://github.com/saleor/saleor/blob/main/LICENSE) |
| Médias | Jellyfin | GPL-2.0 | [jellyfin/jellyfin](https://github.com/jellyfin/jellyfin) | [LICENSE](https://github.com/jellyfin/jellyfin/blob/master/LICENSE) |
| Réseaux | Mastodon | AGPL-3.0 | [mastodon/mastodon](https://github.com/mastodon/mastodon) | [LICENSE](https://github.com/mastodon/mastodon/blob/main/LICENSE) |
| Autre | Awesome Selfhosted | CC-BY-SA-3.0 | [awesome-selfhosted](https://github.com/awesome-selfhosted/awesome-selfhosted) | [LICENSE](https://github.com/awesome-selfhosted/awesome-selfhosted/blob/master/LICENSE) |
| Espace | Stellarium | GPL-2.0 | [Stellarium/stellarium](https://github.com/Stellarium/stellarium) | [COPYING](https://github.com/Stellarium/stellarium/blob/master/COPYING) |
| Télé / Radio | AzuraCast | AGPL-3.0 | [AzuraCast/AzuraCast](https://github.com/AzuraCast/AzuraCast) | [LICENSE.md](https://github.com/AzuraCast/AzuraCast/blob/main/LICENSE.md) |
| Religion | ChurchCRM | MIT | [ChurchCRM/CRM](https://github.com/ChurchCRM/CRM) | [LICENSE](https://github.com/ChurchCRM/CRM/blob/master/LICENSE) |
| Recherche | OpenSearch | Apache-2.0 | [opensearch-project/OpenSearch](https://github.com/opensearch-project/OpenSearch) | [LICENSE.txt](https://github.com/opensearch-project/OpenSearch/blob/main/LICENSE.txt) |
| Configuration | chezmoi | MIT | [twpayne/chezmoi](https://github.com/twpayne/chezmoi) | [LICENSE](https://github.com/twpayne/chezmoi/blob/master/LICENSE) |

Le tableau ci-dessus résume les 12 grandes rubriques; Boxshelf présente 71 slugs de catégorie, 85 références par sous-catégorie et 12 liens de référence pour les rubriques principales. Le TSV contient 96 lignes de preuve et 47 dépôts officiels distincts (la référence Configuration est partagée entre les deux niveaux). Les 77 emplacements affichés dans les 12 modales incluent des catégories transversales répétées. Les 71 slugs correspondent aux dépôts cibles autres que le dépôt personnel préexistant; aucun dépôt cible n’est absent.

### Guides de ressources — état vérifié

Les 68 dépôts ordinaires disposent chacun d’un `RESSOURCES.md` utile, suivi par Git et commité localement. Chaque guide cite un ou plusieurs projets officiels, leur licence détectée, la source de vérification et les limites d’usage. Vérification au 2026-12-18 : **68 guides poussés et confirmés sur GitHub; aucun guide ordinaire ne reste localement**. Les 68 guides ont été contrôlés pour la présence d’URL de source et d’information de licence. Aucune catégorie n’est considérée remplie par un simple README ou un squelette.

Guides publiés (68) : `administration-publique`, `aeronautique-espace`, `agriculture-peche-foret`, `apps-android`, `apps-android-pc`, `apps-pc`, `artisanat-metiers-art`, `autre-divers`, `btp-construction`, `categorie-conseille`, `commerce-crypto`, `commerce-electronique`, `commerce-vente`, `configuration`, `crypto-etf`, `documentation-autre`, `education-enseignement`, `emulateurs`, `emulation-arcade`, `emulation-atari`, `emulation-multi`, `emulation-neogeo`, `emulation-nintendo`, `emulation-playstation`, `emulation-sega`, `emulation-xbox`, `energie-environnement`, `espace-astronomie`, `espace-occultisme`, `films-videotheque`, `films-videos`, `finance-compta`, `hardware-electronique`, `hotellerie-restauration-tourisme`, `ia-machine-learning`, `immobilier`, `industrie-manufacturing`, `informatique-numerique`, `ingenierie-architecture`, `justice-droit`, `livres-bibliotheque`, `livres-musique`, `maritime-fluvial`, `marketing-publicite`, `media-communication-arts`, `mobile-applications`, `multimedia-graphisme`, `musique-audiotheque`, `occulte-esoterisme`, `outils-scripts`, `radio-webradio`, `recherche-science`, `recherche-veille`, `religion-spiritualite`, `reseaux-sociaux`, `rh-recrutement`, `sante-medical`, `securite-defense`, `services-personne-social`, `sites-web`, `sport-loisir`, `systeme-os`, `telechargement`, `tele-guide`, `tele-radio`, `transport-logistique`, `videos-platforme`.

| # | Projet | Catégorie | Secteur | Description | Statut GitHub | État local |
|---:|--------|-----------|---------|-------------|---------------|------------|
| 1 | [autre-divers](https://github.com/secouworld/autre-divers) | Autre | Nouvelles catégories consolidées — Autre | Ressources diverses qui ne relèvent d’aucune catégorie dédiée. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`78bbea5`) |
| 2 | [categorie-conseille](https://github.com/secouworld/categorie-conseille) | Autre | Nouvelles catégories — Conseillé | Guides et sélections de ressources et de produits recommandés. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`ac58bb9`) |
| 3 | [configuration](https://github.com/secouworld/configuration) | Autre | Nouvelles catégories consolidées — Configuration | Ressources documentaires et modèles de configuration système. | Public vérifié — tutoriel chezmoi et fiche de contrôle dotfiles | Guide poussé sur `main` le 2026-12-18 (`193d4ad`) |
| 4 | [documentation-autre](https://github.com/secouworld/documentation-autre) | Autre | Informatique — Documentation & Autre | Documentation et ressources générales pour les projets informatiques. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`4565bd9`) |
| 5 | [espace-occultisme](https://github.com/secouworld/espace-occultisme) | Autre | Nouvelles catégories consolidées — Espace & Occultisme | Ressources documentaires de référence sur l’astronomie et les thèmes ésotériques. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`5fb26e6`) |
| 6 | [occulte-esoterisme](https://github.com/secouworld/occulte-esoterisme) | Autre | Nouvelles catégories — Occulte | Ressources documentaires sur l’ésotérisme et les pratiques associées. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`7ffd18d`) |
| 7 | [pays-du-monde](https://github.com/secouworld/pays-du-monde) | Autre | Nouvelles catégories consolidées — Pays du monde | Ressources documentaires de référence sur les pays du monde. | Public vérifié — fiches administratives partielles Canada, France, Royaume-Uni et États-Unis | Exemple de dépôt familial en Ontario publié le 2026-12-18 (`8a62c27`); conditions fédérales de divorce non résumées |
| 8 | [administration-publique](https://github.com/secouworld/administration-publique) | Logiciel | Métiers — Administration & Fonction publique | Idées de services numériques pour les administrations et collectivités. | Public vérifié — README, LICENSE MIT et squelette publiés | Synchronisé par fast-forward le 2026-12-17 |
| 9 | [aeronautique-espace](https://github.com/secouworld/aeronautique-espace) | Logiciel | Métiers — Aéronautique & Espace | Outils à concevoir pour les métiers aéronautiques et spatiaux. | Public vérifié — dépôt créé; README et LICENSE présents | Commit initial poussé le 2026-12-17 |
| 10 | [agriculture-peche-foret](https://github.com/secouworld/agriculture-peche-foret) | Logiciel | Métiers — Agriculture, Pêche & Forêt | Outils de suivi pour les activités agricoles, halieutiques et forestières. | Public vérifié — README, LICENSE MIT et squelette publiés | Synchronisé par fast-forward le 2026-12-17 |
| 11 | [apps-android](https://github.com/secouworld/apps-android) | Logiciel | Nouvelles catégories — Applications Android | Projets d’applications et d’outils pour l’écosystème Android. | Public vérifié — tutoriel F-Droid et fiche d’évaluation application | Guide poussé sur `main` le 2026-12-18 (`b2f1d10`) |
| 12 | [apps-android-pc](https://github.com/secouworld/apps-android-pc) | Logiciel | Nouvelles catégories consolidées — Applications Android & PC | Projet logiciel de découverte et d’organisation d’applications mobiles et de bureau. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`645dd49`) |
| 13 | [apps-pc](https://github.com/secouworld/apps-pc) | Logiciel | Nouvelles catégories — Applications PC | Projets d’applications pour ordinateurs personnels. | Public vérifié — tutoriel Calc et modèle CSV avec exemples fictifs | Guide poussé sur `main` le 2026-12-18 (`cbc3c29`) |
| 14 | [btp-construction](https://github.com/secouworld/btp-construction) | Logiciel | Métiers — BTP & Construction | Outils et ressources pour préparer les projets de construction. | Public vérifié — estimateur de peinture et guide de rénovation en France | Guide sourcé publié en `8b64409`; miroir local synchronisé |
| 15 | [commerce-crypto](https://github.com/secouworld/commerce-crypto) | Logiciel | Nouvelles catégories consolidées — Commerce & Crypto | Plateforme de consultation pour les activités commerciales et le suivi informatif des crypto-actifs et ETF. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`57151d3`) |
| 16 | [commerce-electronique](https://github.com/secouworld/commerce-electronique) | Logiciel | Nouvelles catégories — Commerce | Espace de projets pour le commerce en ligne et les marketplaces. | Public vérifié — catalogue interactif fictif, tutoriel et fiche de préparation | Démo poussée sur `main` le 2026-12-18 (`8810348`) |
| 17 | [commerce-vente](https://github.com/secouworld/commerce-vente) | Logiciel | Métiers — Commerce & Vente | Outils numériques destinés aux équipes de vente et aux commerces. | Public vérifié — tutoriel Saleor local, modèle produit, guide sourcé; aucun paiement réel configuré | Tutoriel poussé sur `main` le 2026-12-18 (`0904440`) |
| 18 | [education-enseignement](https://github.com/secouworld/education-enseignement) | Logiciel | Métiers — Éducation & Enseignement | Ressources et idées d’outils numériques pour l’enseignement. | Public vérifié — atelier interactif local, modèle de séance, sans collecte ni service payant requis | Activité poussée sur `main` le 2026-12-18 (`9d620ee`) |
| 19 | [emulation-multi](https://github.com/secouworld/emulation-multi) | Logiciel | Consoles — Multi-systèmes | Interface de gestion à concevoir pour des bibliothèques multi-systèmes. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`eb87044`) |
| 20 | [espace-astronomie](https://github.com/secouworld/espace-astronomie) | Logiciel | Nouvelles catégories — Espace | Projets logiciels dédiés à l’astronomie et à l’observation spatiale. | Public vérifié — guide Stellarium, carnet réutilisable et précautions d’observation | Tutoriel poussé sur `main` le 2026-12-18 (`9bf3d80`) |
| 21 | [films-videos](https://github.com/secouworld/films-videos) | Logiciel | Nouvelles catégories consolidées — Films & Vidéos | Application à concevoir pour organiser un catalogue de films et de vidéos. | Public vérifié — guide de publication PeerTube, fiche des droits; aucun média distribué | Tutoriel poussé sur `main` le 2026-12-18 (`5713ab3`) |
| 22 | [films-videotheque](https://github.com/secouworld/films-videotheque) | Logiciel | Nouvelles catégories — Films | Application à concevoir pour cataloguer une vidéothèque personnelle. | Public vérifié — guide Jellyfin local, fiche des droits; aucun média distribué | Tutoriel poussé sur `main` le 2026-12-18 (`d2cdab1`) |
| 23 | [finance-compta](https://github.com/secouworld/finance-compta) | Logiciel | Métiers — Finance & Comptabilité | Outils à concevoir pour la gestion financière et comptable. | Public vérifié — README, LICENSE MIT et squelette publiés | Synchronisé par fast-forward le 2026-12-17 |
| 24 | [hotellerie-restauration-tourisme](https://github.com/secouworld/hotellerie-restauration-tourisme) | Logiciel | Métiers — Hôtellerie, Restauration & Tourisme | Outils numériques pour l’accueil, la restauration et le tourisme. | Public vérifié — README, LICENSE MIT et squelette publiés | Synchronisé par fast-forward le 2026-12-17 |
| 25 | [ia-machine-learning](https://github.com/secouworld/ia-machine-learning) | Logiciel | Informatique — IA & Machine Learning | Projets et ressources logicielles autour de l’IA et de l’apprentissage automatique. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`3ed8872`) |
| 26 | [immobilier](https://github.com/secouworld/immobilier) | Logiciel | Métiers — Immobilier | Outils numériques pour la gestion et le suivi immobilier. | Public vérifié — README, LICENSE MIT et squelette publiés | Synchronisé par fast-forward le 2026-12-17 |
| 27 | [industrie-manufacturing](https://github.com/secouworld/industrie-manufacturing) | Logiciel | Métiers — Industrie & Manufacturing | Idées d’outils pour la production et la maintenance industrielles. | Public vérifié — README, LICENSE MIT et squelette publiés | Synchronisé par fast-forward le 2026-12-17 |
| 28 | [informatique-numerique](https://github.com/secouworld/informatique-numerique) | Logiciel | Métiers — Informatique & Numérique | Ressources et projets logiciels pour les métiers du numérique. | Public vérifié — README, LICENSE MIT et squelette publiés | Synchronisé par fast-forward le 2026-12-17 |
| 29 | [ingenierie-architecture](https://github.com/secouworld/ingenierie-architecture) | Logiciel | Métiers — Ingénierie & Architecture | Outils à concevoir pour les projets d’ingénierie et d’architecture. | Public vérifié — README, LICENSE MIT et squelette publiés | Synchronisé par fast-forward le 2026-12-17 |
| 30 | [justice-droit](https://github.com/secouworld/justice-droit) | Logiciel | Métiers — Justice & Droit | Outils à concevoir pour organiser les activités des professionnels du droit. | Public vérifié — README, LICENSE MIT et squelette publiés | Synchronisé par fast-forward le 2026-12-17 |
| 31 | [livres-bibliotheque](https://github.com/secouworld/livres-bibliotheque) | Logiciel | Nouvelles catégories — Livres | Application à concevoir pour gérer une bibliothèque numérique. | Public vérifié — tutoriel calibre, fiche de lecture et droits, sans redistribution de livres | Tutoriel poussé sur `main` le 2026-12-18 (`d0e507f`) |
| 32 | [livres-musique](https://github.com/secouworld/livres-musique) | Logiciel | Nouvelles catégories consolidées — Livres & Musique | Application à concevoir pour organiser livres, albums et bibliothèques numériques. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`53868f0`) |
| 33 | [marketing-publicite](https://github.com/secouworld/marketing-publicite) | Logiciel | Métiers — Marketing & Publicité | Outils numériques pour planifier et mesurer les actions marketing. | Public vérifié — dépôt créé; README et LICENSE présents | Commit initial poussé le 2026-12-17 |
| 34 | [media-communication-arts](https://github.com/secouworld/media-communication-arts) | Logiciel | Métiers — Média, Communication & Arts | Outils à concevoir pour les médias, la communication et les arts. | Public vérifié — README, LICENSE MIT et squelette publiés | Synchronisé par fast-forward le 2026-12-17 |
| 35 | [mobile-applications](https://github.com/secouworld/mobile-applications) | Logiciel | Informatique — Mobile & Applications | Projets d’applications mobiles et ressources associées. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`4b7394f`) |
| 36 | [multimedia-graphisme](https://github.com/secouworld/multimedia-graphisme) | Logiciel | Informatique — Multimédia & Graphisme | Projets logiciels pour la création multimédia et graphique. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`c0d0406`) |
| 37 | [musique-audiotheque](https://github.com/secouworld/musique-audiotheque) | Logiciel | Nouvelles catégories — Musique | Projets logiciels pour organiser des bibliothèques musicales. | Public vérifié — tutoriel MusicBrainz Picard, fiche de lot audio, sans redistribution de musique | Tutoriel poussé sur `main` le 2026-12-18 (`0088370`) |
| 38 | [politique](https://github.com/secouworld/politique) | Logiciel | Bibliothèque historique — Politique | Chronologie sourcée des présidents et dirigeants par pays et période, avec titres exacts, dates et lacunes explicites. | Public vérifié — 25 entrées France et 80 périodes de Premiers ministres britanniques; filtres et export CSV des résultats visibles avec URL des sources | Export CSV filtré, encodé UTF-8 et échappé pour tableur poussé sur `main` le 2026-12-18 (`f862753`) |
| 39 | [radio-webradio](https://github.com/secouworld/radio-webradio) | Logiciel | Nouvelles catégories — Radio | Projet logiciel pour organiser une webradio et ses programmes. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`843887f`) |
| 40 | [recherche-science](https://github.com/secouworld/recherche-science) | Logiciel | Métiers — Recherche & Science | Outils numériques pour organiser les activités de recherche scientifique. | Public vérifié — README, LICENSE MIT et squelette publiés | Synchronisé par fast-forward le 2026-12-17 |
| 41 | [reseaux-sociaux](https://github.com/secouworld/reseaux-sociaux) | Logiciel | Nouvelles catégories consolidées — Réseaux sociaux | Outils de gestion et d’analyse des réseaux sociaux. | Public vérifié — calendrier éditorial hors ligne, brouillons triés et export CSV; cinq tests réussis | Enrichissement poussé sur `main` le 2026-12-18 (`ed18901`) |
| 42 | [rh-recrutement](https://github.com/secouworld/rh-recrutement) | Logiciel | Métiers — RH & Recrutement | Outils à concevoir pour les ressources humaines et le recrutement. | Public vérifié — dépôt créé; README et LICENSE MIT présents | Commit initial poussé le 2026-12-17 |
| 43 | [sante-medical](https://github.com/secouworld/sante-medical) | Logiciel | Métiers — Santé & Médical | Outils numériques à concevoir pour les professionnels de santé. | Public vérifié — README, LICENSE MIT et squelette publiés | Synchronisé par fast-forward le 2026-12-17 |
| 44 | [Secouba-diedhiou](https://github.com/secouworld/Secouba-diedhiou) | Logiciel | Site personnel existant | Dépôt public préexistant; conserver le contenu et ne générer ni pousser de squelette. | Public vérifié — dépôt préexistant; contenu GitHub préservé | Clone local propre; aucun fichier modifié ni poussé |
| 45 | [securite-defense](https://github.com/secouworld/securite-defense) | Logiciel | Métiers — Sécurité, Défense, Police & Pompiers | Outils de gestion à concevoir pour les métiers de la sécurité civile et publique. | Public vérifié — README, LICENSE MIT et squelette publiés | Synchronisé par fast-forward le 2026-12-17 |
| 46 | [services-personne-social](https://github.com/secouworld/services-personne-social) | Logiciel | Métiers — Services à la personne & Social | Outils à concevoir pour les services à la personne et l’action sociale. | Public vérifié — README, LICENSE MIT et squelette publiés | Synchronisé par fast-forward le 2026-12-17 |
| 47 | [sites-web](https://github.com/secouworld/sites-web) | Logiciel | Nouvelles catégories — Sites web | Projets logiciels pour la création et la gestion de sites web. | Public vérifié — modèle responsive sans dépendance ni collecte, tutoriel local gratuit, trois tests Node réussis | Enrichissement poussé sur `main` le 2026-12-18 (`f2f94d3`) |
| 48 | [sport-loisir](https://github.com/secouworld/sport-loisir) | Logiciel | Métiers — Sport & Loisir | Outils de gestion et de suivi pour les activités sportives et de loisir. | Public vérifié — dépôt créé; README et LICENSE présents | Commit initial poussé le 2026-12-17 |
| 49 | [tele-guide](https://github.com/secouworld/tele-guide) | Logiciel | Nouvelles catégories — Télé | Projet logiciel de guide des programmes et contenus télévisés. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`88b88a5`) |
| 50 | [tele-radio](https://github.com/secouworld/tele-radio) | Logiciel | Nouvelles catégories consolidées — Télé & Radio | Application à concevoir pour consulter programmes télévisés, radios et podcasts. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`a8c1f06`) |
| 51 | [transport-logistique](https://github.com/secouworld/transport-logistique) | Logiciel | Métiers — Transport & Logistique | Outils numériques pour coordonner transport, livraisons et stocks. | Public vérifié — README, LICENSE MIT et squelette publiés | Synchronisé par fast-forward le 2026-12-17 |
| 52 | [videos-platforme](https://github.com/secouworld/videos-platforme) | Logiciel | Nouvelles catégories — Vidéos | Projets logiciels autour de la création et de la gestion vidéo. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`de16cc2`) |
| 53 | [web-site](https://github.com/secouworld/web-site) | Logiciel | Nouvelles catégories consolidées — Web / Site | Le monde de Secouworld : portail interactif et annuaire de raccourcis. | Public vérifié — recherche, références open source et liens Alibaba; 142 raccourcis | Commit `8d323b9` publié et Pages `built`; trois archives datées liées, miroir local synchronisé |
| 54 | [artisanat-metiers-art](https://github.com/secouworld/artisanat-metiers-art) | Utilitaires | Métiers — Artisanat & Métiers d’art | Outils simples de gestion pour ateliers et métiers d’art. | Public vérifié — dépôt créé; README et LICENSE présents | Commit initial poussé le 2026-12-17 |
| 55 | [crypto-etf](https://github.com/secouworld/crypto-etf) | Utilitaires | Nouvelles catégories — Crypto & ETF | Outils de suivi informatif des crypto-actifs et ETF. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`49b8aa2`) |
| 56 | [emulateurs](https://github.com/secouworld/emulateurs) | Utilitaires | Nouvelles catégories consolidées — Émulateurs | Ressources et outils de gestion pour l’émulation multi-systèmes. | Public vérifié — guide RetroArch et limites des licences | Guide publié en `6dfba95`; miroir local synchronisé |
| 57 | [emulation-arcade](https://github.com/secouworld/emulation-arcade) | Utilitaires | Consoles — Arcade | Ressources et outils de gestion pour les systèmes d’arcade. | Public vérifié — guide MAME et conditions des contenus | Guide publié en `8bba7ab`; miroir local synchronisé |
| 58 | [emulation-atari](https://github.com/secouworld/emulation-atari) | Utilitaires | Consoles — Atari | Ressources et outils de gestion pour les systèmes Atari. | Public vérifié — tutoriel Stella ciblé Atari 2600, guide sourcé et branche main | Tutoriel poussé le 2026-12-18 (`a888f47`) |
| 59 | [emulation-neogeo](https://github.com/secouworld/emulation-neogeo) | Utilitaires | Consoles — NeoGeo | Ressources et outils de gestion pour les systèmes NeoGeo. | Public vérifié — guide des systèmes Neo Geo et MAME | Guide publié en `7156837`; miroir local synchronisé |
| 60 | [emulation-nintendo](https://github.com/secouworld/emulation-nintendo) | Utilitaires | Consoles — Nintendo | Ressources et outils de gestion pour les systèmes Nintendo. | Public vérifié — guide Mesen et Dolphin; couverture partielle | Guide publié en `a549da8`; miroir local synchronisé |
| 61 | [emulation-playstation](https://github.com/secouworld/emulation-playstation) | Utilitaires | Consoles — PlayStation | Ressources et outils de gestion pour les systèmes PlayStation. | Public vérifié — tutoriel PCSX2 ciblé PS2, guide sourcé et branche main | Tutoriel poussé le 2026-12-18 (`58a85c8`) |
| 62 | [emulation-sega](https://github.com/secouworld/emulation-sega) | Utilitaires | Consoles — Sega | Ressources et outils de gestion pour les systèmes Sega. | Public vérifié — guide Flycast et limites des cœurs | Guide publié en `6010297`; miroir local synchronisé |
| 63 | [emulation-xbox](https://github.com/secouworld/emulation-xbox) | Utilitaires | Consoles — Xbox | Ressources et outils de gestion pour les systèmes Xbox. | Public vérifié — guide xemu et Xenia; couverture partielle | Guide publié en `c998c1a`; miroir local synchronisé |
| 64 | [energie-environnement](https://github.com/secouworld/energie-environnement) | Utilitaires | Métiers — Énergie & Environnement | Outils légers de suivi énergétique et environnemental. | Public vérifié — suivi électrique local et documentation; autres fonctionnalités prévues | Commit `f0eb541` publié et miroir local synchronisé |
| 65 | [hardware-electronique](https://github.com/secouworld/hardware-electronique) | Utilitaires | Informatique — Hardware & Électronique | Outils pratiques et ressources pour le matériel et l’électronique. | Public vérifié — tutoriel KiCad, fiche de revue et limites de sécurité explicites | Guide poussé sur `main` le 2026-12-18 (`c620fba`) |
| 66 | [maritime-fluvial](https://github.com/secouworld/maritime-fluvial) | Utilitaires | Métiers — Maritime & Fluvial | Outils légers pour les activités maritimes et fluviales. | Public vérifié — dépôt créé; README et LICENSE présents | Commit initial poussé le 2026-12-17 |
| 67 | [outils-scripts](https://github.com/secouworld/outils-scripts) | Utilitaires | Nouvelles catégories consolidées — Outils / Scripts | Collection de petits outils et scripts réutilisables. | Public vérifié — guide sourcé chezmoi/MIT, README et licence MIT; branche main | Commit initial poussé le 2026-12-18 (`97ad107`) |
| 68 | [recherche-veille](https://github.com/secouworld/recherche-veille) | Utilitaires | Nouvelles catégories consolidées — Recherche & Veille | Outils utilitaires de recherche documentaire et de veille. | Public vérifié — guide manuel, modèle CSV et Zotero; automatisation non implémentée | Commit `ff5b909` publié; miroir local préservé et complété |
| 69 | [religion-spiritualite](https://github.com/secouworld/religion-spiritualite) | Utilitaires | Métiers — Religion & Spiritualité | Outils pratiques de gestion pour les communautés religieuses. | Public vérifié — dépôt créé; README et LICENSE présents | Commit initial poussé le 2026-12-17 |
| 70 | [securite-reseau](https://github.com/secouworld/securite-reseau) | Utilitaires | Informatique — Sécurité & Réseau | Outils défensifs et documentation pour la sécurité et les réseaux. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`5c82972`) |
| 71 | [systeme-os](https://github.com/secouworld/systeme-os) | Utilitaires | Informatique — Système & OS | Outils utilitaires pour l’administration et l’observation des systèmes. | Public vérifié — guide sourcé, licence MIT et branche main | Commit initial poussé le 2026-12-18 (`b1e373a`) |
| 72 | [telechargement](https://github.com/secouworld/telechargement) | Utilitaires | Nouvelles catégories consolidées — Téléchargement | Outils de gestion de téléchargements légitimes et de fichiers. | Public vérifié — tutoriel Winget et script SHA-256 testé | Contenu poussé sur `main` le 2026-12-18 (`ff4ac77`) |

> Relevé du 2026-12-18 : les 72 dépôts cibles sont publics, leurs branches `main` ont été poussées et vérifiées, et aucun dépôt cible ne reste absent. Les 16 derniers dépôts ont été publiés en cinq lots contrôlés après la reprise suivant le refus antérieur de limite secondaire.
## 💻 Scripts de synchronisation et création de dépôts

Les trois scripts principaux et leur manifeste TSV sont dans le même dossier que ce fichier. Le script supplémentaire `sources-ouvertes\PUSH-TOUT.ps1` est fourni à l’emplacement demandé. Le chemin local par défaut est `$HOME/Projets` et reste configurable; aucun script n’écrit dans `.copilot/repos`.

- PowerShell : `creer-depots-locaux.ps1` — référence les 72 dépôts, copie le `RESSOURCES.md` vérifié depuis `-ResourceBasePath` (par défaut `$HOME\Projets`), le lie depuis le README et l’ajoute au commit initial. Pré-vérifie les guides requis, refuse de créer un dossier sans source utile et préserve les clones existants propres.
- PowerShell : `sources-ouvertes\PUSH-TOUT.ps1` — pousse les 25 dépôts consolidés listés dans le fichier seulement après vérification qu’ils sont publics, que `origin` pointe exactement vers le dépôt attendu, que `main` est propre et que l’historique distant est un ancêtre du commit local. Il ne crée pas de dépôts, ne réécrit pas les remotes, ne committe pas automatiquement les changements locaux et s’arrête sur les erreurs en les affichant. `tele-chargement` est normalisé vers le nom canonique `telechargement`.
- Bash (Linux / Git Bash) : `creer-depots-locaux.sh` — même préparation locale, avec `RESOURCE_BASE_PATH` configurable (par défaut `$HOME/Projets`), sans push; échoue avant création si les guides requis manquent.
- Bash : `synchroniser-depots.sh` — vérifie le propriétaire, le remote, l’existence et la visibilité publique, la branche par défaut, l’arbre de travail propre et le fast-forward; ne committe pas automatiquement de changements non relus et n’envoie aucun push pour `Secouba-diedhiou`. Délai par défaut de 12 secondes entre pushes (`PUSH_DELAY_SECONDS` configurable).
- Inventaire canonique commun : `GITHUB_PROJECTS_MANIFEST.tsv` (72 noms uniques).

Pour une création GitHub manuelle ultérieure, vérifier d’abord que le nom est toujours absent et que GitHub accepte les créations. Utiliser `gh repo create secouworld/NOM --public --description "Description française"` sans `--add-readme` lorsque le dépôt local contient déjà un premier commit; vérifier ensuite le dépôt et sa branche avant tout push. Arrêter dès qu’une limite secondaire est renvoyée, sans relancer en boucle.

Exécution depuis le dossier contenant les scripts :

```powershell
.\creer-depots-locaux.ps1 -BasePath "$HOME\Projets" -ResourceBasePath "$HOME\Projets"
.\sources-ouvertes\PUSH-TOUT.ps1
```

```bash
bash ./creer-depots-locaux.sh
bash ./synchroniser-depots.sh
```

Les scripts de création préservent les fichiers existants et rendent les erreurs visibles. Le script de synchronisation exige un dépôt public vérifié et un arbre de travail propre; il ne pousse que si l’historique distant est un ancêtre du commit local.

## 🤖 Prompts IA

> Copie-colle ces prompts dans une nouvelle conversation pour que l'IA reprenne le contexte exact.

### Prompt 1 — Créer un dépôt pour un métier spécifique

```
Je veux créer un dépôt GitHub pour le métier de [NOM_DU_METIER] dans le secteur [SECTEUR].
Le dépôt doit contenir :
1. Un README.md avec la description du métier et les besoins logiciels
2. Une arborescence de dossiers suggérée (src, docs, tests, config)
3. Un fichier .gitignore adapté
4. Une liste d'idées de fonctionnalités à développer
5. Un lien vers GITHUB_PROJECTS_SYNC.md pour le traçage

Ne crée pas de fichiers volumineux. Uniquement du markdown et du code structurel.
```

### Prompt 2 — Synchronisation des dépôts de la liste canonique

```
Je veux synchroniser les dépôts de la liste canonique de 72 noms décrite dans GITHUB_PROJECTS_SYNC.md et GITHUB_PROJECTS_MANIFEST.tsv.
Pour chaque dépôt :
1. Vérifie que le dépôt Git local existe et que son remote origin correspond exactement à https://github.com/secouworld/<nom> (ou l’URL SSH équivalente).
2. Vérifie que le dépôt GitHub existe, est public, et que sa branche par défaut correspond à la branche locale.
3. Vérifie git status; ne committe pas automatiquement des changements locaux non relus.
4. Pousse uniquement un dépôt propre, après validation du remote et de l’historique fast-forward.
5. Vérifie le résultat sur GitHub et actualise les statuts et l’historique uniquement après succès confirmé.

Ne crée pas de fichiers volumineux. Uniquement du code et des prompts.
```

### Prompt 3 — Audit des métiers couverts

```
Audit du fichier GITHUB_PROJECTS_SYNC.md :
1. Vérifie que les 26 secteurs de métiers sont tous présents
2. Vérifie que chaque métier a une idée de logiciel associée
3. Signale les secteurs sans dépôt créé (case [ ] non cochée)
4. Propose des métiers manquants si nécessaire
5. Mets à jour le compteur "Total secteurs de métiers couverts"
```

---

## 📅 Historique des synchronisations

| Date | Action | Projet concerné | Résultat |
|------|--------|-----------------|----------|
| `2026-12-17` | Création du fichier complet | Tous | `✅ Fichier initialisé avec 1 projet et checklist métiers complète` |
| `2026-12-17` | Ajout section Tous les métiers | 26 secteurs | `✅ 26 secteurs de métiers ajoutés avec idées de logiciels` |
| `2026-12-17` | Liste canonique étendue et préparation locale | 70 dépôts | `⚠️ 19 publics présents (9 préexistants, 10 créés); 51 noms absents après HTTP 403; 70 structures locales commitées.` |
| `2026-12-17` | Synchronisation des dépôts publics existants | 19 dépôts | `✅ Fast-forward vérifié; README préexistants préservés; squelette et LICENSE MIT publiés.` |
| `2026-12-17` | Nouvelle tentative de création | 51 dépôts absents | `⛔ GitHub a renvoyé « too many repositories, too quickly »; aucune création n’a eu lieu et les tentatives sont arrêtées.` |
| `2026-12-17` | Publication de la page GitHub Pages | `web-site` | `✅ Dépôt créé public; index.html copié à la racine sans modifier la source; Pages actif sur main:/; URL vérifiée en HTTP 200.` |
| `2026-12-17` | Réconciliation du manifeste et vérification GitHub | 72 dépôts cibles | `23 publics vérifiés; 49 absents; politique et pays-du-monde publiés; Secouba-diedhiou préservé sans modification.` |
| `2026-12-17` | Création et premier push de dépôts métiers | 7 dépôts | `7 dépôts créés publics et vérifiés; README et LICENSE publiés; la création a été arrêtée sur le refus de limite secondaire suivant; 42 cibles restent absentes.` |
| `2026-12-17` | Publication Boxshelf et références open source | `web-site` | `✅ Commit 20344f8 poussé; [GitHub Pages](https://secouworld.github.io/web-site/) vérifié en HTTP 200; manifeste chargé et liens/licences visibles dans les 12 catégories.` |
| `2026-12-17` | Extension et publication des corpus politique et administration | `politique`, `pays-du-monde` | `✅ Commits poussés : politique e459456 (80 périodes britanniques, interface filtrable, 54 biographies officielles vérifiées HTTP 200); [GitHub Pages](https://secouworld.github.io/politique/) HTTP 200 et filtres interactifs vérifiés; pays-du-monde 3443572 (8 procédures Royaume-Uni sourcées).` |
| `2026-12-17` | Ajout d’une fiche administrative des États-Unis | `pays-du-monde` | `✅ Commit bf74ffc poussé et fichiers US.json / US.md confirmés sur GitHub; 8 entrées sourcées par USA.gov, TSA et USCIS. La couverture reste partielle : voies de visa temporaire et exigences locales de mariage/divorce non détaillées.` |
| `2026-12-17` | Clarification de licence et portée administrative | `pays-du-monde` | `✅ Commit e495133 poussé; le README identifie ODbL-1.0 comme licence de base de données du jeu de données pays, et la fiche US précise le profil admissible au passeport.` |
| `2026-12-17` | Enrichissement des 68 catégories et disponibilité Boxshelf | 68 guides, `web-site` | `✅ 68/68 guides suivis et commitées localement; 26 pushes de guides vérifiés sur les branches publiques, 42 restent locaux pour des dépôts absents. Commit `d425b4f` poussé; [GitHub Pages](https://secouworld.github.io/web-site/) HTTP 200 avec 71 slugs, 85 références, 72 statuts (30 publics/42 absents); 12 modales et 77 emplacements vérifiés dans le navigateur.` |
| `2026-12-17` | Vérification des copies de contenu consolidées | `sources-ouvertes` | ✅ 16/16 dossiers contiennent du contenu; 13 guides de catégories validés. `03-configuration` est classé Autre, ses exemples sont signalés comme illustratifs et sa licence MIT correspond au fichier du dépôt local. Copies Boxshelf, pays-du-monde et politique vérifiées : 71 slugs/72 statuts, 25 entrées françaises et 80 périodes britanniques, fiches administratives FR/GB/US. |
| `2026-12-18` | Créations publiques en lots et synchronisation des ressources | 10 dépôts | ✅ `configuration`, `outils-scripts`, `emulateurs`, `emulation-arcade`, `emulation-atari`, `emulation-neogeo`, `emulation-nintendo`, `emulation-playstation`, `emulation-sega` et `emulation-xbox` créés publics; commits initiaux et branche `main` vérifiés. `configuration` a aussi reçu le commit documentaire `3622a84`. Inventaire actualisé : 40/72 cibles publiques, 32 absentes; arrêt au refus de limite secondaire sur `emulation-multi`. |
| `2026-12-18` | Contrôle d’une nouvelle création | `emulation-multi` | `⛔ Une première tentative contrôlée a été refusée par la limite secondaire GitHub; le dépôt est resté absent et aucun push n’a eu lieu à ce moment.` |
| `2026-12-18` | Reprise des créations en lot prudent | 4 dépôts | ✅ `emulation-multi` (`eb87044`), `documentation-autre` (`4565bd9`), `systeme-os` (`b1e373a`) et `multimedia-graphisme` (`c0d0406`) créés publics; branches main, README, LICENSE MIT et RESSOURCES.md vérifiés. Inventaire : 44/72 publics, 28 absents. |
| `2026-12-18` | Poursuite des créations en lot prudent | 3 dépôts | ✅ `securite-reseau` (`5c82972`), `mobile-applications` (`4b7394f`) et `ia-machine-learning` (`3ed8872`) créés publics; branches main, README, LICENSE MIT et RESSOURCES.md vérifiés. Inventaire : 47/72 publics, 25 absents. |
| `2026-12-18` | Publication et vérification de la carte Boxshelf | `web-site` | ✅ Commit `a8ddad9` poussé; le build GitHub Pages est `built`, l’URL répond HTTP 200 et le JavaScript servi contient les compteurs vérifiés : 40 dépôts publics et 32 absents sur 72. |
| `2026-12-18` | Actualisation de la carte après les nouvelles créations | `web-site` | ✅ Commit `31e194f` poussé; GitHub Pages répond HTTP 200 et le JavaScript servi vérifie 72 statuts, dont 44 dépôts publics et 28 absents. La copie `sources-ouvertes/02-web-site/open-source-projects.js` est identique. |
| `2026-12-18` | Créations des dépôts demandés et exécution sûre de PUSH-TOUT | 3 dépôts | ✅ `autre-divers` (`78bbea5`), `categorie-conseille` (`ac58bb9`) et `commerce-crypto` (`57151d3`) créés publics; branches main, licences MIT et ressources sourcées vérifiées. Inventaire : 50/72 publics, 22 absents. |
| `2026-12-18` | Actualisation de la carte Boxshelf | `web-site` | ✅ Commit `3a4f01b` poussé; GitHub Pages HTTP 200 sert les 72 statuts actualisés : 50 dépôts publics et 22 absents. La copie locale du JavaScript est identique. |
| `2026-12-18` | Création et synchronisation du lot suivant | 3 dépôts | ✅ `hardware-electronique` (`9e204d7`), `commerce-electronique` (`52594af`) et `crypto-etf` (`49b8aa2`) créés publics; `PUSH-TOUT.ps1` a poussé et vérifié README, LICENSE MIT et RESSOURCES.md. Inventaire : 53/72 publics, 19 absents. |
| `2026-12-18` | Création et synchronisation du lot suivant | 3 dépôts | ✅ `telechargement` (`2da37fe`), `films-videotheque` (`d0001e3`) et `videos-platforme` (`de16cc2`) créés publics; `PUSH-TOUT.ps1` a vérifié les branches main et les fichiers README, LICENSE MIT et RESSOURCES.md. Inventaire : 56/72 publics, 16 absents. |
| `2026-12-18` | Actualisation de la carte Boxshelf | `web-site` | ✅ Commit `8d6ed52` poussé; GitHub Pages répond HTTP 200 et sert 56 dépôts publics et 16 absents sur 72. La copie locale du JavaScript est identique. |
| `2026-12-18` | Création des 16 derniers dépôts et vérification de PUSH-TOUT | 16 dépôts + liste de 25 | ✅ `livres-bibliotheque`, `musique-audiotheque`, `apps-android`, `apps-pc`, `sites-web`, `reseaux-sociaux`, `tele-guide`, `radio-webradio`, `espace-astronomie`, `occulte-esoterisme`, `recherche-veille`, `films-videos`, `livres-musique`, `apps-android-pc`, `tele-radio` et `espace-occultisme` créés publics; branches `main`, README, LICENSE MIT et RESSOURCES.md vérifiés. Exécution complète de `PUSH-TOUT.ps1` : 25 réussis, 0 échec, 0 ignoré. Inventaire : 72/72 dépôts cibles publics, aucun absent. |
| `2026-12-18` | Publication finale des statuts Boxshelf | `web-site` | ✅ Commit `3317009` poussé; GitHub Pages `built`, HTTP 200; le JavaScript servi contient les 72 dépôts cibles, tous publics (0 absent). La copie `sources-ouvertes/02-web-site/open-source-projects.js` est identique. |
| `2026-12-18` | Audit final et enrichissement pratique | 72 dépôts, 96 lignes de preuve | ✅ Vérificateur distant : 71 conformes, 1 dépôt personnel préservé, 0 échec. Pages Boxshelf et politique HTTP 200; 47/47 dépôts de référence publics; guides politiques/administratifs toujours partiels. La fiche administrative Canada (`6ba78c1`) ajoute huit procédures sourcées et signale l’accès bloqué pour les détails fédéraux du divorce; le volet asile cite les changements IRCC de novembre 2026. La chronologie politique offre un export CSV filtré avec sources; le corpus reste limité à la France et au Royaume-Uni. Boxshelf publie la recherche accent-insensible et 77 liens de recherche Alibaba, sans vente ni contact; le navigateur valide les liens côté site mais l’écran CAPTCHA d’Alibaba empêche de vérifier les résultats. `sites-web` fournit un modèle statique responsive et trois tests de recherche; `radio-webradio` un conducteur hors ligne exportable et quatre tests. Tutoriels Stella (Atari 2600, `a888f47`), PCSX2 (PS2, `58a85c8`), Krita (`d3bcf01`), Saleor (`0904440`), atelier pédagogique interactif (`9d620ee`), Stellarium (`9bf3d80`), Jellyfin (`d2cdab1`), PeerTube (`5713ab3`), calibre (`d0e507f`), MusicBrainz Picard (`0088370`), contrôle SHA-256 (`ff4ac77`), gestion chezmoi (`193d4ad`), tutoriel Calc/modèle CSV (`cbc3c29`), conception KiCad/revue CAO (`c620fba`) et F-Droid/évaluation d’applications Android (`b2f1d10`) publiés; catalogue e-commerce fictif et interactif (`8810348`) validé dans le navigateur. Modèles présents dans `multimedia-graphisme`, `commerce-vente`, `commerce-electronique`, `configuration`, `apps-pc`, `hardware-electronique`, `apps-android`, `espace-astronomie`, `education-enseignement`, `films-videotheque`, `films-videos`, `livres-bibliotheque` et `musique-audiotheque`. Le reste des catégories reste à enrichir. |

| `2026-12-18` | Modèle de site statique réutilisable | `sites-web` | ✅ Commit `f2f94d3` publié : mini-site responsive hors ligne, recherche locale accent-insensible, notice de confidentialité, instructions locales gratuites et liens vers les documentations officielles. Trois tests Node réussis; aucune dépendance ajoutée. |
| `2026-12-18` | Conducteur de webradio réutilisable | `radio-webradio` | ✅ Commit `c64b58a` publié : planificateur hors ligne, heures de séquence calculées même au passage de minuit, export CSV, serveur de prévisualisation lié à `127.0.0.1` et guide des coûts/droits de diffusion. Quatre tests Node passent; aucun audio fourni. |
| `2026-12-18` | Calendrier éditorial réutilisable | `reseaux-sociaux` | ✅ Commit `ed18901` publié : brouillons triés par date, décompte Unicode indicatif et export CSV local. Aucune publication, connexion réseau ou sauvegarde; cinq tests Node passent. |
| `2026-12-18` | Vérificateur de brouillon WebVTT hors ligne | `videos-platforme` | ✅ Commit `6fba8aab7f1b7d48ee59bb531c3c60277d75d050` publié et SHA distant confirmé; outil local de contrôle de minutage, texte et chevauchements, serveur de prévisualisation lié à `127.0.0.1`, guide des limites et quatre tests Node réussis. Copie miroir ajoutée sous `sources-ouvertes/20-videos-platforme`. |
| `2026-12-18` | Organisateur de grille TV hors ligne | `tele-guide` | ✅ Commit `618596c78002c3901d045192f26893c2c2ccc4db` publié et SHA distant confirmé; saisie manuelle, tri chronologique, export CSV avec neutralisation des formules, aperçu local lié à `127.0.0.1` et quatre tests Node réussis. Aucune grille de programmes n’est fournie. Copie miroir ajoutée sous `sources-ouvertes/21-tele-guide`. |
| `2026-12-18` | Liste hors ligne Télé, Radio et Podcasts | `tele-radio` | ✅ Commit `cebe7a90656d03096650e495c77acae8ee322344` publié et SHA distant confirmé; liste locale avec filtre accent-insensible, statuts, liens HTTPS explicites et export CSV protégé contre les formules, aperçu lié à `127.0.0.1` et quatre tests Node réussis. Aucun programme, flux ou média n’est fourni. Copie miroir ajoutée sous `sources-ouvertes/22-tele-radio`. |
| `2026-12-18` | Catalogue personnel de livres hors ligne | `livres-bibliotheque` | ✅ Commit `e2f8f20adf1e5c934e07c51e65290cd0b525f14d` publié et SHA distant confirmé; références manuelles, recherche accent-insensible, validation ISBN-10/13, statuts de lecture et export CSV avec neutralisation des formules; aperçu local lié à `127.0.0.1`, quatre tests réussis. Aucun livre ou fichier protégé n’est inclus. Copie miroir ajoutée sous `sources-ouvertes/23-livres-bibliotheque`. |
| `2026-12-18` | Checklist locale de lot audio | `musique-audiotheque` | ✅ Commit `0474b02892eead913298c452a1bc004a5f6ba17e` publié et SHA distant confirmé; inventaire temporaire des noms/extensions/tailles de fichiers choisis, confirmations manuelles de sauvegarde et de droits, export CSV, aperçu local lié à `127.0.0.1` et trois tests réussis. Aucun contenu audio n’est lu, modifié ou téléversé. Copie miroir ajoutée sous `sources-ouvertes/24-musique-audiotheque`. |
| `2026-12-18` | Journal local de parcelles | `agriculture-peche-foret` | ✅ Commit `a3925bbd59a53584fb61b5b9552c2f82a46c5853` publié et SHA distant confirmé; observations/travaux saisis manuellement, tri des dates, export CSV protégé contre les formules, aperçu lié à `127.0.0.1` et quatre tests réussis. Pas de conseil agronomique ni de données sensibles incluses. Copie miroir ajoutée sous `sources-ouvertes/25-agriculture-peche-foret`. |
| `2026-12-18` | Estimateur local de surface peinte | `btp-construction` | ✅ Commit `1da87fc59092f84a2e8f430e8fbec23cf4b7188a` publié et SHA distant confirmé; calcule surfaces brute/nette et volume théorique à partir des hypothèses saisies, aperçu local lié à `127.0.0.1` et trois tests réussis. Limité aux surfaces planes, pas de calcul structurel, devis ou sécurité. Copie miroir ajoutée sous `sources-ouvertes/26-btp-construction`. |
| `2026-12-18` | Miroir local de toutes les catégories | `sources-ouvertes` | ✅ Les 49 catégories sans dossier miroir ont reçu les ressources existantes (`RESSOURCES.md`, tutoriels, documentation et données pertinentes) sans compter les README/squelettes comme contenu. Le manifeste confirme 71/71 catégories uniques représentées; 75 dossiers existent car quatre anciens alias/doublons ont été préservés. `Secouba-diedhiou` est un site personnel hors catégorie et n’a pas été copié. |
| `2026-12-18` | Répertoire de raccourcis Secouworld | `web-site` | ✅ Commit `d34c548` publié sur `main`; GitHub Pages `built`, racine et `/raccourcis/` HTTP 200; 139 liens dans 12 catégories, recherche accent-insensible et filtres testés dans le navigateur. Aucun lien direct de paiement, compte personnel, média copié ou téléchargement douteux; provenance conservée dans le README et miroir local synchronisé. |
| `2026-12-18` | Renommage du portail et contrôle des raccourcis | `web-site` | ✅ Commit `646d788` publié; GitHub Pages `built` et HTTP 200 : identité « Le monde de Secouworld », URL et couleurs conservées. Les 139 adresses restent inchangées : 92 réponses HTTP 2xx, 9 erreurs 404 confirmées, 12 redirections vers un autre domaine non suivies, 26 contrôles incertains ou redirections non vérifiées. Avertissements et filtre ajoutés; une réponse 2xx ne garantit pas la sécurité ou le contenu. |
| `2026-12-18` | Mise à jour de quatre raccourcis | `web-site` | ✅ Commit `3eb8ebe` publié et Pages `built` : deux adresses Service Public, Framasoft et Netatmo corrigées vers des pages officielles vérifiées; adresses d’origine conservées. Sur 139 liens, 96 ont obtenu une réponse HTTP 2xx, 8 une erreur 404, 9 redirigent vers un autre domaine non suivi et 26 restent incertains ou non vérifiés. |
| `2026-12-18` | Exemple de dépôt familial en Ontario | `pays-du-monde` | ✅ Commit `8a62c27` publié; fiche et données canadiennes complétées d’après la source officielle de l’Ontario, avec modalités et limites provinciales; deux miroirs locaux synchronisés. Source fédérale Justice Canada toujours inaccessible au contrôle automatisé; les conditions fédérales de divorce ne sont pas résumées. |
| `2026-12-18` | Précision et enrichissement des raccourcis | `web-site` | ✅ Commit `c024b12` publié et Pages `built`, 142 liens visibles : deux fiches Service Public actualisées avec intitulés et anciennes adresses conservés, trois liens ajoutés (France Rénov’, Promotelec et Biobric). Sur 142 liens : 101 réponses HTTP 2xx, 8 erreurs 404, 9 redirections vers un autre domaine non suivi et 24 contrôles incertains ou non vérifiés. Les anciens liens indisponibles restent signalés. |
| `2026-12-18` | Guide de préparation de rénovation | `btp-construction` | ✅ Commit `8b64409` publié : démarches et précautions pour un projet en France, liens France Rénov’ et Service Public contrôlés, limites et frais externes explicités; miroir local synchronisé. |
| `2026-12-18` | Suivi électrique local | `energie-environnement` | ✅ Commit `f0eb541` publié : comparaison hors ligne de relevés CSV d'un compteur, exemple fictif, validation des données et documentation; miroir local synchronisé. Le suivi des déchets et de l'empreinte carbone reste prévu. |
| `2026-12-18` | Archives de trois raccourcis | `web-site` | ✅ Commit `8d323b9` publié et Pages `built` : copies datées accessibles par Internet Archive pour trois adresses indisponibles, sans modifier leur état HTTP. Contenu historique et potentiellement périmé signalé; miroir local synchronisé. |
| `2026-12-18` | Méthode de recherche documentaire | `recherche-veille` | ✅ Commit `ff5b909` publié : guide de veille manuelle, modèle CSV vide, référence Zotero avec licence et limites; miroir local complété sans remplacer son README distinct. |
| `2026-12-18` | Guides d'émulation | 6 dépôts | ✅ Guides publiés et miroirs synchronisés : RetroArch (`6dfba95`), arcade/MAME (`8bba7ab`), Neo Geo (`7156837`), Nintendo (`a549da8`), Sega (`6010297`) et Xbox (`c998c1a`). Licences, générations, limites et droits des contenus distingués; aucun jeu ni BIOS fourni. La page de téléchargement Dolphin a renvoyé HTTP 403 au contrôle automatisé. |
| `2026-12-18` | Empreintes et sécurité numérique | `outils-scripts`, `securite-reseau` | ✅ Outil Python local de calcul et comparaison SHA-256 publié (`4bb581c`), tests de comparaison, erreur et fichier inchangé réussis; guide défensif sourcé publié (`0363014`). Miroirs locaux complétés sans remplacer le README distinct d'outils-scripts. Un résultat SHA-256 identique ne garantit ni authenticité ni innocuité. |
| `2026-12-18` | Repères financiers et liens croisés | `crypto-etf`, `outils-scripts` | ✅ Guide pédagogique crypto-actifs et ETF publié (`e2b93ec`), sources AMF consultées et miroir complété; aucun outil de suivi financier ni conseil d'investissement. Le guide SHA-256 renvoie aussi à la variante PowerShell existante (`f0b1508`). |
| `2026-12-18` | Guides pour quatre catégories minimales | `systeme-os`, `artisanat-metiers-art`, `maritime-fluvial`, `religion-spiritualite` | ✅ Guides et miroirs publiés : découverte prudente de Debian (`fd32cd0`), préparation d'un projet d'atelier avec fiche vierge (`d8a319e`), repères pour une sortie en mer (`a0940a1`) et recherche documentaire respectueuse de la vie privée (`7511426`). Les outils annoncés restent prévus; la navigation fluviale n'est pas couverte. |
| `2026-12-18` | Amorce administrative suisse | `pays-du-monde` | ✅ Commit `3cdf9d7` publié : fiche et données JSON sourcées pour la commande d'actes d'état civil en Suisse, avec miroir local. Couverture très partielle : les autres démarches suisses ne sont pas documentées. |
| `2026-12-18` | Sources suisses complémentaires | `pays-du-monde` | ✅ Commit `f8fe777` publié : orientations sourcées auprès du SEM pour l'entrée, le travail et l'asile, avec miroir local et quatre entrées JSON distinctes vérifiées. La couverture reste partielle et ne détermine pas les droits individuels. |
| `2026-12-18` | Documents d'identité suisses | `pays-du-monde` | ✅ Commit `7210540` publié : passeport et carte d'identité suisses documentés à partir de fedpol, avec miroir local. Six entrées JSON distinctes; couverture toujours partielle. |

## ⚙️ Comment utiliser ce fichier

1. **Le propriétaire est déjà configuré :** `@secouworld`.
2. **Coche les cases `[x]`** dans le tableau récapitulatif pour les secteurs dont tu as créé le dépôt GitHub.
3. **Crée les dépôts** sur GitHub : `https://github.com/secouworld/NOM-DU-DEPOT`
4. **Initialise les dossiers locaux** avec les scripts PowerShell ou Bash ci-dessus.
5. **Mets à jour** la colonne "Dernier sync" après chaque push.
6. **Commit et pousse** ce fichier `GITHUB_PROJECTS_SYNC.md` lui-même sur un dépôt central (ex: `github-sync` ou ton profil).

---

*Généré pour traçage GitHub — uniquement du markdown, du code et des prompts. Aucun fichier volumineux.*