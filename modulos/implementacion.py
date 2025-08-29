import streamlit as st
import pandas as pd
from modulos.grafico_implementacion import figura_implementacion

def implementacion():
    st.title("Implementación de las Paradas Sangucheras")
    st.markdown("**Figura 2. Implementación de las Paradas Sangucheras**")
    df = pd.read_csv("implementacion.csv")
    fig = figura_implementacion(df)
    st.plotly_chart(fig, use_container_width=True, height=600)