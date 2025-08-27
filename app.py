import streamlit as st
from modulos.main_dashboard import main_dashboard
from modulos.shares import otro_grafico
from modulos.implementacion import implementacion

# Sidebar para navegación
st.sidebar.title("Navegación")
page = st.sidebar.radio(
    "Ir a:",
    ("Dashboard principal", "Implementación PS", "Otro gráfico")
)

# Mostrar la hoja seleccionada
if page == "Dashboard principal":
    main_dashboard()
elif page == "Implementación PS":
    implementacion()
elif page == "Otro gráfico":
    otro_grafico()