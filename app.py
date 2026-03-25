import streamlit as st
import yfinance as yf
import plotly.graph_objects as go
import pandas as pd
from datetime import date

# Configuracao da pagina
st.set_page_config(
    page_title="Dashboard de Acoes 2025",
    page_icon="📈",
    layout="wide",
)

st.title("Dashboard de Performance de Acoes - 2025")
st.markdown("Analise comparativa das cotacoes de **Petrobras (PETR4)**, **Itau (ITUB4)** e **Vale (VALE3)** em 2025.")

# Tickers e nomes
TICKERS = {
    "PETR4.SA": "Petrobras (PETR4)",
    "ITUB4.SA": "Itau (ITUB4)",
    "VALE3.SA": "Vale (VALE3)",
}

CORES = {
    "PETR4.SA": "#1f77b4",
    "ITUB4.SA": "#ff7f0e",
    "VALE3.SA": "#2ca02c",
}

# Sidebar - Filtros
st.sidebar.header("Filtros")

acoes_selecionadas = st.sidebar.multiselect(
    "Selecione as acoes",
    options=list(TICKERS.keys()),
    default=list(TICKERS.keys()),
    format_func=lambda x: TICKERS[x],
)

data_inicio = st.sidebar.date_input("Data inicial", value=date(2025, 1, 1), min_value=date(2025, 1, 1), max_value=date(2025, 12, 31))
data_fim = st.sidebar.date_input("Data final", value=min(date.today(), date(2025, 12, 31)), min_value=date(2025, 1, 1), max_value=date(2025, 12, 31))

if data_inicio >= data_fim:
    st.error("A data inicial deve ser anterior a data final.")
    st.stop()

if not acoes_selecionadas:
    st.warning("Selecione pelo menos uma acao na barra lateral.")
    st.stop()


# Coleta de dados
@st.cache_data(ttl=3600)
def baixar_dados(tickers, inicio, fim):
    dados = {}
    for ticker in tickers:
        df = yf.download(ticker, start=inicio, end=fim, progress=False)
        if not df.empty:
            # Flatten MultiIndex columns if present
            if isinstance(df.columns, pd.MultiIndex):
                df.columns = df.columns.get_level_values(0)
            dados[ticker] = df
    return dados


dados = baixar_dados(acoes_selecionadas, data_inicio, data_fim)

if not dados:
    st.error("Nao foi possivel carregar os dados. Verifique sua conexao com a internet.")
    st.stop()

# Metricas resumo
st.subheader("Resumo do Periodo")
cols = st.columns(len(acoes_selecionadas))

for i, ticker in enumerate(acoes_selecionadas):
    df = dados[ticker]
    preco_atual = df["Close"].iloc[-1]
    preco_inicial = df["Close"].iloc[0]
    variacao = ((preco_atual - preco_inicial) / preco_inicial) * 100
    maxima = df["High"].max()
    minima = df["Low"].min()

    with cols[i]:
        st.metric(
            label=TICKERS[ticker],
            value=f"R$ {preco_atual:.2f}",
            delta=f"{variacao:.2f}%",
        )
        st.caption(f"Max: R$ {maxima:.2f} | Min: R$ {minima:.2f}")

st.divider()

# Grafico 1 - Evolucao do Preco (Linha)
st.subheader("Evolucao do Preco de Fechamento")

fig_linha = go.Figure()
for ticker in acoes_selecionadas:
    df = dados[ticker]
    fig_linha.add_trace(go.Scatter(
        x=df.index,
        y=df["Close"],
        mode="lines",
        name=TICKERS[ticker],
        line=dict(color=CORES[ticker]),
    ))

fig_linha.update_layout(
    xaxis_title="Data",
    yaxis_title="Preco de Fechamento (R$)",
    hovermode="x unified",
    template="plotly_white",
)
st.plotly_chart(fig_linha, use_container_width=True)

# Grafico 2 - Candlestick
st.subheader("Grafico Candlestick")

acao_candle = st.selectbox(
    "Selecione a acao para o candlestick",
    options=acoes_selecionadas,
    format_func=lambda x: TICKERS[x],
)

df_candle = dados[acao_candle]
fig_candle = go.Figure(data=[go.Candlestick(
    x=df_candle.index,
    open=df_candle["Open"],
    high=df_candle["High"],
    low=df_candle["Low"],
    close=df_candle["Close"],
    name=TICKERS[acao_candle],
)])

fig_candle.update_layout(
    xaxis_title="Data",
    yaxis_title="Preco (R$)",
    xaxis_rangeslider_visible=False,
    template="plotly_white",
)
st.plotly_chart(fig_candle, use_container_width=True)

# Grafico 3 - Retorno Acumulado
st.subheader("Retorno Acumulado (%)")

fig_retorno = go.Figure()
for ticker in acoes_selecionadas:
    df = dados[ticker]
    retorno = ((df["Close"] / df["Close"].iloc[0]) - 1) * 100
    fig_retorno.add_trace(go.Scatter(
        x=df.index,
        y=retorno,
        mode="lines",
        name=TICKERS[ticker],
        line=dict(color=CORES[ticker]),
    ))

fig_retorno.update_layout(
    xaxis_title="Data",
    yaxis_title="Retorno Acumulado (%)",
    hovermode="x unified",
    template="plotly_white",
)
st.plotly_chart(fig_retorno, use_container_width=True)

# Grafico 4 - Volume de Negociacao
st.subheader("Volume de Negociacao")

fig_volume = go.Figure()
for ticker in acoes_selecionadas:
    df = dados[ticker]
    fig_volume.add_trace(go.Bar(
        x=df.index,
        y=df["Volume"],
        name=TICKERS[ticker],
        marker_color=CORES[ticker],
        opacity=0.7,
    ))

fig_volume.update_layout(
    xaxis_title="Data",
    yaxis_title="Volume",
    barmode="group",
    hovermode="x unified",
    template="plotly_white",
)
st.plotly_chart(fig_volume, use_container_width=True)

st.divider()
st.caption("Dados obtidos via Yahoo Finance (yfinance). Valores em Reais (R$).")
