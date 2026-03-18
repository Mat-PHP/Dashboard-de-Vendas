import streamlit as st
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt

conn = sqlite3.connect("vendas.db")
df = pd.read_sql("SELECT * FROM vendas", conn)

st.title("📊 Dashboard de Vendas")

df['data'] = pd.to_datetime(df['data'])
data_inicio = st.date_input("Data inicial", df['data'].min())
data_fim = st.date_input("Data final", df['data'].max())

df_filtrado = df[(df['data'] >= pd.to_datetime(data_inicio)) &
                 (df['data'] <= pd.to_datetime(data_fim))]

st.metric("💰 Total de Vendas", f"R$ {df_filtrado['valor'].sum():,.2f}")
st.metric("🛒 Quantidade de Vendas", len(df_filtrado))

st.subheader("Vendas por Produto")
produtos = df_filtrado.groupby("produto")["valor"].sum()

fig, ax = plt.subplots()
produtos.plot(kind="bar", ax=ax)
st.pyplot(fig)

st.subheader("Vendas por Mês")
df_filtrado['mes'] = df_filtrado['data'].dt.to_period('M')
mes = df_filtrado.groupby("mes")["valor"].sum()

fig2, ax2 = plt.subplots()
mes.plot(ax=ax2)
st.pyplot(fig2)

conn.close()
