"""
Script de test rapide pour vérifier que tout fonctionne.
Lance une petite analyse et génère les graphiques.
"""

import numpy as np
from percolation import balayage_densites
from analyse import plot_analyse_complete, afficher_statistiques

print("="*60)
print("TEST RAPIDE DU PROJET DE PERCOLATION")
print("="*60)
print("\nCe script va:")
print("  1. Lancer 5 densités différentes")
print("  2. Faire 20 simulations par densité")
print("  3. Générer les graphiques")
print("\nTemps estimé: ~1-2 minutes\n")

input("Appuyez sur Entrée pour commencer...")

# Paramètres légers pour test rapide
taille = 50
densites = np.arange(0.50, 0.70, 0.05)  # 4 valeurs
n_simulations = 20

print(f"\nLancement du balayage...")
print(f"  Taille: {taille}×{taille}")
print(f"  Densités: {list(densites)}")
print(f"  Simulations: {n_simulations} par densité\n")

# Exécution
resultats = balayage_densites(taille, densites, n_simulations)

# Affichage
print("\n" + "="*60)
afficher_statistiques(resultats)

print("\nGénération des graphiques...")
d_critique = plot_analyse_complete(resultats, sauvegarder=False)

print("\n" + "="*60)
print("✓ Test terminé avec succès!")
print(f"✓ Seuil critique estimé: d_c ≈ {d_critique:.3f}")
print(f"✓ (Valeur théorique attendue: ~0.593)")
print("\n💡 Pour une analyse complète, lancez: python main.py")
print("="*60)
