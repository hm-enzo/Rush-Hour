from colorama import Style
VIDE = "."


class Plateau:
"""classe permettant de créer un plateau vide"""
    
    def __init__(self):
        """fonction pour initialiser le plateau"""
        self.grille = []
        for i in range(6):
            self.grille.append([VIDE, VIDE, VIDE, VIDE, VIDE, VIDE])

    def afficher(self):
    """affichage du plateau avec les séparateurs"""
        for i in range(6):
            ligne = "︱" .join(self.grille[i])
            print(ligne)
            if i < 5 :
                print("—"*len(ligne)


