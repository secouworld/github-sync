#!/usr/bin/env python3
"""Publie une branche Git par catégorie : marketplace/<slug>.

Chaque branche part de la branche de base (défaut : origin/main) et ne contient que la page
de catégorie (apps dont c'est la catégorie principale) + données JSON. Réutilise la branche si
elle existe déjà, sinon la crée. Nécessite d'avoir lancé marketplace_sync.py.
Usage : python scripts/marketplace_branches.py [--base origin/main] [--push]
"""
import argparse
import json
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "marketplace" / "apps.json"


def git(*a, cwd=ROOT, check=True):
    return subprocess.run(["git", *a], cwd=cwd, check=check, capture_output=True, text=True)


def esc(s):
    return (s or "").replace("|", "\\|").replace("\n", " ").strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", default="origin/main")
    ap.add_argument("--push", action="store_true")
    args = ap.parse_args()
    data = json.loads(DATA.read_text(encoding="utf-8"))
    groups = {}
    for a in data["apps"]:
        groups.setdefault(a["primary_category"]["slug"], (a["primary_category"]["name"], []))[1].append(a)

    for slug, (name, apps) in sorted(groups.items()):
        branch = f"marketplace/{slug}"
        apps.sort(key=lambda a: a["name"].lower())
        exists = git("rev-parse", "--verify", "--quiet", f"refs/heads/{branch}", check=False).returncode == 0
        remote = git("rev-parse", "--verify", "--quiet", f"refs/remotes/origin/{branch}", check=False).returncode == 0
        with tempfile.TemporaryDirectory() as tmp:
            wt = Path(tmp) / "wt"
            if exists:
                git("worktree", "add", str(wt), branch)
            elif remote:
                git("worktree", "add", "-b", branch, str(wt), f"origin/{branch}")
            else:
                git("worktree", "add", "-b", branch, str(wt), args.base)
            try:
                d = wt / "marketplace" / "categories"
                d.mkdir(parents=True, exist_ok=True)
                rows = ["| App | Éditeur | Description | Prix | Lien |", "|---|---|---|---|---|"]
                rows += [f"| {esc(a['name'])} | {esc(a['publisher'])} | {esc(a['description'])} | "
                         f"{esc(a['pricing'])} | [Page officielle]({a['url']}) |" for a in apps]
                (d / f"{slug}.md").write_text(
                    f"# SecouWorld Marketplace — {name}\n\n{len(apps)} applications dont {name} est la "
                    f"catégorie principale. Chaque lien redirige vers la page officielle GitHub "
                    f"Marketplace.\n\n" + "\n".join(rows) + "\n", encoding="utf-8")
                (d / f"{slug}.json").write_text(
                    json.dumps(apps, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
                git("add", "-A", cwd=wt)
                if git("diff", "--cached", "--quiet", cwd=wt, check=False).returncode != 0:
                    git("-c", "user.name=SecouWorld", "-c", "user.email=noreply@users.noreply.github.com",
                        "commit", "-m", f"marketplace: {name} ({len(apps)} apps)\n\n"
                        "Co-authored-by: Copilot App <223556219+Copilot@users.noreply.github.com>", cwd=wt)
                if args.push:
                    git("push", "-u", "origin", branch, cwd=wt)
            finally:
                git("worktree", "remove", "--force", str(wt))
        print(f"{branch}: {len(apps)} apps ({'réutilisée' if exists or remote else 'créée'})")


if __name__ == "__main__":
    main()
