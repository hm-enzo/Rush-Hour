VIDE = "."


class Plateau:
    def __init__(self):
        self.grille = []
        for i in range(6):
            self.grille.append([VIDE, VIDE, VIDE, VIDE, VIDE, VIDE])

    def afficher(self):
        for i in range(6):
            ligne = "︱" .join(self.grille[i])
            print(ligne)
            if i < 5 :
                print("—"*(len(ligne)+1))


