"""Exercice 2 : paramètres de requête et filtrage."""
import time

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def get(route, params=None):
    """GET avec délai maximal ; affiche une erreur HTTP le cas échéant."""
    reponse = requests.get(f"{BASE_URL}{route}", params=params, timeout=2)
    reponse.raise_for_status()
    return reponse


def taux(taches):
    """Pourcentage de tâches terminées."""
    return round(100 * sum(t["completed"] for t in taches) / len(taches), 1) if taches else 0.0


def methode_a(ids):
    """Une requête filtrée par utilisateur."""
    return {i: taux(get("/todos", {"userId": i}).json()) for i in ids}


def methode_b():
    """Une seule requête, puis regroupement en Python."""
    groupes = {}
    for tache in get("/todos").json():
        groupes.setdefault(tache["userId"], []).append(tache)
    return {i: taux(t) for i, t in groupes.items()}


def main():
    # URL réellement appelée
    print(get("/todos", {"userId": 3, "completed": "true"}).url)

    # Tâches de l'utilisateur 5
    taches = get("/todos", {"userId": 5}).json()
    terminees = sum(t["completed"] for t in taches)
    print(f"Terminées : {terminees} | Non terminées : {len(taches) - terminees}")

    ids = [u["id"] for u in get("/users").json()]

    debut = time.perf_counter()
    resultat_a = methode_a(ids)
    duree_a = time.perf_counter() - debut

    debut = time.perf_counter()
    resultat_b = methode_b()
    duree_b = time.perf_counter() - debut

    for i in ids:
        print(f"Utilisateur {i} : a) {resultat_a[i]} %  b) {resultat_b[i]} %")
    print(f"Temps a) {duree_a:.2f} s | b) {duree_b:.2f} s")
    # Explication : la méthode a) paie 10 fois la latence réseau (un aller-retour par appel).
    # La méthode b) ne la paie qu'une fois, et le regroupement en mémoire est quasi instantané.

    # Articles 11 à 20
    for article in get("/posts", {"_page": 2, "_limit": 10}).json():
        print(article["id"], article["title"])


if __name__ == "__main__":
    main()
