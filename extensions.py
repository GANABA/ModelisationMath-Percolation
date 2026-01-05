"""
Extensions du modèle de percolation de base

Ce module contient plusieurs variantes intéressantes du modèle :
1. Propagation avec probabilité (feu stochastique)
2. Connectivité 8 (diagonales incluses)
3. Plusieurs points de départ
4. Propagation asymétrique (vent)
5. Barrières
"""

import numpy as np
from numpy import zeros
from random import randint, random
import matplotlib.pyplot as plt
from matplotlib import colors
from matplotlib.animation import FuncAnimation


class FeuForetStochastique:
    """
    Variante où le feu ne se propage pas toujours.
    Ajoute un paramètre p_prop : probabilité de propagation.
    """
    
    _cmap = colors.ListedColormap(['white', 'green', 'red', 'black'])
    _bounds = [0, 1, 2, 3, 4]
    _norm = colors.BoundaryNorm(_bounds, _cmap.N)

    def __init__(self, taille=100, densite=0.6, p_prop=0.8, temps=300, visualiser=True):
        """
        Args:
            taille (int): taille de la grille
            densite (float): densité d'arbres [0, 1]
            p_prop (float): probabilité de propagation [0, 1]
            temps (int): nombre maximum d'itérations
            visualiser (bool): afficher l'animation
        """
        self._n = taille
        self._densite = densite
        self._p_prop = p_prop
        self._foret = zeros((self._n, self._n))
        self._visualiser = visualiser
        self._iteration = 0
        
        # Génère la forêt
        for k in range(int(densite * taille * taille)):
            self._foret[randint(0, self._n - 1), randint(0, self._n - 1)] = 1
        
        self.miseAFeu()
        
        if self._visualiser:
            self.fig, self.ax = plt.subplots(figsize=(6, 6))
            self.ax.axis('off')
            self.ax.set_title(f"Feu stochastique (d={densite:.2f}, p={p_prop:.2f})")
            self.image = self.ax.imshow(self._foret, cmap=self._cmap, norm=self._norm)
            self.anim = FuncAnimation(self.fig, self.boucle_animation, 
                                     frames=temps, interval=50, repeat=False)
            plt.show()

    def miseAFeu(self):
        if self._foret[0, 0] == 1:
            self._foret[0, 0] = 2

    def miseAJour(self):
        """Propagation stochastique"""
        matrice = zeros((self._n, self._n))
        for k in range(self._n):
            for l in range(self._n):
                if self._foret[k, l] == 2:
                    matrice[k, l] = 3
                    for (m, p) in ((k - 1, l), (k + 1, l), (k, l + 1), (k, l - 1)):
                        if m in (-1, self._n) or p in (-1, self._n):
                            pass
                        elif self._foret[m, p] == 1:
                            # Propagation avec probabilité p_prop
                            if random() < self._p_prop:
                                matrice[m, p] = 2
                elif matrice[k, l] == 0:
                    matrice[k, l] = self._foret[k, l]
        self._foret = matrice
        self._iteration += 1

    def est_fini(self):
        return not (self._foret == 2).any()

    def a_percole(self):
        return self._foret[self._n - 1, self._n - 1] == 3

    def compte_brules(self):
        return (self._foret == 3).sum()

    def representeForet(self):
        if self._visualiser:
            self.image.set_data(self._foret)

    def boucle_animation(self, frame):
        self.representeForet()
        if not self.est_fini():
            self.miseAJour()
        return [self.image]

    def executer_sans_visualisation(self, max_iterations=1000):
        while not self.est_fini() and self._iteration < max_iterations:
            self.miseAJour()
        return {
            'percole': self.a_percole(),
            'brules': self.compte_brules(),
            'iterations': self._iteration,
            'densite': self._densite,
            'p_prop': self._p_prop,
            'taille': self._n
        }


