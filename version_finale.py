import random as rd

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
        "- Ce jeu peut se jouer de deux à six joueurs.\n"
    )
    

#lison
def lancer_dé(dés):
    """
    Entrée: une liste de chaîne de caractères
    Sortie: le dictionnaire "valeurs", qui contient les valeurs des dés
    But: Lance les dés sélectionnés et met à jour leurs valeurs dans le dictionnaire valeurs.
    Précondition : dés contient une ou plusieurs lettres entre A et E"""
    
    for choix in dés:
        if choix.strip("()[]") in ("A","B","C","D","E"):                                                                                                    # vérifie si les lettres rentrées sont correctes, on enleve les parenthèses et les crochets s'il y en a
            valeurs[choix.strip("()[]")] = rd.randint(1,6)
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
            if valeur.count(i) == 3:  #compte si un chiffre est apparu 3x
                brelan = True
        return brelan
    elif str(combinaison_a_verifier) == "carré":
        valeur = list(valeurs.values())
        carré = False
        for i in range(1, 7):
            if valeur.count(i) == 4: #compte si un chiffre est apparu 4x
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


#lison
def tour(nom_joueur):
    """
    Entrée : la variable nom_joueur qui correspond au joueur choisi
    Sorties : le nombre de points pour chaque joueur, puis la fiche de points à la fin de chaque tour.
    But : Gère un tour de jeu pour un joueur donné.
    Préconditions : nom_joueur est la même variable que dans la fonction principale.
    """
    # Lancer les dés une première fois
    lancer_dé(valeurs.keys())
    afficher(valeurs.keys())

    relances_restantes = 2  # Limiter à 2 relances

    while relances_restantes > 0:
        choix = input("Il vous reste " + str(relances_restantes) + " relance(s). Voulez-vous relancer des dés ? (oui/non) : ").strip().lower()
        
        if choix == "oui":
            dés_relance = input("Quels dés voulez-vous relancer ? (ex: A,C) : ").strip().upper().split(",")
            # Relancer uniquement les dés choisis
            lancer_dé(dés_relance)
            afficher(valeurs.keys())
            relances_restantes -= 1
        elif choix == "non":
            break  # Le joueur ne veut plus relancer, on termine la boucle
        else:
            print("Réponse invalide, veuillez répondre par 'oui' ou 'non'.")

    # Choisir une combinaison
    combinaison = input("Quelle combinaison choisissez-vous ? : ").strip()
    
    while combinaison not in combinaisons.keys():
        combinaison = input("Quelle combinaison choisissez-vous ? : ").strip()
    # Calculer les points si la combinaison est valide
    while combinaison in joueurs[nom_joueur]["combinaisons_utilisees"]:
        combinaison = input("Vous avez déjà utilisé cette combinaison, veuillez en choisir une autre : ").strip()
          
    if combinaison not in joueurs[nom_joueur]["combinaisons_utilisees"]:
        points_combi = points(combinaison)
        #if points_combi == 0:
            #joueurs[nom_joueur][combinaison] = points_combi 
        joueurs[nom_joueur][combinaison] = points_combi
        print("Points pour "+ str(combinaison) + " : " + str(points_combi))
        joueurs[nom_joueur]["combinaisons_utilisees"].append(combinaison)
    

    # met à jour le total après le tour du joueur
    joueurs[nom_joueur]["total"] = sum(v for k, v in joueurs[nom_joueur].items() if k != "total" and k != "combinaisons_utilisees")
    

#lenny
def afficher_feuille_de_score():
    """
    Entrée : aucune
    Sortie : chaînes de caractères sous forme de tableau
    But : affiche la feuille de score avec les combinaisons et les totaux des joueurs.
    Précondition : aucune
    """
    print("\n--- Feuille de score ---")
    for nom_joueur, score in joueurs.items():
        print("\n" + nom_joueur + ":")
        for combinaison, points in score.items():
            if combinaison != "total" and combinaison != "combinaisons_utilisees":
                if points == 0 and combinaison in joueurs[nom_joueur]["combinaisons_utilisees"]:
                    print("  " + combinaison + ": 0 (déjà utilisé)")
                else:
                    print("  " + combinaison + ": " + str(points))
        print("\n------------------------")
        print("\n  Total: " + str(score['total']) + " points")
        print("\n------------------------")
        
#lenny
def fonction_principale():
    """
    Entrée : aucune
    Sortie : aucune
    Rôle : programme principal.
    """
    print("Bienvenue au jeu de Yams !")
    regles_du_jeu()

    nb_joueurs = int(input("Combien de joueurs êtes-vous ? "))
    if nb_joueurs < 2 or nb_joueurs > 6:
        print("Vous êtes soit trop ou pas assez pour jouer au yams.")
        return

    for i in range(1, nb_joueurs + 1):
        nom_joueur = "Joueur" + str(i)
        joueurs[nom_joueur] = {key: 0 for key in combinaisons.keys()}
        joueurs[nom_joueur]["total"] = 0
        joueurs[nom_joueur]["combinaisons_utilisees"] = [] #stocke les combinaisons utilisées pour les comparer après et ne pas pouvoir faire plusieurs fois une combinaisons meme si celle ci est à 0

    for j in range(12):
        for nom_joueur in joueurs:
            print("\nTour du " + nom_joueur)
            tour(nom_joueur)
        afficher_feuille_de_score()
        
    print("\n\nFin du jeu ! Voici les scores finaux :")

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



fonction_principale()



# split =  permet de couper une chaine de caractere en morceaux, chaque morceau étant séparé des autres par une espace.
# strip = supprime les caractères d'espacement en début de chaîne et en fin de chaîne
# upper = mettre en majuscule une chaine de caractere