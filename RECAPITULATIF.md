# Projet de Modélisation Mathématique : Percolation par Feu de Forêt

## Objectif du projet

Ce projet implémente et analyse numériquement le **modèle de percolation par feu de forêt**, un modèle mathématique introduit par John Hammersley en 1957. L'objectif est d'estimer le **seuil critique de percolation** d_c en dimension 2.

---

## Contenu de la livraison

### Fichiers Python
1. **percolation.py**
   - Classe `FeuForet` : simulation avec ou sans visualisation
   - `simulation_unique()` : une simulation rapide
   - `simulations_multiples()` : statistiques pour une densité
   - `balayage_densites()` : balayage complet pour tracer θ(d)

2. **analyse.py** 
   - `plot_courbe_percolation()` : courbe θ(d)
   - `plot_taille_amas()` : taille de l'amas brûlé
   - `plot_temps_propagation()` : temps de propagation
   - `plot_analyse_complete()` : figure complète avec 4 graphiques
   - Fonctions de sauvegarde/chargement JSON
   - `afficher_statistiques()` : résumé textuel

3. **main.py** 
   - Menu interactif avec 4 modes d'analyse
   - Test avec visualisation
   - Analyse rapide / standard / complète
   - Étude de l'influence de la taille

4. **test_rapide.py** 
   - Script de vérification rapide (~1-2 min)
   - Teste que tout fonctionne correctement

### Documentation
5. **README.md** 
   - Documentation complète du projet
   - Explication théorique du modèle
   - Guide d'utilisation détaillé
   - Conseils pour le rapport
   - Références bibliographiques

6. **GUIDE_DEMARRAGE.md** 
   - Guide de démarrage rapide
   - Installation et premiers pas
   - Exemples d'utilisation
   - Dépannage

7. **exploration.ipynb** (notebook Jupyter)
   - Exploration interactive du modèle
   - Sections avec exemples
   - Cellules prêtes à exécuter

### Autres fichiers
8. **requirements.txt**
   - numpy>=1.20.0
   - matplotlib>=3.3.0

9. **RECAPITULATIF.md** (ce fichier)
   - Vue d'ensemble du projet

---

## Le modèle mathématique

### Principe

On considère une grille carrée n×n représentant une forêt :
- Chaque case contient un arbre avec probabilité **d** (densité)
- Le feu démarre en haut à gauche (coin 0,0)
- À chaque itération, le feu se propage aux 4 voisins adjacents
- **Question** : Quelle est la probabilité θ(d) que le feu atteigne le coin inférieur droit ?

### Transition de phase

Le modèle présente une **transition de phase** :
- **d < d_c** (sous-critique) : θ(d) ≈ 0, pas de percolation
- **d = d_c** (critique) : θ(d_c) ≈ 0.5, transition
- **d > d_c** (sur-critique) : θ(d) ≈ 1, percolation

### Valeur théorique

Pour la percolation de site en dimension 2 :
**p_c ≈ 0.593** (démontré par Harry Kesten en 1980)

---

## Comment utiliser le projet

### Option 1 : Démarrage rapide
```bash
# Installation
pip install -r requirements.txt

# Test rapide
python test_rapide.py

# Menu interactif
python main.py
```

### Option 2 : Analyse programmée
```python
import numpy as np
from percolation import balayage_densites
from analyse import plot_analyse_complete, afficher_statistiques

# Définir les paramètres
densites = np.arange(0.50, 0.70, 0.03)

# Lancer l'analyse
resultats = balayage_densites(
    taille=100,
    densites=densites,
    n_simulations=100
)

# Visualiser
afficher_statistiques(resultats)
plot_analyse_complete(resultats, sauvegarder=True)
```

### Option 3 : Notebook Jupyter
```bash
jupyter notebook exploration.ipynb
```

---

## Références

### Articles fondateurs
- Hammersley, J. M. (1957). "Percolation processes"
- Kesten, H. (1980). "The critical probability of bond percolation on the square lattice equals 1/2"

### Livres
- Grimmett, G. (1999). "Percolation" (2nd ed.)
- Stauffer, D., & Aharony, A. (1994). "Introduction to percolation theory"

### Ressources en ligne
- Wikipedia : Percolation theory
- Scholarpedia : Percolation
- OEIS : A199962 (valeurs de p_c pour différents graphes)

---
