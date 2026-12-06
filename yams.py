import random as rd
import os
import sys
import atexit
import shutil

valeurs = {"A": 0, "B": 0, "C": 0, "D": 0, "E": 0}

combinaisons = {
    "1": [0, 1, 2, 3, 4, 5, 6],
    "2": [0, 2, 4, 6, 8, 10, 12],
    "3": [0, 3, 6, 9, 12, 15, 18],
    "4": [0, 4, 8, 12, 16, 20, 24],
    "5": [0, 5, 10, 15, 20, 25, 30],
    "6": [0, 6, 12, 18, 24, 30, 36],
    "brelan": [3, 6, 9, 12, 15, 18],
    "carré": [4, 8, 12, 16, 20, 24],
    "full": 25,
    "petite_suite": 30,
    "grande_suite": 40,
    "yams": 50,
}

joueurs = {}

NB_TOURS = 12
LARGEUR = 50


# ---------------------------------------------------------------
# Gestion de l'affichage "plein écran"
# ---------------------------------------------------------------
mode_immersif_actif = False


def activer_mode_immersif():
    """
    Entrée : aucune
    Sortie : aucune
    But : bascule le terminal sur un écran alternatif (comme vim ou nano) :
          l'historique du terminal n'est plus visible et il est restauré à la sortie.
    Précondition : aucune
    """
    global mode_immersif_actif
    if not sys.stdout.isatty():
        return  # pas de terminal interactif (redirection, certains IDE) : on ne fait rien
    os.system("")  # active les séquences ANSI sous Windows 10+
    sys.stdout.write("\033[?1049h")  # ouvre l'écran alternatif
    sys.stdout.flush()
    mode_immersif_actif = True
    atexit.register(quitter_mode_immersif)  # garantit la restauration même en cas d'erreur


def quitter_mode_immersif():
    """
    Entrée : aucune
    Sortie : aucune
    But : quitte l'écran alternatif et rend le terminal à son état d'origine.
    Précondition : aucune
    """
    global mode_immersif_actif
    if mode_immersif_actif:
        sys.stdout.write("\033[?1049l")
        sys.stdout.flush()
        mode_immersif_actif = False


def effacer():
    """
    Entrée : aucune
    Sortie : aucune
    But : efface l'écran, remet le curseur en haut à gauche et vide aussi l'historique (scrollback).
    Précondition : aucune
    """
    if sys.stdout.isatty():
        sys.stdout.write("\033[2J\033[3J\033[H")
        sys.stdout.flush()
    else:
        print("\n" * 3)


def bandeau(titre):
    """
    Entrée : une chaîne de caractères, le titre à afficher
    Sortie : des chaînes de caractères affichées
    But : affiche un titre encadré en haut de l'écran.
    Précondition : aucune
    """
    print("=" * LARGEUR)
    print(titre.center(LARGEUR))
    print("=" * LARGEUR)
    print()


class QuitterJeu(Exception):
    """Levée quand le joueur confirme vouloir quitter avec la commande 'quit'."""
    pass


def saisir(texte=""):
    """
    Entrée : une chaîne de caractères, le texte à afficher devant la saisie
    Sortie : une chaîne de caractères, ce que le joueur a tapé
    But : remplace input() ; si le joueur tape 'quit' (et confirme), la partie est interrompue.
    Précondition : aucune
    """
    while True:
        reponse = input(texte)
        if reponse.strip().lower() != "quit":
            return reponse
        confirmation = input("Voulez-vous vraiment quitter la partie ? (oui/non) : ").strip().lower()
        if confirmation == "oui":
            raise QuitterJeu


def attendre():
    """
    Entrée : aucune
    Sortie : aucune
    But : met le jeu en pause jusqu'à ce que le joueur appuie sur Entrée.
    Précondition : aucune
    """
    saisir("\nAppuyez sur Entrée pour continuer...")


