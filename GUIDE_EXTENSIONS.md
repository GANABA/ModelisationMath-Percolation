# Guide des Extensions

## Nouveaux fichiers disponibles

3 nouveaux modules :

1. **extensions.py** - Extensions simples :
   - Propagation stochastique (p_prop < 1)
   - Connectivité 8 (diagonales)
   - Plusieurs points de départ
   - Propagation avec vent
   - Barrières coupe-feu

2. **extensions_avancees.py** - Extensions avancées :
   - Percolation de liens (bond percolation)
   - Percolation 3D
   - Fonction de comparaison site vs liens

3. **test_extensions.py** - Menu interactif pour tester toutes les extensions

## Utilisation

### Démarrage rapide

```bash
python test_extensions.py
```

Ce script affiche un menu avec toutes les extensions. Vous pouvez :
- Tester chaque extension individuellement
- Voir des animations
- Lancer des comparaisons

### Utilisation programmée

```python
from extensions import FeuForetStochastique, FeuForet8Connexe
from extensions_avancees import PercolationLiens

# Exemple 1 : Feu stochastique
sim1 = FeuForetStochastique(taille=100, densite=0.6, p_prop=0.7, visualiser=True)

# Exemple 2 : 8-connexité
sim2 = FeuForet8Connexe(taille=100, densite=0.45, visualiser=True)

# Exemple 3 : Percolation de liens
sim3 = PercolationLiens(taille=100, p_liens=0.5, visualiser=True)
```

## Valeurs théoriques à connaître

| Modèle | Dimension | Seuil critique | Statut |
|--------|-----------|----------------|--------|
| Site (carré) | 2D | p_c ≈ 0.593 | Démontré (Kesten, 1980) |
| Liens (carré) | 2D | p_c = 0.500 | Exact |
| Site (8-connexe) | 2D | p_c ≈ 0.407 | Numérique |
| Site (cube) | 3D | p_c ≈ 0.311 | Numérique |
| Liens (cube) | 3D | p_c ≈ 0.249 | Numérique |
| Site (hexagonal) | 2D | p_c = 0.500 | Exact |
| Liens (hexagonal) | 2D | p_c ≈ 0.653 | Numérique |


## Références pour les extensions

### Percolation de liens
- Sykes, M. F., & Essam, J. W. (1964). "Exact Critical Percolation Probabilities for Site and Bond Problems in Two Dimensions"

### 8-connexité
- Suding, P. N., & Ziff, R. M. (1999). "Site percolation thresholds for Archimedean lattices"

### 3D
- Lorenz, C. D., & Ziff, R. M. (1998). "Precise determination of the bond percolation thresholds on finite lattices"

### Stochastique / Vent
- Applications pratiques : modèles de feux de forêt avec météo
