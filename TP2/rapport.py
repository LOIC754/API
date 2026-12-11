"""Exercice 6 : rapport d'activité des utilisateurs."""
import argparse
import csv
import json
import sys
from collections import Counter

import api

ROUTES = ("users", "posts", "comments", "todos", "albums")


def charger(cache):
    """Une requête par route ; arrêt propre si l'API ne répond pas."""
    donnees = {}
    for route in ROUTES:
        donnees[route] = api.get_route(route, cache)
        if donnees[route] is None:
            sys.exit("API injoignable : rapport non généré.")
    return donnees


def construire(donnees):
    """Calcule les indicateurs, triés par commentaires reçus décroissants."""
    auteurs = {p["id"]: p["userId"] for p in donnees["posts"]}
    articles = Counter(auteurs.values())
    commentaires = Counter(auteurs[c["postId"]] for c in donnees["comments"])
    taches = Counter(t["userId"] for t in donnees["todos"])
    terminees = Counter(t["userId"] for t in donnees["todos"] if t["completed"])
    albums = Counter(a["userId"] for a in donnees["albums"])

    lignes = [
        {
            "id": u["id"],
            "nom": u["name"],
            "ville": u["address"]["city"],
            "articles": articles[u["id"]],
            "commentaires_recus": commentaires[u["id"]],
            "taches": taches[u["id"]],
            "taux_termine": round(100 * terminees[u["id"]] / taches[u["id"]], 1) if taches[u["id"]] else 0.0,
            "albums": albums[u["id"]],
        }
        for u in donnees["users"]
    ]
    return sorted(lignes, key=lambda l: l["commentaires_recus"], reverse=True)


def activite(ligne):
    """Score d'activité : articles + commentaires reçus + tâches terminées + albums."""
    terminees = round(ligne["taches"] * ligne["taux_termine"] / 100)
    return ligne["articles"] + ligne["commentaires_recus"] + terminees + ligne["albums"]


def exporter(lignes, format_sortie):
    """Écrit le CSV et/ou le JSON."""
    if format_sortie in (None, "csv"):
        with open("rapport.csv", "w", newline="", encoding="utf-8") as f:
            ecrivain = csv.DictWriter(f, fieldnames=lignes[0].keys())
            ecrivain.writeheader()
            ecrivain.writerows(lignes)
    if format_sortie in (None, "json"):
        with open("rapport.json", "w", encoding="utf-8") as f:
            json.dump(lignes, f, ensure_ascii=False, indent=2)


def main():
    parseur = argparse.ArgumentParser(description="Rapport d'activité")
    parseur.add_argument("--user", type=int, help="identifiant d'un seul utilisateur")
    parseur.add_argument("--format", choices=["csv", "json"], help="par défaut : les deux")
    parseur.add_argument("--cache", action="store_true", help="réutiliser les réponses locales")
    args = parseur.parse_args()

    lignes = construire(charger(args.cache))
    if args.user is not None:
        lignes = [l for l in lignes if l["id"] == args.user]
    if not lignes:
        sys.exit("Aucun utilisateur à exporter.")

    exporter(lignes, args.format)

    meilleur = max(lignes, key=activite)
    moyenne = sum(l["taux_termine"] for l in lignes) / len(lignes)
    print(f"Utilisateur le plus actif : {meilleur['nom']}")
    print(f"Taux moyen de tâches terminées : {moyenne:.1f} %")
    print(f"Requêtes HTTP envoyées : {api.nb_requetes}")


if __name__ == "__main__":
    main()
