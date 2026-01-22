# models/utilisateur.py
from models.database import get_connection
from utils.security import hash_password, verify_password

class Utilisateur:
    @staticmethod
    def creer_admin_par_defaut():
        """Exécute une seule fois pour créer l'admin par défaut"""
        conn = get_connection()
        c = conn.cursor()
        username = "admin"
        password_clair = "maurice2026"  # CHANGE ÇA IMMÉDIATEMENT APRÈS PREMIER LOGIN !
        password_hash = hash_password(password_clair)
        
        c.execute("INSERT OR IGNORE INTO utilisateurs (username, password_hash, role) VALUES (?, ?, ?)",
                  (username, password_hash, "admin"))
        conn.commit()
        conn.close()

    @staticmethod
    def verifier_login(username: str, password: str):
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT password_hash, role FROM utilisateurs WHERE username = ?", (username,))
        row = c.fetchone()
        conn.close()
        
        if row and verify_password(password, row['password_hash']):
            return {"username": username, "role": row['role']}
        return None

    @staticmethod
    def get_all():
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT id, username, role, parking_id FROM utilisateurs")
        users = [dict(row) for row in c.fetchall()]
        conn.close()
        return users