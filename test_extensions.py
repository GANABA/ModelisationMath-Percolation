"""
Menu interactif pour tester les extensions du modèle de percolation
"""

from extensions import (
    FeuForetStochastique,
    FeuForet8Connexe,
    FeuForetMultiPoints,
    FeuForetVent,
    FeuForetBarrieres
)

from extensions_avancees import (
    PercolationLiens,
    FeuForet3D,
    comparer_site_vs_liens
)


def demo_stochastique():
    """Démo du feu stochastique"""
    print("\n" + "="*60)
    print("PROPAGATION STOCHASTIQUE")
    print("="*60)
    print("\nLe feu ne se propage pas toujours aux voisins.")
    print("Paramètre p_prop : probabilité de propagation.\n")
    
    p = float(input("Probabilité de propagation (0.5-1.0, défaut 0.7) : ") or "0.7")
    d = float(input("Densité d'arbres (0.5-0.8, défaut 0.6) : ") or "0.6")
    
    print(f"\nLancement avec p_prop={p:.2f}, densité={d:.2f}")
    print("Fermez la fenêtre pour continuer...\n")
    
    sim = FeuForetStochastique(taille=100, densite=d, p_prop=p, temps=300, visualiser=True)


def demo_8connexe():
    """Démo de la connectivité 8"""
    print("\n" + "="*60)
    print("CONNECTIVITÉ 8 (AVEC DIAGONALES)")
    print("="*60)
    print("\nLe feu se propage aussi en diagonale (8 voisins au lieu de 4).")
    print("Le seuil critique devrait être plus bas.\n")
    
    d = float(input("Densité d'arbres (0.3-0.6, défaut 0.4) : ") or "0.4")
    
    print(f"\nLancement avec densité={d:.2f}")
    print("Fermez la fenêtre pour continuer...\n")
    
    sim = FeuForet8Connexe(taille=100, densite=d, temps=300, visualiser=True)


def demo_multipoints():
    """Démo avec plusieurs points de départ"""
    print("\n" + "="*60)
    print("PLUSIEURS POINTS DE DÉPART")
    print("="*60)
    print("\nLe feu démarre simultanément en plusieurs endroits aléatoires.\n")
    
    n = int(input("Nombre de points de départ (2-10, défaut 3) : ") or "3")
    d = float(input("Densité d'arbres (0.4-0.7, défaut 0.5) : ") or "0.5")
    
    print(f"\nLancement avec {n} départs, densité={d:.2f}")
    print("Fermez la fenêtre pour continuer...\n")
    
    sim = FeuForetMultiPoints(taille=100, densite=d, n_departs=n, temps=300, visualiser=True)


def demo_vent():
    """Démo avec vent"""
    print("\n" + "="*60)
    print("PROPAGATION AVEC VENT")
    print("="*60)
    print("\nLe vent favorise la propagation vers la droite.\n")
    
    f = float(input("Force du vent (0.0-0.5, défaut 0.3) : ") or "0.3")
    d = float(input("Densité d'arbres (0.5-0.7, défaut 0.6) : ") or "0.6")
    
    print(f"\nLancement avec vent={f:.2f}, densité={d:.2f}")
    print("Fermez la fenêtre pour continuer...\n")
    
    sim = FeuForetVent(taille=100, densite=d, force_vent=f, temps=300, visualiser=True)


def demo_barrieres():
    """Démo avec barrières"""
    print("\n" + "="*60)
    print("PROPAGATION AVEC BARRIÈRES")
    print("="*60)
    print("\nDes barrières (zones grises) bloquent le feu.\n")
    
    n = int(input("Nombre de barrières (1-5, défaut 3) : ") or "3")
    d = float(input("Densité d'arbres (0.5-0.7, défaut 0.6) : ") or "0.6")
    
    print(f"\nLancement avec {n} barrières, densité={d:.2f}")
    print("Fermez la fenêtre pour continuer...\n")
    
    sim = FeuForetBarrieres(taille=100, densite=d, n_barrieres=n, temps=300, visualiser=True)


def demo_percolation_liens():
    """Démo de la percolation de liens"""
    print("\n" + "="*60)
    print("PERCOLATION DE LIENS")
    print("="*60)
    print("\nDans ce modèle, tous les sites ont des arbres,")
    print("mais les liens entre arbres sont aléatoires.")
    print("Seuil critique théorique : p_c = 0.5 (exact)\n")
    
    p = float(input("Probabilité de lien (0.3-0.7, défaut 0.5) : ") or "0.5")
    
    print(f"\nLancement avec p_liens={p:.2f}")
    print("Fermez la fenêtre pour continuer...\n")
    
    sim = PercolationLiens(taille=100, p_liens=p, temps=300, visualiser=True)


def demo_3d():
    """Démo de la percolation 3D"""
    print("\n" + "="*60)
    print("PERCOLATION 3D")
    print("="*60)
    print("\nExtension en 3 dimensions (cube).")
    
    taille = int(input("Taille du cube (20-40, défaut 30) : ") or "30")
    d = float(input("Densité d'arbres (0.2-0.5, défaut 0.3) : ") or "0.3")
    
    print(f"\nLancement 3D : cube {taille}×{taille}×{taille}, densité={d:.2f}")
    print("Calcul en cours...\n")
    
    sim = FeuForet3D(taille=taille, densite=d, temps=200)


