"""
Script principal pour lancer les expériences de percolation

Ce script permet de:
1. Tester rapidement avec visualisation
2. Lancer une analyse complète avec balayage de densités
3. Analyser l'influence de la taille de grille
"""

import numpy as np
from percolation import FeuForet, balayage_densites, simulations_multiples
from analyse import (plot_courbe_percolation, plot_taille_amas, 
                     plot_temps_propagation, plot_analyse_complete,
                     sauvegarder_resultats, afficher_statistiques)


def test_visualisation():
    """
    Test rapide avec visualisation d'une simulation unique.
    """
    print("\n" + "="*60)
    print("TEST AVEC VISUALISATION")
    print("="*60 + "\n")
    
    taille = 100
    densite = 0.6
    
    print(f"Lancement d'une simulation:")
    print(f"  - Taille: {taille}×{taille}")
    print(f"  - Densité: {densite}")
    print("\nFermez la fenêtre pour continuer...\n")
    
    sim = FeuForet(taille=taille, densite=densite, temps=300, visualiser=True)


def analyse_standard():
    """
    Analyse standard: balayage de densités avec paramètres par défaut.
    """
    print("\n" + "="*60)
    print("ANALYSE STANDARD")
    print("="*60 + "\n")
    
    # Paramètres
    taille = 100
    densites = np.arange(0.45, 0.75, 0.03)  # De 0.45 à 0.75 par pas de 0.03
    n_simulations = 100
    
    print(f"Paramètres:")
    print(f"  - Taille: {taille}×{taille}")
    print(f"  - Densités: de {densites[0]:.2f} à {densites[-1]:.2f} ({len(densites)} valeurs)")
    print(f"  - Simulations par densité: {n_simulations}")
    print(f"  - Total de simulations: {len(densites) * n_simulations}")
    print()
    
    input("Appuyez sur Entrée pour lancer l'analyse (cela peut prendre quelques minutes)...")
    
    # Lancement du balayage
    resultats = balayage_densites(taille, densites, n_simulations)
    
    # Sauvegarde des résultats
    sauvegarder_resultats(resultats)
    
    # Affichage des statistiques
    afficher_statistiques(resultats)
    
    # Visualisations
    print("\nGénération des graphiques...")
    d_critique = plot_analyse_complete(resultats, sauvegarder=True)
    
    print(f"\n✓ Analyse terminée!")
    print(f"✓ Seuil critique estimé: d_c ≈ {d_critique:.3f}")
    
    return resultats


def analyse_rapide():
    """
    Analyse rapide avec moins de simulations (pour tests).
    """
    print("\n" + "="*60)
    print("ANALYSE RAPIDE (TEST)")
    print("="*60 + "\n")
    
    # Paramètres réduits
    taille = 50
    densites = np.arange(0.50, 0.70, 0.05)  # Moins de densités
    n_simulations = 30  # Moins de simulations
    
    print(f"Paramètres (réduits pour test rapide):")
    print(f"  - Taille: {taille}×{taille}")
    print(f"  - Densités: de {densites[0]:.2f} à {densites[-1]:.2f} ({len(densites)} valeurs)")
    print(f"  - Simulations par densité: {n_simulations}")
    print(f"  - Total de simulations: {len(densites) * n_simulations}")
    print()
    
    # Lancement du balayage
    resultats = balayage_densites(taille, densites, n_simulations)
    
    # Affichage des statistiques
    afficher_statistiques(resultats)
    
    # Visualisations
    print("\nGénération des graphiques...")
    plot_analyse_complete(resultats)
    
    return resultats


