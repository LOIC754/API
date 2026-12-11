"""Fonctions d'appel : timeout, nouvelles tentatives, compteur et cache."""
import json
import time
from pathlib import Path

import requests

BASE_URL = "https://jsonplaceholder.typicode.com"
DOSSIER_CACHE = Path(".cache")

# Nombre de requêtes HTTP réellement envoyées
nb_requetes = 0


def appel_api(url, tentatives=3):
    """Renvoie le JSON de l'URL, ou None en cas d'échec.

    `tentatives` = nombre de nouveaux essais, espacés de 1 s, 2 s puis 4 s.
    Réessaie sur erreur réseau, timeout ou code 5xx, jamais sur un 4xx.
    """
    global nb_requetes
    for essai in range(tentatives + 1):
        try:
            nb_requetes += 1
            reponse = requests.get(url, timeout=2)
            reponse.raise_for_status()
            return reponse.json()
        except requests.exceptions.Timeout:
            print(f"Réponse trop lente : {url}")
        except requests.exceptions.ConnectionError:
            print(f"Serveur injoignable : {url}")
        except requests.exceptions.HTTPError as erreur:
            code = erreur.response.status_code
            print(f"Erreur HTTP {code} : {url}")
            if code < 500:
                return None
        if essai < tentatives:
            time.sleep(2 ** essai)
    return None


def get_route(route, cache=False):
    """Appelle une route, avec cache local facultatif."""
    fichier = DOSSIER_CACHE / f"{route}.json"
    if cache and fichier.exists():
        return json.loads(fichier.read_text(encoding="utf-8"))
    donnees = appel_api(f"{BASE_URL}/{route}")
    if cache and donnees is not None:
        DOSSIER_CACHE.mkdir(exist_ok=True)
        fichier.write_text(json.dumps(donnees), encoding="utf-8")
    return donnees
