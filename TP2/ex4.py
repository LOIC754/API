"""Exercice 4 : POST, PUT, PATCH, DELETE."""
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
ENTETES = {"Content-Type": "application/json; charset=UTF-8"}


def main():
    # Création : code 201 (Created), car une ressource est créée (200 signifie simplement OK)
    article = {"title": "Mon titre", "body": "Mon contenu", "userId": 1}
    reponse = requests.post(f"{BASE_URL}/posts", json=article, headers=ENTETES, timeout=2)
    print("POST", reponse.status_code, "id =", reponse.json()["id"])
    # Vérification de l'en-tête réellement envoyé
    print("Content-Type envoyé :", reponse.request.headers["Content-Type"])

    url = f"{BASE_URL}/posts/1"

    # Remplacement complet
    complet = {"id": 1, "title": "Titre remplacé", "body": "Contenu remplacé", "userId": 1}
    print("PUT complet", requests.put(url, json=complet, headers=ENTETES, timeout=2).json())

    # PUT avec le titre seul : body et userId disparaissent
    titre = {"title": "Nouveau titre"}
    print("PUT titre seul", requests.put(url, json=titre, headers=ENTETES, timeout=2).json())

    # PATCH avec le titre seul : les autres champs sont conservés
    print("PATCH", requests.patch(url, json=titre, headers=ENTETES, timeout=2).json())

    # Suppression : code 200 et corps vide {}
    reponse = requests.delete(url, timeout=2)
    print("DELETE", reponse.status_code, reponse.json())


if __name__ == "__main__":
    main()
