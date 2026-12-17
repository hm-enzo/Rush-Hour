from plateau import Plateau
from Niveaux import niveau1
from Niveaux import niveau2
from Niveaux import niveau3
from colorama import Fore, Style, just_fix_windows_console

just_fix_windows_console() #Permet de bien afficher les couleurs... (si j'ai bien compris)

nb_mouvement = 0

"""DIRECTIONS permet de définir l'orientation d'une voiture et les mouvements qu'elle peut donc réaliser"""
DIRECTIONS = {
    "H": {"gauche": -1, "droite": 1},
    "V": {"haut": -1, "bas": 1},
}

"""import du niveau choisi"""
NIVEAUX = {"1": niveau1, "2": niveau2,"3": niveau3}

niveau = ""
while niveau not in NIVEAUX:
    niveau = input("Quel niveau voulez-vous jouer ? (1 ou 2 ou 3) ").strip()
    if niveau not in NIVEAUX:
        print("Niveau inconnu, choisissez 1 ou 2 ou 3")

voitures = NIVEAUX[niveau]()
quantite_rouge = 0
for v in voitures: #parcourt dans les le tableau avec toutes les voitures du plateau
    if v.couleur == "rouge":
        quantite_rouge += 1
assert quantite_rouge == 1, "Il doit y avoir exactement une voiture rouge sur le plateau"

plateau = Plateau()
voitures_par_symbole = {}
for v in voitures:
    v.placer(plateau)
    voitures_par_symbole[v.symbole] = v

couleurs = { #donner les couleurs aux voitures
    "rouge": Fore.RED,
    "jaune": Fore.YELLOW,
    "vert clair": Fore.LIGHTGREEN_EX,
    "noire": Fore.WHITE,
    "grise": Fore.LIGHTBLACK_EX,
    "violet": Fore.MAGENTA,
    "beige": Fore.LIGHTYELLOW_EX,
    "orange": Fore.LIGHTRED_EX,
    "rose": Fore.LIGHTMAGENTA_EX,
    "bleue": Fore.BLUE,
    "bleue clair": Fore.LIGHTCYAN_EX,
    "bleue foncée": Fore.BLUE,
    "turquoise": Fore.CYAN
}

couleurs_symboles = {}

for v in voitures:
    couleurs_symboles[v.symbole] = couleurs[v.couleur]

voiture_rouge = voitures_par_symbole["R"]

gagne = False

while not gagne:
    plateau.afficher(couleurs_symboles)
    choix = input("Quelle voiture voulez-vous déplacer ? (R, J, V, N, G, P, B, O, S, L) , 0 pour recommencer").upper()

    if choix == "0":
        voitures = NIVEAUX[niveau]()
        plateau = Plateau()
        voitures_par_symbole = {}

    for v in voitures:
        v.placer(plateau)
        voitures_par_symbole[v.symbole] = v

    couleurs_symboles = {}
    for v in voitures:
        couleurs_symboles[v.symbole] = couleurs[v.couleur]
    voiture_rouge = voitures_par_symbole["R"]
    nb_mouvement = 0
    continue #rejoue avec les niveau remis à 0

    if choix not in voitures_par_symbole:
        print("Pas possible : voiture inconnue")
        continue

    voiture = voitures_par_symbole[choix]
    directions_possibles = DIRECTIONS[voiture.orientation]
    texte = " ou ".join(directions_possibles)
    direction = input("Dans quelle direction ? (" + texte + ") ").lower()

    if direction not in directions_possibles:
        print("Pas possible : direction invalide")
        continue

    nombre_cases = int(input("De combien de cases voulez vous déplacer la voiture ?"))

    if not voiture.avancer(directions_possibles[direction] * nombre_cases, plateau):
        print("Pas possible : collision ou bord du plateau")
            
    if voiture_rouge.coordonnees_y == 4:
        gagne = True

plateau.afficher(couleurs_symboles)
nb_mouvement = sum(v.mouvement for v in voitures)
print("Vous avez gagné en", nb_mouvement, "mouvements")