def comparaison_site_liens():
    """Compare percolation de site et de liens"""
    print("\n" + "="*60)
    print("COMPARAISON SITE vs LIENS")
    print("="*60)
    print("\nCette analyse compare les deux types de percolation.")
    print("Cela peut prendre 5-10 minutes !\n")
    
    reponse = input("Continuer ? (o/n, défaut n) : ") or "n"
    
    if reponse.lower() == 'o':
        comparer_site_vs_liens(taille=100, n_simulations=50)
    else:
        print("Annulé.")


def menu_principal():
    """Menu interactif pour les extensions"""
    while True:
        print("\n" + "="*70)
        print(" "*15 + "EXTENSIONS DU MODÈLE DE PERCOLATION")
        print("="*70)
        print("\nEXTENSIONS SIMPLES (modifications de règles):")
        print("  1. Propagation stochastique (probabilité < 1)")
        print("  2. Connectivité 8 (avec diagonales)")
        print("  3. Plusieurs points de départ")
        print("  4. Propagation avec vent")
        print("  5. Barrières coupe-feu")
        
        print("\nEXTENSIONS AVANCÉES (changements de modèle):")
        print("  6. Percolation de liens (bond percolation)")
        print("  7. Percolation 3D (cube)")
        print("  8. Comparaison site vs liens (analyse)")
        
        print("\n  9. Quitter")
        print()
        
        choix = input("Votre choix (1-9) : ").strip()
        
        if choix == '1':
            demo_stochastique()
        elif choix == '2':
            demo_8connexe()
        elif choix == '3':
            demo_multipoints()
        elif choix == '4':
            demo_vent()
        elif choix == '5':
            demo_barrieres()
        elif choix == '6':
            demo_percolation_liens()
        elif choix == '7':
            demo_3d()
        elif choix == '8':
            comparaison_site_liens()
        elif choix == '9':
            print("\nAu revoir !")
            break
        else:
            print("\nChoix invalide, réessayez.")


def afficher_info_extensions():
    """Affiche des informations sur les extensions"""
    print("\n" + "="*70)
    print(" "*20 + "GUIDE DES EXTENSIONS")
    print("="*70 + "\n")
    
    print("DESCRIPTION DES EXTENSIONS\n")
    
    print("1PROPAGATION STOCHASTIQUE")
    print("   Le feu ne se propage pas toujours aux voisins (probabilité p_prop)")
    print("   → Simule des conditions variables (humidité, vent, etc.)")
    print("   → Seuil critique augmente quand p_prop diminue\n")
    
    print("CONNECTIVITÉ 8")
    print("   Le feu se propage aussi en diagonale (8 voisins au lieu de 4)")
    print("   → Seuil critique plus bas (~0.41 au lieu de ~0.59)")
    print("   → Percolation plus facile\n")
    
    print("PLUSIEURS POINTS DE DÉPART")
    print("   Le feu démarre simultanément en plusieurs endroits")
    print("   → Simule plusieurs incendies ou foudre multiple")
    print("   → Plus de zones brûlées en moyenne\n")
    
    print("PROPAGATION AVEC VENT")
    print("   Le vent favorise une direction (ici : vers la droite)")
    print("   → Propagation asymétrique, plus rapide avec le vent")
    print("   → Applications : prévision d'incendies réels\n")
    
    print("BARRIÈRES COUPE-FEU")
    print("   Des zones imperméables bloquent le feu")
    print("   → Simule des routes, rivières, zones déforestées")
    print("   → Stratégies de protection\n")
    
    print("PERCOLATION DE LIENS (Bond percolation)")
    print("   Tous les sites ont des arbres, mais les liens sont aléatoires")
    print("   → Seuil critique théorique exact : p_c = 0.5 en 2D")
    print("   → Modèle différent, plus facile à analyser mathématiquement\n")
    
    print("PERCOLATION 3D")
    print("   Extension à un cube (6 voisins au lieu de 4)")
    print("   → Seuil critique théorique : p_c ≈ 0.311 en 3D")
    print("   → Plus réaliste pour certaines applications\n")
    
    print("COMPARAISON SITE vs LIENS")
    print("   Analyse comparative des deux modèles")
    print("   → Différences de seuils critiques")
    print("   → Équivalences et différences mathématiques\n")
    
    print("="*70)
    print("\nCONSEILS POUR LE RAPPORT:")
    print("  • Choisir 1-2 extensions à approfondir")
    print("  • Comparer avec le modèle de base")
    print("  • Expliquer l'intérêt pratique de l'extension")
    print("  • Inclure des visualisations comparatives")
    print("="*70 + "\n")
    
    input("Appuyez sur Entrée pour continuer...")


if __name__ == "__main__":
    afficher_info_extensions()
    menu_principal()
