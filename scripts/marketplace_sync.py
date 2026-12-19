#!/usr/bin/env python3
"""Génère l'annuaire des applications du GitHub Marketplace (type=apps).

Source : réponses JSON des pages publiques https://github.com/marketplace
(les pages de liste ne sont pas interdites par robots.txt). Cadence limitée.
Usage : python scripts/marketplace_sync.py [--delay 1.2] [--refresh]
Le cache des fiches est dans scripts/.cache/ (ignoré par git).
"""
import argparse
import csv
import json
import re
import sys
import time
import urllib.request
from collections import OrderedDict
from datetime import date
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "marketplace"
CACHE = Path(__file__).resolve().parent / ".cache"
BASE = "https://github.com/marketplace"
UA = "secouworld-github-sync/1.0 (annuaire marketplace; +https://github.com/secouworld/secouworld-marketplace)"

DELAY = 1.2


def get_json(url):
    for attempt in range(5):
        try:
            time.sleep(DELAY)
            req = urllib.request.Request(url, headers={"Accept": "application/json", "User-Agent": UA})
            with urllib.request.urlopen(req, timeout=60) as r:
                return json.load(r)
        except Exception as exc:  # réseau / 429 : on attend puis on réessaie
            wait = 10 * (attempt + 1)
            print(f"  ! {url} : {exc} ; nouvel essai dans {wait}s", file=sys.stderr)
            time.sleep(wait)
    raise RuntimeError(f"échec : {url}")


def crawl_list(query=""):
    """Parcourt toutes les pages d'une liste ; renvoie (résultats, total annoncé)."""
    results, page, total, pages = [], 1, None, 1
    while page <= pages:
        d = get_json(f"{BASE}?type=apps{query}&page={page}")
        total, pages = d["total"], d["totalPages"]
        results += d["results"]
        page += 1
    return results, total


def category_slugs():
    req = urllib.request.Request(f"{BASE}?type=apps", headers={"User-Agent": UA})
    html = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
    m = re.search(r'data-target="react-app.embeddedData">(.*?)</script>', html, re.S)
    return [c["slug"] for c in json.loads(m.group(1))["payload"]["categories"]["apps"]]


def price_label(plans):
    if not plans:
        return "Non précisé"
    cents = [p.get("monthlyPriceInCents") or 0 for p in plans]
    free = any(not p.get("isPaid") and c == 0 for p, c in zip(plans, cents))
    paid = [c for c in cents if c > 0]
    if free and paid:
        return f"Gratuit + payant (dès {min(paid) / 100:g} $/mois)"
    if free:
        return "Gratuit"
    if paid:
        return f"Payant (dès {min(paid) / 100:g} $/mois)"
    return "Sur devis / variable"


def fetch_detail(slug, refresh):
    CACHE.mkdir(exist_ok=True)
    f = CACHE / f"{slug}.json"
    if f.exists() and not refresh:
        return json.loads(f.read_text(encoding="utf-8"))
    p = get_json(f"{BASE}/{quote(slug)}")["payload"]
    lst, plans = p["listing"], p.get("planInfo", {}).get("plans") or []
    detail = {
        "categories": [{"name": c["name"], "slug": c["slug"]} for c in lst.get("categories", [])],
        "publisher": lst.get("ownerSafeProfileName") or lst.get("ownerLogin"),
        "publisher_login": lst.get("ownerLogin"),
        "verified": bool(lst.get("isVerifiedOwner")),
        "installations": lst.get("installationCount"),
        "plans": [{"name": x.get("name"), "price": x.get("price"),
                   "monthlyPriceInCents": x.get("monthlyPriceInCents"),
                   "isPaid": x.get("isPaid")} for x in plans],
    }
    f.write_text(json.dumps(detail, ensure_ascii=False), encoding="utf-8")
    return detail


def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def md_table(apps):
    rows = ["| App | Éditeur | Description | Prix | Catégories | Lien |", "|---|---|---|---|---|---|"]
    for a in apps:
        cats = ", ".join(c["name"] for c in a["categories"])
        rows.append(f"| {esc(a['name'])} | {esc(a['publisher'])} | {esc(a['description'])} | "
                    f"{esc(a['pricing'])} | {esc(cats)} | [Ouvrir]({a['url']}) |")
    return "\n".join(rows)


