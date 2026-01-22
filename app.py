# app.py
from views.admin_page import afficher_admin_page
import streamlit as st
from models.database import init_database
from models.utilisateur import Utilisateur
from controllers.auth_controller import initialiser_session, require_login, logout
from models.parking import Parking

# === INITIALISATION ===
st.set_page_config(page_title="ParkSmart Maurice", layout="wide")
initialiser_session()

# Créer la base + admin par défaut (une seule fois)
init_database()
Utilisateur.creer_admin_par_defaut()  # Exécute seulement si admin n'existe pas

# === AUTHENTIFICATION ===
require_login()
logout()  # Bouton déconnexion en sidebar

# === INTERFACE APRÈS LOGIN ===
st.sidebar.success(f"Connecté : {st.session_state.user['username']} ({st.session_state.user['role']})")

# Sélection du parking
parkings = Parking.get_all()
if not parkings:
    st.error("Aucun parking configuré !")
    st.stop()

parking_names = [p['nom'] for p in parkings]
selected_parking_name = st.sidebar.selectbox("🏢 Choisir le parking", parking_names)
selected_parking = next(p for p in parkings if p['nom'] == selected_parking_name)
parking_id = selected_parking['id']

st.sidebar.markdown(f"""
**Parking sélectionné**  
{selected_parking['nom']}  
{selected_parking.get('adresse', '')}  
Places max : {selected_parking.get('places_max', '?')}
""")

# === Pages principales ===
page = st.sidebar.radio("Navigation", ["Tableau de bord", "Détection en direct", "Administration"])

if page == "Tableau de bord":
    st.header(f"Tableau de bord – {selected_parking['nom']}")
    st.info("🔧 Page en construction – stats, occupation, rapports ici bientôt !")

elif page == "Détection en direct":
    st.header(f"Détection plaques – {selected_parking['nom']}")
    st.warning("🔴 Caméra débranchée pour l'instant – on ajoute la détection proprement dans le prochain message !")

elif page == "Administration":
    st.header("Administration système")
    afficher_admin_page(st.session_state.user['role'])
#elif page == "Administration":
#    st.header("Administration système")
#    if st.session_state.user['role'] == "admin":
#        st.subheader("Gestion des parkings et utilisateurs bientôt ici")
#    else:
#        st.warning("Accès réservé aux administrateurs")