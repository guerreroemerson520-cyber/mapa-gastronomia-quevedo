import streamlit as st
import folium
from streamlit_folium import st_folium
from datetime import datetime
import requests  # Librería para enviar datos por internet

# 1. Configuración de la página web
st.set_page_config(page_title="Mapa Gastronómico Popular", layout="wide")

st.title("🗺️ Mapa Digital de Gastronomía Popular")
st.markdown("### *Ubicación de pequeños negocios tradicionales para la promoción económica local*")
st.write("---")

# 2. Base de datos con tus locales reales de Quevedo
negocios = [
    {
        "nombre": "Bolones del Negro",
        "categoria": "Desayunos",
        "descripcion": "El mejor bolon tradicional.",
        "lat": -1.0214792179457879, "lon": -79.4613289806933,
        "contacto": "Sin contacto"
    },
    {
        "nombre": "Marisqueria Juan Camaron'",
        "categoria": "Marisco",
        "descripcion": "El mejor marisco fresco.",
        "lat": -1.0307259865325469, "lon": -79.46928805681226,
        "contacto": "Sin contacto"
    },
    {
        "nombre": "Chifa miraflores",
        "categoria": "China",
        "descripcion": "El mejor chaulafan.",
        "lat": -1.0308692946103661, "lon": -79.4697220794537,
        "contacto": "Sin contacto"
    },
    {
        "nombre": "Mary Mar",
        "categoria": "Marisco",
        "descripcion": "el mejor camaron.",
        "lat": -1.0309491178809733, "lon": -79.46995912853168,
        "contacto": "Sin contacto"
    },
    {
        "nombre": "Chifa 'muralla'",
        "categoria": "China",
        "descripcion": "El mejor chaulafan mixto.",
        "lat": -1.0304723891067527, "lon": -79.46859611245526,
        "contacto": "Sin contacto"
    }
]

# ⚠️ PEGA AQUÍ TU URL DE GOOGLE APPS SCRIPT QUE COPIASTE EN EL PASO 2
URL_GOOGLE_SHEETS = "https://script.google.com/macros/s/AKfycbxqQK5YfETyB2NB5op_1dAG8MD7ZPLQ6LUx_jd49SghXN2I-iK_lYeAXNA4JZ6cvf59Sg/exec"

# 3. Barra lateral - Filtros y Registro rápido
st.sidebar.header("Filtros y Gestión")
categorias = ["Todos"] + list(set([n["categoria"] for n in negocios]))
categoria_seleccionada = st.sidebar.selectbox("Filtrar por categoría:", categorias)

st.sidebar.write("---")
st.sidebar.subheader("📢 Registrar Nuevo Negocio")
st.sidebar.caption("Formulario conectado a la nube en tiempo real (Google Sheets).")

with st.sidebar.form("registro_negocio", clear_on_submit=True):
    nuevo_nombre = st.text_input("Nombre del negocio:")
    nueva_cat = st.text_input("Categoría (ej: Postres, Almuerzos):")
    nueva_desc = st.text_area("Descripción de su especialidad:")
    submit = st.form_submit_button("Enviar solicitud")
    
    if submit:
        if nuevo_nombre and nueva_cat and nueva_desc:
            fecha_registro = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            
            # Preparamos el paquete de datos para mandar a internet
            datos_registro = {
                "fecha": fecha_registro,
                "nombre": nuevo_nombre,
                "categoria": nueva_cat,
                "descripcion": nueva_desc
            }
            
            try:
                # Enviamos los datos a Google Sheets mediante una petición POST
                respuesta = requests.post(URL_GOOGLE_SHEETS, json=datos_registro)
                
                if respuesta.status_code == 200:
                    st.sidebar.success(f"¡Éxito! '{nuevo_nombre}' guardado en la nube de Google Sheets.")
                else:
                    st.sidebar.error("Error al conectar con Google Sheets.")
            except Exception as e:
                st.sidebar.error(f"Error de conexión: {e}")
        else:
            st.sidebar.error("Por favor, llena todos los campos del formulario.")

# 4. Filtrado de datos
if categoria_seleccionada != "Todos":
    negocios_filtrados = [n for n in negocios if n["categoria"] == categoria_seleccionada]
else:
    negocios_filtrados = negocios

# 5. Renderizado del mapa interactivo
st.subheader("📍 Explora los sabores locales")

mapa = folium.Map(location=[negocios[0]["lat"], negocios[0]["lon"]], zoom_start=15, control_scale=True)

for n in negocios_filtrados:
    popup_html = f"""
    <div style="font-family: Arial, sans-serif; width: 200px;">
        <h4 style="margin: 0 0 5px 0; color: #d35400;">{n['nombre']}</h4>
        <p><b>Categoría:</b> {n['categoria']}</p>
        <p>{n['descripcion']}</p>
        <p style="font-size: 12px; color: #555;">📞 {n['contacto']}</p>
    </div>
    """
    folium.Marker(
        location=[n["lat"], n["lon"]],
        popup=folium.Popup(popup_html, max_width=250),
        tooltip=n["nombre"],
        icon=folium.Icon(color="orange", icon="cutlery", prefix="fa")
    ).add_to(mapa)

st_folium(mapa, width=1000, height=500)

# 6. Lista informativa inferior
st.write("---")
st.subheader("📋 Directorio de Emprendimientos")
for n in negocios_filtrados:
    with st.expander(f"✨ {n['nombre']} ({n['categoria']})"):
        st.write(f"**Especialidad:** {n['descripcion']}")
        st.write(f"**Contacto directo:** {n['contacto']}")