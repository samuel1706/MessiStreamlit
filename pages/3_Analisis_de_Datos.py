import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Análisis Estadístico de Lionel Messi")
st.write("Análisis de goles y asistencias por temporada (ejemplo).")

df = pd.read_csv("data/messi_stats.csv")

st.subheader("Tabla de Datos")
st.dataframe(df)

st.subheader("Goles por temporada")
fig, ax = plt.subplots()
ax.bar(df["Temporada"], df["Goles"])
ax.set_xlabel("Temporada")
ax.set_ylabel("Goles")
st.pyplot(fig)

st.subheader("Asistencias por temporada")
fig2, ax2 = plt.subplots()
ax2.plot(df["Temporada"], df["Asistencias"], marker="o")
ax2.set_xlabel("Temporada")
ax2.set_ylabel("Asistencias")
st.pyplot(fig2)

st.subheader("Distribución total Goles vs Asistencias")
fig3, ax3 = plt.subplots()
ax3.pie([df["Goles"].sum(), df["Asistencias"].sum()], labels=["Goles", "Asistencias"], autopct="%1.1f%%")
st.pyplot(fig3)

st.write("""
**Interpretación:**  
- Observa las temporadas con picos de goles y asistencias.
- Compara si en algún año las asistencias superaron la proporción habitual.
""")
