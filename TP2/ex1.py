"""Exercice 1 : première requête GET."""
import requests

BASE_URL = "https://jsonplaceholder.typicode.com"


def get_user(user_id):
    """Renvoie le dictionnaire d'un utilisateur."""
    reponse = requests.get(f"{BASE_URL}/users/{user_id}", timeout=2)
    reponse.raise_for_status()
    return reponse.json()


def main():
    reponse = requests.get(f"{BASE_URL}/users/1", timeout=2)
    print(reponse.status_code)
    # reponse.json() renvoie ici un dictionnaire (dict)
    print(type(reponse.json()))

    # Nom, e-mail et ville de l'utilisateur 1
    user = get_user(1)
    print(user["name"], user["email"], user["address"]["city"], sep=" | ")

    # Une ligne par utilisateur
    reponse = requests.get(f"{BASE_URL}/users", timeout=2)
    reponse.raise_for_status()
    for u in reponse.json():
        print(f"[{u['id']}] {u['name']} - {u['company']['name']}")


if __name__ == "__main__":
    main()
