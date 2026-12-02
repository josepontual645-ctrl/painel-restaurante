"""
Geração de gráficos interativos com Plotly a partir das análises do analise.py.
Cada função devolve um dicionário (data + layout) pronto para ser serializado em JSON.
"""
import json

import pandas as pd
import plotly.graph_objects as go

from analise import vendas_por_unidade


def faturamento_por_unidade():
    """Gera um gráfico de barras com o faturamento de cada unidade."""
    dados = vendas_por_unidade()
    df = pd.DataFrame(dados)

    if df.empty:
        unidades = []
        faturamentos = []
    else:
        # Converte as colunas do Pandas para listas nativas do Python
        unidades = df["unidade"].tolist()
        faturamentos = df["faturamento"].tolist()

    fig = go.Figure(
        data=[
            go.Bar(
                x=unidades,
                y=faturamentos,
                marker_color="#0030D6",
                hovertemplate="<b>%{x}</b><br>Faturamento: R$ %{y:,.2f}<extra></extra>",
            )
        ]
    )

    fig.update_layout(
        margin=dict(l=48, r=20, t=20, b=40),
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        xaxis=dict(title="Unidade", showgrid=False),
        yaxis=dict(title="Faturamento (R$)", gridcolor="#F0F1F3", tickprefix="R$ "),
        height=320,
    )

    return json.loads(fig.to_json())


# Dicionário usado pela rota GET /api/graficos/{nome} no server.py
GRAFICOS = {
    "faturamento-unidade": faturamento_por_unidade,
}
