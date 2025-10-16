# Programme de Gestion de Tournois d'Échecs

## Description

Application hors ligne pour la gestion de tournois d'échecs suivant le système suisse. Ce programme permet de créer des tournois, gérer les joueurs, générer automatiquement les paires, enregistrer les résultats et produire divers rapports.

## Caractéristiques principales

- Gestion complète des tournois d'échecs (système suisse)
- Base de données locale des joueurs
- Génération automatique des paires selon le système suisse
- Enregistrement des résultats des matchs
- Rapports détaillés (joueurs, tournois, tours, matchs)
- Sauvegarde/chargement automatique avec TinyDB
- Interface console simple et intuitive

## Prérequis

- Python 3.6 ou supérieur
- pip (gestionnaire de paquets Python)

## Installation

### 1. Cloner ou télécharger le projet

```bash
cd chess_tourament
```

### 2. Créer un environnement virtuel

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Installer les dépendances

```bash
pip install -r requirements.txt
```

## Utilisation

### Lancer le programme

```bash
python main.py
```

### Menu principal

Le programme affiche un menu interactif avec les options suivantes:

1. **Gestion des joueurs**
   - Ajouter un nouveau joueur
   - Afficher tous les joueurs
   - Modifier le classement d'un joueur
   - Sauvegarder/charger les joueurs

2. **Gestion des tournois**
   - Créer un nouveau tournoi
   - Ajouter des joueurs à un tournoi
   - Générer les paires du premier tour
   - Enregistrer les résultats d'un tour
   - Afficher les détails d'un tournoi

3. **Rapports**
   - Liste de tous les joueurs (alphabétique ou par classement)
   - Liste des joueurs d'un tournoi
   - Liste de tous les tournois
   - Détails d'un tournoi (tours et matchs)

## Structure du projet

```
chess_tourament/
│
├── main.py                      # Point d'entrée du programme
├── requirements.txt             # Dépendances Python
├── db.json                      # Base de données TinyDB (créé automatiquement)
├── README.md                    # Ce fichier
│
├── models/                      # Modèles de données
│   ├── player.py               # Modèle Joueur
│   ├── tournament.py           # Modèle Tournoi
│   ├── round.py                # Modèle Tour
│   └── match.py                # Modèle Match
│
├── views/                       # Interface utilisateur
│   └── menu_view.py            # Menus console
│
├── controllers/                 # Logique métier
│   ├── player_controller.py    # Gestion des joueurs
│   ├── tournament_controller.py # Gestion des tournois
│   └── pair_controller.py      # Génération des paires
│
├── services/                    # Services transversaux
│   └── data_manager.py         # Gestion de la persistance (TinyDB)
│
└── flake8_rapport/             # Rapport de conformité PEP 8
    └── index.html              # Rapport HTML flake8
```

## Architecture

Le programme suit le modèle **MVC (Modèle-Vue-Contrôleur)** :

- **Modèles** : Classes représentant les entités (Joueur, Tournoi, Tour, Match)
- **Vues** : Interface console pour l'interaction utilisateur
- **Contrôleurs** : Logique métier et orchestration

## Système de tournoi suisse

### Premier tour
1. Les joueurs sont triés par classement
2. Divisés en deux moitiés (supérieure et inférieure)
3. Meilleur de la moitié supérieure vs meilleur de la moitié inférieure

### Tours suivants
1. Tri des joueurs par points totaux (puis par classement)
2. Appariement séquentiel (1 vs 2, 3 vs 4, etc.)
3. Évitement des matchs déjà joués

## Scoring

- Victoire : 1 point
- Nul : 0.5 point
- Défaite : 0 point

## Conformité PEP 8

Le code respecte les directives PEP 8 avec une longueur de ligne maximale de 119 caractères.

### Générer un rapport flake8

```bash
flake8 --max-line-length=119 --format=html --htmldir=flake8_rapport .
```

Le rapport HTML sera disponible dans `flake8_rapport/index.html`.

### Vérifier les erreurs flake8

```bash
flake8 --max-line-length=119 .
```

## Persistance des données

Les données sont sauvegardées automatiquement dans `db.json` via TinyDB avec deux tables :
- **players** : Tous les joueurs enregistrés
- **tournaments** : Tous les tournois créés

## Dépendances

- `tinydb==4.8.2` : Base de données locale JSON
- `flake8==7.3.0` : Vérification de la conformité PEP 8
- `flake8-html==0.4.3` : Génération de rapports HTML pour flake8

## Support

Pour toute question ou problème, veuillez consulter la documentation du code ou contacter l'équipe de développement.

## Licence

Projet développé pour le Centre Échecs.
