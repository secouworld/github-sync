# 🔗 Synchronisation — Projets GitHub

Fichier de traçage et de synchronisation des projets GitHub. Léger (Markdown, scripts et prompts), trié par secteur et lisible sur GitHub.

## 📑 Table des matières

- [📋 Vue d’ensemble](#-vue-densemble)
- [👔 Tous les métiers — Dépôt central](#-tous-les-métiers--dépôt-central)
  - [Tableau récapitulatif par secteur](#tableau-récapitulatif-par-secteur)
  - [Détail par secteur](#détail-par-secteur)
- [📦 Dépôts détaillés](#-dépôts-détaillés)
- [💻 Scripts de synchronisation et création](#-scripts-de-synchronisation-et-création)
- [🤖 Prompts IA](#-prompts-ia)
- [📅 Historique](#-historique)
- [⚙️ Comment utiliser ce fichier](#️-comment-utiliser-ce-fichier)

## 📋 Vue d’ensemble

| Champ | Valeur |
|---|---|
| Propriétaire | `@secouworld` |
| Dernière mise à jour | `2026-12-17` |
| Dépôts publics détectés | `11` (dont le dépôt central) |
| Secteurs métiers suivis | `26` |
| Dépôts sectoriels créés | `9 / 26` |
| Statut | `En cours` |

Les dépôts sectoriels existants ont un README d’amorçage avec leur périmètre et des idées, pas encore des applications métier complètes. Dix-sept dépôts restent à créer. La création de certains dépôts a été refusée par l’intégration GitHub de la session ; cela n’indique pas les permissions du compte personnel.

## 👔 Tous les métiers — Dépôt central

Objectif : suivre un dépôt par secteur métier, les besoins logiciels possibles et l’état réel de création. Les idées ci-dessous sont des pistes à valider avec les personnes concernées, pas des fonctions déjà implémentées.

### Tableau récapitulatif par secteur

| # | Secteur | Métiers principaux | Dépôt créé ? | Idée logicielle principale |
|---:|---|---|:---:|---|
| 1 | Santé & Médical | Médecin, infirmier, dentiste, pharmacien, kinésithérapeute | [x] | Rendez-vous et outils de gestion de cabinet |
| 2 | Éducation & Enseignement | Professeur, directeur, formateur, conseiller scolaire | [x] | ENT, notes et emploi du temps |
| 3 | Justice & Droit | Avocat, juge, greffier, notaire, huissier | [x] | Dossiers juridiques et échéances |
| 4 | Administration & Fonction publique | Agent administratif, mairie, préfecture, douane | [x] | Démarches en ligne et guichet unique |
| 5 | Finance & Comptabilité | Comptable, auditeur, trésorier, analyste financier | [x] | Facturation, paie et reporting |
| 6 | Commerce & Vente | Vendeur, caissier, responsable magasin, acheteur | [x] | Caisse, stock et fidélité client |
| 7 | Industrie & Manufacturing | Opérateur, régleur, chef d’atelier, responsable qualité | [ ] | Production, maintenance et traçabilité |
| 8 | BTP & Construction | Maçon, électricien, plombier, architecte, conducteur de travaux | [x] | Devis et suivi de chantier |
| 9 | Transport & Logistique | Chauffeur, livreur, magasinier, transitaire | [x] | Flotte et optimisation de tournées |
| 10 | Agriculture, Pêche & Forêt | Agriculteur, éleveur, viticulteur, pêcheur, bûcheron | [x] | Parcelles, élevage et météo agricole |
| 11 | Énergie & Environnement | Technicien éolien, électricien réseau, recycleur | [ ] | Consommation, renouvelables et déchets |
| 12 | Informatique & Numérique | Développeur, sysadmin, data analyst, cybersécurité | [ ] | Outils de développement et supervision |
| 13 | Média, Communication, Arts & Culture | Journaliste, graphiste, musicien, acteur, conservateur | [ ] | Publication, création et billetterie |
| 14 | Hôtellerie, Restauration & Tourisme | Réceptionniste, serveur, cuisinier, guide touristique | [ ] | Réservations et gestion d’établissement |
| 15 | Services à la personne & Social | Aide à domicile, assistant social, éducateur, baby-sitter | [ ] | Planning et coordination des interventions |
| 16 | Sécurité, Défense, Police & Secours | Policier, gendarme, pompier, agent de sécurité | [ ] | Rapports et planification des équipes |
| 17 | Recherche & Science | Chercheur, ingénieur de recherche, technicien de laboratoire | [ ] | Gestion de laboratoire et données de recherche |
| 18 | Ingénierie & Architecture | Ingénieur civil, dessinateur, urbaniste, géomètre | [ ] | CAO/DAO, calcul et simulation |
| 19 | Immobilier | Agent immobilier, syndic, diagnostiqueur, promoteur | [ ] | Gestion des biens, locations et charges |
| 20 | RH & Recrutement | Recruteur, responsable RH, gestionnaire de paie, formateur | [ ] | Candidatures, congés et compétences |
| 21 | Marketing & Publicité | Chef de produit, community manager, graphiste, SEO | [ ] | Campagnes, réseaux sociaux et analytics |
| 22 | Artisanat & Métiers d’art | Cordonnier, bijoutier, céramiste, sellier, ébéniste | [ ] | Gestion d’atelier et commandes sur mesure |
| 23 | Sport & Loisir | Entraîneur, sportif, arbitre, gérant de salle, animateur | [ ] | Gestion de club et réservations |
| 24 | Religion & Spiritualité | Prêtre, pasteur, imam, rabbin, aumônier | [ ] | Agenda, membres et activités communautaires |
| 25 | Aéronautique & Espace | Pilote, contrôleur aérien, mécanicien, ingénieur aérospatial | [ ] | Maintenance et planification aéronautique |
| 26 | Maritime & Fluvial | Marin, capitaine, docker, pêcheur maritime, sauveteur | [ ] | Gestion de port et suivi de cargaison |

### Détail par secteur

#### 1. Santé & Médical — `sante-medical` [x]
**Métiers :** médecins, chirurgiens, infirmiers, dentistes, pharmaciens, kinésithérapeutes, sages-femmes, ambulanciers, laborantins et psychologues.  
**Pistes :** rendez-vous avec rappels, gestion administrative de cabinet, suivi des ordonnances et stock pharmaceutique. Toute solution manipulant des données de santé doit faire l’objet d’une analyse de sécurité et de conformité ; ne pas déposer de données patient réelles ici.

#### 2. Éducation & Enseignement — `education-enseignement` [x]
**Métiers :** enseignants, professeurs, directeurs, CPE, formateurs, bibliothécaires scolaires et conseillers d’orientation.  
**Pistes :** ENT, cahier de texte et emploi du temps, suivi des notes et absences, plateforme de cours et communication école-famille. Utiliser des données fictives pour les prototypes.

#### 3. Justice & Droit — `justice-droit` [x]
**Métiers :** avocats, juges, greffiers, notaires, huissiers, médiateurs, conciliateurs et experts judiciaires.  
**Pistes :** organisation de dossiers, agenda d’échéances, veille juridique, suivi des temps et circuit de validation documentaire. Ne pas publier de documents réels de clients.

#### 4. Administration & Fonction publique — `administration-publique` [x]
**Métiers :** agents administratifs, secrétaires de mairie, agents territoriaux, préfecture, douanes et services fiscaux.  
**Pistes :** guichet de démarches, prise de rendez-vous, suivi de demandes, état civil et archivage administratif. Prévoir accessibilité et protection des données.

#### 5. Finance & Comptabilité — `finance-compta` [x]
**Métiers :** comptables, experts-comptables, auditeurs, trésoriers, gestionnaires de paie et analystes financiers.  
**Pistes :** suivi de factures et paiements, tableau de bord, gestion d’échéances et rapprochement comptable. Valider les règles comptables et fiscales avant tout usage réel.

#### 6. Commerce & Vente — `commerce-vente` [x]
**Métiers :** vendeurs, caissiers, responsables de magasin, acheteurs, commerciaux et conseillers de vente.  
**Pistes :** inventaire, catalogue, commandes, programme de fidélité et analyse des ventes. Limiter les données personnelles des clients.

#### 7. Industrie & Manufacturing — `industrie-manufacturing` [ ]
**Métiers :** opérateurs, régleurs, responsables d’atelier et qualité, caristes et techniciens de maintenance.  
**Pistes :** ordonnancement de production, maintenance préventive, traçabilité des lots, gestion des matières et indicateurs de performance.

#### 8. BTP & Construction — `btp-construction` [x]
**Métiers :** maçons, électriciens, plombiers, chauffagistes, architectes, géomètres et conducteurs de travaux.  
**Pistes :** devis, planning et avancement de chantier, gestion documentaire et coordination des intervenants. Les calculs et consignes de sécurité doivent être validés par des professionnels.

#### 9. Transport & Logistique — `transport-logistique` [x]
**Métiers :** chauffeurs, livreurs, magasiniers, caristes, transitaires, logisticiens et préparateurs de commandes.  
**Pistes :** suivi de flotte, planification de tournées, traçabilité des colis, gestion d’entrepôt et documents de transport. Encadrer la collecte des données de localisation.

#### 10. Agriculture, Pêche & Forêt — `agriculture-peche-foret` [x]
**Métiers :** agriculteurs, éleveurs, viticulteurs, maraîchers, pêcheurs, bûcherons, apiculteurs et sylviculteurs.  
**Pistes :** suivi de parcelles et cultures, inventaire de cheptel, météo, gestion des intrants et circuits courts.

#### 11. Énergie & Environnement — `energie-environnement` [ ]
**Métiers :** techniciens éoliens et solaires, électriciens réseau, agents de recyclage, hydrologues et conseillers énergie.  
**Pistes :** suivi de consommation, production renouvelable, gestion des déchets, empreinte carbone et tableaux de bord environnementaux.

#### 12. Informatique & Numérique — `informatique-numerique` [ ]
**Métiers :** développeurs, administrateurs système, analystes de données, spécialistes cybersécurité, DevOps et support informatique.  
**Pistes :** automatisation de développement, supervision, sauvegarde, gestion de projets et outils de données.

#### 13. Média, Communication, Arts & Culture — `media-communication-arts` [ ]
**Métiers :** journalistes, rédacteurs, graphistes, photographes, monteurs vidéo, musiciens, artistes et conservateurs.  
**Pistes :** publication de contenus, gestion de collections, montage et diffusion multimédia, billetterie et planification éditoriale.

#### 14. Hôtellerie, Restauration & Tourisme — `hotellerie-restauration-tourisme` [ ]
**Métiers :** réceptionnistes, serveurs, chefs, sommeliers, guides, personnel hôtelier et animateurs touristiques.  
**Pistes :** réservations, planning, gestion de salle, commandes, stocks de cuisine et recommandations locales.

#### 15. Services à la personne & Social — `services-personne-social` [ ]
**Métiers :** aides à domicile, auxiliaires de vie, assistants sociaux, éducateurs, baby-sitters et accompagnants.  
**Pistes :** planification des interventions, coordination d’équipes, suivi administratif de bénéficiaires et gestion des alertes. Protéger les données sensibles.

#### 16. Sécurité, Défense, Police & Secours — `securite-defense` [ ]
**Métiers :** policiers, gendarmes, pompiers, agents de sécurité, militaires et opérateurs de centres d’urgence.  
**Pistes :** comptes rendus, plannings, gestion des équipements et supports de formation. Respecter les règles d’accès et de conservation des informations sensibles.

#### 17. Recherche & Science — `recherche-science` [ ]
**Métiers :** chercheurs, ingénieurs de recherche, techniciens de laboratoire, doctorants et équipes scientifiques.  
**Pistes :** inventaire d’échantillons, suivi de protocoles, bibliographie, analyse de données et gestion de projets de recherche.

#### 18. Ingénierie & Architecture — `ingenierie-architecture` [ ]
**Métiers :** ingénieurs civils et structure, dessinateurs-projeteurs, urbanistes, géomètres et topographes.  
**Pistes :** CAO/DAO, calcul et simulation, gestion de plans et métrés. Faire valider les résultats techniques par des personnes qualifiées.

#### 19. Immobilier — `immobilier` [ ]
**Métiers :** agents immobiliers, gestionnaires de syndic, diagnostiqueurs, promoteurs et administrateurs de biens.  
**Pistes :** catalogue de biens, suivi locatif, gestion des demandes, charges et échéances d’entretien.

#### 20. RH & Recrutement — `rh-recrutement` [ ]
**Métiers :** recruteurs, responsables RH, gestionnaires de paie, formateurs et coachs professionnels.  
**Pistes :** suivi de candidatures, congés, entretiens, compétences et onboarding. Éviter les décisions automatisées non contrôlées et protéger les données des candidats.

#### 21. Marketing & Publicité — `marketing-publicite` [ ]
**Métiers :** chefs de produit, community managers, graphistes, spécialistes SEO et chargés de communication.  
**Pistes :** calendrier de campagnes, suivi de publications, newsletters, analytics et mesure de résultats.

#### 22. Artisanat & Métiers d’art — `artisanat-metiers-art` [ ]
**Métiers :** cordonniers, tapissiers, bijoutiers, céramistes, selliers, verriers, ébénistes et luthiers.  
**Pistes :** suivi d’atelier, devis, commandes sur mesure, matières premières, catalogue et vente en ligne.

#### 23. Sport & Loisir — `sport-loisir` [ ]
**Métiers :** entraîneurs, sportifs, arbitres, gérants de salles, animateurs, guides de montagne et moniteurs.  
**Pistes :** adhésions, calendrier d’entraînements, réservation de créneaux, résultats et organisation de compétitions.

#### 24. Religion & Spiritualité — `religion-spiritualite` [ ]
**Métiers :** prêtres, pasteurs, imams, rabbins, aumôniers, responsables de communautés et bénévoles.  
**Pistes :** agenda, organisation d’activités, coordination de bénévoles et gestion de ressources. Respecter la confidentialité des membres.

#### 25. Aéronautique & Espace — `aeronautique-espace` [ ]
**Métiers :** pilotes, contrôleurs aériens, mécaniciens, agents d’escale et ingénieurs aérospatiaux.  
**Pistes :** documentation de maintenance, formation, gestion logistique et outils de planification non opérationnels. Les systèmes critiques de navigation ou de sécurité exigent certification et validation spécialisées.

#### 26. Maritime & Fluvial — `maritime-fluvial` [ ]
**Métiers :** marins, capitaines, ouvriers portuaires, pêcheurs, sauveteurs et agents maritimes.  
**Pistes :** gestion de port, suivi de cargaison, inventaire, planification de maintenance et documentation. Les systèmes de navigation et de sécurité doivent rester soumis à validation professionnelle.

## 📦 Dépôts détaillés

| # | Projet | Lien | Catégorie | Description | Statut | Dernier sync |
|---:|---|---|---|---|---|---|
| 1 | Secouba-diedhiou | [Dépôt](https://github.com/secouworld/Secouba-diedhiou) | Web / Site, Multimédia | Site principalement HTML/PHP lié à MULTIVERS STUDIO et workflows de traitement vidéo. | Actif | 2026-12-17 |
| 2 | github-sync | [Dépôt](https://github.com/secouworld/github-sync) | Documentation / Autre | Registre central des dépôts et secteurs métiers. | Actif | 2026-12-17 |
| 3 | sante-medical | [Dépôt](https://github.com/secouworld/sante-medical) | Santé & Médical | README d’amorçage avec pistes de projets santé. | Démarré | 2026-12-17 |
| 4 | education-enseignement | [Dépôt](https://github.com/secouworld/education-enseignement) | Éducation & Enseignement | README d’amorçage avec pistes d’outils éducatifs. | Démarré | 2026-12-17 |
| 5 | justice-droit | [Dépôt](https://github.com/secouworld/justice-droit) | Justice & Droit | README d’amorçage avec pistes d’outils juridiques. | Démarré | 2026-12-17 |
| 6 | administration-publique | [Dépôt](https://github.com/secouworld/administration-publique) | Administration & Fonction publique | README d’amorçage avec pistes d’outils administratifs. | Démarré | 2026-12-17 |
| 7 | finance-compta | [Dépôt](https://github.com/secouworld/finance-compta) | Finance & Comptabilité | README d’amorçage avec pistes d’outils comptables. | Démarré | 2026-12-17 |
| 8 | commerce-vente | [Dépôt](https://github.com/secouworld/commerce-vente) | Commerce & Vente | README d’amorçage avec pistes d’outils de vente. | Démarré | 2026-12-17 |
| 9 | btp-construction | [Dépôt](https://github.com/secouworld/btp-construction) | BTP & Construction | README d’amorçage avec pistes d’outils de chantier. | Démarré | 2026-12-17 |
| 10 | transport-logistique | [Dépôt](https://github.com/secouworld/transport-logistique) | Transport & Logistique | README d’amorçage avec pistes logistiques. | Démarré | 2026-12-17 |
| 11 | agriculture-peche-foret | [Dépôt](https://github.com/secouworld/agriculture-peche-foret) | Agriculture, Pêche & Forêt | README d’amorçage avec pistes agricoles. | Démarré | 2026-12-17 |

> Les dépôts sectoriels non créés restent marqués `[ ]`. Les dépôts existants sont publics ; ne placez pas de secrets, données personnelles ou fichiers volumineux dans ce registre.

## 💻 Scripts de synchronisation et création

Les commandes ci-dessous vérifient l’état des dépôts et demandent confirmation avant une création publique. Elles ne font pas de commit ni de push automatique.

### PowerShell — vérifier les dépôts locaux

```powershell
$Base = if ($args.Count -gt 0) { $args[0] } else { Join-Path $HOME 'Projets' }
Get-ChildItem -Path $Base -Directory | ForEach-Object {
    if (Test-Path (Join-Path $_.FullName '.git')) {
        Write-Host "`n--- $($_.FullName) ---"
        git -C $_.FullName status --short --branch
        git -C $_.FullName remote -v
    }
}
```

### Bash — vérifier les dépôts locaux

```bash
#!/usr/bin/env bash
set -eu
BASE="${1:-$HOME/Projets}"
for path in "$BASE"/*/; do
  [ -d "$path/.git" ] || continue
  printf '\n--- %s ---\n' "$path"
  git -C "$path" status --short --branch
  git -C "$path" remote -v
done
```

### GitHub CLI — créer un dépôt public manuellement

```bash
gh repo create secouworld/NOM-DU-DEPOT --public --add-readme
```

Exécuter séparément pour chaque secteur après vérification du nom. Cette commande crée un dépôt distant public et nécessite une session GitHub CLI autorisée.

## 🤖 Prompts IA

### Prompt 1 — préparer un dépôt sectoriel

```text
Prépare un dépôt pour le secteur [SECTEUR] et le métier [MÉTIER]. Propose un README
avec le contexte, les besoins, des fonctionnalités possibles, une arborescence simple
(src, docs, tests, config) et un .gitignore adapté. Distingue clairement les idées
non implémentées. N’ajoute ni données réelles sensibles ni fichiers volumineux.
```

### Prompt 2 — synchroniser un dépôt

```text
Pour le dépôt [URL], vérifie le dossier local, git status, la branche et le remote.
Présente les changements à publier avant toute action. N’exécute git add, commit ou push
qu’après ma confirmation explicite.
```

### Prompt 3 — auditer le registre

```text
Vérifie GITHUB_PROJECTS_SYNC.md : liens, doublons, compteurs, catégories et cases cochées.
Compare la liste au profil public GitHub. Signale les divergences et n’effectue aucune
création, suppression ou publication sans confirmation.
```

## 📅 Historique des synchronisations

| Date | Action | Résultat |
|---|---|---|
| 2026-12-17 | Création du registre initial | Un dépôt de profil recensé et 26 secteurs documentés. |
| 2026-12-17 | Création du dépôt central et des dépôts sectoriels | github-sync et 9 dépôts sectoriels créés ; 17 secteurs restent à créer. |
| 2026-12-17 | Enrichissement du registre | Statuts réconciliés avec les dépôts publics détectés ; descriptions métiers et précautions ajoutées. |

## ⚙️ Comment utiliser ce fichier

1. Le propriétaire est `@secouworld` ; le registre central se trouve dans [`github-sync`](https://github.com/secouworld/github-sync).
2. Coche `[x]` uniquement lorsqu’un dépôt correspondant existe réellement.
3. Mets à jour le tableau des dépôts après chaque création ou changement vérifié.
4. Garde les README sectoriels descriptifs tant que les fonctionnalités ne sont pas développées.
5. Vérifie `git status`, la branche et le remote avant toute synchronisation locale ; confirme avant commit/push.
6. Ne publie pas de secrets, données de santé, données clients ou autres informations sensibles.

---

*Registre GitHub — Markdown, code et prompts uniquement ; aucun fichier volumineux.*