def main():
    global DELAY
    ap = argparse.ArgumentParser()
    ap.add_argument("--delay", type=float, default=1.2)
    ap.add_argument("--refresh", action="store_true", help="ignorer le cache des fiches")
    args = ap.parse_args()
    DELAY = args.delay

    print("Liste globale…")
    listing, total = crawl_list()
    uniq = OrderedDict((r["slug"], r) for r in listing)
    print(f"  {len(uniq)} apps uniques / total annoncé {total}")

    # Le tri par popularité n'est pas stable entre pages : on complète avec les listes par
    # catégorie, les apps déjà vues (cache) et, à défaut, une recherche sur le slug.
    cat_lists = {}
    for s in category_slugs():
        res, tot = crawl_list(f"&category={s}")
        cat_lists[s] = (res, tot)
        for r in res:
            uniq.setdefault(r["slug"], r)
    seen = CACHE / "_seen.json"
    if seen.exists():
        for r in json.loads(seen.read_text(encoding="utf-8")):
            uniq.setdefault(r["slug"], r)
    for f in sorted(CACHE.glob("*.json")):
        if f.stem.startswith("_") or f.stem in uniq:
            continue
        d = get_json(f"{BASE}?type=apps&query={quote(f.stem)}")
        hit = [r for r in d["results"] if r["slug"] == f.stem]
        if hit:
            uniq[f.stem] = hit[0]
        else:
            print(f"  ? introuvable par recherche : {f.stem}", file=sys.stderr)
    CACHE.mkdir(exist_ok=True)
    seen.write_text(json.dumps(list(uniq.values()), ensure_ascii=False), encoding="utf-8")
    print(f"  après union : {len(uniq)} apps / total annoncé {total}")

    apps = []
    for i, (slug, r) in enumerate(uniq.items(), 1):
        d = fetch_detail(slug, args.refresh)
        cats = d["categories"] or [{"name": "Sans catégorie", "slug": "sans-categorie"}]
        apps.append({
            "name": r["name"], "slug": slug, "publisher": d["publisher"],
            "publisher_login": d["publisher_login"], "verified_publisher": d["verified"],
            "categories": cats, "primary_category": cats[0],
            "description": r.get("shortDescription", ""), "pricing": price_label(d["plans"]),
            "plans": d["plans"], "installations": d["installations"],
            "url": f"{BASE}/{slug}",
        })
        if i % 50 == 0:
            print(f"  fiches {i}/{len(uniq)}")

    # Vérification de complétude : par catégorie, total annoncé vs apps connues
    cat_names = {}
    for a in apps:
        for c in a["categories"]:
            cat_names[c["slug"]] = c["name"]
    members = {s: [] for s in cat_names}
    for a in apps:
        for c in a["categories"]:
            members[c["slug"]].append(a)
    check = []
    for s in sorted(cat_names):
        if s == "sans-categorie":
            continue
        res, tot = cat_lists.get(s) or crawl_list(f"&category={s}")
        got = {r["slug"] for r in res}
        mine = {a["slug"] for a in members[s]}
        check.append({"category": s, "annonce": tot, "listees": len(got), "connues": len(mine),
                      "manquantes": sorted(got - set(uniq))})
        print(f"  catégorie {s}: annoncé {tot}, listé {len(got)}, fiches {len(mine)}")
    missing = sorted({m for c in check for m in c["manquantes"]})
    if missing:
        print("Apps absentes de la liste globale :", missing, file=sys.stderr)

    OUT.mkdir(exist_ok=True)
    (OUT / "categories").mkdir(exist_ok=True)
    today = date.today().isoformat()
    (OUT / "apps.json").write_text(json.dumps(
        {"generated": today, "total_announced": total, "total_collected": len(apps),
         "apps": apps}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    with open(OUT / "apps.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.writer(f)
        w.writerow(["nom", "editeur", "slug", "categorie_principale", "categories",
                    "description", "prix", "lien_marketplace"])
        for a in apps:
            w.writerow([a["name"], a["publisher"], a["slug"], a["primary_category"]["name"],
                        "; ".join(c["name"] for c in a["categories"]),
                        a["description"], a["pricing"], a["url"]])

    primary = {}
    for a in apps:
        primary.setdefault(a["primary_category"]["slug"], []).append(a)
    for s, name in sorted(cat_names.items()):
        lst = sorted(members[s], key=lambda a: a["name"].lower())
        (OUT / "categories" / f"{s}.md").write_text(
            f"# SecouWorld Marketplace — {name}\n\n{len(lst)} applications dans cette catégorie "
            f"(données du {today}). Chaque lien « Ouvrir » redirige vers la page officielle GitHub "
            f"Marketplace. Retour à l'[index](../README.md).\n\n{md_table(lst)}\n",
            encoding="utf-8")

    lines = ["# 🛒 SecouWorld Marketplace", "",
             "> La vitrine SecouWorld des applications GitHub : chaque fiche redirige vers la page "
             "officielle de l'app sur le GitHub Marketplace.", "",
             f"Annuaire généré le {today} à partir de "
             f"[github.com/marketplace?type=apps]({BASE}?type=apps).", "",
             f"- Apps annoncées par le Marketplace : **{total}**",
             f"- Apps recensées : **{len(apps)}**",
             "- Données : [apps.json](apps.json) · [apps.csv](apps.csv)",
             "- Ressources complémentaires : [RESSOURCES.md](RESSOURCES.md)",
             "- Chaque app est rangée dans la branche Git de sa catégorie principale "
             "(`marketplace/<catégorie>`) ; une app peut apparaître dans plusieurs pages de catégorie.", "",
             "## Catégories", "",
             "| Catégorie | Apps (toutes) | Apps (catégorie principale) | Page | Branche |",
             "|---|---|---|---|---|"]
    for s, name in sorted(cat_names.items(), key=lambda kv: kv[1].lower()):
        lines.append(f"| {name} | {len(members[s])} | {len(primary.get(s, []))} | "
                     f"[{s}](categories/{s}.md) | [`marketplace/{s}`](https://github.com/secouworld/secouworld-marketplace/tree/marketplace/{s}) |")
    lines += ["", "## Vérification de complétude", "",
              "| Catégorie | Total annoncé | Listées | Fiches recensées |", "|---|---|---|---|"]
    lines += [f"| {c['category']} | {c['annonce']} | {c['listees']} | {c['connues']} |" for c in check]
    (OUT / "README.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (OUT / "completeness.json").write_text(json.dumps(
        {"total_announced": total, "collected": len(apps), "missing_from_global": missing,
         "categories": check}, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(f"Terminé : {len(apps)} / {total}")


if __name__ == "__main__":
    main()
