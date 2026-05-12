import random

# Liste de mots prédéfinis
mots = ["python", "windows", "linux", "programming", "internet"]

# Choisir un mot aléatoire
mot_secret = random.choice(mots)

# Variables du jeu
lettres_trouvees = []
erreurs = 0
max_erreurs = 6

print("==== JEU DU PENDU ====")
print("Devinez le mot une lettre à la fois.\n")

# Boucle principale
while erreurs < max_erreurs:

    # Afficher le mot caché
    affichage = ""

    for lettre in mot_secret:
        if lettre in lettres_trouvees:
            affichage += lettre + " "
        else:
            affichage += "_ "

    print("\nMot :", affichage)

    # Vérifier si le mot est entièrement trouvé
    if "_" not in affichage:
        print("Félicitations ! Vous avez trouvé le mot :", mot_secret)
        break

    # Demander une lettre
    proposition = input("Entrez une lettre : ").lower()

    # Vérification simple
    if len(proposition) != 1:
        print("Veuillez entrer une seule lettre.")
        continue

    # Vérifier si la lettre existe dans le mot
    if proposition in mot_secret:
        if proposition not in lettres_trouvees:
            lettres_trouvees.append(proposition)
            print("Bonne réponse !")
        else:
            print("Vous avez déjà proposé cette lettre.")
    else:
        erreurs += 1
        print("Mauvaise réponse !")
        print("Erreurs :", erreurs, "/", max_erreurs)

# Si le joueur perd
if erreurs == max_erreurs:
    print("\nVous avez perdu !")
    print("Le mot était :", mot_secret)