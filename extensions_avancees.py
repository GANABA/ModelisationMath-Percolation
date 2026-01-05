"""
Extensions avancées du modèle de percolation

1. Percolation de liens (bond percolation)
2. Percolation 3D
"""

import numpy as np
from numpy import zeros
from random import randint, random
import matplotlib.pyplot as plt
from matplotlib import colors
from matplotlib.animation import FuncAnimation
from mpl_toolkits.mplot3d import Axes3D


class PercolationLiens:
    """
    Percolation de liens (bond percolation) au lieu de percolation de sites.
    
    Dans ce modèle:
    - Tous les sites (cases) ont des arbres
    - Les liens entre arbres adjacents sont présents avec probabilité p
    - Le feu se propage uniquement par les liens présents
    """
    
    _cmap = colors.ListedColormap(['white', 'green', 'red', 'black'])
    _bounds = [0, 1, 2, 3, 4]
    _norm = colors.BoundaryNorm(_bounds, _cmap.N)

    def __init__(self, taille=100, p_liens=0.5, temps=300, visualiser=True):
        """
        Args:
            taille (int): taille de la grille
            p_liens (float): probabilité qu'un lien existe [0, 1]
            temps (int): nombre maximum d'itérations
            visualiser (bool): afficher l'animation
        """
        self._n = taille
        self._p_liens = p_liens
        self._foret = np.ones((self._n, self._n))  # Tous les sites ont des arbres
        self._visualiser = visualiser
        self._iteration = 0
        
        # Créer les liens : matrice de liens horizontaux et verticaux
        # liens_h[i,j] = 1 si lien entre (i,j) et (i,j+1)
        # liens_v[i,j] = 1 si lien entre (i,j) et (i+1,j)
        self._liens_h = np.random.random((self._n, self._n - 1)) < p_liens
        self._liens_v = np.random.random((self._n - 1, self._n)) < p_liens
        
        self.miseAFeu()
        
        if self._visualiser:
            self.fig, self.ax = plt.subplots(figsize=(6, 6))
            self.ax.axis('off')
            self.ax.set_title(f"Percolation de liens (p={p_liens:.2f})")
            self.image = self.ax.imshow(self._foret, cmap=self._cmap, norm=self._norm)
            self.anim = FuncAnimation(self.fig, self.boucle_animation, 
                                     frames=temps, interval=50, repeat=False)
            plt.show()

    def miseAFeu(self):
        self._foret[0, 0] = 2

    def miseAJour(self):
        """Propagation uniquement par les liens existants"""
        matrice = self._foret.copy()
        
        for k in range(self._n):
            for l in range(self._n):
                if self._foret[k, l] == 2:  # Case en feu
                    matrice[k, l] = 3  # Devient brûlée
                    
                    # Propagation à droite si lien existe
                    if l + 1 < self._n and self._liens_h[k, l] and self._foret[k, l + 1] == 1:
                        matrice[k, l + 1] = 2
                    
                    # Propagation à gauche si lien existe
                    if l - 1 >= 0 and self._liens_h[k, l - 1] and self._foret[k, l - 1] == 1:
                        matrice[k, l - 1] = 2
                    
                    # Propagation en bas si lien existe
                    if k + 1 < self._n and self._liens_v[k, l] and self._foret[k + 1, l] == 1:
                        matrice[k + 1, l] = 2
                    
                    # Propagation en haut si lien existe
                    if k - 1 >= 0 and self._liens_v[k - 1, l] and self._foret[k - 1, l] == 1:
                        matrice[k - 1, l] = 2
        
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
            'p_liens': self._p_liens,
            'taille': self._n
        }


