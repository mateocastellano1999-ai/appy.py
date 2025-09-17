# app.py
import streamlit as st
import pandas as pd
import re

st.set_page_config(page_title="Asistente Virtual Aduanero", layout="wide")

# -----------------------------
# Datos simulados (puedes ampliar/editar)
# -----------------------------
regulaciones_data = [
    {
        "pais": "Alemania",
        "producto": "café",
        "resumen": "Arancel 5%. Certificado de calidad (fitosanitario) requerido. Etiquetado en alemán.",
        "documentos": [
            {"nombre": "Certificado Fitosanitario", "tipo": "PDF", "contenido": "Plantilla Certificado Fitosanitario..."},
            {"nombre": "Factura Comercial (proforma/definitiva)", "tipo": "DOC", "contenido": "Modelo Factura Comercial..."}
        ],
        "ultima_modificacion": "2025-08-15"
    },
    {
        "pais": "Alemania",
        "producto": "textiles",
        "resumen": "Arancel 12%. Inspección obligatoria en puerto. Certificado de origen preferencial si aplica.",
        "documentos": [
            {"nombre": "Certificado de Origen", "tipo": "PDF", "contenido": "Plantilla Certificado de Origen..."},
            {"nombre": "Packing List", "tipo": "XLS", "contenido": "Modelo Packing List..."}
        ],
        "ultima_modificacion": "2025-07-20"
    },
    {
        "pais": "India",
        "producto": "café",
        "resumen": "Arancel 3%. Licencia de exportación requerida para ciertos volúmenes. Control de residuos permitido.",
        "documentos": [
            {"nombre": "Licencia de Exportación", "tipo": "PDF", "contenido": "Instrucciones Licencia..."},
            {"nombre": "Factura Comercial", "tipo": "DOC", "contenido": "Modelo Factura..."}
        ],
        "ultima_modificacion": "2025-06-01"
    },
    {
        "pais": "Brasil",
        "producto": "acero",
        "resumen": "Arancel 18%. Medidas antidumping vigentes en ciertos subítems. Revisión técnica obligatoria.",
        "documentos": [
            {"nombre": "Declaración Técnica", "tipo": "PDF", "contenido": "Formato Declaración Técnica..."},
            {"nombre": "Certificado de Calidad", "tipo": "PDF", "contenido": "Formato Certificado..."}
        ],
        "ultima_modificacion": "2025-05-10"
    },
]

df_reg = pd.DataFrame(regulaciones_data)

# -----------------------------
# Funciones utilitarias
# -----------------------------
def buscar_regulaciones(pais=None, producto=None):
    resultados = df_reg.copy()
    if pais:
        resultados = resultados[resultados["pais"].str.lower().str.contains(pais.lower())]
    if producto:
        resultados = resultados[resultados["producto"].str.lower().str.contains(producto.lower())]
    return resultados

def responder_pregunta_libre(pregunta):
    """
    Respuesta simple basada en coincidencias de palabras clave en la DB simulada.
    Se puede reemplazar por llamada a IA (OpenAI) más adelante.
    """
    text = pregunta.lower()
    # buscar coincidencias pais+producto
    for _, row in df_reg.iterrows():
        if row["pais"].lower() in text and row["producto"].lower() in text:
            return f"Regulación para {row['producto'].title()} en {row['pais']}:\n{row['resumen']}\nÚltima modificación: {row['ultima_modificacion']}"
    # buscar por palabra clave producto
    for _, row in df_reg[df_reg["producto"].str.lower().apply(lambda x: x in text)].iterrows():
        return f"{row['pais']} - {row['producto'].title()}: {row['resumen']}"
    # buscar por país solo
    for _, row in df_reg[df_reg["pais"].str.lower().apply(lambda x: x in text)].iterrows():
        return f"{row['pais']} - {row['producto'].title()}: {row['resumen']}"
    # casos más generales:
    if re.search(r"documentos|qué necesita|qué requisitos|qué documentos", text):
        return "Dime el país y el producto (ej: 'documentos para exportar café a Alemania') para darte el checklist específico."
    return "No encontré una respuesta específica en la base simulada. Puedes consultar por país y producto, o escribir una pregunta más concreta."

def obtener_checklist(pais, producto):
    res = buscar_regulaciones(pais=pais, producto=producto)
    if res.empty:
        return None
    row = res.iloc[0]
    checklist = [doc["nombre"] for doc in row["documentos"]]
    return checklist, row["resumen"], row["ultima_modificacion"], row["documentos"]

# -----------------------------
# UI: Layout
# -----------------------------
st.title("🤖 Asistente Virtual Aduanero")
st.markdown("Ayuda rápida sobre regulaciones, checklist de documentos y guía para el personal de importación/exportación.")

col1, col2 = st.columns([2,1])

with col2:
    st.header("Buscar regulación")
    pais_sel = st.selectbox("País", options=[""] + sorted(df_reg["pais"].unique().tolist()))
    producto_sel = st.selectbox("Producto", options=[""] + sorted(df_reg["producto"].unique().tolist()))
    if st.button("Buscar"):
        resultados = buscar_regulaciones(pais=pais_sel, producto=producto_sel)
        if resultados.empty:
            st.warning("No se encontró información con esos filtros.")
        else:
            for _, r in resultados.iterrows():
                st.subheader(f"{r['producto'].title()} — {r['pais']}")
                st.write(r["resumen"])
                st.caption(f"Última modificación: {r['ultima_modificacion']}")
                if st.button(f"Ver checklist y documentos: {r['producto']} - {r['pais']}", key=f"docs_{r['pais']}_{r['producto']}"):
                    checklist, resumen, fecha, documentos = obtener_checklist(r['pais'], r['producto'])
                    if checklist:
                        st.markdown("**Checklist de documentos requeridos:**")
                        for doc in checklist:
                            st.write(f"- {doc}")
                        st.markdown("**Documentos disponibles (simulados):**")
                        for i, d in enumerate(documentos):
                            if st.button(f"Ver '{d['nombre']}'", key=f"view_{r['pais']}_{r['producto']}_{i}"):
                                st.info(f"Mostrando contenido simulado del documento: {d['nombre']}")
                                st.write(d['contenido'])

with col1:
    st.header("Chat rápido (preguntas libres)")
    if "historial" not in st.session_state:
        st.session_state.historial = []
    pregunta = st.text_input("Escribe tu pregunta (ej: '¿Qué documentos necesito para exportar café a Alemania?')")
    if st.button("Enviar pregunta"):
        if pregunta.strip() == "":
            st.warning("Escribe una pregunta.")
        else:
            resp = responder_pregunta_libre(pregunta)
            st.session_state.historial.append(("Usuario", pregunta))
            st.session_state.historial.append(("Asistente", resp))
    # Mostrar historial
    st.markdown("**Historial de conversación**")
    for quien, texto in st.session_state.historial[::-1]:
        if quien == "Usuario":
            st.markdown(f"**Tú:** {texto}")
        else:
            st.markdown(f"**Asistente:** {texto}")

st.markdown("---")
st.markdown("### Acciones sugeridas y siguientes pasos")
st.markdown("""
- Integrar IA (OpenAI) para respuestas más naturales y manejo de contexto.
- Conectar base de regulaciones real (CSV/DB) y añadir versión y fuente (link del boletín).
- Añadir funcionalidad de subida de documentos (PDF) y búsqueda por contenido (OCR si hace falta).
- Registrar consultas frecuentes (analytics) para construir un FAQ y respuestas preaprobadas.
""")
