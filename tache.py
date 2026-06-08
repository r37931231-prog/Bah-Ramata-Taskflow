# tache.py
import mysql.connector
from utilisateur import get_session

# Configuration MySQL
CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",  # METTEZ VOTRE MOT DE PASSE ICI
    "database": "taskflow_db"
}

def get_config():
    return CONFIG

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


# ==================== F04 — AJOUTER UNE TÂCHE ====================
def ajouter_tache():
    session = get_session()
    if not session:
        afficher_erreur("Vous devez être connecté")
        return False
    
    afficher_titre("AJOUTER UNE TÂCHE")
    
    titre = input("Titre de la tâche : ").strip()
    if not titre:
        afficher_erreur("Le titre est obligatoire")
        return False
    
    description = input("Description (optionnelle) : ").strip()
    if not description:
        description = None
    
    date_echeance = input("Date d'échéance (AAAA-MM-JJ) : ").strip()
    if not date_echeance:
        date_echeance = None
    
    print("\nPriorités :")
    print("1. basse")
    print("2. normale")
    print("3. haute")
    print("4. urgente")
    
    choix = input("Votre choix (1-4) [défaut: 2] : ").strip() or "2"
    priorites = {"1": "basse", "2": "normale", "3": "haute", "4": "urgente"}
    priorite = priorites.get(choix, "normale")
    
    conn = None
    cursor = None
    
    try:
        conn = mysql.connector.connect(**get_config())
        cursor = conn.cursor()
        
        sql = """
            INSERT INTO TACHE (titre, description, date_echeance, priorite, statut, id_user)
            VALUES (%s, %s, %s, %s, 'a_faire', %s)
        """
        cursor.execute(sql, (titre, description, date_echeance, priorite, session["id_user"]))
        conn.commit()
        
        afficher_succes(f"Tâche '{titre}' ajoutée avec succès !")
        return True
        
    except Exception as e:
        afficher_erreur(f"Erreur : {e}")
        return False
    finally:
        if cursor:
            cursor.close()
        if conn:
            conn.close()


# ==================== F05 — VOIR LES TÂCHES ====================
def voir_taches():
    session = get_session()
    if not session:
        afficher_erreur("Vous devez être connecté")
        return
    
    conn = mysql.connector.connect(**get_config())
    cursor = conn.cursor(dictionary=True)
    
    try:
        cursor.execute("""
            SELECT id_tache, titre, description, date_echeance, priorite, statut
            FROM TACHE
            WHERE id_user = %s
            ORDER BY 
                CASE priorite
                    WHEN 'urgente' THEN 1
                    WHEN 'haute' THEN 2
                    WHEN 'normale' THEN 3
                    WHEN 'basse' THEN 4
                END
        """, (session["id_user"],))
        
        taches = cursor.fetchall()
        
        if not taches:
            afficher_info("Aucune tâche trouvée")
            return
        
        afficher_titre("MES TÂCHES")
        for t in taches:
            couleur = "\033[91m" if t['priorite'] == 'urgente' else "\033[93m" if t['priorite'] == 'haute' else "\033[97m"
            symboles = {'a_faire': '[ ]', 'en_cours': '[~]', 'terminee': '[X]', 'annulee': '[-]'}
            symbole = symboles.get(t['statut'], '[ ]')
            
            print(f"\n  {symbole} {couleur}#{t['id_tache']} - {t['titre']}\033[0m")
            print(f"     Priorité: {t['priorite']} | Statut: {t['statut']}")
            if t['date_echeance']:
                print(f"     Échéance: {t['date_echeance']}")
        
    except Exception as e:
        afficher_erreur(f"Erreur : {e}")
    finally:
        cursor.close()
        conn.close()