class FeuForet3D:
    """
    Extension en 3 dimensions du modèle de percolation.
    
    La grille est maintenant un cube n×n×n.
    Visualisation simplifiée (projection 2D de chaque couche).
    """
    
    def __init__(self, taille=30, densite=0.5, temps=100):
        """
        Args:
            taille (int): taille du cube (n×n×n)
            densite (float): densité d'arbres [0, 1]
            temps (int): nombre maximum d'itérations
        """
        self._n = taille
        self._densite = densite
        # Grille 3D : (z, y, x)
        self._foret = zeros((self._n, self._n, self._n))
        self._iteration = 0
        
        # Génère la forêt 3D
        n_arbres = int(densite * taille ** 3)
        for _ in range(n_arbres):
            i = randint(0, self._n - 1)
            j = randint(0, self._n - 1)
            k = randint(0, self._n - 1)
            self._foret[i, j, k] = 1
        
        # Départ en (0, 0, 0)
        if self._foret[0, 0, 0] == 1:
            self._foret[0, 0, 0] = 2
        
        # Simulation
        print(f"Simulation 3D : cube {taille}×{taille}×{taille}, densité {densite:.2f}")
        max_iter = temps
        while not self.est_fini() and self._iteration < max_iter:
            self.miseAJour()
        
        print(f"Terminé en {self._iteration} itérations")
        print(f"Cases brûlées : {self.compte_brules()}/{self._n**3}")
        print(f"Percolation : {'OUI' if self.a_percole() else 'NON'}")
        
        # Visualisation simple : afficher les couches
        self.visualiser_couches()

    def miseAJour(self):
        """Propagation aux 6 voisins (haut, bas, gauche, droite, avant, arrière)"""
        matrice = zeros((self._n, self._n, self._n))
        
        for i in range(self._n):
            for j in range(self._n):
                for k in range(self._n):
                    if self._foret[i, j, k] == 2:
                        matrice[i, j, k] = 3
                        
                        # 6 voisins en 3D
                        voisins = [
                            (i-1, j, k), (i+1, j, k),  # z
                            (i, j-1, k), (i, j+1, k),  # y
                            (i, j, k-1), (i, j, k+1)   # x
                        ]
                        
                        for (ni, nj, nk) in voisins:
                            if 0 <= ni < self._n and 0 <= nj < self._n and 0 <= nk < self._n:
                                if self._foret[ni, nj, nk] == 1:
                                    matrice[ni, nj, nk] = 2
                    
                    elif matrice[i, j, k] == 0:
                        matrice[i, j, k] = self._foret[i, j, k]
        
        self._foret = matrice
        self._iteration += 1

    def est_fini(self):
        return not (self._foret == 2).any()

    def a_percole(self):
        """Vérifie si le coin opposé (n-1, n-1, n-1) a brûlé"""
        return self._foret[self._n - 1, self._n - 1, self._n - 1] == 3

    def compte_brules(self):
        return (self._foret == 3).sum()

    def visualiser_couches(self):
        """Affiche les couches du cube"""
        # Sélectionner quelques couches à afficher
        n_couches = min(5, self._n)
        indices_couches = np.linspace(0, self._n - 1, n_couches, dtype=int)
        
        fig, axes = plt.subplots(1, n_couches, figsize=(15, 3))
        if n_couches == 1:
            axes = [axes]
        
        cmap = colors.ListedColormap(['white', 'green', 'red', 'black'])
        bounds = [0, 1, 2, 3, 4]
        norm = colors.BoundaryNorm(bounds, cmap.N)
        
        for idx, z in enumerate(indices_couches):
            axes[idx].imshow(self._foret[z, :, :], cmap=cmap, norm=norm)
            axes[idx].set_title(f'Couche z={z}')
            axes[idx].axis('off')
        
        plt.suptitle(f'Percolation 3D - Cube {self._n}×{self._n}×{self._n}', fontweight='bold')
        plt.tight_layout()
        plt.show()

    def executer_analyse(self):
        """Retourne les résultats de la simulation"""
        return {
            'percole': self.a_percole(),
            'brules': self.compte_brules(),
            'iterations': self._iteration,
            'densite': self._densite,
            'taille': self._n,
            'dimension': 3
        }


def comparer_site_vs_liens(taille=100, n_simulations=50):
    """
    Compare la percolation de site et la percolation de liens.
    """
    print("\n" + "="*60)
    print("COMPARAISON PERCOLATION DE SITE vs PERCOLATION DE LIENS")
    print("="*60 + "\n")
    
    from percolation import simulation_unique
    
    parametres = np.arange(0.40, 0.70, 0.05)
    
    resultats_site = []
    resultats_liens = []
    
    print("Analyse de la percolation de SITE...")
    for d in parametres:
        print(f"  Densité {d:.2f}...")
        percole_count = 0
        for _ in range(n_simulations):
            res = simulation_unique(taille, d)
            if res['percole']:
                percole_count += 1
        proba = percole_count / n_simulations
        resultats_site.append(proba)
        print(f"    θ(d) = {proba:.3f}")
    
    print("\nAnalyse de la percolation de LIENS...")
    for p in parametres:
        print(f"  Probabilité de lien {p:.2f}...")
        percole_count = 0
        for _ in range(n_simulations):
            sim = PercolationLiens(taille, p, visualiser=False)
            res = sim.executer_sans_visualisation()
            if res['percole']:
                percole_count += 1
        proba = percole_count / n_simulations
        resultats_liens.append(proba)
        print(f"    θ(p) = {proba:.3f}")
    
    # Visualisation
    plt.figure(figsize=(10, 6))
    plt.plot(parametres, resultats_site, 'o-', linewidth=2, markersize=8, label='Site percolation')
    plt.plot(parametres, resultats_liens, 's-', linewidth=2, markersize=8, label='Bond percolation')
    plt.axhline(0.5, color='r', linestyle='--', alpha=0.5)
    plt.xlabel('Paramètre (densité ou probabilité de lien)')
    plt.ylabel('Probabilité de percolation θ')
    plt.title('Comparaison site vs liens')
    plt.legend()
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.show()
    
    # Estimation des seuils
    idx_site = np.argmin(np.abs(np.array(resultats_site) - 0.5))
    idx_liens = np.argmin(np.abs(np.array(resultats_liens) - 0.5))
    
    print("\n" + "="*60)
    print(f"Seuil critique (site) : p_c ≈ {parametres[idx_site]:.3f}")
    print(f"Seuil critique (liens) : p_c ≈ {parametres[idx_liens]:.3f}")
    print("\nValeurs théoriques en 2D:")
    print("  Site : p_c ≈ 0.593")
    print("  Liens : p_c = 0.500 (exact, démontré)")
    print("="*60 + "\n")


if __name__ == "__main__":
    print("Test des extensions avancées\n")
    
    # Test percolation de liens
    print("1. Percolation de liens (p=0.5)...")
    sim1 = PercolationLiens(taille=100, p_liens=0.5, temps=300, visualiser=True)
    
    # Test 3D (attention : peut être long)
    print("\n2. Percolation 3D...")
    sim2 = FeuForet3D(taille=30, densite=0.5, temps=100)
