import streamlit as st
import pandas as pd

# Configurazione stile Iubenda (Colori: Blu, Bianco, Grigio Chiaro)
st.set_page_config(page_title="Titanium Sentinel - Compliance Solutions", layout="wide")

st.markdown("""
    <style>
    .main { background-color: #f4f7f9; }
    .stButton>button { width: 100%; border-radius: 5px; height: 3em; background-color: #0073e6; color: white; border: none; }
    .stButton>button:hover { background-color: #005bb5; color: white; }
    .price-card { padding: 20px; border-radius: 10px; background-color: white; border: 1px solid #e0e6ed; text-align: center; }
    .price-header { color: #34495e; font-size: 24px; font-weight: bold; }
    .price-value { color: #0073e6; font-size: 32px; font-weight: bold; margin: 10px 0; }
    </style>
    """, unsafe_allow_html=True)

# --- HEADER ---
st.image("https://img.icons8.com/fluency/96/shield.png", width=60)
st.title("Soluzioni di Compliance per il tuo Business")
st.write("Software di auditing forense allineato agli standard ISO 9001 e ISO 27001[cite: 96].")

st.markdown("---")

# --- TABELLA PREZZI (STILE IUBENDA) ---
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""<div class="price-card">
        <div class="price-header">Basic</div>
        <div class="price-value">€ 199</div>
        <p>Ideale per piccoli professionisti</p>
        <hr>
        <p align="left">✅ 10 Audit Mensili</p>
        <p align="left">✅ Analisi HFLS Base</p>
        <p align="left">❌ Report PDF Personalizzato</p>
    </div>""", unsafe_allow_html=True)
    if st.button("Scegli Basic", key="b1"):
        st.info("Reindirizzamento al pagamento...")

with col2:
    st.markdown("""<div class="price-card" style="border: 2px solid #0073e6;">
        <div class="price-header">Professional</div>
        <div class="price-value">€ 499</div>
        <p><b>Il più scelto</b></p>
        <hr>
        <p align="left">✅ Audit Illimitati</p>
        <p align="left">✅ Analisi AML & GDPR [cite: 269, 271]</p>
        <p align="left">✅ Report PDF Certificato [cite: 359]</p>
    </div>""", unsafe_allow_html=True)
    if st.button("Scegli Professional", key="b2"):
        st.info("Reindirizzamento al pagamento...")

with col3:
    st.markdown("""<div class="price-card">
        <div class="price-header">Enterprise</div>
        <div class="price-value">€ 999</div>
        <p>Soluzione full-custom</p>
        <hr>
        <p align="left">✅ Supporto Prioritario</p>
        <p align="left">✅ Accesso API Core v18.0 [cite: 94]</p>
        <p align="left">✅ Ledger Immutabile [cite: 210]</p>
    </div>""", unsafe_allow_html=True)
    if st.button("Scegli Enterprise", key="b3"):
        st.info("Contatta l'ufficio commerciale")

st.markdown("---")

# --- SEZIONE SERVIZI ACCESSORI ---
st.subheader("I nostri servizi legali e tecnici")
acc1, acc2 = st.columns(2)
with acc1:
    st.markdown(f"**Audit Forense:** Gestito da David Zucchelli[cite: 3, 99].")
    st.markdown(f"**Consulenza Legale:** Disponibile tramite rete di partner accreditati.")
with acc2:
    st.markdown("**Localizzazione:** Via Roma 108e, Treviolo (BG)[cite: 14].")