# ==================== VOIR TÂCHES SIMPLES (pour catégories/étiquettes) ====================
def voir_taches_simples():
    """Affiche un aperçu simple des tâches (ID + titre)"""
    session = get_session()
    if not session:
        return
    
    conn = mysql.connector.connect(**get_config())
    cursor = conn.cursor(dictionary=True)
    
    try:
        cursor.execute(
            "SELECT id_tache, titre FROM TACHE WHERE id_user = %s ORDER BY id_tache",
            (session["id_user"],)
        )
        taches = cursor.fetchall()
        
        if not taches:
            print("\n  Aucune tâche")
        else:
            print("\n--- MES TÂCHES ---")
            for t in taches:
                print(f"  {t['id_tache']}. {t['titre']}")
        
    except Exception as e:
        print(f"Erreur : {e}")
    finally:
        cursor.close()
        conn.close()


# ==================== F07 — MODIFIER UNE TÂCHE ====================
def modifier_tache():
    session = get_session()
    if not session:
        afficher_erreur("Vous devez être connecté")
        return
    
    voir_taches()
    
    try:
        id_tache = int(input("\nID de la tâche à modifier : "))
    except ValueError:
        afficher_erreur("ID invalide")
        return
    
    conn = mysql.connector.connect(**get_config())
    cursor = conn.cursor(dictionary=True)
    
    try:
        cursor.execute("SELECT * FROM TACHE WHERE id_tache = %s AND id_user = %s", 
                      (id_tache, session["id_user"]))
        tache = cursor.fetchone()
        
        if not tache:
            afficher_erreur("Tâche non trouvée")
            return
        
        afficher_titre(f"MODIFICATION - {tache['titre']}")
        print("(Laissez vide pour conserver la valeur actuelle)\n")
        
        nouveau_titre = input(f"Titre [{tache['titre']}] : ").strip()
        titre = nouveau_titre if nouveau_titre else tache['titre']
        
        nouvelle_desc = input(f"Description [{tache['description'] or 'Aucune'}] : ").strip()
        description = nouvelle_desc if nouvelle_desc else tache['description']
        
        nouvelle_date = input(f"Date échéance [{tache['date_echeance'] or 'Non définie'}] : ").strip()
        date_echeance = nouvelle_date if nouvelle_date else tache['date_echeance']
        
        print(f"\nPriorité actuelle: {tache['priorite']}")
        print("Nouvelle priorité (basse/normale/haute/urgente) : ")
        nouvelle_prio = input().strip()
        priorite = nouvelle_prio if nouvelle_prio in ['basse','normale','haute','urgente'] else tache['priorite']
        
        print("\nNouveau statut (a_faire/en_cours/terminee/annulee) : ")
        nouveau_statut = input().strip()
        statut = nouveau_statut if nouveau_statut in ['a_faire','en_cours','terminee','annulee'] else tache['statut']
        
        cursor.execute("""
            UPDATE TACHE 
            SET titre=%s, description=%s, date_echeance=%s, priorite=%s, statut=%s 
            WHERE id_tache=%s
        """, (titre, description, date_echeance, priorite, statut, id_tache))
        conn.commit()
        
        afficher_succes("Tâche modifiée avec succès !")
        
    except Exception as e:
        afficher_erreur(f"Erreur : {e}")
    finally:
        cursor.close()
        conn.close()


# ==================== F09 — SUPPRIMER UNE TÂCHE ====================
def supprimer_tache():
    session = get_session()
    if not session:
        afficher_erreur("Vous devez être connecté")
        return
    
    voir_taches()
    
    try:
        id_tache = int(input("\nID de la tâche à supprimer : "))
    except ValueError:
        afficher_erreur("ID invalide")
        return
    
    conn = mysql.connector.connect(**get_config())
    cursor = conn.cursor()
    
    try:
        cursor.execute("SELECT titre FROM TACHE WHERE id_tache = %s AND id_user = %s", 
                      (id_tache, session["id_user"]))
        tache = cursor.fetchone()
        
        if not tache:
            afficher_erreur("Tâche non trouvée")
            return
        
        confirm = input(f"Supprimer '{tache[0]}' ? (o/N) : ").strip().lower()
        
        if confirm == 'o':
            cursor.execute("DELETE FROM TACHE WHERE id_tache = %s", (id_tache,))
            conn.commit()
            afficher_succes("Tâche supprimée !")
        else:
            afficher_info("Suppression annulée")
        
    except Exception as e:
        afficher_erreur(f"Erreur : {e}")
    finally:
        cursor.close()
        conn.close()