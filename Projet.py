# l'objectif  de ce TP est d'analyser la base de données E+C
# Analyser ACV (Analyse de Cycle de Vie)
# Grace à une application Streamlit

# instrcution pour exécuter l'application depuis VSCode en local
# conda activate Projet
# streamlit run Projet.py

# STEP 1 : Importation des librairies
import streamlit as st
import numpy as np
import pandas as pd
import matplotlib.puplot as plt
import seaborn as sns
import plotly.express as px

# STEP 2 : Présentation de l'application
st.title("Analyse ACV - E+C")
st.markdown("Bienvenue dans cette application d'analyse ACV")

# STEP 3 : Charger les données
uploaded_file = st.file_uploader(
    "Charger un fichier excel (.xlsx ou .xls)", type = ["xlsx", "xls"])

if uploaded_file is not None:
    try :
        df = pd.read_excel(uploaded_file, sheet_name="batiments", header=[0,1])   #lecture du fichier Excel par pandas
        df.columns = df.columns.droplevel(0) # supprime la premiere ligne de l'en tete
        st.success("Fichier chargé avec succès !")
        st.subheader("Apercu des 5 premiere données")
        st.dataframe(df.head(5))

        # STEP 4 : Scatter plot Plotly avec eges en ordonnée
        st.subheader("Nuage de points Plotly")
        if 'eges' in df.columns:
            x_candidate = [col for col in df.columns if col != 'eges']
            if x_candidate:
                x_col = st.selectbox("Sélectionnez la variable à afficher en abscisse", x_candidate)
                df_plot = df[[x_col, 'eges']].copy()
                fig = px.scatter(df_plot, x=x_col, y='eges', title=f"Nuage de points : {x_col} vs EGES")
                st.plotly_chart(fig)
            else:
                st.warning("Aucune variable disponible pour l'axe des abscisses.")
        else:
            st.warning("La colonne 'eges' est introuvable dans les données.")
    except Exception as e:
        st.error(f"Erreur lors du chargement du fichier : {e}")

