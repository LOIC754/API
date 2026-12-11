"""Exercice 3 : combiner plusieurs ressources.

Nombre de requêtes HTTP envoyées : 3 (/users, /posts, /comments).
"""
from collections import Counter

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def get(route):
    """Appelle une route et renvoie le JSON."""
    reponse = requests.get(f"{BASE_URL}{route}", timeout=2)
    reponse.raise_for_status()
    return reponse.json()


def afficher_article(post_id, users, posts, nb_commentaires):
    """Affiche le titre, l'auteur et le nombre de commentaires d'un article."""
    article = posts[post_id]
    print(f"Titre   : {article['title']}")
    print(f"Auteur  : {users[article['userId']]['name']}")
    print(f"Comment.: {nb_commentaires[post_id]}")


def main():
    # Chaque route n'est appelée qu'une fois ; indexation par identifiant
    users = {u["id"]: u for u in get("/users")}
    posts = {p["id"]: p for p in get("/posts")}
    comments = get("/comments")
    nb_commentaires = Counter(c["postId"] for c in comments)

    afficher_article(1, users, posts, nb_commentaires)

    # Total de commentaires reçus par auteur
    totaux = Counter(posts[c["postId"]]["userId"] for c in comments)
    maximum = max(totaux.values())
    # Plusieurs utilisateurs peuvent être à égalité : on les affiche tous
    for user_id, total in totaux.items():
        if total == maximum:
            print(f"{users[user_id]['name']} : {total} commentaires")

    # Domaines des commentateurs des articles de l'utilisateur 1
    domaines = {c["email"].split("@")[1] for c in comments if posts[c["postId"]]["userId"] == 1}
    print(sorted(domaines, key=str.lower))


if __name__ == "__main__":
    main()
