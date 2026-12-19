# GitHub Project Sync

Registre léger des dépôts publics et projets de `@secouworld`, organisé par secteur d’activité.

- [Consulter le tableau de suivi](GITHUB_PROJECTS_SYNC.md)
- 26 secteurs métiers suivis
- 9 dépôts sectoriels créés sur 26 prévus

Les dépôts sectoriels sont des amorces documentaires : les idées listées ne sont pas des fonctionnalités implémentées. Vérifier tout changement avant de le synchroniser ou de le publier.

## SecouWorld Marketplace

Annuaire des applications du [GitHub Marketplace](https://github.com/marketplace?type=apps) : [marketplace/README.md](marketplace/README.md) (données : `apps.json`, `apps.csv`, une page par catégorie, chaque app renvoie vers sa page officielle).

Mise à jour (Python 3, sans dépendance ; cadence ~1 requête/s, durée ≈ 30 min) :

```powershell
python scripts/marketplace_sync.py            # régénère marketplace/ (cache : scripts/.cache)
python scripts/marketplace_sync.py --refresh  # ignore le cache des fiches
python scripts/marketplace_branches.py --push # crée/met à jour marketplace/<catégorie> et pousse
```