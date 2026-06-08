# utilisateur.py
import hashlib
from connexion import obtenir_connexion, fermer_connexion
from mysql.connector import Error
from affichage import afficher_succes, afficher_erreur, afficher_info, afficher_alerte, afficher_titre

# Variable globale pour stocker l'utilisateur connecté
session_utilisateur = None


# ==================== FONCTIONS DE HASHAGE ====================

def hasher_mdp(mot_de_passe):
    """
    Hashage SHA-256 du mot de passe
    Retourne le hash hexadécimal
    """
    return hashlib.sha256(mot_de_passe.encode()).hexdigest()


def verifier_mdp(mot_de_passe_saisi, hash_stocke):
    """
    Vérifie si le mot de passe saisi correspond au hash stocké
    Retourne True ou False
    """
    return hasher_mdp(mot_de_passe_saisi) == hash_stocke


# ==================== F01 — INSCRIPTION ====================

def inscription():
    """
    F01 — Inscription d'un nouvel utilisateur
    """
    print("\n" + "=" * 40)
    print("INSCRIPTION".center(40))
    print("=" * 40)
    
    conn = None
    cursor = None
    
    try:
        # ----- 1. Saisie du nom d'utilisateur -----
        while True:
            nom_utilisateur = input("\nNom d'utilisateur : ").strip()
            
            # Vérification que le champ n'est pas vide
            if not nom_utilisateur:
                afficher_erreur("Le nom d'utilisateur ne peut pas être vide.")
                continue
            
            # Vérification de la longueur
            if len(nom_utilisateur) < 3:
                afficher_erreur("Le nom d'utilisateur doit contenir au moins 3 caractères.")
                continue
            
            # Vérification si le nom existe déjà dans la base
            conn = obtenir_connexion()
            if not conn:
                afficher_erreur("Impossible de se connecter à la base de données.")
                return False
            
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id_user FROM UTILISATEUR WHERE nom_utilisateur = %s",
                (nom_utilisateur,)
            )
            
            if cursor.fetchone():
                afficher_erreur(f"Le nom '{nom_utilisateur}' est déjà pris.")
                fermer_connexion(conn)
                conn = None
                continue
            
            fermer_connexion(conn)
            conn = None
            break
        
        # ----- 2. Saisie de l'email -----
        while True:
            email = input("Email : ").strip()
            
            # Vérification basique du format email
            if "@" not in email or "." not in email:
                afficher_erreur("Email invalide. Format attendu: exemple@domaine.com")
                continue
            
            if len(email) < 5:
                afficher_erreur("Email trop court.")
                continue
            
            # Vérification si l'email existe déjà
            conn = obtenir_connexion()
            if not conn:
                afficher_erreur("Impossible de se connecter à la base de données.")
                return False
            
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id_user FROM UTILISATEUR WHERE email = %s",
                (email,)
            )
            
            if cursor.fetchone():
                afficher_erreur("Cet email est déjà utilisé par un autre compte.")
                fermer_connexion(conn)
                conn = None
                continue
            
            fermer_connexion(conn)
            conn = None
            break
        
        # ----- 3. Saisie du mot de passe -----
        while True:
            mot_de_passe = input("Mot de passe (min 4 caractères) : ").strip()
            
            if len(mot_de_passe) < 4:
                afficher_erreur("Le mot de passe doit contenir au moins 4 caractères.")
                continue
            
            confirmation = input("Confirmez le mot de passe : ").strip()
            
            if mot_de_passe != confirmation:
                afficher_erreur("Les mots de passe ne correspondent pas.")
                continue
            
            break
        
        # ----- 4. Hashage et insertion dans la base -----
        mot_de_passe_hash = hasher_mdp(mot_de_passe)
        
        conn = obtenir_connexion()
        if not conn:
            afficher_erreur("Impossible de se connecter à la base de données.")
            return False
        
        cursor = conn.cursor()
        sql = """
            INSERT INTO UTILISATEUR (nom_utilisateur, mot_de_passe, email, date_creation)
            VALUES (%s, %s, %s, NOW())
        """
        valeurs = (nom_utilisateur, mot_de_passe_hash, email)
        
        cursor.execute(sql, valeurs)
        conn.commit()
        
        afficher_succes(f"Inscription réussie ! Bienvenue {nom_utilisateur} !")
        afficher_info("Vous pouvez maintenant vous connecter.")
        return True
        
    except Error as e:
        afficher_erreur(f"Erreur base de données : {e}")
        return False
    
    finally:
        if cursor:
            cursor.close()
        if conn:
            fermer_connexion(conn)


