"""Bonus : exercice 1 refait avec PokeAPI."""
import requests

BASE_URL = "https://pokeapi.co/api/v2"


def get_pokemon(pokemon_id):
    """Renvoie le dictionnaire d'un Pokémon."""
    reponse = requests.get(f"{BASE_URL}/pokemon/{pokemon_id}", timeout=5)
    reponse.raise_for_status()
    return reponse.json()


def main():
    # Une ligne par Pokémon pour les 10 premiers
    for i in range(1, 11):
        p = get_pokemon(i)
        print(f"[{p['id']}] {p['name']} - {p['types'][0]['type']['name']}")


if __name__ == "__main__":
    main()
