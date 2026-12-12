VIDE = "."


class Plateau:
    def __init__(self):
        self.grille = []
        for i in range(6):
            self.grille.append([VIDE, VIDE, VIDE, VIDE, VIDE, VIDE])

    def afficher(self):
        for i in range(6):
            print(self.grille[i], self.grille[i], self.grille[i], self.grille[i], self.grille[i], self.grille[i])
