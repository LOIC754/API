# API
Application Programing Interface

## TP API REST : lancement et liaison

## TP 1 : API TMDB avec Postman

1. Importer les deux fichiers JSON du dossier `tp-api-tmdb/postman/`.
2. Sélectionner l'environnement `TMDB` et renseigner `api_key`.
3. Lancer la collection avec le **Collection Runner**.

## TP 2 : API JSONPlaceholder avec Python
Aucune clé n'est nécessaire. Dans `tp-jsonplaceholder/` :

```bash
pip install -r requirements.txt
python ex1.py      # idem jusqu'à ex6.py
```

## Liaison entre les deux
Les deux TP portent sur la consommation d'une API REST : requêtes, paramètres, réponses JSON et enchaînement par identifiants.
Le TP 1 sert à **explorer et documenter** une API avec Postman. Le TP 2 passe à l'**automatisation** en Python : écritures, gestion des erreurs et export CSV/JSON, soit les bases d'un pipeline ETL.

Les deux TP s'exécutent indépendamment : aucun n'utilise les données de l'autre.
