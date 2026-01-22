# controllers/auth_controller.py
import streamlit as st
from models.utilisateur import Utilisateur

def initialiser_session():
    if "logged_in" not in st.session_state:
        st.session_state.logged_in = False
    if "user" not in st.session_state:
        st.session_state.user = None

def login():
    st.subheader("🔒 Connexion au système")
    with st.form("login_form"):
        username = st.text_input("Nom d'utilisateur")
        password = st.text_input("Mot de passe", type="password")
        submitted = st.form_submit_button("Se connecter")
        
        if submitted:
            user_info = Utilisateur.verifier_login(username, password)
            if user_info:
                st.session_state.logged_in = True
                st.session_state.user = user_info
                st.success(f"Bienvenue {username} !")
                st.rerun()
            else:
                st.error("Identifiants incorrects")

def logout():
    if st.sidebar.button("🚪 Déconnexion"):
        st.session_state.logged_in = False
        st.session_state.user = None
        st.rerun()

def require_login():
    if not st.session_state.logged_in:
        login()
        st.stop()