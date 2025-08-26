

import streamlit as st
import pandas as pd
import plotly.express as px



variable_labels = {
    'id_t': 'Mes',
    'volumen': 'Total Combustible (m3)',
    'q_c1': 'Nafta Súper (m3)',
    'q_c2': 'Nafta Premium (m3)',
    'q_c3': 'Gasoil (m3)',
    'q_c4': 'Gasoil Premium (m3)',
    'volumen_index': 'Total Combustible (Index)',
    'q_c1_index': 'Nafta Súper (Index)',
    'q_c2_index': 'Nafta Premium (Index)',
    'q_c3_index': 'Gasoil (Index)',
    'q_c4_index': 'Gasoil Premium (Index)',
    # ...agrega más si es necesario
}

category_labels = {
    'axion_nops': 'Axion (Nevertreated)',
    'shell_aux': 'Shell',
    'ypf_aux': 'YPF',
    'ps_expres': 'Parada Sanguchera Express',
    'ps_normal': 'Parada Sanguchera Normal',
    'tratada_aux': 'Parada Sanguchera',
    # ...agrega más si es necesario
}

# Colores personalizados para cada categoría de 'id'
custom_colors = {
    'tratada_aux': 'rgb(196, 77, 138)',
    'ps_expres': 'rgb(196, 77, 138)',
    'ps_normal': 'rgb(196, 77, 138)',
    'axion_nops': 'rgb(198,0,101)',
    'shell_aux': 'rgb(255,209,0)',
    'ypf_aux': 'rgb(65, 109, 204)'
}


# Titulo
st.title("Dashboard Tesis")
st.markdown("""
Este gráfico muestra las cantidades vendidas de combustible en los grupos de estaciones de servicio correspondientes. 
- Puedes elegir la variable a graficar en el panel lateral. 
- Están disponibles las variables en metros cúbicos y en índice (2021m1 base).
- Como referencia las paradas sangucheras comenzaron en 2022m1 y las expres en 2024m1.
""")

# Data
df = pd.read_csv("index.csv")

# Detectar columnas numéricas y de fecha/tiempo
numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()


# Sidebar: selección de variables (usando etiquetas)
time_col_label = st.sidebar.selectbox(
    "Seleccioná la variable de tiempo",
    [variable_labels.get(col, col) for col in ["id_t"]]
)
time_col = [col for col in ["id_t"] if variable_labels.get(col, col) == time_col_label][0]

default_y = 'volumen_index' if 'volumen_index' in numeric_cols else numeric_cols[0]
y_col_label = st.sidebar.selectbox(
    "Seleccioná la variable a graficar",
    [variable_labels.get(col, col) for col in numeric_cols],
    index=numeric_cols.index(default_y)
)
y_col = [col for col in numeric_cols if variable_labels.get(col, col) == y_col_label][0]
group_col = 'id'  # Fijar la columna de grupo/categoría a 'id'


# Checkboxes para elegir qué categorías mostrar (usando etiquetas)
all_ids = df[group_col].unique().tolist()
default_ids = [i for i in all_ids if i not in ['ps_expres', 'ps_normal']]
selected_ids = []
st.sidebar.markdown('**Seleccioná qué grupo de EESS graficar:**')
for cat in all_ids:
    checked = cat in default_ids
    label = category_labels.get(cat, cat)
    if st.sidebar.checkbox(label, value=checked, key=f"cat_{cat}"):
        selected_ids.append(cat)
df = df[df[group_col].isin(selected_ids)]

# Filtro por rango de fechas
if pd.api.types.is_numeric_dtype(df[time_col]) or pd.api.types.is_datetime64_any_dtype(df[time_col]):
    min_val, max_val = df[time_col].min(), df[time_col].max()
    range_vals = st.sidebar.slider("Rango de tiempo", min_value=int(min_val), max_value=int(max_val),
                                   value=(int(min_val), int(max_val)))
    df = df[(df[time_col] >= range_vals[0]) & (df[time_col] <= range_vals[1])]

# Si hay valores distintos a los definidos, usar color por defecto
unique_ids = df[group_col].unique()
color_discrete_map = {k: custom_colors.get(k, '#888') for k in unique_ids}


fig = px.line(
    df,
    x=time_col,
    y=y_col,
    color=group_col,
    markers=True,
    color_discrete_map=color_discrete_map,
    labels={
        time_col: variable_labels.get(time_col, time_col),
        y_col: variable_labels.get(y_col, y_col),
        group_col: 'Categoría'
    }
)

# Cambiar el estilo de línea a dash para 'ps_expres' y 'ps_normal' y mostrar etiquetas en la leyenda
for trace in fig.data:
    if trace.name in ['ps_expres', 'ps_normal']:
        trace.line['dash'] = 'dash'
    # Cambiar el nombre en la leyenda por la etiqueta
    trace.name = category_labels.get(trace.name, trace.name)


# Mover la leyenda arriba del gráfico para mejor visualización en mobile
fig.update_layout(
    legend=dict(
        orientation="h",
        yanchor="bottom",
        y=1.08,
        xanchor="center",
        x=0.5
    )
)
st.plotly_chart(fig, use_container_width=True, height=800)

# Mostrar primeras filas para referencia
#st.write("Vista previa de los datos:")
#st.dataframe(df.head())