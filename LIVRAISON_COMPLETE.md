# PROJET COMPLET - Percolation avec Extensions

## Contenu de la livraison COMPLÈTE

### Fichiers principaux (modèle de base)
1. **percolation.py** - Module de simulation de base
2. **analyse.py** - Analyses et visualisations
3. **main.py** - Menu interactif principal
4. **test_rapide.py** - Test de vérification rapide

### Fichiers d'extensions
5. **extensions.py** - 5 extensions simples :
   - Propagation stochastique (p_prop)
   - Connectivité 8 (diagonales)
   - Plusieurs points de départ
   - Propagation avec vent
   - Barrières coupe-feu

6. **extensions_avancees.py** - Extensions avancées :
   - Percolation de liens (bond percolation)
   - Percolation 3D (cube n×n×n)
   - Fonction de comparaison site vs liens

7. **test_extensions.py** - Menu pour tester toutes les extensions

### Documentation
8. **README.md** - Documentation complète du projet de base
9. **GUIDE_DEMARRAGE.md** - Guide de démarrage rapide
10. **RECAPITULATIF.md** - Vue d'ensemble du projet
11. **GUIDE_EXTENSIONS.md** - Guide complet des extensions 

### Autres
12. **exploration.ipynb** - Notebook Jupyter interactif
13. **requirements.txt** - Dépendances Python

## Démarrage ultra-rapide

### Option 1 : Projet de base
```bash
pip install -r requirements.txt
python main.py
```

### Option 2 : Tester les extensions
```bash
python test_extensions.py
```

### Option 3 : Test rapide
```bash
python test_rapide.py
```

## Ce qui est fait

### Analyses de base
1. Simulation unique avec animation
2. Balayage de densités
3. Estimation du seuil critique (~0.59)
4. Courbes θ(d), taille d'amas, temps de propagation
5. Influence de la taille de grille
6. Sauvegarde des résultats (JSON + PNG)

### Extensions simples
7. Feu stochastique (probabilité de propagation < 1)
8. Propagation en diagonale (8 voisins)
9. Plusieurs foyers d'incendie simultanés
10. Effet du vent (propagation asymétrique)
11. Barrières coupe-feu (zones protégées)

### Extensions avancées
12. Percolation de liens (modèle différent, p_c = 0.5)
13. Extension 3D (cube, p_c ≈ 0.31)
14. Comparaison automatique site vs liens