class FeuForet8Connexe:
    """
    Variante avec connectivité 8 (propagation en diagonale).
    """
    
    _cmap = colors.ListedColormap(['white', 'green', 'red', 'black'])
    _bounds = [0, 1, 2, 3, 4]
    _norm = colors.BoundaryNorm(_bounds, _cmap.N)

    def __init__(self, taille=100, densite=0.6, temps=300, visualiser=True):
        self._n = taille
        self._densite = densite
        self._foret = zeros((self._n, self._n))
        self._visualiser = visualiser
        self._iteration = 0
        
        for k in range(int(densite * taille * taille)):
            self._foret[randint(0, self._n - 1), randint(0, self._n - 1)] = 1
        
        self.miseAFeu()
        
        if self._visualiser:
            self.fig, self.ax = plt.subplots(figsize=(6, 6))
            self.ax.axis('off')
            self.ax.set_title(f"8-connexité (d={densite:.2f})")
            self.image = self.ax.imshow(self._foret, cmap=self._cmap, norm=self._norm)
            self.anim = FuncAnimation(self.fig, self.boucle_animation, 
                                     frames=temps, interval=50, repeat=False)
            plt.show()

    def miseAFeu(self):
        if self._foret[0, 0] == 1:
            self._foret[0, 0] = 2

    def miseAJour(self):
        """Propagation aux 8 voisins"""
        matrice = zeros((self._n, self._n))
        for k in range(self._n):
            for l in range(self._n):
                if self._foret[k, l] == 2:
                    matrice[k, l] = 3
                    # 8 voisins au lieu de 4
                    for (m, p) in [(k-1,l-1), (k-1,l), (k-1,l+1),
                                   (k,l-1),            (k,l+1),
                                   (k+1,l-1), (k+1,l), (k+1,l+1)]:
                        if m in (-1, self._n) or p in (-1, self._n):
                            pass
                        elif self._foret[m, p] == 1:
                            matrice[m, p] = 2
                elif matrice[k, l] == 0:
                    matrice[k, l] = self._foret[k, l]
        self._foret = matrice
        self._iteration += 1

    def est_fini(self):
        return not (self._foret == 2).any()

    def a_percole(self):
        return self._foret[self._n - 1, self._n - 1] == 3

    def compte_brules(self):
        return (self._foret == 3).sum()

    def representeForet(self):
        if self._visualiser:
            self.image.set_data(self._foret)

    def boucle_animation(self, frame):
        self.representeForet()
        if not self.est_fini():
            self.miseAJour()
        return [self.image]

    def executer_sans_visualisation(self, max_iterations=1000):
        while not self.est_fini() and self._iteration < max_iterations:
            self.miseAJour()
        return {
            'percole': self.a_percole(),
            'brules': self.compte_brules(),
            'iterations': self._iteration,
            'densite': self._densite,
            'taille': self._n
        }


class FeuForetMultiPoints:
    """
    Variante avec plusieurs points de départ pour le feu.
    """
    
    _cmap = colors.ListedColormap(['white', 'green', 'red', 'black'])
    _bounds = [0, 1, 2, 3, 4]
    _norm = colors.BoundaryNorm(_bounds, _cmap.N)

    def __init__(self, taille=100, densite=0.6, n_departs=3, temps=300, visualiser=True):
        """
        Args:
            n_departs (int): nombre de points de départ aléatoires
        """
        self._n = taille
        self._densite = densite
        self._n_departs = n_departs
        self._foret = zeros((self._n, self._n))
        self._visualiser = visualiser
        self._iteration = 0
        
        for k in range(int(densite * taille * taille)):
            self._foret[randint(0, self._n - 1), randint(0, self._n - 1)] = 1
        
        self.miseAFeu()
        
        if self._visualiser:
            self.fig, self.ax = plt.subplots(figsize=(6, 6))
            self.ax.axis('off')
            self.ax.set_title(f"Multi-points (d={densite:.2f}, {n_departs} départs)")
            self.image = self.ax.imshow(self._foret, cmap=self._cmap, norm=self._norm)
            self.anim = FuncAnimation(self.fig, self.boucle_animation, 
                                     frames=temps, interval=50, repeat=False)
            plt.show()

    def miseAFeu(self):
        """Allume le feu en plusieurs points aléatoires"""
        for _ in range(self._n_departs):
            i, j = randint(0, self._n - 1), randint(0, self._n - 1)
            if self._foret[i, j] == 1:
                self._foret[i, j] = 2

    def miseAJour(self):
        matrice = zeros((self._n, self._n))
        for k in range(self._n):
            for l in range(self._n):
                if self._foret[k, l] == 2:
                    matrice[k, l] = 3
                    for (m, p) in ((k - 1, l), (k + 1, l), (k, l + 1), (k, l - 1)):
                        if m in (-1, self._n) or p in (-1, self._n):
                            pass
                        elif self._foret[m, p] == 1:
                            matrice[m, p] = 2
                elif matrice[k, l] == 0:
                    matrice[k, l] = self._foret[k, l]
        self._foret = matrice
        self._iteration += 1

    def est_fini(self):
        return not (self._foret == 2).any()

    def compte_brules(self):
        return (self._foret == 3).sum()

    def representeForet(self):
        if self._visualiser:
            self.image.set_data(self._foret)

    def boucle_animation(self, frame):
        self.representeForet()
        if not self.est_fini():
            self.miseAJour()
        return [self.image]

    def executer_sans_visualisation(self, max_iterations=1000):
        while not self.est_fini() and self._iteration < max_iterations:
            self.miseAJour()
        return {
            'brules': self.compte_brules(),
            'iterations': self._iteration,
            'densite': self._densite,
            'n_departs': self._n_departs,
            'taille': self._n
        }


