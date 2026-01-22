# models/parking.py
from models.database import get_connection

class Parking:
    @staticmethod
    def get_all():
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT id, nom, adresse, places_max FROM parkings ORDER BY nom")
        parkings = [dict(row) for row in c.fetchall()]
        conn.close()
        return parkings

    @staticmethod
    def get_by_id(parking_id):
        conn = get_connection()
        c = conn.cursor()
        c.execute("SELECT * FROM parkings WHERE id = ?", (parking_id,))
        row = c.fetchone()
        conn.close()
        return dict(row) if row else None