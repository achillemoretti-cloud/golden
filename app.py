import streamlit as st
import google.generativeai as genai

# --- CONFIGURAZIONE PRIVATA (Solo tu la vedi) ---
st.set_page_config(page_title="La Mia App AI Pubblica", page_icon="🚀")

# Recupera la chiave in modo sicuro dai "Secrets" di Streamlit
if "GOOGLE_API_KEY" in st.secrets:
    genai.configure(api_key=st.secrets["GOOGLE_API_KEY"])
else:
    st.error("Chiave API non configurata!")

# Qui imposti il comportamento dell'IA (System Instruction)
model = genai.GenerativeModel('gemini-1.5-flash', 
                              system_instruction="Tu sei un assistente esperto in...")

# --- INTERFACCIA PUBBLICA (Quello che vede il mondo) ---
st.title("Benvenuti nella mia App")
st.write("Interagisci con l'intelligenza artificiale qui sotto.")

user_input = st.chat_input("Scrivi qui la tua domanda...")

if user_input:
    with st.chat_message("user"):
        st.write(user_input)
    
    with st.chat_message("assistant"):
        response = model.generate_content(user_input)
        st.write(response.text)