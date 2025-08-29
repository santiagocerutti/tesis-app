from modulos.grafico_size_banderas import grafico_size_banderas
import streamlit as st
from modulos.main_dashboard import main_dashboard
from modulos.shares import otro_grafico
from modulos.implementacion import implementacion

# Sidebar para navegación
st.sidebar.title("Navegación")
page = st.sidebar.radio(
    "Ir a:",
    ("Dashboard principal", "Implementación PS", "Distribución tamaños", "Otro gráfico")
)

# Mostrar la hoja seleccionada
if page == "Dashboard principal":
    main_dashboard()
elif page == "Implementación PS":
    implementacion()
elif page == "Distribución tamaños":
    grafico_size_banderas()
elif page == "Otro gráfico":
    otro_grafico()