# ==================== F02 — CONNEXION ====================

def connexion():
    """
    F02 — Connexion d'un utilisateur existant
    Retourne les informations de l'utilisateur connecté ou None
    """
    global session_utilisateur
    
    print("\n" + "=" * 40)
    print("CONNEXION".center(40))
    print("=" * 40)
    
    conn = None
    cursor = None
    
    try:
        # ----- 1. Saisie des identifiants -----
        nom_utilisateur = input("\nNom d'utilisateur : ").strip()
        mot_de_passe = input("Mot de passe : ").strip()
        
        if not nom_utilisateur or not mot_de_passe:
            afficher_erreur("Tous les champs sont obligatoires.")
            return None
        
        # ----- 2. Recherche de l'utilisateur dans la base -----
        conn = obtenir_connexion()
        if not conn:
            afficher_erreur("Impossible de se connecter à la base de données.")
            return None
        
        cursor = conn.cursor(dictionary=True)
        sql = """
            SELECT id_user, nom_utilisateur, mot_de_passe, email, date_creation
            FROM UTILISATEUR 
            WHERE nom_utilisateur = %s
        """
        cursor.execute(sql, (nom_utilisateur,))
        utilisateur = cursor.fetchone()
        
        # ----- 3. Vérification de l'existence -----
        if not utilisateur:
            afficher_erreur(f"Nom d'utilisateur '{nom_utilisateur}' introuvable.")
            return None
        
        # ----- 4. Vérification du mot de passe -----
        if not verifier_mdp(mot_de_passe, utilisateur["mot_de_passe"]):
            afficher_erreur("Mot de passe incorrect.")
            return None
        
        # ----- 5. Connexion réussie - Stockage en session -----
        session_utilisateur = {
            "id_user": utilisateur["id_user"],
            "nom_utilisateur": utilisateur["nom_utilisateur"],
            "email": utilisateur["email"]
        }
        
        afficher_succes(f"Connexion réussie ! Bonjour {nom_utilisateur} !")
        return session_utilisateur
        
    except Error as e:
        afficher_erreur(f"Erreur base de données : {e}")
        return None
    
    finally:
        if cursor:
            cursor.close()
        if conn:
            fermer_connexion(conn)


# ==================== F03 — DÉCONNEXION ====================

def deconnexion():
    """
    F03 — Déconnexion de l'utilisateur
    """
    global session_utilisateur
    
    if session_utilisateur:
        nom = session_utilisateur["nom_utilisateur"]
        session_utilisateur = None
        afficher_info(f"À bientôt {nom} ! Vous êtes déconnecté.")
    else:
        afficher_alerte("Aucun utilisateur connecté.")


# ==================== FONCTIONS UTILITAIRES ====================

def est_connecte():
    """
    Vérifie si un utilisateur est actuellement connecté
    """
    return session_utilisateur is not None


def get_session():
    """
    Retourne la session utilisateur actuelle
    """
    return session_utilisateur


def afficher_profil():
    """
    Affiche les informations de l'utilisateur connecté
    """
    if session_utilisateur:
        afficher_titre("MON PROFIL")
        print(f"ID Utilisateur : {session_utilisateur['id_user']}")
        print(f"Nom            : {session_utilisateur['nom_utilisateur']}")
        print(f"Email          : {session_utilisateur['email']}")
    else:
        afficher_alerte("Aucun utilisateur connecté.")


# ==================== TEST ====================

# Ce bloc s'exécute UNIQUEMENT si on lance CE fichier directement
if __name__ == "__main__":
    print("\n" + "=" * 50)
    print("TEST DU MODULE UTILISATEUR".center(50))
    print("=" * 50)
    
    print("\n1. Test de hashage :")
    test_mdp = "monMotDePasse123"
    hash_test = hasher_mdp(test_mdp)
    print(f"   Mot de passe : {test_mdp}")
    print(f"   Hash SHA-256 : {hash_test}")
    print(f"   Vérification : {'OK' if verifier_mdp(test_mdp, hash_test) else 'ÉCHEC'}")
    
    print("\n2. Test d'inscription :")
    print("   (Vous pouvez tester l'inscription ici)")
    
    print("\n3. Pour tester l'application complète, lancez main.py")
    print("=" * 50)