#nous 2
def regles_du_jeu():
    """Entrée: aucune
       Sortie : chaîne de caractères
       Rôle : renvoie les règles du jeu
       Précondition : aucune"""

    print(
        "Règles du jeu :\n",
        "- Le Yams se joue avec 5 dés nommés A, B, C, D, et E.\n",
        "- À chaque tour, vous pouvez relancer certains dés jusqu'à 2 fois.\n",
        "- Vous devez choisir une combinaison pour marquer vos points.\n",
        "- Les combinaisons possibles sont :\n  - 1, 2, 3, 4, 5, 6 \n  - brelan: 3 dés identiques\n  - carré: 4 dés identiques\n  - full: 3 dés identiques et 2 autres identiques\n  - petite_suite: suite de 4 chiffres\n  - grande_suite: suite de 5 chiffres\n  - yams: 5 dés identiques.\n",
        "- Ce jeu peut se jouer de deux à six joueurs.\n",
        "- Tapez 'quit' à tout moment pour quitter la partie.\n"
    )


#lison
def lancer_dé(dés):
    """
    Entrée: une liste de chaîne de caractères
    Sortie: le dictionnaire "valeurs", qui contient les valeurs des dés
    But: Lance les dés sélectionnés et met à jour leurs valeurs dans le dictionnaire valeurs.
    Précondition : dés contient une ou plusieurs lettres entre A et E"""

    for choix in dés:
        if choix.strip("()[] ") in ("A","B","C","D","E"):                                                                                                    # vérifie si les lettres rentrées sont correctes, on enleve les parenthèses, les crochets et les espaces s'il y en a
            valeurs[choix.strip("()[] ")] = rd.randint(1,6)
        else:
            print("Aucun dé n'a été trouvé pour la lettre : " + choix + ". Veuillez bien écrire sous ce format à la prochaine relance : A,B")
    return valeurs


#lison
def afficher(dés):
    """
    Entrée : une liste de chaîne de caractères
    Sortie : des chaînes de caractères: le nom des dés et leur valeurs
    But : Affiche les valeurs actuelles des dés.
    Précondition : dés contient une ou plusieurs lettres entre A et E
    """
    for dé in dés:
        print("Dé " + str(dé) + " : " + str(valeurs[dé]))


#lenny
def verifier_combinaison(combinaison_a_verifier):
    """
    Entrée : une chaine de caractère, le nom de la combinaison
    Sortie : un booléen
    But : Vérifie si une combinaison est possible avec les valeurs actuelles des dés.
    Précondition : combinaison_a_verifier est une clé du dictionnaire combinaison
    """
    if str(combinaison_a_verifier) == "1":
        if 1 in valeurs.values():
            return True
        else:
            return False
    elif str(combinaison_a_verifier) == "2":
        if 2 in valeurs.values():
            return True
        else:
            return False
    elif str(combinaison_a_verifier) == "3":
        if 3 in valeurs.values():
            return True
        else:
            return False
    elif str(combinaison_a_verifier) == "4":
        if 4 in valeurs.values():
            return True
        else:
            return False
    elif str(combinaison_a_verifier) == "5":
        if 5 in valeurs.values():
            return True
        else:
            return False
    elif str(combinaison_a_verifier) == "6":
        if 6 in valeurs.values():
            return True
        else:
            return False
    elif str(combinaison_a_verifier) == "brelan":
        valeur = list(valeurs.values())
        brelan = False
        for i in range(1, 7):
            if valeur.count(i) >= 3:  #compte si un chiffre est apparu au moins 3x
                brelan = True
        return brelan
    elif str(combinaison_a_verifier) == "carré":
        valeur = list(valeurs.values())
        carré = False
        for i in range(1, 7):
            if valeur.count(i) >= 4: #compte si un chiffre est apparu au moins 4x
                carré = True
        return carré
    elif str(combinaison_a_verifier) == "full":
        somme = {"1": 0, "2": 0, "3": 0, "4": 0, "5": 0, "6": 0} # initialise un compteur de chiffre à 0
        full = False
        for v in valeurs.values():
            somme[str(v)] += 1 # rajoute +1 quand le chiffre apparait
        for a in somme.values():
            for b in somme.values():
                if (a == 3 and b == 2) or (a == 2 and b == 3):
                    full = True
        return full
    elif str(combinaison_a_verifier) == "petite_suite":
        if (1 in valeurs.values() and 2 in valeurs.values() and 3 in valeurs.values() and 4 in valeurs.values()) or (2 in valeurs.values() and 3 in valeurs.values() and 4 in valeurs.values() and 5 in valeurs.values()) or (3 in valeurs.values() and 4 in valeurs.values() and 5 in valeurs.values() and 6 in valeurs.values()):
            return True
        else:
            return False
    elif str(combinaison_a_verifier) == "grande_suite":
        if (1 in valeurs.values() and 2 in valeurs.values() and 3 in valeurs.values() and 4 in valeurs.values() and 5 in valeurs.values()) or (2 in valeurs.values() and 3 in valeurs.values() and 4 in valeurs.values() and 5 in valeurs.values() and 6 in valeurs.values()):
            return True
        else:
            return False
    elif str(combinaison_a_verifier) == "yams":
        valeur = list(valeurs.values())
        yams = False
        for i in range(1, 7):
            if valeur.count(i) == 5: #compte si un chiffre est apparu 5x
                yams = True
        return yams


