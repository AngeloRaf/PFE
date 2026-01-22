# views/admin_page.py
import streamlit as st
from controllers.admin_controller import (
    afficher_gestion_parkings,
    afficher_gestion_utilisateurs,
    afficher_gestion_autorises
)

def afficher_admin_page(user_role: str):
    if user_role != "admin":
        st.error("Accès réservé aux administrateurs uniquement.")
        return

    st.header("🛠️ Panneau d'Administration")
    st.markdown("Gestion complète du système : parkings, utilisateurs et plaques autorisées.")

    tab1, tab2, tab3 = st.tabs(["Parkings", "Utilisateurs", "Plaques autorisées"])

    with tab1:
        afficher_gestion_parkings()

    with tab2:
        afficher_gestion_utilisateurs()

    with tab3:
        afficher_gestion_autorises()