def analyse_influence_taille():
    """
    Analyse de l'influence de la taille de grille sur l'estimation du seuil critique.
    """
    print("\n" + "="*60)
    print("ANALYSE DE L'INFLUENCE DE LA TAILLE DE GRILLE")
    print("="*60 + "\n")
    
    # Paramètres
    tailles = [50, 100, 200]
    densites = np.arange(0.50, 0.70, 0.04)
    n_simulations = 50
    
    print(f"Paramètres:")
    print(f"  - Tailles testées: {tailles}")
    print(f"  - Densités: de {densites[0]:.2f} à {densites[-1]:.2f} ({len(densites)} valeurs)")
    print(f"  - Simulations par (taille, densité): {n_simulations}")
    print(f"  - Total de simulations: {len(tailles) * len(densites) * n_simulations}")
    print()
    
    input("Appuyez sur Entrée pour lancer l'analyse (cela peut prendre du temps)...")
    
    resultats_par_taille = {}
    
    for taille in tailles:
        print(f"\n{'='*60}")
        print(f"Analyse pour taille {taille}×{taille}")
        print('='*60 + "\n")
        
        resultats = balayage_densites(taille, densites, n_simulations)
        resultats_par_taille[taille] = resultats
    
    # Comparaison des seuils critiques
    print("\n" + "="*60)
    print("COMPARAISON DES SEUILS CRITIQUES")
    print("="*60 + "\n")
    
    import matplotlib.pyplot as plt
    
    fig, axes = plt.subplots(1, 2, figsize=(14, 5))
    
    seuils = []
    for taille in tailles:
        resultats = resultats_par_taille[taille]
        densites_t = [r['densite'] for r in resultats]
        probas = [r['proba_percolation'] for r in resultats]
        
        # Graphique des courbes
        axes[0].plot(densites_t, probas, 'o-', linewidth=2, 
                     markersize=6, label=f'{taille}×{taille}')
        
        # Estimation du seuil
        idx = np.argmin(np.abs(np.array(probas) - 0.5))
        d_c = densites_t[idx]
        seuils.append(d_c)
        print(f"Taille {taille}×{taille}: d_c ≈ {d_c:.3f}")
    
    axes[0].axhline(y=0.5, color='r', linestyle='--', alpha=0.5)
    axes[0].set_xlabel('Densité d')
    axes[0].set_ylabel('Probabilité θ(d)')
    axes[0].set_title('Courbes de percolation par taille')
    axes[0].legend()
    axes[0].grid(True, alpha=0.3)
    
    # Graphique de convergence du seuil
    axes[1].plot(tailles, seuils, 'o-', linewidth=2, markersize=10)
    axes[1].axhline(y=0.593, color='r', linestyle='--', alpha=0.5, 
                    label='Valeur théorique (≈0.593)')
    axes[1].set_xlabel('Taille de grille')
    axes[1].set_ylabel('Seuil critique estimé d_c')
    axes[1].set_title('Convergence du seuil critique')
    axes[1].legend()
    axes[1].grid(True, alpha=0.3)
    
    plt.tight_layout()
    plt.savefig('influence_taille.png', dpi=300, bbox_inches='tight')
    print(f"\nFigure sauvegardée: influence_taille.png")
    plt.show()
    
    print("="*60 + "\n")
    
    return resultats_par_taille


def menu_principal():
    """
    Menu interactif pour choisir le type d'analyse.
    """
    while True:
        print("\n" + "="*60)
        print("MODÈLE DE PERCOLATION - FEU DE FORÊT")
        print("="*60)
        print("\nChoisissez une option:")
        print("  1. Test avec visualisation (1 simulation)")
        print("  2. Analyse rapide (test, ~2-3 min)")
        print("  3. Analyse standard (complète, ~10-15 min)")
        print("  4. Analyse de l'influence de la taille (longue, ~30-45 min)")
        print("  5. Quitter")
        print()
        
        choix = input("Votre choix (1-5): ").strip()
        
        if choix == '1':
            test_visualisation()
        elif choix == '2':
            resultats = analyse_rapide()
        elif choix == '3':
            resultats = analyse_standard()
        elif choix == '4':
            resultats = analyse_influence_taille()
        elif choix == '5':
            print("\nAu revoir!")
            break
        else:
            print("\nChoix invalide, réessayez.")


if __name__ == "__main__":
    menu_principal()
