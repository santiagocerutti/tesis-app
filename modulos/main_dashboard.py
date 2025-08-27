import streamlit as st
import pandas as pd
import plotly.express as px
from modulos.graficos import figura_implementacion


# Etiquetas y colores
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
}
category_labels = {
    'axion_nops': 'Axion (Nevertreated)',
    'shell_aux': 'Shell',
    'ypf_aux': 'YPF',
    'ps_expres': 'Parada Sanguchera Express',
    'ps_normal': 'Parada Sanguchera Normal',
    'tratada_aux': 'Parada Sanguchera',
}
custom_colors = {
    'tratada_aux': 'rgb(196, 77, 138)',
    'ps_expres': 'rgb(196, 77, 138)',
    'ps_normal': 'rgb(196, 77, 138)',
    'axion_nops': 'rgb(198,0,101)',
    'shell_aux': 'rgb(255,209,0)',
    'ypf_aux': 'rgb(65, 109, 204)'
}

def main_dashboard():
    st.title("Dashboard Tesis")
    st.markdown("""
    Este gráfico muestra las cantidades vendidas de combustible en los grupos de estaciones de servicio correspondientes. 
    - Puedes elegir la variable a graficar y los grupos debajo.
    """)
    df = pd.read_csv("index.csv")
    numeric_cols = df.select_dtypes(include=["number"]).columns.tolist()
    time_col = "id_t"
    default_y = 'volumen_index' if 'volumen_index' in numeric_cols else numeric_cols[0]
    y_col_label = st.selectbox(
        "**Seleccioná la variable a graficar:**",
        [variable_labels.get(col, col) for col in numeric_cols],
        index=numeric_cols.index(default_y)
    )
    y_col = [col for col in numeric_cols if variable_labels.get(col, col) == y_col_label][0]
    group_col = 'id'
    all_ids = df[group_col].unique().tolist()
    default_ids = [i for i in all_ids if i not in ['ps_expres', 'ps_normal']]
    selected_ids = st.multiselect(
        '**Seleccioná qué grupo de EESS graficar:**',
        options=[category_labels.get(cat, cat) for cat in all_ids],
        default=[category_labels.get(cat, cat) for cat in default_ids]
    )
    # Map back to original ids
    selected_ids_raw = [cat for cat in all_ids if category_labels.get(cat, cat) in selected_ids]
    df = df[df[group_col].isin(selected_ids_raw)]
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
    for trace in fig.data:
        if trace.name in ['ps_expres', 'ps_normal']:
            trace.line['dash'] = 'dash'
        trace.name = category_labels.get(trace.name, trace.name)
    fig.update_layout(
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=1.08,
            xanchor="center",
            x=0.5
        ),
        margin=dict(t=80, b=80),
    )
    st.plotly_chart(fig, use_container_width=True, height=800)

    st.markdown("**Figura 2. Implementación de las Paradas Sangucheras**")
    df_impl = pd.read_csv("implementacion.csv")
    fig_impl = figura_implementacion(df_impl)
    st.plotly_chart(fig_impl, use_container_width=True, height=300)


