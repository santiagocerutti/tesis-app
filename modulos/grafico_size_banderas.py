import streamlit as st
import pandas as pd

import plotly.express as px
from modulos.config import custom_colors

def grafico_size_banderas():
    st.title("Distribución de tamaños por bandera")
    df = pd.read_csv("size_banderas.csv")
    # Obtener fechas únicas ordenadas
    fechas = sorted(df['id_t'].unique())
    # Selector de fecha
    fecha_sel = st.select_slider(
        'Seleccioná la fecha (mes):',
        options=fechas,
        value=fechas[-1]
    )
    # Filtrar por fecha seleccionada
    df_sel = df[df['id_t'] == fecha_sel].copy()
    # Ordenar los bins de size correctamente
    def size_sort_key(s):
        # Extrae el primer número del rango para ordenar
        try:
            return int(s.split('-')[0])
        except:
            return 0
    size_order = sorted(df['size'].unique(), key=size_sort_key)
    df_sel['size'] = pd.Categorical(df_sel['size'], categories=size_order, ordered=True)
    # Gráfico de líneas para cada bandera SOLO para la fecha seleccionada
    fig = px.line(
        df_sel,
        x='size',
        y='_freq',
        color='bandera_desagregada',
        color_discrete_map=custom_colors,
        labels={
            'size': 'Tamaño (m3/mes)',
            '_freq': 'Cantidad de EESS',
            'bandera_desagregada': 'Bandera'
        },
        markers=True
    )
    fig.update_layout(
        title=f"Distribución de tamaños por bandera - {fecha_sel}",
        yaxis=dict(range=[0, 300], dtick=50)
    )
    st.plotly_chart(fig, use_container_width=True, height=600)
