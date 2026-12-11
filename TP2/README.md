# TP - Scripter avec une API REST (JSONPlaceholder)

## Lancement
```bash
pip install -r requirements.txt
python ex1.py          # idem pour ex2 à ex6
python blog.py lire 5
python rapport.py --user 3 --format csv --cache
```

## Réponses
- Ex. 1 : `reponse.json()` renvoie un `dict` pour un utilisateur, une `list` pour `/users`.
- Ex. 2 : la méthode a) paie 10 fois la latence réseau. La méthode b) ne la paie qu'une fois, et le regroupement en mémoire est quasi instantané.
- Ex. 3 : 3 requêtes HTTP. Tous les utilisateurs sont à égalité avec 50 commentaires.
- Ex. 4 : POST renvoie 201 (ressource créée). Avec un PUT du titre seul, `body` et `userId` disparaissent.
- Ex. 5 : `/users/999` renvoie 404 et `{}`.

| Situation | Exception ou code | Réaction du script |
|---|---|---|
| Ressource introuvable | 404 (`HTTPError`) | Message, renvoie `None`, aucun nouvel essai |
| Serveur injoignable | `ConnectionError` | Nouveaux essais (1, 2, 4 s), puis `None` |
| Réponse trop lente | `Timeout` | Nouveaux essais (1, 2, 4 s), puis `None` |
| Erreur serveur | 5xx (`HTTPError`) | Nouveaux essais (1, 2, 4 s), puis `None` |
