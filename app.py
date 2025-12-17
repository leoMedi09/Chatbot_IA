import streamlit as st
from dotenv import load_dotenv
from src.brain import HardwareExpert 

# Cargar variables de entorno
load_dotenv()

# Configuración de UI
st.set_page_config(page_title="TechMatch AI", page_icon="💻")
st.title("TechMatch: Tu Asesor Experto")

# Inicializar el cerebro de la IA y el historial
if "expert" not in st.session_state:
    st.session_state.expert = HardwareExpert()
    
# Inicializar el historial con un saludo si está vacío
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant", 
            "content": "¡Hola! Soy **TechMatch**, tu asesor experto en hardware. 💻\n\n¿Buscas una laptop nueva o quieres armar una PC? Cuéntame qué uso le darás y cuál es tu presupuesto para empezar."
        }
    ]

# Dibujar mensajes del historial
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Input del usuario
if prompt := st.chat_input("¿En qué puedo ayudarte hoy?"):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Obtener respuesta usando la clase HardwareExpert
    with st.chat_message("assistant"):
        stream = st.session_state.expert.get_response(st.session_state.messages)
        full_response = st.write_stream(stream)
    
    st.session_state.messages.append({"role": "assistant", "content": full_response})