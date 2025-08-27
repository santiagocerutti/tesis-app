import plotly.graph_objects as go
import pandas as pd


# HACER QUE EMPIECE EN 2021m1 EL EJE PARA QUE QUEDE IGUAL QUE EL DE ARRIBA
def figura_implementacion(df):
    def format_label(val):
        if pd.isna(val):
            return ''
        if val == 1:
            return '<span style="font-size:12px">1</span>'
        return str(int(val))
    labels_exp = [format_label(v) for v in df['paradas_exp']]
    labels_tot = [format_label(v) for v in df['paradas_cla']]
    fig = go.Figure()
    fig.add_bar(
        x=df['id_t'],
        y=df['paradas_exp'],
        name='PS Express',
        marker_color='rgba(196, 77, 138, 0.5)',
        text=labels_exp,
        textposition='outside',
        width=0.6
    )
    fig.add_bar(
        x=df['id_t'],
        y=df['paradas_cla'],
        name='PS Total',
        marker_color='rgba(196, 77, 138, 0.0)',
        marker_line_color='rgb(196, 77, 138)',
        marker_line_width=2,
        text=labels_tot,
        textposition='outside',
        width=0.6
    )
    fig.update_layout(
        barmode='overlay',
        xaxis_title='Mes',
        yaxis_title='Cantidad de estaciones de servicio',
        legend=dict(orientation="h", yanchor="bottom", y=1.08, xanchor="center", x=0.5),
        margin=dict(t=80, b=80),
        font=dict(size=16),
        bargap=0.2
    )
    return fig