#lenny
def points(combinaison_a_verifier):
    """
    Entrée : une chaine de caractère, le nom de la combinaison
    Sortie : un nombre entier, les points attribués à la combinaison choisie
    But : calcule les points pour une combinaison donnée.
    Précondition : combinaison_a_verifier est une clé du dictionnaire combinaison
    """
    valeur = list(valeurs.values())

    # Calcul des points pour les combinaisons 1 à 6
    if combinaison_a_verifier in ["1", "2", "3", "4", "5", "6"]:
        nb = valeur.count(int(combinaison_a_verifier))
        return combinaisons[combinaison_a_verifier][nb]

    if combinaison_a_verifier == "brelan":
        if verifier_combinaison("brelan"):
            for i in range(1, 7):
                if valeur.count(i) >= 3:
                    return i * 3  # 3 fois la valeur du dé
        return 0  # Pas de brelan

    if combinaison_a_verifier == "carré":
        if verifier_combinaison("carré"):
            for i in range(1, 7):
                if valeur.count(i) >= 4:
                    return i * 4  # 4 fois la valeur du dé
        return 0  # Pas de carré

    if combinaison_a_verifier == "full":
        if verifier_combinaison("full"):
            return combinaisons["full"]
        return 0  # Pas de Full

    if combinaison_a_verifier == "petite_suite":
        if verifier_combinaison("petite_suite"):
            return combinaisons["petite_suite"]
        return 0  # Pas de petite suite

    if combinaison_a_verifier == "grande_suite":
        if verifier_combinaison("grande_suite"):
            return combinaisons["grande_suite"]
        return 0  # Pas de grande suite

    if combinaison_a_verifier == "yams":
        if verifier_combinaison("yams"):
            return combinaisons["yams"]
        return 0  # Pas de yams

    return 0


def afficher_ecran_tour(nom_joueur, num_tour):
    """
    Entrée : le nom du joueur (chaîne de caractères) et le numéro du tour (entier)
    Sortie : des chaînes de caractères affichées
    But : efface l'écran et affiche l'en-tête du tour (joueur, tour en cours, total actuel).
    Précondition : nom_joueur est une clé du dictionnaire joueurs
    """
    effacer()
    bandeau("YAMS - Tour " + str(num_tour) + "/" + str(NB_TOURS))
    print("C'est à " + nom_joueur + " de jouer !  (total : " + str(joueurs[nom_joueur]["total"]) + " points)")
    print("(tapez 'quit' à tout moment pour quitter)\n")