class FeuForetVent:
    """
    Variante avec vent : propagation asymétrique.
    Le vent favorise une direction (par défaut : vers la droite).
    """
    
    _cmap = colors.ListedColormap(['white', 'green', 'red', 'black'])
    _bounds = [0, 1, 2, 3, 4]
    _norm = colors.BoundaryNorm(_bounds, _cmap.N)

    def __init__(self, taille=100, densite=0.6, force_vent=0.3, temps=300, visualiser=True):
        """
        Args:
            force_vent (float): probabilité supplémentaire de propagation dans le sens du vent
                              0 = pas de vent, 1 = propagation certaine avec le vent
        """
        self._n = taille
        self._densite = densite
        self._force_vent = force_vent
        self._foret = zeros((self._n, self._n))
        self._visualiser = visualiser
        self._iteration = 0
        
        for k in range(int(densite * taille * taille)):
            self._foret[randint(0, self._n - 1), randint(0, self._n - 1)] = 1
        
        self.miseAFeu()
        
        if self._visualiser:
            self.fig, self.ax = plt.subplots(figsize=(6, 6))
            self.ax.axis('off')
            self.ax.set_title(f"Avec vent (d={densite:.2f}, vent={force_vent:.2f})")
            self.image = self.ax.imshow(self._foret, cmap=self._cmap, norm=self._norm)
            self.anim = FuncAnimation(self.fig, self.boucle_animation, 
                                     frames=temps, interval=50, repeat=False)
            plt.show()

    def miseAFeu(self):
        if self._foret[0, 0] == 1:
            self._foret[0, 0] = 2

    def miseAJour(self):
        """Propagation avec vent vers la droite"""
        matrice = zeros((self._n, self._n))
        for k in range(self._n):
            for l in range(self._n):
                if self._foret[k, l] == 2:
                    matrice[k, l] = 3
                    # Droite (sens du vent) : propagation favorisée
                    if l + 1 < self._n and self._foret[k, l + 1] == 1:
                        if random() < (1.0 + self._force_vent):  # Toujours si force_vent > 0
                            matrice[k, l + 1] = 2
                    
                    # Autres directions : propagation normale
                    for (m, p) in ((k - 1, l), (k + 1, l), (k, l - 1)):
                        if m in (-1, self._n) or p in (-1, self._n):
                            pass
                        elif self._foret[m, p] == 1:
                            matrice[m, p] = 2
                            
                elif matrice[k, l] == 0:
                    matrice[k, l] = self._foret[k, l]
        self._foret = matrice
        self._iteration += 1

    def est_fini(self):
        return not (self._foret == 2).any()

    def a_percole(self):
        return self._foret[self._n - 1, self._n - 1] == 3

    def compte_brules(self):
        return (self._foret == 3).sum()

    def representeForet(self):
        if self._visualiser:
            self.image.set_data(self._foret)

    def boucle_animation(self, frame):
        self.representeForet()
        if not self.est_fini():
            self.miseAJour()
        return [self.image]

    def executer_sans_visualisation(self, max_iterations=1000):
        while not self.est_fini() and self._iteration < max_iterations:
            self.miseAJour()
        return {
            'percole': self.a_percole(),
            'brules': self.compte_brules(),
            'iterations': self._iteration,
            'densite': self._densite,
            'force_vent': self._force_vent,
            'taille': self._n
        }


