"""Exercice 5 : gérer les erreurs."""
import requests

from api import BASE_URL, appel_api


def get_user(user_id):
    """Renvoie l'utilisateur, ou None avec un message clair."""
    try:
        reponse = requests.get(f"{BASE_URL}/users/{user_id}", timeout=2)
        reponse.raise_for_status()
        return reponse.json()
    except requests.exceptions.HTTPError as erreur:
        if erreur.response.status_code == 404:
            print(f"L'utilisateur {user_id} n'existe pas.")
        else:
            print(f"Erreur HTTP : {erreur}")
    except requests.exceptions.Timeout:
        print("Délai dépassé.")
    except requests.exceptions.ConnectionError:
        print("Serveur injoignable.")
    return None


def main():
    # Utilisateur inexistant : code 404 et corps {}
    try:
        reponse = requests.get(f"{BASE_URL}/users/999", timeout=2)
        print(reponse.status_code, reponse.json())
    except requests.exceptions.RequestException as erreur:
        print(erreur)

    print(get_user(999))

    # Panne réseau simulée
    try:
        requests.get("https://jsonplaceholder.invalid", timeout=2)
    except requests.exceptions.ConnectionError:
        print("ConnectionError interceptée.")

    # Nouvelles tentatives (1 s, 2 s, 4 s), puis abandon
    print(appel_api("https://jsonplaceholder.invalid"))
    # Aucun nouvel essai sur un 404
    print(appel_api(f"{BASE_URL}/users/999"))


if __name__ == "__main__":
    main()
