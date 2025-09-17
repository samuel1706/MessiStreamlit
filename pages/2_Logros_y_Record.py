import streamlit as st

st.title("Logros y Récords de Lionel Messi")
st.write("""
- 8 Balones de Oro (récord).
- Máximo goleador del FC Barcelona.
- Campeón del Mundial 2022.
- Más de 800 goles en su carrera (aprox.).
""")
st.image("images/messi_balon.jpg", caption="Messi con un Balón de Oro", use_container_width=True)

opcion = st.radio("Elige una categoría:", ["Balones de Oro", "Títulos con clubes", "Títulos con Argentina"])
if opcion == "Balones de Oro":
    st.write("Messi ha ganado 8 Balones de Oro.")
elif opcion == "Títulos con clubes":
    st.write("Con Barcelona: Ligas, Champions y copas.")
else:
    st.write("Con Argentina: Mundial 2022, Copa América 2021.")
