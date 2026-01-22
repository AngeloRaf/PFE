# controllers/admin_controller.py
import streamlit as st
import pandas as pd
from models.database import get_connection
from models.parking import Parking
from models.utilisateur import Utilisateur
from utils.security import hash_password

def afficher_gestion_parkings():
    st.subheader("Gestion des Parkings")

    # Charger les données actuelles
    parkings = Parking.get_all()
    df = pd.DataFrame(parkings)

    # Éditeur interactif
    edited_df = st.data_editor(
        df,
        column_config={
            "id": st.column_config.NumberColumn("ID", disabled=True),
            "nom": st.column_config.TextColumn("Nom", required=True),
            "adresse": st.column_config.TextColumn("Adresse"),
            "places_max": st.column_config.NumberColumn("Places max", min_value=10, step=10)
        },
        num_rows="dynamic",
        use_container_width=True,
        hide_index=False,
        key="parkings_editor"
    )

    if st.button("💾 Sauvegarder les modifications des parkings"):
        conn = get_connection()
        c = conn.cursor()

        # Simple sync : delete all then insert new (pour MVP, on optimisera plus tard)
        c.execute("DELETE FROM parkings")
        for _, row in edited_df.iterrows():
            if pd.notna(row['nom']):  # Skip lignes vides
                c.execute("""
                    INSERT INTO parkings (id, nom, adresse, places_max) 
                    VALUES (?, ?, ?, ?)
                """, (int(row['id']) if pd.notna(row['id']) else None, 
                      row['nom'], row['adresse'], int(row['places_max']) if pd.notna(row['places_max']) else 100))
        
        conn.commit()
        conn.close()
        st.success("Parkings mis à jour !")
        st.rerun()

def afficher_gestion_utilisateurs():
    st.subheader("Gestion des Utilisateurs")

    users = Utilisateur.get_all()
    df_users = pd.DataFrame(users)

    # Ajouter un formulaire pour nouveau user
    with st.expander("Ajouter un nouvel utilisateur"):
        new_username = st.text_input("Nom d'utilisateur")
        new_password = st.text_input("Mot de passe", type="password")
        new_role = st.selectbox("Rôle", ["admin", "agent"])
        new_parking_id = st.selectbox("Parking assigné (optionnel)", [0] + [p['id'] for p in Parking.get_all()], 
                                      format_func=lambda x: "Aucun" if x == 0 else next((p['nom'] for p in Parking.get_all() if p['id']==x), "?"))

        if st.button("Créer utilisateur"):
            if new_username and new_password:
                hashed = hash_password(new_password)
                conn = get_connection()
                c = conn.cursor()
                c.execute("""
                    INSERT INTO utilisateurs (username, password_hash, role, parking_id) 
                    VALUES (?, ?, ?, ?)
                """, (new_username, hashed, new_role, new_parking_id if new_parking_id != 0 else None))
                conn.commit()
                conn.close()
                st.success(f"Utilisateur {new_username} créé !")
                st.rerun()
            else:
                st.error("Nom d'utilisateur et mot de passe requis")

    # Édition des existants (simple : on peut étendre avec data_editor si besoin)
    st.write("Utilisateurs existants :")
    st.dataframe(df_users[['id', 'username', 'role', 'parking_id']])

def afficher_gestion_autorises():
    st.subheader("Gestion des Plaques Autorisée")

    conn = get_connection()
    df_aut = pd.read_sql_query("""
        SELECT a.id, a.plaque, p.nom as parking, a.abonnement 
        FROM autorises a 
        LEFT JOIN parkings p ON a.parking_id = p.id
    """, conn)
    conn.close()

    edited_aut = st.data_editor(
        df_aut,
        column_config={
            "id": st.column_config.NumberColumn(disabled=True),
            "plaque": st.column_config.TextColumn("Plaque", required=True),
            "parking": st.column_config.TextColumn("Parking", disabled=True),
            "abonnement": st.column_config.SelectboxColumn("Abonnement", options=["mensuel", "annuel", "visiteur", "autre"])
        },
        num_rows="dynamic"
    )

    if st.button("Sauvegarder plaques autorisées"):
        st.info("Fonctionnalité CRUD complète à implémenter dans la prochaine étape si besoin")
        # Logique similaire aux parkings...