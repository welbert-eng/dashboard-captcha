import streamlit as st
import sqlite3
import pandas as pd

DB = "api/data.db"

st.set_page_config(page_title="RPA Fiscal – Painel", layout="wide")
st.title("📊 RPA Fiscal – Status em Tempo Real")

conn = sqlite3.connect(DB)
df = pd.read_sql("SELECT * FROM logs ORDER BY timestamp DESC", conn)
conn.close()

col1, col2, col3 = st.columns(3)
col1.metric("Execuções", len(df))
col2.metric("Sucesso", (df["status"]=="sucesso").sum())
col3.metric("Falhas", (df["status"]=="falha").sum())

st.dataframe(df, use_container_width=True)