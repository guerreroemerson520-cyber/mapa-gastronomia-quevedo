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
    [
    {
        "nombre": "Bolones del Negro",
        "categoria": "Desayunos",
        "descripcion": "El mejor bolon tradicional.",
        "lat": -1.0214792179457879, 
        "lon": -79.4613289806933,
        "contacto": "+593 98 279 4745"
    },
    {
        "nombre": "Marisquería Juan Camarón",
        "categoria": "Marisco",
        "descripcion": "El mejor marisco fresco.",
        "lat": -1.0307259865325469, 
        "lon": -79.46928805681226,
        "contacto": "+593 5-275-8049"
    },
    {
        "nombre": "Chifa Miraflores",
        "categoria": "China",
        "descripcion": "El mejor chaulafan.",
        "lat": -1.0308692946103661, 
        "lon": -79.4697220794537,
        "contacto": "+593 96 813 2172"
    },
    {
        "nombre": "Mary Mar",
        "categoria": "Marisco",
        "descripcion": "el mejor camaron.",
        "lat": -1.0309491178809733, 
        "lon": -79.46995912853168,
        "contacto": "+593 98 557 8086"
    },
    {
        "nombre": "Chifa \"Muralla\"",
        "categoria": "China",
        "descripcion": "El mejor chaulafan mixto.",
        "lat": -1.0304723891067527, 
        "lon": -79.46859611245526,
        "contacto": "+593 99 302 0804"
    },
    {
        "nombre": "La Terraza El Mirador",
        "categoria": "Restaurante",
        "descripcion": "Comida variada y picadas nocturnas con gran vista panorámica.",
        "lat": -1.0264,
        "lon": -79.4673,
        "contacto": "+593 98 102 7815"
    },
    {
        "nombre": "Lux Restobar",
        "categoria": "Restobar",
        "descripcion": "Bebidas y comida variada al pie de la Ruta del Río.",
        "lat": -1.0125,
        "lon": -79.4648,
        "contacto": "+593 95 906 9328"
    },
    {
        "nombre": "Santorini Restaurant | Quevedo",
        "categoria": "Restaurante",
        "descripcion": "Platos locales e internacionales en un ambiente cómodo para cenas.",
        "lat": -1.0416,
        "lon": -79.4691,
        "contacto": "+593 98 921 9597"
    },
    {
        "nombre": "ROOFTOP SPORT BAR",
        "categoria": "Restobar",
        "descripcion": "Ambiente deportivo para ver partidos con opciones de piqueos.",
        "lat": -1.0342,
        "lon": -79.4741,
        "contacto": "+593 98 000 6558"
    },
    {
        "nombre": "Chifa Express el original.com",
        "categoria": "China",
        "descripcion": "Menú rápido con porciones abundantes de chaulafán y platos combinados.",
        "lat": -1.0315,
        "lon": -79.4698,
        "contacto": "Sin contacto"
    },
    {
        "nombre": "Chifa XiangLong",
        "categoria": "China",
        "descripcion": "Sazón asiática tradicional y atención constante.",
        "lat": -1.0331,
        "lon": -79.4752,
        "contacto": "+593 96 973 2211"
    },
    {
        "nombre": "Chifa China",
        "categoria": "China",
        "descripcion": "Opción céntrica y tradicional ideal para almuerzos familiares.",
        "lat": -1.0258,
        "lon": -79.4631,
        "contacto": "Sin contacto"
    },
    {
        "nombre": "Pizzería La Fiamma",
        "categoria": "Pizzería",
        "descripcion": "Masas de excelente calidad y gran variedad de pizzas artesanales.",
        "lat": -1.0210,
        "lon": -79.4625,
        "contacto": "+593 99 713 6070"
    },
    {
        "nombre": "BOHO GARDEN PLAZA",
        "categoria": "Restaurante",
        "descripcion": "Plaza gastronómica con excelente ambiente y variedad de platos en la Ruta del Río.",
        "lat": -1.0118,
        "lon": -79.4645,
        "contacto": "+593 96 314 2601"
    },
    {
        "nombre": "Fritadas de Reina restaurant",
        "categoria": "Tradicional",
        "descripcion": "Especialidad en fritadas tradicionales con sazón local criolla.",
        "lat": -1.0185,
        "lon": -79.4610,
        "contacto": "+593 99 473 7623"
    }
]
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
