import sqlite3
from config import DB_PATH

def get_connection():
    conn = sqlite3.connect(DB_PATH, check_same_thread=False)
    conn.row_factory = sqlite3.Row  # Pour accéder par nom de colonne
    return conn

def init_database():
    conn = get_connection()
    c = conn.cursor()
    
    # Table parkings
    c.execute('''CREATE TABLE IF NOT EXISTS parkings (
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 nom TEXT UNIQUE NOT NULL,
                 adresse TEXT,
                 places_max INTEGER DEFAULT 100)''')
    
    # Table utilisateurs
    c.execute('''CREATE TABLE IF NOT EXISTS utilisateurs (
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 username TEXT UNIQUE NOT NULL,
                 password_hash TEXT NOT NULL,
                 role TEXT DEFAULT 'agent',  -- admin ou agent
                 parking_id INTEGER,
                 FOREIGN KEY (parking_id) REFERENCES parkings(id))''')
    
    # Table vehicules
    c.execute('''CREATE TABLE IF NOT EXISTS vehicules (
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 plaque TEXT NOT NULL,
                 heure_entree TEXT,
                 heure_sortie TEXT,
                 parking_id INTEGER,
                 photo_path TEXT,
                 FOREIGN KEY (parking_id) REFERENCES parkings(id))''')
    
    # Table plaques autorisées
    c.execute('''CREATE TABLE IF NOT EXISTS autorises (
                 id INTEGER PRIMARY KEY AUTOINCREMENT,
                 plaque TEXT NOT NULL,
                 parking_id INTEGER,
                 abonnement TEXT,
                 FOREIGN KEY (parking_id) REFERENCES parkings(id))''')
    
    # Parking par défaut
    c.execute("INSERT OR IGNORE INTO parkings (nom, adresse) VALUES (?, ?)",
              ("Parking Test Ébène", "Cybercity, Ébène"))
    
    conn.commit()
    conn.close()