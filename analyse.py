"""
Module d'analyse et de visualisation pour le modèle de percolation
"""

import numpy as np
import matplotlib.pyplot as plt
import json
from datetime import datetime


def plot_courbe_percolation(resultats, sauvegarder=False, nom_fichier=None):
    """
    Trace la courbe de probabilité de percolation en fonction de la densité.
    
    Args:
        resultats (list): liste des résultats issus de balayage_densites()
        sauvegarder (bool): sauvegarder la figure
        nom_fichier (str): nom du fichier de sauvegarde
    """
    densites = [r['densite'] for r in resultats]
    probas = [r['proba_percolation'] for r in resultats]
    ecarts = [r['ecart_type_percolation'] for r in resultats]
    
    plt.figure(figsize=(10, 6))
    plt.errorbar(densites, probas, yerr=ecarts, fmt='o-', capsize=5, 
                 linewidth=2, markersize=8, label='Probabilité de percolation θ(d)')
    
    plt.axhline(y=0.5, color='r', linestyle='--', alpha=0.5, label='θ(d) = 0.5')
    plt.xlabel('Densité d', fontsize=12)
    plt.ylabel('Probabilité de percolation θ(d)', fontsize=12)
    plt.title('Courbe de percolation - Feu de forêt', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.legend(fontsize=11)
    plt.ylim(-0.05, 1.05)
    
    # Estimation du seuil critique
    idx_proche_05 = np.argmin(np.abs(np.array(probas) - 0.5))
    d_critique = densites[idx_proche_05]
    plt.axvline(x=d_critique, color='g', linestyle=':', alpha=0.5, 
                label=f'Seuil critique estimé: d_c ≈ {d_critique:.3f}')
    plt.legend(fontsize=11)
    
    if sauvegarder:
        if nom_fichier is None:
            nom_fichier = f'courbe_percolation_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png'
        plt.savefig(nom_fichier, dpi=300, bbox_inches='tight')
        print(f"Figure sauvegardée: {nom_fichier}")
    
    plt.tight_layout()
    plt.show()
    
    return d_critique


def plot_taille_amas(resultats, sauvegarder=False, nom_fichier=None):
    """
    Trace la taille moyenne de l'amas brûlé en fonction de la densité.
    
    Args:
        resultats (list): liste des résultats issus de balayage_densites()
        sauvegarder (bool): sauvegarder la figure
        nom_fichier (str): nom du fichier de sauvegarde
    """
    densites = [r['densite'] for r in resultats]
    brules_moyens = [r['brules_moyen'] for r in resultats]
    brules_stds = [r['brules_std'] for r in resultats]
    
    # Normaliser par la taille de la grille
    taille = resultats[0]['resultats_individuels'][0]['taille']
    brules_normalises = np.array(brules_moyens) / (taille ** 2)
    stds_normalises = np.array(brules_stds) / (taille ** 2)
    
    plt.figure(figsize=(10, 6))
    plt.errorbar(densites, brules_normalises, yerr=stds_normalises, 
                 fmt='s-', capsize=5, linewidth=2, markersize=8, 
                 color='darkred', label='Proportion de cases brûlées')
    
    plt.xlabel('Densité d', fontsize=12)
    plt.ylabel('Proportion de la grille brûlée', fontsize=12)
    plt.title('Taille de l\'amas brûlé en fonction de la densité', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.legend(fontsize=11)
    plt.ylim(0, None)
    
    if sauvegarder:
        if nom_fichier is None:
            nom_fichier = f'taille_amas_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png'
        plt.savefig(nom_fichier, dpi=300, bbox_inches='tight')
        print(f"Figure sauvegardée: {nom_fichier}")
    
    plt.tight_layout()
    plt.show()


def plot_temps_propagation(resultats, sauvegarder=False, nom_fichier=None):
    """
    Trace le temps moyen de propagation en fonction de la densité.
    
    Args:
        resultats (list): liste des résultats issus de balayage_densites()
        sauvegarder (bool): sauvegarder la figure
        nom_fichier (str): nom du fichier de sauvegarde
    """
    densites = [r['densite'] for r in resultats]
    iterations_moyennes = [r['iterations_moyen'] for r in resultats]
    iterations_stds = [r['iterations_std'] for r in resultats]
    
    plt.figure(figsize=(10, 6))
    plt.errorbar(densites, iterations_moyennes, yerr=iterations_stds, 
                 fmt='d-', capsize=5, linewidth=2, markersize=8, 
                 color='darkorange', label='Nombre d\'itérations moyen')
    
    plt.xlabel('Densité d', fontsize=12)
    plt.ylabel('Nombre d\'itérations', fontsize=12)
    plt.title('Temps de propagation du feu', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.legend(fontsize=11)
    plt.ylim(0, None)
    
    if sauvegarder:
        if nom_fichier is None:
            nom_fichier = f'temps_propagation_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png'
        plt.savefig(nom_fichier, dpi=300, bbox_inches='tight')
        print(f"Figure sauvegardée: {nom_fichier}")
    
    plt.tight_layout()
    plt.show()


def plot_analyse_complete(resultats, sauvegarder=False):
    """
    Crée une figure avec tous les graphiques d'analyse.
    
    Args:
        resultats (list): liste des résultats issus de balayage_densites()
        sauvegarder (bool): sauvegarder la figure
    """
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    densites = [r['densite'] for r in resultats]
    probas = [r['proba_percolation'] for r in resultats]
    ecarts = [r['ecart_type_percolation'] for r in resultats]
    brules_moyens = [r['brules_moyen'] for r in resultats]
    brules_stds = [r['brules_std'] for r in resultats]
    iterations_moyennes = [r['iterations_moyen'] for r in resultats]
    iterations_stds = [r['iterations_std'] for r in resultats]
    
    taille = resultats[0]['resultats_individuels'][0]['taille']
    brules_normalises = np.array(brules_moyens) / (taille ** 2)
    stds_normalises = np.array(brules_stds) / (taille ** 2)
    
    # 1. Courbe de percolation
    axes[0, 0].errorbar(densites, probas, yerr=ecarts, fmt='o-', capsize=5, 
                        linewidth=2, markersize=6)
    axes[0, 0].axhline(y=0.5, color='r', linestyle='--', alpha=0.5)
    idx_proche_05 = np.argmin(np.abs(np.array(probas) - 0.5))
    d_critique = densites[idx_proche_05]
    axes[0, 0].axvline(x=d_critique, color='g', linestyle=':', alpha=0.5)
    axes[0, 0].set_xlabel('Densité d')
    axes[0, 0].set_ylabel('Probabilité θ(d)')
    axes[0, 0].set_title('Courbe de percolation', fontweight='bold')
    axes[0, 0].grid(True, alpha=0.3)
    axes[0, 0].set_ylim(-0.05, 1.05)
    
    # 2. Taille de l'amas
    axes[0, 1].errorbar(densites, brules_normalises, yerr=stds_normalises, 
                        fmt='s-', capsize=5, linewidth=2, markersize=6, color='darkred')
    axes[0, 1].set_xlabel('Densité d')
    axes[0, 1].set_ylabel('Proportion brûlée')
    axes[0, 1].set_title('Taille de l\'amas brûlé', fontweight='bold')
    axes[0, 1].grid(True, alpha=0.3)
    
    # 3. Temps de propagation
    axes[1, 0].errorbar(densites, iterations_moyennes, yerr=iterations_stds, 
                        fmt='d-', capsize=5, linewidth=2, markersize=6, color='darkorange')
    axes[1, 0].set_xlabel('Densité d')
    axes[1, 0].set_ylabel('Nombre d\'itérations')
    axes[1, 0].set_title('Temps de propagation', fontweight='bold')
    axes[1, 0].grid(True, alpha=0.3)
    
    # 4. Distribution autour du seuil critique
    # Sélectionner les densités proches du seuil
    idx_start = max(0, idx_proche_05 - 2)
    idx_end = min(len(densites), idx_proche_05 + 3)
    densites_zoom = densites[idx_start:idx_end]
    probas_zoom = probas[idx_start:idx_end]
    
    axes[1, 1].plot(densites_zoom, probas_zoom, 'o-', linewidth=2, markersize=8)
    axes[1, 1].axhline(y=0.5, color='r', linestyle='--', alpha=0.5)
    axes[1, 1].axvline(x=d_critique, color='g', linestyle=':', alpha=0.5)
    axes[1, 1].set_xlabel('Densité d')
    axes[1, 1].set_ylabel('Probabilité θ(d)')
    axes[1, 1].set_title(f'Zoom autour du seuil (d_c ≈ {d_critique:.3f})', fontweight='bold')
    axes[1, 1].grid(True, alpha=0.3)
    axes[1, 1].set_ylim(-0.05, 1.05)
    
    plt.suptitle(f'Analyse complète - Grille {taille}×{taille} - {resultats[0]["n_simulations"]} simulations/densité',
                 fontsize=15, fontweight='bold', y=0.995)
    
    if sauvegarder:
        nom_fichier = f'analyse_complete_{datetime.now().strftime("%Y%m%d_%H%M%S")}.png'
        plt.savefig(nom_fichier, dpi=300, bbox_inches='tight')
        print(f"Figure sauvegardée: {nom_fichier}")
    
    plt.tight_layout()
    plt.show()
    
    return d_critique


def sauvegarder_resultats(resultats, nom_fichier=None):
    """
    Sauvegarde les résultats dans un fichier JSON.
    
    Args:
        resultats (list): liste des résultats
        nom_fichier (str): nom du fichier
    """
    if nom_fichier is None:
        nom_fichier = f'resultats_percolation_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json'
    
    # Convertir les arrays numpy en listes pour JSON
    resultats_json = []
    for r in resultats:
        r_copy = r.copy()
        # Supprimer les résultats individuels pour alléger le fichier
        if 'resultats_individuels' in r_copy:
            del r_copy['resultats_individuels']
        resultats_json.append(r_copy)
    
    with open(nom_fichier, 'w') as f:
        json.dump(resultats_json, f, indent=2)
    
    print(f"Résultats sauvegardés dans: {nom_fichier}")


def charger_resultats(nom_fichier):
    """
    Charge des résultats depuis un fichier JSON.
    
    Args:
        nom_fichier (str): nom du fichier
    
    Returns:
        list: résultats chargés
    """
    with open(nom_fichier, 'r') as f:
        resultats = json.load(f)
    
    print(f"Résultats chargés depuis: {nom_fichier}")
    return resultats


def afficher_statistiques(resultats):
    """
    Affiche un résumé des statistiques.
    
    Args:
        resultats (list): liste des résultats
    """
    print("\n" + "="*60)
    print("STATISTIQUES DE L'ANALYSE DE PERCOLATION")
    print("="*60)
    
    if len(resultats) > 0:
        taille = resultats[0]['resultats_individuels'][0]['taille']
        n_sims = resultats[0]['n_simulations']
        print(f"\nParamètres de simulation:")
        print(f"  - Taille de grille: {taille}×{taille}")
        print(f"  - Simulations par densité: {n_sims}")
        print(f"  - Nombre de densités testées: {len(resultats)}")
    
    print(f"\nRésultats par densité:")
    print(f"{'Densité':<10} {'θ(d)':<10} {'Écart-type':<12} {'Taille amas':<15} {'Itérations'}")
    print("-" * 60)
    
    for r in resultats:
        print(f"{r['densite']:<10.3f} {r['proba_percolation']:<10.3f} "
              f"{r['ecart_type_percolation']:<12.3f} {r['brules_moyen']:<15.1f} "
              f"{r['iterations_moyen']:<10.1f}")
    
    # Estimation du seuil critique
    probas = [r['proba_percolation'] for r in resultats]
    densites = [r['densite'] for r in resultats]
    idx_proche_05 = np.argmin(np.abs(np.array(probas) - 0.5))
    d_critique = densites[idx_proche_05]
    
    print("\n" + "-" * 60)
    print(f"SEUIL CRITIQUE ESTIMÉ: d_c ≈ {d_critique:.3f}")
    print(f"(Valeur théorique pour percolation de site 2D: p_c ≈ 0.593)")
    print("="*60 + "\n")
