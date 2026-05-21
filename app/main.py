import streamlit as st
import pandas as pd
import plotly.express as px

st.write("APP INICIOU")

# =========================
# CONFIGURAÇÃO DA PÁGINA
# =========================

st.set_page_config(
    page_title="Dashboard Financeiro",
    page_icon="📈",
    layout="wide"
)

# =========================
# TÍTULO
# =========================

st.title("📊 Dashboard Financeiro")

st.markdown("---")

# =========================
# LER EXCEL
# =========================

arquivo = "data/vendas.xlsx"

df = pd.read_excel(arquivo)
st.write(df.columns)
# =========================
# TRANSFORMAR DADOS
# =========================

# Colunas fixas
# Colunas fixas
colunas_fixas = ["Conta"]

# Colunas que NÃO queremos transformar
colunas_excluir = [
    "Variação Trimestral",
    "Variação Anual"
]

# Pegando apenas colunas de períodos
colunas_periodos = [
    col for col in df.columns
    if col not in colunas_fixas + colunas_excluir
]

# Converter formato
df_long = df.melt(
    id_vars=colunas_fixas,
    value_vars=colunas_periodos,
    var_name="Periodo",
    value_name="Valor"
)

# Remover linhas inválidas
# Remover linhas vazias
df_long = df_long.dropna()

# Converter valores para número
df_long["Valor"] = pd.to_numeric(
    df_long["Valor"],
    errors="coerce"
)

# Remover valores inválidos
df_long = df_long.dropna(subset=["Valor"])

# =========================
# FILTRO
# =========================

st.sidebar.header("Filtros")

conta = st.sidebar.multiselect(
    "Selecione as Contas",
    df_long["Conta"].unique(),
    default=df_long["Conta"].unique()
)

df_filtrado = df_long[
    df_long["Conta"].isin(conta)
]

# =========================
# KPIs
# =========================

total = df_filtrado["Valor"].sum()

media = df_filtrado["Valor"].mean()

maximo = df_filtrado["Valor"].max()

# =========================
# KPIs VISUAIS
# =========================

col1, col2, col3 = st.columns(3)

col1.metric(
    "💰 Valor Total",
    f"{total:,.0f}"
)

col2.metric(
    "📈 Média",
    f"{media:,.0f}"
)

col3.metric(
    "🚀 Máximo",
    f"{maximo:,.0f}"
)

st.markdown("---")

# =========================
# GRÁFICO LINHA
# =========================

grafico_linha = px.line(
    df_filtrado,
    x="Periodo",
    y="Valor",
    color="Conta",
    markers=True,
    title="Evolução Financeira"
)

st.plotly_chart(
    grafico_linha,
    use_container_width=True
)

# =========================
# GRÁFICO BARRAS
# =========================

grafico_barra = px.bar(
    df_filtrado,
    x="Periodo",
    y="Valor",
    color="Conta",
    barmode="group",
    title="Comparação por Período"
)

st.plotly_chart(
    grafico_barra,
    use_container_width=True
)

# =========================
# TABELA
# =========================

st.subheader("📋 Dados Financeiros")

st.dataframe(
    df_filtrado,
    use_container_width=True
)