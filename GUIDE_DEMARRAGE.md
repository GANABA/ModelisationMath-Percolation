# Guide de Démarrage Rapide - Projet Percolation

## Installation

1. Assurez-vous d'avoir Python 3.7+ installé
2. Installez les dépendances :
   ```bash
   pip install -r requirements.txt
   ```

## Premiers pas (3 options)

### Option 1 : Menu interactif
```bash
python main.py
```
Vous aurez un menu avec 4 options :
- Test avec visualisation (voir une simulation animée)
- Analyse rapide (~2-3 min)
- Analyse standard (~10-15 min)
- Analyse complète avec influence de taille (~30-45 min)

### Option 2 : Test rapide
```bash
python test_rapide.py
```
Lance une petite analyse pour vérifier que tout fonctionne (~1-2 min)

### Option 3 : Notebook Jupyter
```bash
jupyter notebook exploration.ipynb
```
Pour une exploration interactive cellule par cellule

## Structure des fichiers

```
percolation.py          # Module principal (simulation)
analyse.py              # Module d'analyse et visualisation
main.py                 # Script avec menu interactif
test_rapide.py          # Test rapide
exploration.ipynb       # Notebook Jupyter
README.md               # Documentation complète
GUIDE_DEMARRAGE.md      # Ce fichier
requirements.txt        # Dépendances
```

## Utilisation avancée

### Exemple 1 : Simulation unique
```python
from percolation import FeuForet

sim = FeuForet(taille=100, densite=0.6, temps=300, visualiser=True)
```

### Exemple 2 : Analyse statistique
```python
import numpy as np
from percolation import balayage_densites
from analyse import plot_analyse_complete

densites = np.arange(0.50, 0.70, 0.05)
resultats = balayage_densites(
    taille=100, 
    densites=densites, 
    n_simulations=100
)

plot_analyse_complete(resultats, sauvegarder=True)
```

## Résultats attendus

Vous devriez obtenir :
- Une courbe de percolation θ(d) en forme de sigmoïde
- Un seuil critique d_c ≈ 0.59 - 0.60
- Des graphiques de la taille de l'amas et du temps de propagation

## Paramètres recommandés

### Pour des tests rapides
- Taille : 50×50
- Simulations : 20-30
- Temps : ~1-2 minutes

### Pour des résultats publiables
- Taille : 100×100 ou plus
- Simulations : 100-200
- Temps : ~10-30 minutes

## Dépannage

### Problème : "No module named 'numpy'"
**Solution :** Installez les dépendances
```bash
pip install numpy matplotlib
```

### Problème : L'animation ne s'affiche pas
**Solution :** Utilisez `visualiser=False` ou fermez les fenêtres matplotlib

### Problème : Les calculs sont trop longs
**Solution :** Réduisez la taille ou le nombre de simulations dans `main.py`

## Aide

Pour toute question :
1. Consultez le README.md complet
2. Regardez les exemples dans exploration.ipynb
3. Lancez test_rapide.py pour vérifier l'installation

---
