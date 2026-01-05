"""
Modèle de percolation par feu de forêt

États de la grille:
    0: pas d'arbre
    1: arbre intact
    2: arbre en feu
    3: arbre brûlé
"""

import numpy as np
from numpy import zeros
from random import randint
import matplotlib.pyplot as plt
from matplotlib import colors
from matplotlib.animation import FuncAnimation


class FeuForet:
    """Classe de base pour la simulation de feu de forêt"""
    
    _cmap = colors.ListedColormap(['white', 'green', 'red', 'black'])
    _bounds = [0, 1, 2, 3, 4]
    _norm = colors.BoundaryNorm(_bounds, _cmap.N)

    def __init__(self, taille=512, densite=0.6, temps=300, visualiser=True):
        """
        Args:
            taille (int): taille de la grille (n×n)
            densite (float): densité d'arbres [0, 1]
            temps (int): nombre maximum d'itérations
            visualiser (bool): afficher l'animation (True) ou non (False)
        """
        self._n = taille
        self._densite = densite
        self._foret = zeros((self._n, self._n))
        self._visualiser = visualiser
        self._iteration = 0
        
        # Génère la forêt aléatoire
        for k in range(int(densite * taille * taille)):
            self._foret[randint(0, self._n - 1), randint(0, self._n - 1)] = 1
        
        # Met le feu au départ
        self.miseAFeu()
        
        # Lance l'animation si demandé
        if self._visualiser:
            self.fig, self.ax = plt.subplots(figsize=(6, 6))
            self.ax.axis('off')
            self.ax.set_title(f"Feu de Forêt (densité={densite:.2f})")
            self.image = self.ax.imshow(self._foret, cmap=self._cmap, norm=self._norm)
            self.anim = FuncAnimation(self.fig, self.boucle_animation, 
                                     frames=temps, interval=50, repeat=False)
            plt.show()

    def miseAFeu(self):
        """Allume le feu en haut à gauche (0, 0)"""
        if self._foret[0, 0] == 1:
            self._foret[0, 0] = 2

    def miseAJour(self):
        """Propage le feu d'une itération"""
        matrice = zeros((self._n, self._n))
        for k in range(self._n):
            for l in range(self._n):
                if self._foret[k, l] == 2:  # Case en feu
                    matrice[k, l] = 3  # Devient brûlée
                    # Propage aux 4 voisins
                    for (m, p) in ((k - 1, l), (k + 1, l), (k, l + 1), (k, l - 1)):
                        if m in (-1, self._n) or p in (-1, self._n):
                            pass
                        elif self._foret[m, p] == 1:  # Arbre intact
                            matrice[m, p] = 2  # Prend feu
                elif matrice[k, l] == 0:
                    matrice[k, l] = self._foret[k, l]
        self._foret = matrice
        self._iteration += 1

    def est_fini(self):
        """Vérifie s'il n'y a plus de feu actif"""
        return not (self._foret == 2).any()

    def a_percole(self):
        """Vérifie si le coin inférieur droit a brûlé"""
        return self._foret[self._n - 1, self._n - 1] == 3

    def compte_brules(self):
        """Compte le nombre total de cases brûlées"""
        return (self._foret == 3).sum()
    
    def get_iteration(self):
        """Retourne le numéro d'itération actuel"""
        return self._iteration

    def representeForet(self):
        """Met à jour l'affichage"""
        if self._visualiser:
            self.image.set_data(self._foret)

    def boucle_animation(self, frame):
        """Fonction appelée à chaque frame de l'animation"""
        self.representeForet()
        if not self.est_fini():
            self.miseAJour()
        return [self.image]
    
    def executer_sans_visualisation(self, max_iterations=1000):
        """
        Exécute la simulation complète sans visualisation.
        Utile pour les analyses statistiques.
        
        Returns:
            dict: Dictionnaire avec les résultats de la simulation
        """
        iteration = 0
        while not self.est_fini() and iteration < max_iterations:
            self.miseAJour()
            iteration += 1
        
        return {
            'percole': self.a_percole(),
            'brules': self.compte_brules(),
            'iterations': iteration,
            'densite': self._densite,
            'taille': self._n
        }


def simulation_unique(taille, densite, max_iterations=1000):
    """
    Lance une simulation unique sans visualisation.
    
    Args:
        taille (int): taille de la grille
        densite (float): densité d'arbres
        max_iterations (int): nombre max d'itérations
    
    Returns:
        dict: résultats de la simulation
    """
    sim = FeuForet(taille=taille, densite=densite, visualiser=False)
    return sim.executer_sans_visualisation(max_iterations)


def simulations_multiples(taille, densite, n_simulations=100, max_iterations=1000, verbose=True):
    """
    Lance plusieurs simulations pour une densité donnée.
    
    Args:
        taille (int): taille de la grille
        densite (float): densité d'arbres
        n_simulations (int): nombre de simulations à effectuer
        max_iterations (int): nombre max d'itérations par simulation
        verbose (bool): afficher la progression
    
    Returns:
        dict: statistiques agrégées
    """
    resultats = []
    
    for i in range(n_simulations):
        if verbose and (i + 1) % 10 == 0:
            print(f"  Simulation {i + 1}/{n_simulations}")
        
        res = simulation_unique(taille, densite, max_iterations)
        resultats.append(res)
    
    # Calcul des statistiques
    percoles = [r['percole'] for r in resultats]
    brules = [r['brules'] for r in resultats]
    iterations = [r['iterations'] for r in resultats]
    
    return {
        'densite': densite,
        'n_simulations': n_simulations,
        'proba_percolation': np.mean(percoles),
        'ecart_type_percolation': np.std(percoles),
        'brules_moyen': np.mean(brules),
        'brules_std': np.std(brules),
        'iterations_moyen': np.mean(iterations),
        'iterations_std': np.std(iterations),
        'resultats_individuels': resultats
    }


def balayage_densites(taille, densites, n_simulations=100, max_iterations=1000):
    """
    Balaye différentes valeurs de densité pour estimer la courbe de percolation.
    
    Args:
        taille (int): taille de la grille
        densites (list): liste des densités à tester
        n_simulations (int): nombre de simulations par densité
        max_iterations (int): nombre max d'itérations
    
    Returns:
        list: liste de dictionnaires avec les résultats pour chaque densité
    """
    resultats = []
    
    print(f"Balayage de {len(densites)} valeurs de densité...")
    print(f"Taille de grille: {taille}×{taille}")
    print(f"Simulations par densité: {n_simulations}\n")
    
    for i, d in enumerate(densites):
        print(f"Densité {i + 1}/{len(densites)}: d = {d:.3f}")
        res = simulations_multiples(taille, d, n_simulations, max_iterations, verbose=True)
        resultats.append(res)
        print(f"  → Probabilité de percolation: {res['proba_percolation']:.3f}\n")
    
    return resultats


# Test rapide
if __name__ == "__main__":
    # Test avec visualisation
    print("Test avec visualisation...")
    sim = FeuForet(taille=100, densite=0.7, temps=300, visualiser=True)