class FeuForetBarrieres:
    """
    Variante avec barrières (zones imperméables au feu).
    """
    
    _cmap = colors.ListedColormap(['white', 'green', 'red', 'black', 'gray'])
    _bounds = [0, 1, 2, 3, 4, 5]
    _norm = colors.BoundaryNorm(_bounds, _cmap.N)

    def __init__(self, taille=100, densite=0.6, n_barrieres=3, temps=300, visualiser=True):
        """
        Args:
            n_barrieres (int): nombre de barrières horizontales
        """
        self._n = taille
        self._densite = densite
        self._foret = zeros((self._n, self._n))
        self._visualiser = visualiser
        self._iteration = 0
        
        # Génère la forêt
        for k in range(int(densite * taille * taille)):
            i, j = randint(0, self._n - 1), randint(0, self._n - 1)
            if self._foret[i, j] == 0:  # Ne pas écraser les barrières
                self._foret[i, j] = 1
        
        # Ajoute des barrières (état 4 = gris)
        for _ in range(n_barrieres):
            ligne = randint(self._n // 4, 3 * self._n // 4)
            debut = randint(0, self._n // 2)
            fin = randint(self._n // 2, self._n)
            for j in range(debut, fin):
                self._foret[ligne, j] = 4  # Barrière
        
        self.miseAFeu()
        
        if self._visualiser:
            self.fig, self.ax = plt.subplots(figsize=(6, 6))
            self.ax.axis('off')
            self.ax.set_title(f"Avec barrières (d={densite:.2f})")
            self.image = self.ax.imshow(self._foret, cmap=self._cmap, norm=self._norm)
            self.anim = FuncAnimation(self.fig, self.boucle_animation, 
                                     frames=temps, interval=50, repeat=False)
            plt.show()

    def miseAFeu(self):
        if self._foret[0, 0] == 1:
            self._foret[0, 0] = 2

    def miseAJour(self):
        matrice = zeros((self._n, self._n))
        for k in range(self._n):
            for l in range(self._n):
                if self._foret[k, l] == 2:
                    matrice[k, l] = 3
                    for (m, p) in ((k - 1, l), (k + 1, l), (k, l + 1), (k, l - 1)):
                        if m in (-1, self._n) or p in (-1, self._n):
                            pass
                        elif self._foret[m, p] == 1:  # Seulement les arbres (pas les barrières)
                            matrice[m, p] = 2
                elif self._foret[k, l] == 4:  # Préserver les barrières
                    matrice[k, l] = 4
                elif matrice[k, l] == 0:
                    matrice[k, l] = self._foret[k, l]
        self._foret = matrice
        self._iteration += 1

    def est_fini(self):
        return not (self._foret == 2).any()

    def a_percole(self):
        return self._foret[self._n - 1, self._n - 1] == 3

    def compte_brules(self):
        return (self._foret == 3).sum()

    def representeForet(self):
        if self._visualiser:
            self.image.set_data(self._foret)

    def boucle_animation(self, frame):
        self.representeForet()
        if not self.est_fini():
            self.miseAJour()
        return [self.image]

    def executer_sans_visualisation(self, max_iterations=1000):
        while not self.est_fini() and self._iteration < max_iterations:
            self.miseAJour()
        return {
            'percole': self.a_percole(),
            'brules': self.compte_brules(),
            'iterations': self._iteration,
            'densite': self._densite,
            'taille': self._n
        }


# Fonction de test rapide
if __name__ == "__main__":
    print("Test des extensions du modèle de percolation\n")
    
    print("1. Propagation stochastique (p=0.7)...")
    sim1 = FeuForetStochastique(taille=100, densite=0.6, p_prop=0.7, temps=300, visualiser=True)
