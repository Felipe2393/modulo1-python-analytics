import streamlit as st
import pandas as pd
import io
from PIL import Image

# ============================================================
# CONFIGURACIÓN GENERAL
# ============================================================
st.set_page_config(
    page_title="Startup Financial Dashboard",
    page_icon="🚀",
    layout="wide"
)

# ============================================================
# ESTILO STARTUP TECNOLÓGICO
# ============================================================
st.markdown("""
<style>

/* Fondo oscuro degradado */
.stApp {
    background: linear-gradient(to right, #0f2027, #203a43, #2c5364);
    color: white;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background-color: #111827;
    color: white;
}

/* Títulos */
h1, h2, h3 {
    color: #00f5d4;
}

/* KPI Cards estilo startup */
.kpi-card {
    background: linear-gradient(135deg, #141e30, #243b55);
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    box-shadow: 0px 4px 20px rgba(0,255,255,0.2);
    border: 1px solid rgba(0,255,255,0.3);
    margin-bottom: 20px;
}

/* Botones modernos */
div.stButton > button {
    background: linear-gradient(90deg, #00f5d4, #00bbf9);
    color: black;
    font-weight: bold;
    border-radius: 10px;
    height: 3em;
}

/* Inputs */
div[data-baseweb="input"] {
    background-color: #1f2937;
    border-radius: 8px;
}

</style>
""", unsafe_allow_html=True)

# ============================================================
# SESSION STATE
# ============================================================
if "actividades" not in st.session_state:
    st.session_state.actividades = []

# ============================================================
# SIDEBAR CON LOGO Y NAVEGACIÓN
# ============================================================
try:
    logo = Image.open("assets/logo.png")
    st.sidebar.image(logo, width=180)
except:
    st.sidebar.write("🚀 Startup Dashboard")

st.sidebar.markdown("## 🚀 Navegación")

menu = st.sidebar.selectbox(
    "",
    ["Home", "Ejercicio 1", "Ejercicio 2", "Ejercicio 3", "Ejercicio 4"]
)

# ============================================================
# HOME
# ============================================================
if menu == "Home":

    st.title("🚀 Startup Financial Dashboard")

    try:
        st.image("assets/banner.jpg", use_container_width=True)
    except:
        st.info("Agrega un banner en la carpeta assets")

    st.markdown("""
    ### 👨‍💻 Autor
    **Felipe Reyes**  
    Especialización en Python for Analytics  
    Instituto DMC – Perú  
    2026

    ---
    ### 🎯 Objetivo del Proyecto
    Aplicación interactiva desarrollada en Streamlit que permite:

    - Registrar actividades financieras
    - Evaluar cumplimiento presupuestal
    - Calcular retornos esperados
    - Visualizar KPIs en tiempo real
    - Exportar resultados a Excel
    - Aplicar Programación Orientada a Objetos

    ---
    ### 🛠 Tecnologías
    Python | Streamlit | Pandas | POO | Programación Funcional
    """)

# ============================================================
# EJERCICIO 1 – VARIABLES Y CONDICIONALES
# ============================================================
elif menu == "Ejercicio 1":

    st.title("Ejercicio 1 – Variables y Condicionales")

    presupuesto = st.number_input("Ingrese el presupuesto", min_value=0.0)
    gasto = st.number_input("Ingrese el gasto", min_value=0.0)

    if st.button("Evaluar presupuesto"):

        diferencia = presupuesto - gasto

        if gasto <= presupuesto:
            st.success("El gasto está dentro del presupuesto.")
        else:
            st.warning("El presupuesto ha sido excedido.")

        st.write(f"Diferencia: {diferencia}")

# ============================================================
# EJERCICIO 2 – LISTAS Y DICCIONARIOS
# ============================================================
elif menu == "Ejercicio 2":

    st.title("Ejercicio 2 – Listas y Diccionarios")

    nombre = st.text_input("Nombre de la actividad")
    tipo = st.text_input("Tipo de actividad")
    presupuesto = st.number_input("Presupuesto", min_value=0.0)
    gasto_real = st.number_input("Gasto Real", min_value=0.0)

    if st.button("Agregar actividad"):

        actividad = {
            "nombre": nombre,
            "tipo": tipo,
            "presupuesto": presupuesto,
            "gasto_real": gasto_real
        }

        st.session_state.actividades.append(actividad)
        st.success("Actividad agregada correctamente")

    if st.session_state.actividades:

        df = pd.DataFrame(st.session_state.actividades)
        st.dataframe(df, use_container_width=True)

        # Mostrar estado de cada actividad
        for act in st.session_state.actividades:
            if act["gasto_real"] <= act["presupuesto"]:
                st.write(f"{act['nombre']} → Dentro del presupuesto")
            else:
                st.write(f"{act['nombre']} → Presupuesto excedido")

        # PLUS: KPIs
        col1, col2 = st.columns(2)
        col1.metric("Total Presupuesto", df["presupuesto"].sum())
        col2.metric("Total Gasto", df["gasto_real"].sum())

        # PLUS: gráfico de barras
        st.bar_chart(df.set_index("nombre")[["presupuesto", "gasto_real"]])

# ============================================================
# EJERCICIO 3 – FUNCIONES Y PROGRAMACIÓN FUNCIONAL
# ============================================================
elif menu == "Ejercicio 3":

    st.title("Ejercicio 3 – Funciones y Programación Funcional")

    if st.session_state.actividades:

        tasa = st.slider("Tasa de retorno", 0.0, 1.0, 0.1)
        meses = st.number_input("Meses", min_value=1, value=1)

        def calcular_retorno(actividad, tasa, meses):
            return actividad["presupuesto"] * tasa * meses

        if st.button("Calcular retornos"):

            resultados = list(
                map(
                    lambda x: calcular_retorno(x, tasa, meses),
                    st.session_state.actividades
                )
            )

            for actividad, retorno in zip(st.session_state.actividades, resultados):
                st.write(f"{actividad['nombre']} → Retorno esperado: {retorno}")

    else:
        st.warning("No hay actividades registradas en el Ejercicio 2.")

# ============================================================
# EJERCICIO 4 – PROGRAMACIÓN ORIENTADA A OBJETOS
# ============================================================
elif menu == "Ejercicio 4":

    st.title("Ejercicio 4 – Programación Orientada a Objetos")

    class Actividad:

        def __init__(self, nombre, tipo, presupuesto, gasto_real):
            self.nombre = nombre
            self.tipo = tipo
            self.presupuesto = presupuesto
            self.gasto_real = gasto_real

        def esta_en_presupuesto(self):
            return self.gasto_real <= self.presupuesto

        def mostrar_info(self):
            return f"{self.nombre} | Tipo: {self.tipo} | Presupuesto: {self.presupuesto} | Gasto: {self.gasto_real}"

    if st.session_state.actividades:

        for act in st.session_state.actividades:

            obj = Actividad(
                act["nombre"],
                act["tipo"],
                act["presupuesto"],
                act["gasto_real"]
            )

            st.write(obj.mostrar_info())

            if obj.esta_en_presupuesto():
                st.success("Dentro del presupuesto")
            else:
                st.warning("Presupuesto excedido")

    else:
        st.warning("No hay actividades registradas")