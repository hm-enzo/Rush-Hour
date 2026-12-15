from colorama import Fore, Style
VIDE = "."


class Plateau:
    """classe permettant de créer un plateau vide"""

    def __init__(self):
        """fonction pour initialiser le plateau"""
        self.grille = []
        for i in range(6):
            self.grille.append([VIDE, VIDE, VIDE, VIDE, VIDE, VIDE])

    def afficher(self, couleurs_symboles):
        """affichage du plateau avec les séparateurs"""
        for i in range(6):
            ligne = ""
            for j in range(6):
                symbole = self.grille[i][j]

                if symbole == VIDE:
                    ligne += symbole
                else:
                    ligne += couleurs_symboles[symbole] + symbole + Style.RESET_ALL

                if j < 5:
                    ligne += "︱"
            if i==2:
                print(ligne + Fore.RED + "  Sortie ->" + Style.RESET_ALL)
            else:
                print(ligne)

            if i < 5:
                print("—" * 15)
