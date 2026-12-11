"""Client en ligne de commande : lire, creer, modifier, supprimer."""
import argparse
import sys

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
ENTETES = {"Content-Type": "application/json; charset=UTF-8"}


def lire_arguments():
    """Définit les quatre commandes."""
    parseur = argparse.ArgumentParser(description="Mini client de blog")
    commandes = parseur.add_subparsers(dest="commande", required=True)
    commandes.add_parser("lire").add_argument("id", type=int)
    creer = commandes.add_parser("creer")
    creer.add_argument("titre")
    creer.add_argument("contenu")
    modifier = commandes.add_parser("modifier")
    modifier.add_argument("id", type=int)
    modifier.add_argument("titre")
    commandes.add_parser("supprimer").add_argument("id", type=int)
    return parseur.parse_args()


def main():
    args = lire_arguments()
    # Méthode, route et corps selon la commande
    if args.commande == "lire":
        methode, route, corps = "GET", f"/posts/{args.id}", None
    elif args.commande == "creer":
        methode, route, corps = "POST", "/posts", {"title": args.titre, "body": args.contenu, "userId": 1}
    elif args.commande == "modifier":
        methode, route, corps = "PATCH", f"/posts/{args.id}", {"title": args.titre}
    else:
        methode, route, corps = "DELETE", f"/posts/{args.id}", None

    try:
        reponse = requests.request(methode, f"{BASE_URL}{route}", json=corps, headers=ENTETES, timeout=2)
        reponse.raise_for_status()
    except requests.exceptions.RequestException as erreur:
        sys.exit(f"Erreur : {erreur}")
    print(reponse.status_code, reponse.json())


if __name__ == "__main__":
    main()
