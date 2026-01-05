# Projet de Modélisation Mathématique : Percolation par Feu de Forêt

## Description

Ce projet implémente et analyse le modèle de percolation par feu de forêt, un modèle mathématique introduit par John Hammersley en 1957. Le modèle permet d'étudier la propagation d'un feu dans une forêt dont la distribution des arbres est aléatoire.

### Principe du modèle

- On considère une grille carrée n×n (modélisation de Z²)
- Chaque case peut contenir un arbre avec une probabilité d (densité)
- Le feu démarre dans le coin supérieur gauche
- À chaque itération, le feu se propage aux arbres adjacents (4-connexité)
- **Question centrale** : Quelle est la probabilité que le feu atteigne le coin inférieur droit en fonction de la densité d ?

### Transition de phase

Le modèle présente une **transition de phase** au seuil critique d_c :
- **d < d_c** (sous-critique) : Pas de percolation, le feu s'éteint rapidement
- **d = d_c** (critique) : Comportement intermédiaire
- **d > d_c** (sur-critique) : Percolation, le feu se propage sur de grandes distances

Pour la percolation de site en dimension 2, la valeur théorique est **p_c ≈ 0.593**.


### Détail des modules

#### 1. `percolation.py`
Contient :
- **Classe `FeuForet`** : Simulation d'un feu de forêt avec ou sans visualisation
- **`simulation_unique()`** : Lance une simulation rapide sans visualisation
- **`simulations_multiples()`** : Lance N simulations pour une densité donnée
- **`balayage_densites()`** : Balaye plusieurs densités pour tracer θ(d)

#### 2. `analyse.py`
Contient :
- **`plot_courbe_percolation()`** : Trace θ(d) vs d
- **`plot_taille_amas()`** : Trace la taille de l'amas brûlé
- **`plot_temps_propagation()`** : Trace le temps de propagation
- **`plot_analyse_complete()`** : Génère une figure avec 4 graphiques
- **`sauvegarder_resultats()`** / **`charger_resultats()`** : Gestion des données
- **`afficher_statistiques()`** : Affiche un résumé textuel

#### 3. `main.py`
Script principal avec menu interactif proposant :
1. Test avec visualisation
2. Analyse rapide 
3. Analyse standard 
4. Analyse de l'influence de la taille 

## Utilisation

### Installation des dépendances

```bash
pip install numpy matplotlib
```

### Lancement rapide

```bash
python main.py
```

Le menu interactif vous guidera à travers les différentes options.

### Exemples d'utilisation directe

#### Exemple 1 : Simulation unique avec visualisation

```python
from percolation import FeuForet

# Simulation animée
sim = FeuForet(taille=100, densite=0.6, temps=300, visualiser=True)
```

#### Exemple 2 : Analyse statistique pour une densité

```python
from percolation import simulations_multiples
from analyse import afficher_statistiques

# 100 simulations pour d=0.6
resultats = simulations_multiples(taille=100, densite=0.6, n_simulations=100)
print(f"Probabilité de percolation: {resultats['proba_percolation']:.3f}")
```

#### Exemple 3 : Balayage de densités complet

```python
import numpy as np
from percolation import balayage_densites
from analyse import plot_analyse_complete, sauvegarder_resultats

# Définir les densités à tester
densites = np.arange(0.45, 0.75, 0.03)

# Lancer le balayage
resultats = balayage_densites(
    taille=100, 
    densites=densites, 
    n_simulations=100
)

# Sauvegarder
sauvegarder_resultats(resultats)

# Visualiser
plot_analyse_complete(resultats, sauvegarder=True)
```

## Résultats attendus

### Courbe de percolation θ(d)

La probabilité de percolation suit une courbe sigmoïde :
- θ(d) ≈ 0 pour d < d_c
- θ(d) ≈ 0.5 pour d ≈ d_c
- θ(d) ≈ 1 pour d > d_c

### Estimation du seuil critique

Avec des grilles de taille raisonnable (100×100 ou plus) et suffisamment de simulations (100+), on devrait obtenir :

**d_c ≈ 0.59 - 0.60**

Cette valeur est proche de la valeur théorique de 0.593 pour la percolation de site en dimension 2.

### Influence de la taille de grille

Plus la grille est grande, plus l'estimation de d_c est précise. Les effets de bord diminuent et la courbe θ(d) devient plus abrupte au voisinage du seuil critique.

## Références

- Hammersley, J. M. (1957). "Percolation processes"
- Kesten, H. (1980). "The critical probability of bond percolation on the square lattice equals 1/2"
- Grimmett, G. (1999). "Percolation" (2nd ed.)
- Stauffer, D., & Aharony, A. (1994). "Introduction to percolation theory"

## Notes techniques

### États de la grille
- 0 : Pas d'arbre
- 1 : Arbre intact
- 2 : Arbre en feu
- 3 : Arbre brûlé

### Temps de calcul estimés
- Simulation unique (100×100) : < 1 seconde
- 100 simulations (100×100) : ~10-30 secondes
- Balayage complet (10 densités, 100 sims chacune) : ~5-15 minutes
- Analyse influence taille (3 tailles, 5 densités, 50 sims) : ~30-45 minutes

---

**Auteur** : Sémih, Rodanim, Christ 
**Date** : Janvier 2026  
**Contexte** : Projet de modélisation mathématique
