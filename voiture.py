from plateau import VIDE


class Voiture:
    """classe permettant de créer des voitures pour le placer, gérer leurs mouvements, vérifier les colisions"""
    def __init__(self, couleur, taille, orientation, coordonnees_x, coordonnees_y, symbole, nb_mouvement=0):
        """initialisation de la voiture"""
        self.couleur = couleur
        self.symbole = symbole
        self.taille = taille
        self.orientation = orientation
        self.coordonnees_x = coordonnees_x
        self.coordonnees_y = coordonnees_y
        self.mouvement = nb_mouvement

    def cases(self, x=None, y=None):
        
        if x is None:
            x = self.coordonnees_x
        if y is None:
            y = self.coordonnees_y
        if self.orientation == "H":
            return [(x, y + i) for i in range(self.taille)]
        return [(x + i, y) for i in range(self.taille)]

    def placer(self, plateau):
        """placement de la voiture sur le plateau"""
        for ligne, colonne in self.cases():
            plateau.grille[ligne][colonne] = self.symbole
            
    def effacer(self, plateau):
        """permet d'effacer une voiture sur la plateau"""
        for ligne, colonne in self.cases():
            plateau.grille[ligne][colonne] = VIDE

    def _cases_libres(self, nouvelles_cases, plateau):
        for ligne, colonne in nouvelles_cases:
            if not (0 <= ligne < 6 and 0 <= colonne < 6):
                return False
            case = plateau.grille[ligne][colonne]
            if case != VIDE and case != self.symbole:
                return False
        return True

    def peut_avancer(self, nb_cases, plateau):
        """fonctionj pour vérifier si la case ou l'on veut aller est libre"""
        pas = 1 if nb_cases > 0 else -1
        for i in range(pas, nb_cases + pas, pas):
            if self.orientation == "H":
                nouvelles_cases = self.cases(y=self.coordonnees_y + i)
            else:
                nouvelles_cases = self.cases(x=self.coordonnees_x + i)
            if not self._cases_libres(nouvelles_cases, plateau):
                return False
        return True

    def avancer(self, nb_cases, plateau):
        """fonction pour déplacer la voiture"""
        if nb_cases == 0 or not self.peut_avancer(nb_cases, plateau):
            return False
        self.effacer(plateau)
        if self.orientation == "H":
            self.coordonnees_y += nb_cases
        else:
            self.coordonnees_x += nb_cases
        self.mouvement += 1
        self.placer(plateau)
        return True

    def avancer_jusqu_au_bout(self, sens, plateau):
        """avancer jusqu'à colision"""
        nb_cases = 0
        while self.peut_avancer(sens * (nb_cases + 1), plateau):
            nb_cases += 1
        if nb_cases > 0:
            self.avancer(sens * nb_cases, plateau)  # compte déjà 1 mouvement
        return nb_cases
