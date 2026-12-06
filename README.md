# 🎲 Yams

![Python 3](https://img.shields.io/badge/Python-3-3776AB?logo=python&logoColor=white)
![Joueurs](https://img.shields.io/badge/joueurs-2%20à%206-success)
![Dépendances](https://img.shields.io/badge/dépendances-aucune-lightgrey)

Un jeu de **Yams** en console, en Python, pour **2 à 6 joueurs** sur le même ordinateur.
Un seul fichier, aucune dépendance, et une interface plein écran dans le terminal : l'écran est effacé à chaque étape, sans historique visible, comme dans `vim` ou `nano`.

<p align="center">
  <img src="screenshots/04-combinaison.png" alt="Un tour de jeu" width="720">
</p>

## Sommaire

- [Fonctionnalités](#fonctionnalités)
- [Lancer le jeu](#lancer-le-jeu)
- [Aperçu en jeu](#aperçu-en-jeu)
- [Règles et points](#règles-et-points)
- [Déroulement d'un tour](#déroulement-dun-tour)
- [Commandes](#commandes)
- [Compatibilité du terminal](#compatibilité-du-terminal)
- [Structure du code](#structure-du-code)

## Fonctionnalités

- De 2 à 6 joueurs, avec des **noms personnalisés** (jusqu'à 15 caractères, sans doublon).
- Les 12 combinaisons du Yams, chacune utilisable **une seule fois** par joueur, même si elle rapporte 0 point.
- Jusqu'à **2 relances** par tour, en choisissant les dés à relancer.
- **Feuille de score en tableau** (une colonne par joueur) qui s'adapte à la largeur du terminal.
- **Affichage immersif** : écran alternatif du terminal, effacement à chaque étape, restauration du terminal à la sortie.
- Commande **`quit`** disponible à tout moment, avec confirmation.
- Classement final et annonce du gagnant.

## Lancer le jeu

```bash
git clone https://github.com/ClaryXV/Yams.git
cd Yams
python yams.py
```

Il faut seulement Python 3 : le jeu n'utilise que la bibliothèque standard.

## Aperçu en jeu

### 1. Accueil et règles

<p align="center">
  <img src="screenshots/01-regles.png" alt="Écran d'accueil et règles du jeu" width="720">
</p>

### 2. Préparation de la partie

On choisit le nombre de joueurs, puis le nom de chacun (Entrée pour garder `Joueur1`, `Joueur2`, etc.).

<p align="center">
  <img src="screenshots/02-preparation.png" alt="Choix du nombre de joueurs et des noms" width="720">
</p>

### 3. Lancer et relancer les dés

Les cinq dés sont nommés `A` à `E`. Pour relancer, on tape les lettres séparées par des virgules, par exemple `B,C,D`.

<p align="center">
  <img src="screenshots/03-relance.png" alt="Relance de dés" width="720">
</p>

### 4. Choisir une combinaison

Le jeu liste les combinaisons encore disponibles et affiche les points obtenus.

<p align="center">
  <img src="screenshots/04-combinaison.png" alt="Choix d'une combinaison" width="720">
</p>

### 5. Feuille de score

À la fin de chaque tour, un tableau récapitule les points : `-` pour une combinaison pas encore jouée, les points dès qu'elle l'est.

<p align="center">
  <img src="screenshots/05-score.png" alt="Feuille de score" width="720">
</p>

### 6. Classement final

<p align="center">
  <img src="screenshots/06-fin.png" alt="Scores finaux et gagnant" width="720">
</p>

## Règles et points

Le Yams se joue avec 5 dés. La partie dure **12 tours** : à chaque tour, chaque joueur lance les dés, relance jusqu'à 2 fois les dés de son choix, puis inscrit son score dans une combinaison de sa feuille, qu'il ne pourra plus utiliser ensuite.

| Combinaison | Condition | Points |
|---|---|---|
| `1` à `6` | Compter les dés qui montrent cette valeur | valeur × nombre de dés |
| `brelan` | 3 dés identiques ou plus | 3 × la valeur du brelan |
| `carré` | 4 dés identiques ou plus | 4 × la valeur du carré |
| `full` | 3 dés identiques + 2 autres identiques | 25 |
| `petite_suite` | 4 valeurs qui se suivent (ex. 2-3-4-5) | 30 |
| `grande_suite` | 5 valeurs qui se suivent | 40 |
| `yams` | 5 dés identiques | 50 |

Une combinaison non réalisée rapporte 0 point, mais elle est quand même consommée. Le joueur qui a le plus de points après 12 tours gagne.

## Déroulement d'un tour

1. Les 5 dés sont lancés automatiquement.
2. Le jeu demande si on veut relancer (`oui` / `non`), puis quels dés (`A,C` par exemple). Une saisie invalide ne consomme pas la relance.
3. Après 2 relances, ou dès qu'on répond `non`, on choisit une combinaison parmi celles encore disponibles.
4. Les points sont affichés, puis on passe au joueur suivant.
5. Une fois que tous les joueurs ont joué, la feuille de score s'affiche.

## Commandes

| Saisie | Effet |
|---|---|
| `oui` / `non` | Relancer des dés ou garder sa main |
| `A,C` | Relancer les dés A et C (les lettres vont de `A` à `E`) |
| `brelan`, `full`, `3`… | Choisir une combinaison |
| Entrée | Passer à l'écran suivant |
| `quit` | Quitter la partie, après confirmation (`Ctrl+C` fonctionne aussi) |

## Compatibilité du terminal

L'effet plein écran repose sur des séquences ANSI.

| Terminal | Support |
|---|---|
| Windows Terminal, PowerShell récent | ✅ |
| macOS Terminal, iTerm2 | ✅ |
| Terminaux Linux (GNOME Terminal, Konsole, xterm…) | ✅ |
| Terminal intégré de VS Code | ✅ |
| IDLE | ⚠️ le jeu se lance, mais l'écran n'est pas effacé |

Pour que la feuille de score tienne en entier, il faut un terminal d'au moins 80 colonnes et 22 lignes.

## Structure du code

Tout le jeu tient dans `yams.py`.

| Fonction | Rôle |
|---|---|
| `fonction_principale()` | Programme principal : accueil, préparation, 12 tours, classement |
| `tour(nom_joueur, num_tour)` | Gère le tour d'un joueur : lancer, relances, choix de la combinaison |
| `lancer_dé(dés)` | Lance les dés demandés et met à jour `valeurs` |
| `verifier_combinaison(combinaison)` | Dit si une combinaison est réalisée avec les dés actuels |
| `points(combinaison)` | Calcule les points d'une combinaison |
| `afficher_feuille_de_score(num_tour)` | Affiche le tableau des scores |
| `choisir_noms(nb_joueurs)` | Demande et valide les noms des joueurs |
| `saisir(texte)` | Remplace `input()` et gère la commande `quit` |
| `activer_mode_immersif()` / `quitter_mode_immersif()` | Entrée et sortie de l'écran alternatif du terminal |
| `effacer()` | Efface l'écran et l'historique du terminal |
