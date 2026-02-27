# Invest Finder

Application avec une interface en ligne de commande permettant de tester plusieurs algorithmes (force brute, programmation dynamique et glouton) afin de résoudre une alternative du problème du sac à dos.
L'application recherche parmi une liste d'actions lesquelles seraient les plus rentables à acheter afin de maximiser le profit d'un client au bout de deux ans.

## Fonctionnalités

- Chargement d'un fichier de données d'actions catégorisées par leurs prix et leurs intérêts sur deux ans ;
- Permet de choisir et tester différents algorithmes afin de les tester ;
- Génère un rapport concernant les actions à acheter pour un profit optimal selon un budget donné (par défaut 500 euros) ;
- Permet de générer un benchmark concernant la complexité temporelle et spatiale de l'algorithme.

### Types d'algorithmes implémentés
- brute force récursif naïf ;
- brute force itératif avec boucle while ;
- brute force itératif avec itertools ;
- glouton ;
- programmation dynamique bottom-up 1D ;
- programmation dynamique bottom_up 2D ;
- programmation dynamique top-down lru-cache ;
- programmation dynamique top-down dictionnaire.

## Prérequis

- Python `3.8+` ;
- (Optionnel) Git pour cloner le dépôt ;
- Compatible avec n'importe quel OS (Windows/Linux/macOS).

## Installation

- Cloner ou sauvegarder le dépôt dans le répertoire de travail de votre choix.

## Usage

Lancer l'application depuis le répertoire de travail:

```bash
python main.py # Ou py main.py
```
Les fichiers de données doivent être au format CSV, et enregistrés dans le dossier /data.
La première colonne doit être l'ID de l'action, la deuxième son prix, et la troisième son intérêt sur deux ans en pourcentage.

