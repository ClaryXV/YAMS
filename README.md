# 🎲 Yams

Jeu de Yams en console, écrit en Python, pour 2 à 6 joueurs sur le même ordinateur.

Projet réalisé dans le cadre de mon cours de NSI.

## Aperçu

![Règles du jeu](captures/capture_1_regles.png)

![Un tour de jeu](captures/capture_2_tour.png)

![Feuille de score](captures/capture_3_score.png)

![Fin de partie](captures/capture_4_fin.png)

## Prérequis

- Python 3
- Aucune dépendance externe (seul le module standard `random` est utilisé)

## Lancer le jeu

```bash
git clone https://github.com/ClaryXV/Yams.git
cd Yams
python yams.py
```

## Règles

- Le jeu se joue avec 5 dés, nommés `A`, `B`, `C`, `D` et `E`.
- À chaque tour, vous lancez les 5 dés, puis vous pouvez relancer certains dés **jusqu'à 2 fois**.
- Pour relancer, indiquez les lettres séparées par des virgules (ex. `A,C`).
- À la fin du tour, vous choisissez **une combinaison** pour marquer des points.
- Chaque combinaison ne peut être utilisée **qu'une seule fois par joueur**, même si elle a rapporté 0 point.
- La partie dure 12 tours par joueur. Le joueur avec le plus de points gagne.

## Combinaisons et points

| Combinaison | Description | Points |
|---|---|---|
| `1` à `6` | Dés affichant ce chiffre | nombre de dés × valeur |
| `brelan` | 3 dés identiques ou plus | 3 × la valeur du dé |
| `carré` | 4 dés identiques ou plus | 4 × la valeur du dé |
| `full` | 3 dés identiques + 2 autres identiques | 25 |
| `petite_suite` | Suite de 4 chiffres | 30 |
| `grande_suite` | Suite de 5 chiffres | 40 |
| `yams` | 5 dés identiques | 50 |

## Déroulement d'une partie

1. Le programme affiche les règles et demande le nombre de joueurs (entre 2 et 6).
2. Chaque joueur joue son tour à tour de rôle : lancer, relances éventuelles, choix de la combinaison.
3. Une feuille de score est affichée après chaque série de tours.
4. À la fin, le classement final et le gagnant sont annoncés.

## Structure du code

| Fonction | Rôle |
|---|---|
| `regles_du_jeu()` | Affiche les règles |
| `lancer_dé(dés)` | Lance les dés choisis |
| `afficher(dés)` | Affiche la valeur des dés |
| `verifier_combinaison(...)` | Vérifie si une combinaison est réalisée |
| `points(...)` | Calcule les points d'une combinaison |
| `tour(nom_joueur)` | Gère le tour d'un joueur |
| `afficher_feuille_de_score()` | Affiche la feuille de score |
| `fonction_principale()` | Programme principal |

## Auteurs

Projet réalisé par [ClaryXV](https://github.com/ClaryXV) et son binôme.
