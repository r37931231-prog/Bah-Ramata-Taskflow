# main.py
import mysql.connector
from datetime import date

# Configuration MySQL - À MODIFIER AVEC VOTRE MOT DE PASSE
CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",  # METTEZ VOTRE MOT DE PASSE ICI
    "database": "taskflow_db"
}

# Variable de session
session_utilisateur = None

# ==================== FONCTIONS D'AFFICHAGE ====================
def afficher_succes(msg):
    print(f"\033[92m✓ {msg}\033[0m")

def afficher_erreur(msg):
    print(f"\033[91m✗ {msg}\033[0m")

def afficher_info(msg):
    print(f"\033[94mℹ {msg}\033[0m")

def afficher_titre(msg):
    print("\n" + "=" * 40)
    print(msg.center(40))
    print("=" * 40)

def vider_ecran():
    import os
    os.system("cls" if os.name == "nt" else "clear")

# ==================== F01 - INSCRIPTION ====================
def inscription():
    global session_utilisateur
    afficher_titre("INSCRIPTION")
    
    nom = input("Nom d'utilisateur : ").strip()
    email = input("Email : ").strip()
    mdp = input("Mot de passe : ").strip()
    confirmation = input("Confirmation : ").strip()
    
    if mdp != confirmation:
        afficher_erreur("Les mots de passe ne correspondent pas")
        return False
    
    conn = mysql.connector.connect(**CONFIG)
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT id_user FROM UTILISATEUR WHERE nom_utilisateur = %s", (nom,))
        if cursor.fetchone():
            afficher_erreur("Ce nom d'utilisateur existe déjà")
            return False
        
        import hashlib
        mdp_hash = hashlib.sha256(mdp.encode()).hexdigest()
        
        cursor.execute("""
            INSERT INTO UTILISATEUR (nom_utilisateur, mot_de_passe, email, date_creation)
            VALUES (%s, %s, %s, NOW())
        """, (nom, mdp_hash, email))
        conn.commit()
        
        afficher_succes(f"Inscription réussie ! Bienvenue {nom} !")
        return True
    except Exception as e:
        afficher_erreur(f"Erreur : {e}")
        return False
    finally:
        cursor.close()
        conn.close()

# ==================== F02 - CONNEXION ====================
def connexion():
    global session_utilisateur
    afficher_titre("CONNEXION")
    
    nom = input("Nom d'utilisateur : ").strip()
    mdp = input("Mot de passe : ").strip()
    
    conn = mysql.connector.connect(**CONFIG)
    cursor = conn.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT id_user, nom_utilisateur, mot_de_passe FROM UTILISATEUR WHERE nom_utilisateur = %s", (nom,))
        user = cursor.fetchone()
        
        if not user:
            afficher_erreur("Nom d'utilisateur incorrect")
            return None
        
        import hashlib
        mdp_hash = hashlib.sha256(mdp.encode()).hexdigest()
        
        if mdp_hash != user["mot_de_passe"]:
            afficher_erreur("Mot de passe incorrect")
            return None
        
        session_utilisateur = {
            "id_user": user["id_user"],
            "nom_utilisateur": user["nom_utilisateur"]
        }
        afficher_succes(f"Connexion réussie ! Bonjour {nom} !")
        return session_utilisateur
    except Exception as e:
        afficher_erreur(f"Erreur : {e}")
        return None
    finally:
        cursor.close()
        conn.close()

# ==================== F03 - DECONNEXION ====================
def deconnexion():
    global session_utilisateur
    session_utilisateur = None
    afficher_info("Déconnecté")

def est_connecte():
    return session_utilisateur is not None

def get_session():
    return session_utilisateur

# ==================== F04 à F09 - GESTION DES TÂCHES ====================
from tache import (
    ajouter_tache, voir_taches, modifier_tache, 
    supprimer_tache, voir_taches_simples
)

# ==================== F15 à F17 - GESTION DES CATÉGORIES ====================
from categorie import (
    creer_categorie, lister_categories, supprimer_categorie, assigner_categorie_a_tache
)

# ==================== F18 à F19 - GESTION DES ÉTIQUETTES ====================
from etiquette import (
    creer_etiquette, lister_etiquettes, ajouter_etiquette_a_tache, retirer_etiquette_de_tache
)

# ==================== MENU CATÉGORIES ====================
def menu_categories():
    while True:
        afficher_titre("GESTION DES CATÉGORIES")
        print("\n1. Créer une catégorie")
        print("2. Lister mes catégories")
        print("3. Supprimer une catégorie")
        print("4. Assigner une catégorie à une tâche")
        print("0. Retour")
        
        choix = input("\nChoix : ")
        
        if choix == '1':
            creer_categorie()
        elif choix == '2':
            lister_categories()
        elif choix == '3':
            supprimer_categorie()
        elif choix == '4':
            assigner_categorie_a_tache()
        elif choix == '0':
            break
        else:
            afficher_erreur("Choix invalide")
        
        input("\nAppuyez sur Entrée...")

# ==================== MENU ÉTIQUETTES ====================
def menu_etiquettes():
    while True:
        afficher_titre("GESTION DES ÉTIQUETTES")
        print("\n1. Créer une étiquette")
        print("2. Lister mes étiquettes")
        print("3. Ajouter une étiquette à une tâche")
        print("4. Retirer une étiquette d'une tâche")
        print("0. Retour")
        
        choix = input("\nChoix : ")
        
        if choix == '1':
            creer_etiquette()
        elif choix == '2':
            etiquettes = lister_etiquettes()
            if etiquettes:
                print("\n--- MES ÉTIQUETTES ---")
                for e in etiquettes:
                    print(f"  {e['id_etiquette']}. {e['nom_etiquette']}")
        elif choix == '3':
            ajouter_etiquette_a_tache()
        elif choix == '4':
            retirer_etiquette_de_tache()
        elif choix == '0':
            break
        else:
            afficher_erreur("Choix invalide")
        
        input("\nAppuyez sur Entrée...")

# ==================== MENU PRINCIPAL ====================
def main():
    while True:
        vider_ecran()
        
        if not est_connecte():
            print("\n" + "=" * 40)
            print("TASKFLOW".center(40))
            print("=" * 40)
            print("\n1. Se connecter")
            print("2. S'inscrire")
            print("0. Quitter")
            print("-" * 40)
            
            choix = input("\nChoix : ")
            
            if choix == '1':
                connexion()
                input("\nAppuyez sur Entrée...")
            elif choix == '2':
                inscription()
                input("\nAppuyez sur Entrée...")
            elif choix == '0':
                print("Au revoir !")
                break
        else:
            user = get_session()
            print(f"\n--- Menu Principal - {user['nom_utilisateur']} ---")
            print("1. Voir mes tâches")
            print("2. Ajouter une tâche")
            print("3. Modifier une tâche")
            print("4. Supprimer une tâche")
            print("5. 📁 Gérer les catégories")
            print("6. 🏷️ Gérer les étiquettes")
            print("0. Se déconnecter")
            print("-" * 40)
            
            choix = input("\nChoix : ")
            
            if choix == '1':
                voir_taches()
            elif choix == '2':
                ajouter_tache()
            elif choix == '3':
                modifier_tache()
            elif choix == '4':
                supprimer_tache()
            elif choix == '5':
                menu_categories()
            elif choix == '6':
                menu_etiquettes()
            elif choix == '0':
                deconnexion()
            else:
                afficher_erreur("Choix invalide")
            
            if choix not in ['5', '6']:
                input("\nAppuyez sur Entrée...")

if __name__ == "__main__":
    main()