#lison
def tour(nom_joueur, num_tour):
    """
    Entrée : nom_joueur (le joueur choisi) et num_tour (le numéro du tour en cours)
    Sorties : le nombre de points pour chaque joueur, puis la fiche de points à la fin de chaque tour.
    But : Gère un tour de jeu pour un joueur donné.
    Préconditions : nom_joueur est la même variable que dans la fonction principale.
    """
    # Lancer les dés une première fois
    lancer_dé(valeurs.keys())

    relances_restantes = 2  # Limiter à 2 relances
    message = ""

    while True:
        afficher_ecran_tour(nom_joueur, num_tour)
        afficher(valeurs.keys())
        if message != "":
            print("\n" + message)
            message = ""
        if relances_restantes == 0:
            break

        choix = saisir("\nIl vous reste " + str(relances_restantes) + " relance(s). Voulez-vous relancer des dés ? (oui/non) : ").strip().lower()

        if choix == "oui":
            dés_relance = [d.strip().strip("()[] ") for d in saisir("Quels dés voulez-vous relancer ? (ex: A,C) : ").strip().upper().split(",")]
            if all(d in valeurs for d in dés_relance):
                # Relancer uniquement les dés choisis
                lancer_dé(dés_relance)
                relances_restantes -= 1
            else:
                message = "Format invalide, la relance n'est pas comptée. Écrivez les lettres comme ceci : A,B"
        elif choix == "non":
            break  # Le joueur ne veut plus relancer, on termine la boucle
        else:
            message = "Réponse invalide, veuillez répondre par 'oui' ou 'non'."

    # Choisir une combinaison
    disponibles = [c for c in combinaisons if c not in joueurs[nom_joueur]["combinaisons_utilisees"]]
    print("\nCombinaisons disponibles : " + ", ".join(disponibles))
    combinaison = saisir("Quelle combinaison choisissez-vous ? : ").strip().lower()

    while combinaison not in disponibles:
        if combinaison in combinaisons:
            combinaison = saisir("Vous avez déjà utilisé cette combinaison, veuillez en choisir une autre : ").strip().lower()
        else:
            combinaison = saisir("Combinaison inconnue, veuillez en choisir une autre : ").strip().lower()

    # Calculer les points
    points_combi = points(combinaison)
    joueurs[nom_joueur][combinaison] = points_combi
    joueurs[nom_joueur]["combinaisons_utilisees"].append(combinaison)
    print("\nPoints pour " + str(combinaison) + " : " + str(points_combi))

    # met à jour le total après le tour du joueur
    joueurs[nom_joueur]["total"] = sum(v for k, v in joueurs[nom_joueur].items() if k != "total" and k != "combinaisons_utilisees")

    attendre()


