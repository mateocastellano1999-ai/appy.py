import streamlit as st

# Configuración inicial
st.set_page_config(page_title="Asistente Virtual Aduanero", page_icon="🛃", layout="wide")

# Título principal
st.title("🛃 Asistente Virtual Aduanero")
st.markdown("Ayuda rápida sobre regulaciones, checklist de documentos y guía para el personal de importación/exportación.")

# Crear pestañas
tab1, tab2, tab3 = st.tabs(["💬 Chat rápido", "📑 Buscar regulación", "🕑 Historial"])

# -------- TAB 1: CHAT RÁPIDO --------
with tab1:
    st.subheader("💬 Chat rápido (preguntas libres)")
    pregunta = st.text_input("Escribe tu pregunta (ejemplo: *¿Qué documentos necesito para exportar café a Alemania?*)")
    
    if st.button("Enviar pregunta", key="chat"):
        # Simulación de respuesta
        st.info("**Asistente:** Para exportar café a Alemania necesitas: certificado fitosanitario, factura comercial, y etiquetado en alemán.")

# -------- TAB 2: BÚSQUEDA --------
with tab2:
    st.subheader("📑 Buscar regulación específica")
    col1, col2 = st.columns(2)

    with col1:
        pais = st.selectbox("🌍 Selecciona el país", ["Alemania", "Colombia", "EE.UU.", "España"])
    with col2:
        producto = st.selectbox("📦 Selecciona el producto", ["Café", "Cacao", "Banano", "Flores"])

    if st.button("Buscar regulación", key="buscar"):
        st.success(f"""
        **Regulación para {producto} en {pais}:**
        - 📑 Documentos: Factura comercial, certificado fitosanitario, declaración aduanera.  
        - 💰 Arancel: 5%  
        - 🏷️ Etiquetado: En idioma oficial de {pais}  
        - 🔗 Fuente: [Reglamento Oficial](https://ec.europa.eu/)  
        """)

# -------- TAB 3: HISTORIAL --------
with tab3:
    st.subheader("🕑 Historial de consultas")
    st.warning("Aquí se mostrará el historial de preguntas y respuestas en futuras versiones.")

