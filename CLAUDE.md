# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

A Streamlit dashboard for analyzing Brazilian stock performance (PETR4, ITUB4, VALE3) in 2025, using Yahoo Finance data via yfinance. All UI text is in Portuguese (Brazilian).

## Commands

- **Install dependencies:** `pip install -r requirements.txt`
- **Run the app:** `streamlit run app.py`
- The app runs at http://localhost:8501

## Architecture

Single-file Streamlit app (`app.py`) with this flow:

1. **Configuration** — page config, ticker/color mappings (`TICKERS`, `CORES` dicts)
2. **Sidebar filters** — stock multiselect and date range inputs (constrained to 2025)
3. **Data fetching** — `baixar_dados()` downloads via yfinance, cached with `@st.cache_data(ttl=3600)`. Handles MultiIndex column flattening from yfinance.
4. **Visualizations** — four Plotly charts: closing price line chart, candlestick (single stock selector), cumulative return (%), and trading volume (grouped bars)

## Key Details

- Requires Python 3.10+ and internet access for live stock data
- Currency is BRL (R$); tickers use `.SA` suffix for B3 (Brazilian exchange)
- Dependencies: streamlit, yfinance, plotly, pandas

## GitHub & Auto-sync

- **Repositório:** https://github.com/euaraujomarcos/dashboard-acoes-brasileiras
- **Auto-sync:** configurado via hook `Stop` em `.claude/settings.json`. Após cada resposta do Claude que modifica arquivos, o hook executa automaticamente `git add -A`, cria um commit com timestamp e faz `git push origin master`.
- **GitHub CLI:** instalado em `C:\Program Files\GitHub CLI\gh.exe`, autenticado como `euaraujomarcos`.
- Para sincronizar manualmente: `cd` para o diretório do projeto e execute `git add -A && git commit -m "mensagem" && git push origin master`.
