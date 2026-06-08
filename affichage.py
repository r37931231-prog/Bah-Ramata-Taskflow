# affichage.py
import os

# ==================== COULEURS ANSI ====================
# Ces codes sont interprétés par le terminal pour afficher des couleurs

# Couleurs de texte
ROUGE = "\033[91m"
VERT = "\033[92m"
JAUNE = "\033[93m"
BLEU = "\033[94m"
MAGENTA = "\033[95m"
CYAN = "\033[96m"
BLANC = "\033[97m"
RESET = "\033[0m"      # Réinitialise toutes les couleurs

# Styles
GRAS = "\033[1m"
SOULIGNE = "\033[4m"

# ==================== FONCTIONS D'AFFICHAGE ====================

def afficher_succes(message):
    """Affiche un message de succès en VERT"""
    print(f"{VERT}{GRAS}[✓]{RESET} {message}")

def afficher_erreur(message):
    """Affiche un message d'erreur en ROUGE"""
    print(f"{ROUGE}{GRAS}[✗]{RESET} {message}")

def afficher_info(message):
    """Affiche un message d'information en CYAN"""
    print(f"{CYAN}[ℹ]{RESET} {message}")

def afficher_alerte(message):
    """Affiche un message d'alerte en JAUNE"""
    print(f"{JAUNE}{GRAS}[!]{RESET} {message}")

def afficher_titre(message):
    """Affiche un titre encadré en BLEU"""
    print("\n" + "=" * 50)
    print(f"{BLEU}{GRAS}{message.center(50)}{RESET}")
    print("=" * 50)

def afficher_separateur():
    """Affiche une ligne de séparation"""
    print(f"{BLEU}{'-' * 50}{RESET}")

def vider_ecran():
    """Efface l'écran du terminal"""
    # cls pour Windows, clear pour Mac/Linux
    os.system("cls" if os.name == "nt" else "clear")

# ==================== MENUS ====================

def afficher_menu_accueil():
    """
    Menu d'accueil (avant connexion)
    """
    print("\n" + "=" * 50)
    print(f"{BLEU}{GRAS}         TASKFLOW - Gestionnaire de Tâches{RESET}")
    print("=" * 50)
    print()
    print(f"  {GRAS}1.{RESET} {VERT}Se connecter{RESET}")
    print(f"  {GRAS}2.{RESET} {CYAN}S'inscrire{RESET}")
    print()
    print(f"  {GRAS}0.{RESET} {ROUGE}Quitter{RESET}")
    print("=" * 50)

def afficher_menu_principal(nom_utilisateur):
    """
    Menu principal (après connexion)
    """
    print("\n" + "=" * 50)
    print(f"{BLEU}{GRAS}  TASKFLOW — Bienvenue, {nom_utilisateur}{RESET}")
    print("=" * 50)
    print()
    print(f"  {GRAS}1.{RESET} Voir toutes mes tâches")
    print(f"  {GRAS}2.{RESET} Ajouter une nouvelle tâche")
    print(f"  {GRAS}3.{RESET} Modifier une tâche")
    print(f"  {GRAS}4.{RESET} Changer le statut d'une tâche")
    print(f"  {GRAS}5.{RESET} Supprimer une tâche")
    print()
    print(f"  {GRAS}6.{RESET} Gérer mes catégories")
    print(f"  {GRAS}7.{RESET} Gérer mes étiquettes")
    print(f"  {GRAS}8.{RESET} Voir l'historique d'une tâche")
    print(f"  {GRAS}9.{RESET} Rechercher des tâches")
    print()
    print(f"  {GRAS}0.{RESET} {ROUGE}Se déconnecter{RESET}")
    print("=" * 50)

def afficher_demo_couleurs():
    """
    Fonction de démonstration pour tester l'affichage des couleurs
    """
    print("\n" + "=" * 50)
    print("TEST D'AFFICHAGE DES COULEURS".center(50))
    print("=" * 50)
    print()
    print(f"{ROUGE}Ce texte est ROUGE{RESET}")
    print(f"{VERT}Ce texte est VERT{RESET}")
    print(f"{JAUNE}Ce texte est JAUNE{RESET}")
    print(f"{BLEU}Ce texte est BLEU{RESET}")
    print(f"{MAGENTA}Ce texte est MAGENTA{RESET}")
    print(f"{CYAN}Ce texte est CYAN{RESET}")
    print(f"{BLANC}Ce texte est BLANC{RESET}")
    print()
    print(f"{GRAS}Ce texte est en GRAS{RESET}")
    print(f"{SOULIGNE}Ce texte est SOULIGNÉ{RESET}")
    print()
    print(f"{VERT}{GRAS}[✓] Message de succès{RESET}")
    print(f"{ROUGE}{GRAS}[✗] Message d'erreur{RESET}")
    print(f"{CYAN}[ℹ] Message d'information{RESET}")
    print(f"{JAUNE}{GRAS}[!] Message d'alerte{RESET}")
    print()
    print("=" * 50)

# ==================== FONCTION DE SAISIE ====================

def demander_choix(mini, maxi):
    """
    Demande à l'utilisateur de saisir un nombre entre mini et maxi.
    Retourne le choix valide.
    """
    while True:
        try:
            choix = int(input(f"Votre choix ({mini}-{maxi}) : "))
            if mini <= choix <= maxi:
                return choix
            else:
                print(f"{ROUGE}Erreur : Choisissez entre {mini} et {maxi}{RESET}")
        except ValueError:
            print(f"{ROUGE}Erreur : Veuillez entrer un nombre{RESET}")

# ==================== TEST ====================

# Ce bloc s'exécute UNIQUEMENT si on lance CE fichier directement
if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("TEST DU MODULE D'AFFICHAGE".center(50))
    print("=" * 50)
    
    # Test des couleurs
    afficher_demo_couleurs()
    
    print("\n" + "=" * 50)
    print("TEST DES MENUS".center(50))
    print("=" * 50)
    
    # Test du menu d'accueil
    print("\n1. MENU D'ACCUEIL :")
    afficher_menu_accueil()
    
    # Test du menu principal
    print("\n2. MENU PRINCIPAL :")
    afficher_menu_principal("Jean")
    
    # Test des fonctions
    print("\n3. TEST DES FONCTIONS :")
    afficher_succes("Opération réussie !")
    afficher_erreur("Une erreur est survenue")
    afficher_info("Information importante")
    afficher_alerte("Attention, action requise")
    afficher_titre("TITRE IMPORTANT")
    afficher_separateur()
    
    print("\n" + "=" * 50)
    print("TEST RÉUSSI ! Toutes les couleurs fonctionnent.")
    print("=" * 50)