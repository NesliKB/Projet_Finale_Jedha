
import streamlit as st
import pandas as pd
import joblib
import json
from pathlib import Path

# =========================
# CONFIGURATION
# =========================

MODELS_DIR = Path("outputs/models")
META_PATH = MODELS_DIR / "metadata.json"

st.set_page_config(
    page_title="Prédiction des marchés financiers",
    page_icon="📈",
    layout="wide"
)

# =========================
# CHARGEMENT DES DONNÉES
# =========================

@st.cache_resource
def load_metadata():
    with open(META_PATH, "r") as f:
        return json.load(f)

@st.cache_resource
def load_model(model_path):
    return joblib.load(model_path)

# =========================
# INTERFACE
# =========================

st.title("📈 Prédiction de la direction des actifs financiers")

st.markdown("""
Cette application permet de visualiser les résultats des modèles de classification
pour prédire la hausse ou la baisse des actifs financiers étudiés.
""")

# Chargement metadata
metadata = load_metadata()

assets = list(metadata.keys())
asset = st.sidebar.selectbox("Choisir un actif", assets)

st.sidebar.markdown("### Informations")
st.sidebar.write("Actif sélectionné :", asset)

# Infos modèle
st.subheader(f"Résultats pour : {asset}")

metrics = metadata[asset]["metrics"]

col1, col2, col3 = st.columns(3)

col1.metric("Accuracy", metrics["acc"])
col2.metric("AUC", metrics["auc"])
col3.metric("F1-score", metrics["f1"])

st.markdown("---")

# Features utilisées
st.subheader("Variables utilisées par le modèle")

features = metadata[asset]["features"]
st.dataframe(pd.DataFrame(features, columns=["Features"]))

st.markdown("---")

st.info("Les modèles détaillés et les prédictions sont générés dans les scripts de machine learning.")