#lenny
def afficher_feuille_de_score(num_tour):
    """
    Entrée : le numéro du tour qui vient de se terminer (entier)
    Sortie : chaînes de caractères sous forme de tableau
    But : affiche la feuille de score en un tableau compact (une colonne par joueur) qui tient dans le terminal.
    Précondition : aucune
    """
    effacer()
    print("FEUILLE DE SCORE - fin du tour " + str(num_tour) + "/" + str(NB_TOURS) + "\n")

    colonnes = shutil.get_terminal_size((80, 24)).columns
    largeur_label = 14
    noms = list(joueurs.keys())
    # largeur de chaque colonne adaptée au nombre de joueurs et à la largeur du terminal
    largeur_col = max(5, min(15, (colonnes - largeur_label) // len(noms) - 1))

    def cellule(texte):
        texte = str(texte)
        if len(texte) > largeur_col:
            texte = texte[:largeur_col - 1] + "…"  # nom trop long : on le coupe
        return texte.rjust(largeur_col)

    entete = "".ljust(largeur_label) + " ".join(cellule(nom) for nom in noms)
    print(entete)
    print("-" * len(entete))
    for combinaison in combinaisons:
        cases = []
        for nom in noms:
            if combinaison in joueurs[nom]["combinaisons_utilisees"]:
                cases.append(cellule(joueurs[nom][combinaison]))  # combinaison jouée : ses points (même 0)
            else:
                cases.append(cellule("-"))  # pas encore jouée
        print(combinaison.ljust(largeur_label) + " ".join(cases))
    print("-" * len(entete))
    print("TOTAL".ljust(largeur_label) + " ".join(cellule(joueurs[nom]["total"]) for nom in noms))


def choisir_noms(nb_joueurs):
    """
    Entrée : le nombre de joueurs (entier)
    Sortie : une liste de chaînes de caractères, les noms choisis
    But : demande le nom de chaque joueur (Entrée = nom par défaut), sans doublon, 15 caractères maximum.
    Précondition : nb_joueurs est compris entre 2 et 6
    """
    noms = []
    for i in range(1, nb_joueurs + 1):
        nom = ""
        while nom == "":
            saisie = saisir("Nom du joueur " + str(i) + " (Entrée = Joueur" + str(i) + ") : ").strip()
            if saisie == "":
                saisie = "Joueur" + str(i)
            if saisie in noms:
                print("Ce nom est déjà pris, choisissez-en un autre.")
            elif len(saisie) > 15:
                print("15 caractères maximum.")
            else:
                nom = saisie
        noms.append(nom)
    return noms


#lenny
def fonction_principale():
    """
    Entrée : aucune
    Sortie : aucune
    Rôle : programme principal.
    """
    effacer()
    bandeau("BIENVENUE AU JEU DE YAMS")
    regles_du_jeu()
    attendre()

    effacer()
    bandeau("PRÉPARATION DE LA PARTIE")
    nb_joueurs = 0
    while nb_joueurs < 2 or nb_joueurs > 6:
        saisie = saisir("Combien de joueurs êtes-vous ? (entre 2 et 6) ")
        if saisie.strip().isdigit():
            nb_joueurs = int(saisie)
        if nb_joueurs < 2 or nb_joueurs > 6:
            print("Vous êtes soit trop ou pas assez pour jouer au yams.")

    print()
    noms = choisir_noms(nb_joueurs)

    for nom_joueur in noms:
        joueurs[nom_joueur] = {key: 0 for key in combinaisons.keys()}
        joueurs[nom_joueur]["total"] = 0
        joueurs[nom_joueur]["combinaisons_utilisees"] = [] #stocke les combinaisons utilisées pour les comparer après et ne pas pouvoir faire plusieurs fois une combinaisons meme si celle ci est à 0

    for j in range(1, NB_TOURS + 1):
        for nom_joueur in joueurs:
            tour(nom_joueur, j)
        afficher_feuille_de_score(j)
        attendre()

    effacer()
    bandeau("FIN DU JEU - SCORES FINAUX")

    # Construire une liste avec les noms des joueurs et leurs scores en tuple
    classement = []
    for nom_joueur in joueurs:
        classement.append((nom_joueur, joueurs[nom_joueur]["total"]))

    # Triage de la liste par score décroissant
    for i in range(len(classement)):
        max_index = i # initialise comme maximum
        for j in range(i + 1, len(classement)):
            if classement[j][1] > classement[max_index][1]:
                max_index = j
        # Échanger l'élément courant avec le maximum trouvé
        temp = classement[i]             # On sauvegarde la valeur de classement[i] dans une variable temporaire.
        classement[i] = classement[max_index]  # On remplace classement[i] par classement[max_index].
        classement[max_index] = temp

    rang = 1
    for joueur, score in classement:
        print(rang, ".", joueur, ":", score, "points")
        rang += 1

    print("\nLe gagnant est", classement[0][0], "avec", classement[0][1], "points ! Félicitations !")
    saisir("\nAppuyez sur Entrée pour quitter...")


if __name__ == "__main__":
    activer_mode_immersif()
    interrompue = False
    try:
        fonction_principale()
    except (KeyboardInterrupt, QuitterJeu):
        interrompue = True  # 'quit' ou Ctrl+C : on quitte proprement
    finally:
        quitter_mode_immersif()
    if interrompue:
        print("Partie interrompue. À bientôt !")