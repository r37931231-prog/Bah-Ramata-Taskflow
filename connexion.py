# connexion.py
import mysql.connector
from mysql.connector import Error

# Informations de connexion - À MODIFIER avec vos identifiants MySQL
CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",  # METTEZ VOTRE MOT DE PASSE MySQL ICI
    "database": "taskflow_db",
    "charset": "utf8mb4"
}


def obtenir_connexion():
    """
    Ouvre et retourne une connexion à la base de données.
    Retourne None si la connexion échoue.
    """
    try:
        conn = mysql.connector.connect(**CONFIG)
        return conn
    except Error as e:
        print(f"Erreur de connexion à la base de données : {e}")
        return None


def fermer_connexion(conn):
    """
    Ferme proprement la connexion si elle est ouverte.
    """
    if conn and conn.is_connected():
        conn.close()


def test_connexion():
    """
    Fonction de test pour vérifier la connexion à MySQL.
    Affiche "Connexion réussie" ou le message d'erreur.
    """
    print("=" * 50)
    print("TEST DE CONNEXION À MYSQL".center(50))
    print("=" * 50)
    
    print(f"\nTentative de connexion à :")
    print(f"  - Hôte     : {CONFIG['host']}")
    print(f"  - Base     : {CONFIG['database']}")
    print(f"  - Utilisateur : {CONFIG['user']}")
    print()
    
    conn = obtenir_connexion()
    
    if conn:
        print("✓ Connexion réussie !")
        print(f"  Version MySQL : {conn.get_server_info()}")
        print(f"  Base de données : {CONFIG['database']}")
        
        # Vérifier que les tables existent
        cursor = conn.cursor()
        cursor.execute("SHOW TABLES")
        tables = cursor.fetchall()
        
        if tables:
            print(f"\n  Tables trouvées : {len(tables)}")
            for table in tables:
                print(f"    - {table[0]}")
        else:
            print("\n  ⚠ Aucune table trouvée. Exécutez d'abord les scripts SQL.")
        
        fermer_connexion(conn)
        return True
    else:
        print("✗ Échec de la connexion !")
        print("\nVérifiez que :")
        print("  1. MySQL est démarré")
        print("  2. Le mot de passe dans CONFIG est correct")
        print("  3. La base de données 'taskflow_db' existe")
        print("  4. L'utilisateur a les droits d'accès")
        return False


# Ce bloc s'exécute UNIQUEMENT si on lance CE fichier directement
if __name__ == "__main__":
    test_connexion()