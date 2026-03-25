# Dashboard de Performance de Acoes - 2025

Aplicacao web em Python para analisar a performance das cotacoes de **Petrobras (PETR4)**, **Itau (ITUB4)** e **Vale (VALE3)** ao longo de 2025, com graficos interativos.

## Pre-requisitos

- Python 3.10 ou superior
- Conexao com a internet (para baixar os dados de cotacao)

## Instalacao

1. Abra o terminal na pasta do projeto

2. Instale as dependencias:

```bash
pip install -r requirements.txt
```

## Como rodar

Execute o comando abaixo no terminal:

```bash
streamlit run app.py
```

O navegador abrira automaticamente em **http://localhost:8501**.

## Funcionalidades

- **Filtros interativos**: selecao de acoes e intervalo de datas na barra lateral
- **Metricas resumo**: preco atual, variacao percentual, maxima e minima do periodo
- **Grafico de Linha**: evolucao do preco de fechamento das 3 acoes
- **Grafico Candlestick**: analise tecnica com abertura, fechamento, maxima e minima
- **Retorno Acumulado**: comparativo percentual de rendimento desde o inicio de 2025
- **Volume de Negociacao**: volume diario de negociacao por acao
